# Functional core, imperative shell: coding version

Purpose
- Helps you build a rule that you can test and replay with plain values, inside a shell that saves and announces its result safely.

Use it when
- The design entry or the ticket names a functional core.
- You're about to read a clock, a database or a setting inside a function that also holds a business condition.
- A rule's test needs a database, a stand-in or a patched clock.
- You're about to copy a rule into another handler.
- A bug only shows up around midnight, on a second try or under load.

## Don't use it when
- Something smaller does it. Say so in your plan:
  - the rule depends on the time: add a `now` parameter
  - a value depends on a type: use a table
  - a few settings differ by caller: use keyword arguments with defaults
  - no two rows may clash: use a database constraint, when it can express the rule, and report its refusal
- The work is mostly outside calls, with little to compute between them. Write it straight, with one small pure helper.
- The part is forms over data. A plain handler is right.
- Even then, pass the time in and give the result a name. Both cost almost nothing.

## What it looks like in code
The example: customers of a parcel service book a pickup, up to 12 hours before the van leaves, as long as the van has room.

**The core.** Values in, a named result out. It imports nothing but plain data types.

```python
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import Union

@dataclass(frozen=True)
class PickupRequest:
    key: str                     # made once by the caller, sent again with every retry
    customer_id: int
    day: date
    weight_kg: int

@dataclass(frozen=True)
class PickupFacts:
    received_at: datetime        # when this key first arrived, with its offset
    van_leaves_at: datetime
    free_kg: int
    notice: timedelta            # the rule's own number, in the version for this request

@dataclass(frozen=True)
class TellCustomer:              # describes an effect, and can't carry it out
    customer_id: int

@dataclass(frozen=True)
class Booked:
    weight_kg: int
    effects: tuple[TellCustomer, ...]

@dataclass(frozen=True)
class Refused:
    reason: str

def decide_pickup(request: PickupRequest, facts: PickupFacts) -> Union[Booked, Refused]:
    if facts.van_leaves_at - facts.received_at < facts.notice:
        return Refused("it is too late for that day")
    if facts.free_kg < request.weight_kg:
        return Refused("the van is full that day")
    return Booked(request.weight_kg, (TellCustomer(request.customer_id),))
```

**The shell.** Gather, decide, act, in one transaction. This one uses SQLite, and needs `sqlite3` imported.

```python
def book_pickup(db: sqlite3.Connection, request: PickupRequest) -> Union[Booked, Refused]:
    with db:                                      # commits at the end, rolls back on any error
        db.execute("BEGIN IMMEDIATE")             # take the write lock before the first read
        earlier = find_outcome(db, request)       # an inquiry, not a new decision
        if earlier is not None:
            return earlier
        outcome = decide_pickup(request, gather(db, request))
        if isinstance(outcome, Booked):
            save_booking(db, request, outcome)    # the booking, the free weight, a row for each effect
        save_outcome(db, request, outcome)        # a refusal is remembered too
    return outcome
```

- `find_outcome`, `gather`, `save_booking` and `save_outcome` are yours to write. They hold SQL and no rule.
- `gather` reads what the decision needs and nothing more. It turns rows into the core's own types. Read slow, stable facts first and fast-changing ones last.
- `find_outcome` raises an error when a known key comes back with a different request.
- `save_outcome` saves a refusal too, so a repeat hears the same "no". When the design wants a refused request decided again, save only what was booked.
- The code that receives the request saves its key (a request key, or idempotency key) with the arrival time first, in a save of its own. A retry finds that first arrival. A key with an arrival time and no outcome hasn't been decided yet, so decide it with that time.
- When the design counts the moment that we handle it, only the entry point reads the clock, once. It passes the time through the shell. Then a test can choose the time for the shell too.
- The booking row itself is no effect description. The shell writes it because the result says "booked". Effect descriptions are for everything beyond that row, and for everything after the commit.
- With ports and adapters, the application service is this shell. It calls the ports, and the core never sees one.

**When you can't hold a lock from the first read to the save,** guard with a version (Optimistic Offline Lock). Read it together with the facts.

```python
def save_if_unchanged(db: sqlite3.Connection, request: PickupRequest, outcome: Booked, version: int) -> bool:
    day = request.day.isoformat()
    with db:
        db.execute("BEGIN")
        moved = db.execute("UPDATE van_day SET version = version + 1, free_kg = free_kg - ?"
                           " WHERE day = ? AND version = ?", (outcome.weight_kg, day, version))
        if moved.rowcount == 0:
            return False                          # somebody was faster
        db.execute("INSERT INTO pickup (request_key, customer_id, day, kg) VALUES (?, ?, ?, ?)",
                   (request.key, request.customer_id, day, outcome.weight_kg))
        db.executemany("INSERT INTO outbox (key, customer_id, status) VALUES (?, ?, 'pending')",
                       [(f"booked-{request.key}", effect.customer_id) for effect in outcome.effects])
    return True
```

