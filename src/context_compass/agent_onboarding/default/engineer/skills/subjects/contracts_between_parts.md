# Contracts between parts: coding version

Purpose
- Build either side of a call, a message or a file so that the other side can rely on it, also when something repeats, gets lost or changes.

Use it when
- You build either side of a call, a message or a file between two programs.
- You rename, remove or reuse a field, a value or a status that something else reads.
- You put another supplier behind an interface that is in use.

Don't use it when
- Both sides are in one program and change in the same commit. A typed function and a test of the real path will do. No keys, no versions, and no check repeated in every layer.

What it looks like in code
- The provider. The edge has already refused what isn't valid. `request` has a primary key on (caller, key), so that nobody gets another caller's answer.

```python
import sqlite3

def hold(db: sqlite3.Connection, caller: str, key: str, item: str, count: int) -> str:
    with db:  # key, stock and answer are saved together, or not at all
        db.execute("INSERT OR IGNORE INTO request VALUES (?, ?, ?, ?, NULL)", (caller, key, item, count))
        first = db.execute("SELECT item, count, answer FROM request WHERE (caller, key) = (?, ?)", (caller, key))
        first_item, first_count, answer = first.fetchone()
        if (first_item, first_count) != (item, count):
            return "key_reused"
        if answer is None:  # not a repeat: check and act in one statement
            take = "UPDATE stock SET free = free - ? WHERE item = ? AND free >= ?"
            answer = "held" if db.execute(take, (count, item, count)).rowcount else "out_of_stock"
            db.execute("UPDATE request SET answer = ? WHERE (caller, key) = (?, ?)", (answer, caller, key))
    return answer
```

- A twin that comes in meanwhile waits at the insert, and gets the first answer. If your store doesn't make it wait, answer "still working on it", and don't save that answer.
- The same examples for both sides. Run `broken` against the stand-in in the caller's tests, and against the real provider. Both lists must be empty.

```python
from typing import Callable

# Written by the side that reads the answer: free stock, count asked for, and only the fields it uses.
EXAMPLES = [((5, 2), {"outcome": "held"}), ((1, 2), {"outcome": "out_of_stock"})]

def broken(side: Callable[[int, int], dict[str, object]]) -> list[tuple[int, int]]:
    return [asked for asked, expected in EXAMPLES if not expected.items() <= side(*asked).items()]
```

Rules

The words in bold are the same in the design version.
1. **Say what each outcome lets the caller do next. Fields and types give the shape of an answer, not its meaning.** Two readers of "sent" can both parse it and take opposite steps. Write a branch for each outcome, and a safe default for a value you don't know.
2. **Ask the caller only for what it can keep true until the call. If somebody else can change it in between, the provider checks and acts in one step, and reports the outcome.** Two callers can both see "free", and both be right. Then the last item is sold twice, and no test with one user shows it. When a caller changes something it read earlier, have it send the version it read, and refuse an old one in the same step as the write.
3. **Keep "accepted" apart from "done". The caller can ask which of the two it has.** Accepted work can still fail or expire. If `sent` is set at the hand-over, nobody chases what never arrived.
4. **No reply means unknown, not failed. Look up the first attempt, and send it again only with the same key.** The work may be done, and only the reply lost. With a new key, your own first request looks like somebody else's: the customer hears "sold out", and has the item. Save the key and commit before the first send. Send again only if the look-up finds nothing or there is no look-up, and only while keys are still kept. After that, hand it to a person. If the other side has no keys and no look-up, the owner chooses between twice and not at all.
5. **Answer a repeat the same way, and do the work once. The same key with other content is refused.** The caller repeats because it missed the answer. Save each outcome that was decided once the work began, refusals too, unless the design says that a no isn't kept. Don't save "not valid": the caller may fix it and use the same key. A request that only sets a state needs no key, if you act on the change and not on the request. Otherwise a second "cancel" sends a second message.
6. **Give each kind of refusal its own answer: the request is wrong, the caller may not do this, or it conflicts with the current state.** With one general error, callers retry what can never work. In HTTP: 422 can never work as sent. 409 could work in another state. 412 means that the caller's copy is old. 403 means that this caller may not do it in any state. Use 404 if even the thing's existence is private. Never put a failure inside a 200, because retries and alerts read only the status.
7. **Never change what a published field, value or status means. A new meaning gets a new name.** No type or schema check sees it. "Confirmed" starts to include "waiting for payment", and the old app says that all is settled.
8. **A new version asks for no more and promises no less.** Old callers keep sending the old request, and act on the old answer. For a new supplier, matching types prove nothing. Ask which valid requests it refuses, and which promised results get lost.
9. **Save a job or an event in the same commit as the change it comes from.** A crash between two commits loses the message, or announces what never happened. So write the message to a table in that commit, and let a sender pass it on (transactional outbox). It may pass it on twice.
10. **Each check has one owner. The side that faces the outside checks everything that comes in.** Refuse a request field you don't know, because ignoring it hides a typo. Ignore an answer field you don't know, so that the provider can add one. A webhook counts as an answer. If you refuse it for a new field, nothing comes through any more.

