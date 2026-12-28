# Serverless: coding version

Purpose
- Write functions that can be stopped, repeated or run side by side at any moment without losing work, doing it twice or breaking a rule.

Use it when
- The design entry or the design ticket says that the part runs on functions.
- You write or change a handler, a trigger, a time limit, a retry setting or a failure store.
- The runs are green, and work is late, missing or done twice.
- You move work between a function and a resident worker.

## Don't use it when

- The host already runs supervised processes and has room. A small worker that polls the same records is less to run. It needs the same saved work, claims and keys.
- One item takes longer than the time limit, or needs a connection that stays open. Use a job, a container or a worker.

Two things to leave out, while the rest still counts:

- The queue and the workflow engine, when one kind of work becomes due and gets done. A timer and a table are enough, as long as single runs meet the deadline.
- The claim and the second commit, when the whole effect is a change in your own database. One guarded transaction does it. Save the ID of the input in it, so that a repeat changes nothing.

## What it looks like in code

- **Handler.** A thin adapter. It reads the input, calls the application's own code, and reports the outcome. Pass the clock and the version of the input in, so that the decision can be tested without the platform.
- **Work record.** One row for each piece of work: what it is about and which revision, when it is due, how long it makes sense, its state, the next try, the tries so far, the claim and its end, the key, and the receipt.
- **Settings.** The trigger, the limits, the retries and the identity shape the behavior as much as the code does. They are part of the change.

**One effect outside** is two commits around one call:

```python
from typing import NamedTuple, Optional, Protocol


class ReplyLost(Exception):
    """The provider may have accepted the call. Nobody knows yet."""


class Notice(NamedTuple):
    text: str
    state: str


class Store(Protocol):
    def load(self, key: str) -> Notice: ...
    def authorize(self, key: str, claim: str) -> bool: ...
    def save_receipt(self, key: str, claim: str, receipt: str) -> bool: ...


class Provider(Protocol):
    def send(self, key: str, text: str) -> str: ...
    def lookup(self, key: str) -> Optional[str]: ...


def settle(key: str, claim: str, store: Store, provider: Provider) -> str:
    """Move one notice forward. Safe to call again after a crash."""
    notice = store.load(key)
    if notice.state not in {"ready", "unknown"}:
        return notice.state
    receipt = provider.lookup(key) if notice.state == "unknown" else None
    if receipt is None:
        if not store.authorize(key, claim):  # Commit 1: "unknown", one try used.
            return store.load(key).state
        try:
            receipt = provider.send(key, notice.text)
        except ReplyLost:
            return "unknown"
    saved = store.save_receipt(key, claim, receipt)  # Commit 2: "accepted".
    return "accepted" if saved else "unknown"
```

- This is safe only while the provider treats the same key and the same content as one request, even when two calls arrive at once. Without that, stop at "unknown", and let a person settle it.
- The text never changes under a key. A new text or a new address is a new piece of work with a new key.
- A clear refusal needs a branch of its own. See the provider's answers below.

**The first commit** decides whether the call may go out. Everything that may have changed is checked in the same write:

```python
import sqlite3


def authorize(db: sqlite3.Connection, key: str, claim: str, now: int) -> bool:
    """Allow one try. False means that this worker may not send."""
    with db:
        changed = db.execute(
            "UPDATE notice SET state = 'unknown', tries = tries + 1"
            " WHERE key = :key AND claim = :claim AND claim_until > :now AND next_try <= :now"
            " AND send_before > :now AND tries < 3 AND state IN ('ready', 'unknown')"
            " AND revision = (SELECT revision FROM orders WHERE orders.id = notice.order_id)",
            {"key": key, "claim": claim, "now": now},
        ).rowcount
    return changed == 1
```

- A claim (a lease) is a fresh token with an end time. One conditional update writes it into a due row, and only when no other claim is running. It lets another worker take over after a crash. It doesn't allow a call by itself.
- A worker whose claim has ended writes nothing more into the record, not even a receipt. The next worker finds that receipt with a lookup.
- The code that changes the order updates its notice in the same commit. So a change and a send can't slip past each other. A notice that is already "unknown" keeps its key until its outcome is known.
- Count a try when you allow it. A call that timed out has used one, too.
- `now` is passed in here only so that the sample can be tested. In the real statement, use the database's clock (rule 18).