- On `False`, read again and decide again. Nothing has to be undone, because the core performed nothing.
- Stop after about three tries, and raise an error with a name of its own, such as `FactsKeptChanging`. Never return `Refused` for it.
- Save the result under the request's key in this transaction too, and make the key unique. Then two copies of one request can't both get in.

**The relay** sends what the outbox holds, afterward (a transactional outbox):
- For each pending row it reads the contact details, sends with the row's key, and then marks the row. It logs the read when the data is protected. The row holds the customer's id, not the phone number.
- When it stops between sending and marking, the row goes out again. So the key comes from the decision, and never changes.
- What to do with a late message is a decision too. Give the relay a small core of its own: wait, send, drop, or give it to a person. After an outage, that core keeps useless messages from going out.

**Other shapes.** Take the one that the design names:

| Shape | Signature | What to get right |
| --- | --- | --- |
| Facts in, answer out | `facts -> result` | Nothing more |
| A result with effects | `facts -> result with effects` | The shape above |
| Step function | `(state, message) -> (state, effects)` | Feed each stored message in once, in order, by the provider's message id. The state absorbs a person's second "yes". When another shell saves the real change, that shell announces it |
| Several rounds | `facts -> result or NeedFact`, then `answer -> result` | "I need this fact" is a result like the others. The shell fetches it, and calls the second round. "Not found" and "unavailable" are two different answers |

When an outside action decides, such as a payment, it goes between two rounds:
1. The first round says "yes, once it's paid". The shell saves a hold, and commits.
2. The shell calls the provider with a key made from the hold, and with no transaction open.
3. The second round turns the answer into a confirmation or a release. Announcements wait for this second save.
4. If the reply is lost, ask by the key. If there's no answer at all, the result is "pending", never a refusal.

## Rules
The architect's version has the same rules. One to four make it a functional core. Five to nine keep its shell safe.

1. **The core touches nothing outside itself.** No database, network, file, setting, logger, clock or random number.
   - Why: a call can then be replaced by its result. A test can check values, the shell can decide again for free, and somebody can replay the decision a year later.
   - Without it: the answer depends on when and where the code ran, and nobody can say why it came out that way.
   - Easy to miss: a module setting that changes at startup, the server's time zone, a loop over a `set`, rows without `ORDER BY`, a log line, and `.sort()` on a list that was passed in.
   - Every choice has a stated rule, also for ties. When chance should decide, the shell draws once, passes the number in and saves it. Drawing again on a retry is a new decision.
2. **The core receives everything as values.** Facts come in immutable, already turned from rows and messages into the core's own types. No connection, no clock object, and no object that loads data when you touch it.
   - Why: handing in a clock or a connection only moves the read. The function still looks at the world, at a moment that nobody chose.
   - Without it: a rule that asks the clock once for each item checks the first at 9:59 and the second at 10:00. Its answer was right at neither moment.
   - In Python, use frozen dataclasses with tuples. Frozen is shallow, so a list inside one can still change.
3. **The core returns, and never performs.** What it wants done comes back as a plain value inside its result.
   - Why: a value can be checked in a test, saved with the change, and sent later.
   - Without it: the save fails, and the message is already out.
   - Give each effect its own small dataclass, with exactly the fields that the shell needs. A function such as `lambda: send(...)` can't be saved or checked, and whoever calls it decides when it happens. A loose string says nothing about what it needs.
   - Return a business "no". Don't raise it. An exception hides it from the signature.
4. **The shell decides nothing about the business.** Its branches are about effects: which one to carry out, whether the save went through, whether to read and decide again, and when to give up.
   - Why: a rule in the shell can't be tested with values, and the next handler will copy it.
   - Without it: two ways in give two answers.
   - How to tell: a condition that the core never evaluated is a rule in the wrong place. A condition that repeats a fact that the core read, such as `AND status = 'open'` in an update, is a guard. It belongs there.
5. **One decision uses one moment, and the design says which.** This applies when the rule depends on time.
   - Why: "now" can be when the person acted, when you received it, or when a worker got to it. The owner chooses, not the line of code that happens to read the clock.
   - Without it: a save fails, the retry starts 20 seconds later, and a yes has become a no.
   - A retry uses a past event again, as long as nobody can amend it. It reads everything else again, also facts about the past that can still be corrected.
   - Hand the core times with an offset. The shell converts them, and keeps the original text. Never guess a missing offset: the same text can mean "in time" as UTC and "too late" as local time.