| | Safe | Breaks a reader |
| --- | --- | --- |
| Request | A new optional field, if leaving it out does what happened before. One more accepted value | A new required field. A field or value no longer accepted. Stricter checks |
| Answer | A new field, if a reader that skips it still does the right thing | A field renamed, removed or sometimes missing. A new value in a list that wasn't marked open. Pages in a list that had none |

For messages and files:
- Save the message's identity, and how far you have read, in the same commit as your change. A repeat finds it, and does nothing. If you save how far you have read before the work, a crash skips the message.
- That doesn't stop an older message that comes late. Keep the version you last applied, for each item and each sender, and skip what isn't newer. If you need every step, fetch the missing one first.
- A message says what happened, not how things are now. Ask the part that owns the data before an effect you can't take back.
- Set aside a version you don't know, and raise it.
- Write a file under a temporary name, and rename it when it's complete. Send its record count along, so that nobody reads half of it.
- A file that was received isn't loaded. Check the count. A failed import may say nothing, so also check how old the data is.

Steps
1. **Plan.** List each outcome and what your side does. One without a next step is a question for the architect. For a change, list every reader: versions in use, saved jobs, stored events. Write what each decides from the answer.
2. **Build.** Write the examples first. Then build the edge, the step that checks and acts, and the repeat. For a change, add the new form beside the old one, move the readers, watch until nothing uses the old form, and then remove it. If old readers can't take the new form, such as a new value or a missing field, release the readers first.
3. **Hand over.** Say which promises changed, for whom, and which test shows it.

Tests that prove it
- Drop the reply after the commit, and repeat: one effect, same answer. Do it for a refusal too.
- The same key with other content, and from another caller.
- Two callers for the last item at once, against the real store.
- Stop between the commit and the send, and restart: the message goes out. Roll back: nothing does.
- A message twice, an old one after a new one, and an unknown version.
- The examples of every version in use, each from its own starting state.
- The whole answer, for what must not be in it. The examples let extra fields pass.

What a break looks like
- An expected answer was edited in the commit that broke it. Only the side that reads it may change it.
- The key is made inside the retry loop.

When to push back
- The contract asks for what you can't keep true. Show two callers who both check, then both act.
- It promises more than the supplier behind you. Show the supplier's terms on repeats and look-ups.
- It says nothing about "no reply", or has one word for "accepted" and "done".
- One reader owes a step, and the design calls it an event. Ask who sees that it didn't happen.
- It is heavier than the need. Show that all callers change in the same commit.

Done when
- Every outcome has a branch and a test, "no reply" too.
- The examples of every version in use pass, and you edited none that belong to the other side.
- The contract's version moved if a promise was added or broken, and only then.

Then open
- `cache/contracts/connect_to_another_system.md` when nobody knows the other system yet.
- `subjects/what_happens_when_it_fails.md` when no reply came.
- `cache/failure/idempotency_keys.md`, `cache/failure/timeouts.md` and `cache/failure/retries.md` when you build the repeat.
- `cache/failure/messages_and_channels.md` for messages.
- `cache/failure/transactional_outbox.md` and `cache/communication/event_driven_architecture.md` for events.
- `cache/data/schema_evolution.md` when stored data changes too.
- `cache/data/files_in_and_out.md` when it's a file.
- `cache/contracts/api_design.md` for a web API.
- `cache/data/money_and_currencies.md` when an amount goes to a payment service.
- `cache/language_models/tools_for_a_model.md` when the caller is a language model.