**Working against the time limit:**

```python
from typing import Callable, Iterable


def sweep(
    due: Iterable[str],
    settle_one: Callable[[str], None],
    seconds_left: Callable[[], float],
    slowest_item: float,
) -> None:
    for key in due:
        if seconds_left() < slowest_item:
            return
        settle_one(key)
```

`slowest_item` covers the lookup, the call up to its own time limit, and both commits. What is left over stays due for the next run. Take the oldest work first.

**What is still warm** may be used again. Create clients outside the handler, and keep no user's data in them. A kept connection can be dead. Files in the scratch area can outlive a call, so clean up what is sensitive.

What each trigger needs from your code:

| Trigger | What to do |
| --- | --- |
| Direct call or HTTP | Answer after the commit. Save the caller's request key, the content and the result in that commit. The same request again gets the saved result, after the usual permission check. The same key with other content is refused |
| Asynchronous call | The platform only says "queued". If anybody will ask about the work, save it first, and hand out a reference of your own. Count finished work apart from accepted calls |
| Schedule | Look for due work in the table. Never tie one piece of work to one tick. If two runs at once would hurt, save the ID of the tick, and let only one run be active |
| File or object event | Fetch exactly the version that the event names. Compare your own version number before you apply the content. Check separately that an expected file came at all |
| Queue | Acknowledge each message by itself, once its outcome is saved or it is safely in the failure store. An error for the whole batch brings back the finished ones, too |
| Stream | Decide what later records may do while one fails. Save the position only up to the point where everything has an outcome |

On SQS, switch on partial batch responses, and return the message ID of each failed message as `itemIdentifier`. In a FIFO queue, stop at the first failure, and report it together with everything that you didn't process. If you delete messages yourself, use the receipt handle of the latest delivery.

Which ID is good for what:

| ID | Use it to recognize | It doesn't tell you |
| --- | --- | --- |
| Request key of the caller | The same request again, for one caller and one operation | Anything about another operation |
| Event ID, together with the name of its producer | The same fact again. A replay keeps the ID | Whether your work for it was done |
| Message ID and delivery receipt | The message, and this one delivery. They are for the acknowledgment | Whether the same fact came in another message |
| Record and revision | Input that is out of date | Whether the message went out |
| Key of the outside effect | One effect with one exact content at one provider | Whether it was delivered |

Never build an ID from a person and a time. It blocks two valid pieces of work, or lets one through again after a replay.

What the provider's answer means:

| Answer | Save | Next |
| --- | --- | --- |
| Accepted, with a receipt for this key | The receipt | Nothing. Accepted is not delivered |
| Refused before any effect, for a passing reason | The time of the next try, with backoff (a growing delay) and jitter (a random part in it) | Check that the work is still wanted, then try again |
| Refused for good | The reason, without personal data | A person looks |
| Timeout, lost connection, or unclear | "Unknown" | Look it up. Send again only under the conditions of rule 7 |

## Rules

Rules 1 to 15 have the same numbers and the same words in the design version.

1. **A function keeps nothing that matters in memory.** The platform can replace it at any moment, and functions that run side by side don't share anything. Use memory to be faster, never to decide what is true.
   Breaks: a list of finished IDs is empty after the next start, and the work is done again.
2. **Save the work in the same commit as the change that needs it (transactional outbox).** Two separate writes fail in both directions: a message about a change that never happened, or a change whose message got lost.
   Breaks: the code stops between the commit and the message, and the order never gets its notice.
3. **Say "done" only when the outcome is saved, or when the work is saved where something will pick it up.** After an acknowledgment, nobody else looks for that work.
   Breaks: the handler reports success while the call is still running, and the platform stops both.