6. **The save is guarded against every fact that the decision used.** A fact that nobody can change any more needs no guard.
   - Why: a decision is a proposal, made from a snapshot. Two decisions can each be right, and wrong together.
   - Without it: two customers get the last space in the van.
   - Cover what the rule read, not only what you write. A version on each customer misses the van that they share.
   - Move the version in the same transaction as the change. When you read something without changing it, check its version and don't move it. Moving it only makes others collide. But a version that you only check can still change before you commit, on PostgreSQL at its default isolation level too. Keep what you checked locked until the commit, such as with `SELECT ... FOR SHARE`.
   - Pick by its cost. A lock before the first read makes others wait, so keep it short. A version makes the loser decide again. A constraint catches only what it can express: two equal start times, but not two times that overlap.
   - Know your database. Under PostgreSQL's default isolation level, Read Committed, a check and then an insert can let two clashing saves through. `UPDATE ... WHERE version = ...` holds there: the second one waits, looks at the row again, and changes nothing.
7. **Nothing is announced before it's committed.** What has to follow the commit is saved in the same transaction, in an outbox. This applies as soon as the shell tells anybody anything.
   - Why: a save can still fail at the commit. And a message that's sent right after the commit is lost when the process stops in between.
   - Without it: customers hear about things that never happened, or don't hear about things that did.
   - What you get is at least one attempt, not exactly one. A second send is harmless only when the receiver honors the key. Check that for each provider.
8. **"We couldn't decide" is never reported as a refusal.** A refusal is a decision from good facts.
   - Why: after a timeout there was no decision at all.
   - Without it: a customer is sent away from a free van because a server was slow.
9. **After a lost reply, ask what happened. Don't decide again.** This applies when a save or an outside call may have gone through.
   - Why: the first attempt may have been saved.
   - Without it: the retry finds the customer's own booking, and refuses it.
   - A save ends in one of three ways. It was refused or rolled back: nothing was saved, so read and decide again. It was confirmed: report the result. Or the connection dropped during the commit: you don't know, so ask.
   - Look the key up in the same transaction as the save. Otherwise two copies of one request both find nothing, and both decide. Save what was asked and the result under the key.

"Run it again" can mean four things. Know which one you're writing:

| You want to | Facts to use | What it may change |
| --- | --- | --- |
| Explain an old decision (replay) | The facts and the rule version that were saved with it | Nothing |
| Try again after a save that's known to have failed (new attempt) | Past events again, current state read again | It may save, if the guard lets it |
| Find out what an earlier attempt did (inquiry) | The record under the request's key | Nothing |
| Send a saved effect again (delivery retry) | The saved effect and its key | Only that effect |

## Steps

Plan:
1. Mark each step of the operation: it observes, it decides, or it changes something. Look for every path that reaches the same rule.
2. List the facts. For each one, write who observes it, what a retry does with it, and what guards it at the save. If the design doesn't say which moment counts, ask the architect. Don't choose it yourself.
3. Name the results and the effects.
4. Say which test shows each promise in the design entry.

Build:
5. Write the core with its tests, from values alone.
6. Write the shell: look up the key, gather, decide, save the change with its effects and its result, commit. Call no provider while the transaction is open.
7. Write the shell's tests against the real database, with failures on purpose.
8. When decisions have to be explained later, save the facts and the rule version with each one.
9. Add a check that fails when the core's module imports a database driver, a network client, `logging`, `random`, `os` or `time`, or calls `now()` or `today()`. It finds the usual slips. It can't prove that a module is pure.

Hand over:
10. Tell the design engineer what's new: the decision, its facts and results, the guard, and each effect with who sends it. Say which module has to stay free of effects.

When the rule still lives in old code:
1. Find out what the old code really does: which time it reads, which order it relies on, and every path to the rule.
2. Write the core, and run it beside the old code on the same facts. It saves and sends nothing.
3. Sort every difference. It's a bug in the core, or a change in behavior. Take a change in behavior to the architect, because the owner has to agree.
4. Switch over. Keep the old code's request keys and outbox rows, so that retries still find their results.

## Tests that prove it

| Claim | Test | What it can't show |
| --- | --- | --- |
| The rule is right at its edges | Call the core exactly at the edge, and one second past it | That the shell passes the right moment |
| Too late stays too late | Call the core for every minute of a few days | Anything about a rule that's added later. State the property again when the rule changes |
| The shell passes the right moment | Save an arrival before the deadline, and run the attempt after it. Check which moment reached the core | That a provider's real timestamps mean what you think |
| Two writers can't both win | Two connections to the real database. Both read, then both save | Other isolation settings than the ones you ran |
| A failed save sends nothing | Fail before the commit, and check that the outbox is empty | That no other code sends by itself |
| A retry gets the first result | Save, then send the same key again. Then send it with a different request, and expect an error | Two copies at the same moment. That takes two connections |
| A relay that stops doesn't tell the customer twice | Stop it after sending and before marking, then run it again, with a fake that honors keys | That the real provider honors them |