4. **Expect every input again, late and out of order.** A trigger that delivers at least once can repeat after every lost acknowledgment. A promise of "exactly once" counts only for the unit and the scope that it names.
   Breaks: the outcome was saved, the acknowledgment got lost, and the second delivery sends again.
5. **Check the version and the state again at the moment of the change.** The input says what was true when it was sent.
   Breaks: a late input about the old pickup time replaces the new one.
6. **Save the intent before a call that changes something outside, and the outcome after it.** Between the two commits, the outcome is unknown. A crash there looks the same as a call that never went out.
   Breaks: the provider accepted, the code stopped, and no record says that there was a call.
7. **An unknown outcome is not a failure.** The effect may have happened. Look it up under its original key. Send again only with the same key and the same content, while the work still makes sense and the provider still recognizes the key. When that can't be known, a person settles it.
   Breaks: a timeout is saved as "failed", the next run takes a new key, and the customer gets two.
8. **One layer owns the retries of an effect, with a budget and a deadline.** Three layers with three tries each can make 27 calls for one piece of work.
   Breaks: the client, the queue and your code all retry, and a slow provider gets many times the load.
9. **A rule over shared records is kept in one transaction that every writer uses.** Reading first and writing later lets two writers both see "free".
   Breaks: two people reserve the last item, and a test with one session never shows it.
10. **Limit the load on what stands behind the functions.** New functions can start faster than a database or a provider can take them. Keep a share of the connections for the work that people wait for.
    Breaks: a burst of notices takes every connection, and nobody can place an order.
11. **Stop before the platform stops you.** A run that is cut off leaves an unknown outcome. Start the next item only when the time that is left covers it, together with saving its outcome.
    Breaks: the run ends between the call and the second commit, and one more outcome is unknown.
12. **Inputs, logs and failure stores carry references, never personal data.** Each of them is one more store, with readers and a lifetime of its own. A reference that can be matched with the real records needs protection, too.
    Breaks: the provider repeats an address in its error, and the address stays in the logs.
13. **Measure from due to done.** Green runs show only that functions started and ended.
    Breaks: every run ends well, and the oldest notice is two days old.
14. **A function runs under its own identity, with only the rights that it needs.** It never borrows the identity of the main application. A mistake in the function then can't reach what the application owns.
    Breaks: a function that sends notices can also change orders.
15. **A rollback of the code takes nothing back that was already done outside.** Keep a version running that can settle the old work.
    Breaks: the old code is back, and nothing in it can finish the refunds that are still open.

These are about the building itself:

16. **Keep no transaction open during a call to the outside.** It blocks everybody who needs the same records, and a rollback can't take the call back.
    Breaks: the provider is slow, and orders stand still.
17. **Wait for what you started, or save it.** When the handler returns, the platform may stop whatever still runs.
    Breaks: the send works on your machine, and gets lost now and then on the platform.
18. **Use the database's clock for due times, claims and holds, and read it after you hold the lock.** The clocks of different machines don't agree exactly. A request can also come in on time, and then wait for the lock until it is too late. In PostgreSQL, take `clock_timestamp()`, because `CURRENT_TIMESTAMP` is the start of the transaction.
    Breaks: a payment confirms a hold that had already run out.
19. **Give the last moment to the provider, too, if it can enforce one.** A check before the call can't stop a request that arrives late. If the provider can't enforce it, find out how late a request can arrive, and stop sending that much earlier. If you can't know that, don't send an unknown one again until somebody has settled it.
    Breaks: a request arrives after the provider has forgotten the key, and counts as a new one.
20. **Treat old work that is sent again like new work.** Before a replay (a redrive), check that it is still wanted, keep its key, and compare its age with the time that the provider remembers keys. It may have been done, moved or canceled since.
    Breaks: somebody sends the whole dead-letter queue again, and customers get last week's notices.

## Steps

Plan:

1. Read the design entry. Write down the outcome, the deadline, the last moment to send, and what happens to an unknown outcome.
2. For each trigger, write what acknowledges, when, who retries, and where failed work goes.
3. Write down the states of the work and the commit behind each move. Mark every gap between two commits.
4. Do the sums. Items in a run = (useful seconds minus seconds to scan) divided by the seconds for each item, rounded down, with the provider at its slowest. Then parallel functions times the connections of each.
5. List every writer of the same records, also scripts, imports and older versions that still run.