```python
from datetime import datetime, timedelta, timezone

LEAVES, NOTICE = datetime(2030, 5, 6, 7, 0, tzinfo=timezone.utc), timedelta(hours=12)

def ask(received_at: datetime) -> Union[Booked, Refused]:
    facts = PickupFacts(received_at, LEAVES, free_kg=100, notice=NOTICE)
    return decide_pickup(PickupRequest("k1", 7, LEAVES.date(), 20), facts)

def test_the_deadline_has_one_sharp_edge() -> None:
    assert isinstance(ask(LEAVES - NOTICE), Booked)
    assert isinstance(ask(LEAVES - NOTICE + timedelta(seconds=1)), Refused)
    kinds = [type(ask(LEAVES - timedelta(minutes=left))) for left in range(3 * 24 * 60, -1, -1)]
    assert Booked not in kinds[kinds.index(Refused):]      # once too late, never in time again
```

- Write no stand-ins for the core. They tie the test to calls that the core doesn't make.
- An in-memory stand-in runs one call at a time, so it can't show a race.

## What a break looks like

| In the code | What goes wrong | Rule |
| --- | --- | --- |
| `clock.now()`, `date.today()`, `random` or a settings lookup beside a business condition | The answer can't be repeated or explained | 1, 2 |
| `logging` in the core, or a parameter that gets changed | A hidden effect. The caller's data changes behind its back | 1 |
| A loop over a `set`, or rows without `ORDER BY`, that picks a winner | A tie breaks differently after an upgrade | 1 |
| A record object from the ORM as a parameter | A query in the middle of the rule | 2 |
| `-> bool`, and an `if` in the shell that works out why | The rule lives in two places | 3, 4 |
| `if product_type == "heavy":` in the shell | The rule gets copied into the next handler | 4 |
| A retry that reads the time again, when the moment of the request counts | Our own delay changes the answer | 5 |
| A plain `INSERT` after an earlier read | Two winners | 6 |
| `send(...)` above `commit()` | A message about something that was never saved | 7 |
| `except TimeoutError: return Refused(...)` | A slow server turns customers away | 8 |
| A retry that runs the whole operation as new | The customer's own booking refuses them | 9 |

## When to push back
Bring the proof, and propose something:
- **The design doesn't say which moment counts, or names one that nobody saves.** Show the path of a request, with the times that you really have.
- **The design promises exactly one message.** Send the same key twice to the provider's test system, and show what arrives.
- **The guard misses a fact.** Show the test with two connections that lets both through.
- **The core would only pass values through.** Put the core and the shell side by side, and propose the plain handler.
- **Every fact depends on the last answer.** Show the chain, and propose direct code with a helper, or two rounds.
- **Gathering everything reads a slow or protected fact that most requests don't need.** Count how many requests do, and propose a second round.
- **One version over everything makes unrelated requests collide.** Count the repeated decisions, and propose a version for each thing that the rule reads.

## Watch for
- **The quiet slip.** A clock read, a query or a log line in the core is the shortest way to make a test pass. Put it in the shell, and pass the value in.
- **A shell change with green tests.** The core's tests can all pass while the order of effects, the guard, the key or the outbox is broken. Run the shell's tests for every change to the shell.
- **"Sent" that means "accepted".** Name the status after what you know. A provider that took a message hasn't delivered it yet.
- **Money.** Count in whole cents. Round in one named place, by a named rule. A refund that was decided correctly hasn't been paid yet.
- **A match that misses a case.** In Python it silently does nothing. End each `match` on a result with a last case that raises.
- **A runner for effects that's bigger than the rules.** Drop back to a lighter shape.
- **Taking a core out.** When it only passes values through, fold it into the shell. Keep the order of effects, the outbox, the request keys, the guard and the saved facts.

## Done when
- The core's module imports nothing that reads or changes the world, and its tests use nothing but values.
- Every result has a name, and "couldn't decide" isn't one of the refusals.
- Every fact that the rule reads has a guard at the save, or a reason why it needs none.
- The shell's tests ran against the real database: two writers, a failure before the commit, a repeated key, and a relay that stopped halfway.
- Each promise in the design entry has a test, or a line that says what couldn't be shown.

## Then open
- `cache/failure/transactional_outbox.md`: you're writing the outbox or the relay
- `cache/failure/idempotency_keys.md`: you're saving request keys and their results
- `cache/storage/unit_of_work.md`: one save covers several objects
- `cache/dependencies/hexagonal.md`: the shell should reach the world through ports
- `cache/data/functional.md`: result types, immutable data and small rules that combine
- `cache/describing/state_machines.md`: the core is a step function with many states
- `cache/principles/refactoring.md`: the rule still sits in old code
- `cache/storage/transaction_script.md`: a plain handler is enough