Build:

6. Begin with the decision as plain code, with the clock passed in. Then build the store, then the provider's adapter. The handler comes last.
7. Save the work together with the change that needs it. Guard the rule for every writer.
8. Set the limits, one layer of retries, the failure store and the identity.
9. Deploy it, and fire one safe, made-up input through the real trigger. Follow it to its saved outcome.

When something is live already:

10. **New form of an input.** First release readers that accept the old and the new form. Then switch the senders. Remove the old form when old messages, saved positions, replays and callbacks have run out. Keep the record of seen IDs longer than anything can be replayed.
11. **Another runner,** such as from a function to a worker. Keep the table, the states and the keys. Let the new runner only watch and count at first. Stop new claims in the old one, and let its work end or expire. Settle what is unknown. Then let the new one claim.
12. **A feature that holds something.** Switching it off stops new holds. Keep a version running that settles the open ones.

Hand over:

13. Give the design engineer the live settings, read from the platform and not from the code: what each trigger points to, the deployed version, the schedule, batch and retry settings, the time limit, the limit on parallel functions, the failure store, and the rights of each identity.
14. Say what you tested on the real platform, and what nobody has tested yet.

## Tests that prove it

Stop the code at each of these points, and run it again:

| Stopped | What has to happen next |
| --- | --- |
| After the change is saved, before any run | The next run finds the work |
| After the first commit, before the call | The state is "unknown". The lookup finds nothing, and one more try goes out under the same key |
| After the provider accepted, before the second commit | The lookup finds the receipt. Nothing is sent again |
| After the second commit, before the acknowledgment | The input comes again, and the saved outcome stops it |
| In the middle of a batch | Finished items can come back, too. The saved outcome stops them, and only the others get done |

Each kind of test shows something else:

| Test | What to do | What it can't show |
| --- | --- | --- |
| Unit | The decision, with the clock and the version passed in: too early, due, too late, old revision, no tries left | Whether the trigger is installed, or what the provider does |
| Contract | The real adapter in the provider's test mode: accepted, refused, timeout, the same key twice at once, the same key with other content, an arrival after the last moment, and a lookup later on | Races in your own database |
| Integration | Two real database sessions at once for each rule, held at a barrier to force the order. Then the crash points from the table above | The installed settings |
| Deployed | One safe input through the real trigger and identity, at each release. Look into the logs and the failure store for fields that don't belong there | Bursts and slow providers |
| Load | The worst burst with a slow provider. Watch the age of the oldest work and the free connections | Rare races |
| Recovery | A backlog of made-up work, and a restored backup. Compare with the provider before anything is sent again | - |

## What a break looks like

| What you see | What it means | First repair |
| --- | --- | --- |
| A global list of finished IDs, or a lock in memory | Fresh and parallel functions don't see it | Move the guard into the store that saves the change. Use claims for work that only one may do |
| A check, and then an insert without a guard | Two writers can both pass the check, also with warm functions | A guard in the database for all writers, and a test with two sessions |
| A commit, and then a message | A crash between them loses the work | Save the work in the commit. Let the reader accept repeats |
| Green schedule logs, and the oldest work gets older | The timer works, and the work doesn't get done | An alert on overdue work. Then time the dispatch, the start, the calls and the outcome one by one |
| Old work goes out after its useful time | Retries have no last moment | One saved schedule of tries, with a budget and an end |
| A payment notice is dropped, because "this order is paid" | A repeated notice and a second charge look the same | Save the ID of the charge. Open a case for a second one |
| Whole inputs or provider errors in the logs | Personal data has a new home | A reference and a rough reason. The rest stays inside the protected store |
| A function that waits for a function that waits | Time limits and bills add up, and one lost answer starts several retries | Put one decision into one function. Save a handoff for the rest |

When harm is going on, stop the step that does it, and leave the rest running. Settle the unknown outcomes before you replay anything. A longer time limit and a replay of the whole queue can make it worse.

When it is slow, find out which wait has grown:

| What you see | Look at | What may help |
| --- | --- | --- |
| The wait grows before the code starts, in a burst | The limit on parallel functions, the ramp-up, the backlog | Spread scheduled work, or keep it in a queue. Raise the limit only if the database and the provider have room |
| A long start before the handler | The size of the package, clients and code that load early | Load less at the start, and measure the first call that needs the rest. Warm functions, only where a person waits |
| The handler starts at once, and then waits for connections | A new connection for each try, or a used-up pool | Use healthy clients again. Bound the pools over all functions |
| Many short runs, and old work | The rhythm, retries, or one stuck partition | Time the work from "due". Compare new work and retries with finished work |

## When to push back

| The design says | You found | Your proof |
| --- | --- | --- |
| Run it on functions | The load is steady, and a host has room | The arrivals for each hour, and the free capacity of the host |
| One run a minute meets the deadline | The burst doesn't fit | The sum for the slowest provider, and a run with a made-up burst |
| It happens exactly once | The provider doesn't recognize keys, or forgets them too early | Two sends with the same key in its test mode that had two effects |
| No outdated notice ever arrives | One that was handed over can't be called back | A change between the first commit and the arrival |
| Two parts each keep half of the rule | Two at once break it | Two real sessions that were forced to overlap |
| It fits the time limit | The slowest items don't | The measured times of the slowest calls, and how many there were |
| Warm functions cure the delay | The time is lost in the queue, the connections or the provider | The wait, split into its pieces |

## Watch for

- **A mock and green logs as proof.** A mock that always answers hides the moment between "accepted" and your commit. That moment is the one to test.
- **"Not found" in a lookup.** The first request may still be on its way. It doesn't allow a new key.
- **A limit on functions as a limit on connections.** Idle functions keep theirs open, and one run can make several calls at once.
- **Two settings that sound alike.** On Lambda, provisioned concurrency keeps functions warm. Reserved concurrency only limits them and sets a share aside.
- **Averages.** With 5 slow calls in 1,000, even the 99th percentile looks fine. Give the number of slow calls. Measure after a quiet time, in a sudden burst, and right after a release.
- **One guard for two things.** When a booking takes a person and a room, each of them needs a guard of its own. One guard over the pair stops only the case in which both are the same.
- **An answer from a person.** Check that it really came through the provider. It has to name the exact piece of work, and that work has to be current. Otherwise change nothing. Opening a link only shows a page. A separate step makes the change.
- **An answer that comes early.** It can arrive before your code has noted that it waits. Save it anyway.
- **Workflow code that is replayed.** It has to decide the same way each time. Take the time from the engine, put outside calls into its activities, and keep the old version while old runs are open.

## Done when

- You stopped the code at every point in the first test table, and nothing was lost or done twice.
- Two sessions at once can't break a rule, whichever writers they are.
- One safe input went through the installed trigger to its saved outcome.
- The worst burst finishes in time with a slow provider, and people can still place orders.
- An alert watches the age of the oldest open work, also of work that is claimed or unknown. Another one notices when the timer stops.
- Logs, traces and the failure store hold no personal data.
- The design engineer has the live settings.

## Then open

- `cache/failure/transactional_outbox.md` for saving the work with the change
- `cache/failure/idempotency_keys.md` for keys, repeats and lost answers
- `cache/failure/retries.md` and `cache/failure/timeouts.md` for budgets, backoff and limits
- `cache/failure/dead_letters.md` for failed work and its replay
- `cache/failure/bulkheads.md` for a separate share of the connections
- `cache/failure/watching_and_changing.md` for alerts on old work, and for changes to a running system
- `cache/describing/state_machines.md` for the states of the work record
- `cache/data/schema_evolution.md` when the form of an input changes
- `subjects/rules_that_must_never_break.md` when two writers share a rule
- `agent_onboarding/default/engineer/skills/testing_discipline.md` when you decide what to test at which level
