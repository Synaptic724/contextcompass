# Idempotency keys: coding version

Purpose
- Let a caller repeat a risky request and get the first answer back, without a second effect

Use it when
- A write can arrive twice, because a reply got lost, a person pressed twice, or a message came again
- The design entry or the design ticket names a request key, or says that an effect happens once
- You call a provider that moves money or sends something, and the call may have to be repeated
- You handle notifications that the sender may deliver again

## Don't use it when
- The write can be repeated as it is. It sets a value on the current version, sends nothing and moves no money, and the caller only needs the state afterward. Check the version, so that a repeat for an old one doesn't change the new one.
- The caller can choose a lasting ID for the new thing, and the write says "create once". That needs fewer records. It works only if the interface accepts that ID and can tell a different request apart.
- An ID from the business that you already save covers the same scope, commits with the effect, and lives long enough.

A uniqueness rule doesn't replace a key. It stops a second reservation of the same locker. It can't tell a caller what became of the first request. A key doesn't replace the uniqueness rule either, because two callers have two keys.

## What it looks like in code
The key, the effect and the answer are one transaction. The database claims the key, not a lookup before it.

```python
import sqlite3
from typing import Optional

SCHEMA = """
CREATE TABLE reservation (id INTEGER PRIMARY KEY, locker TEXT NOT NULL, active INTEGER NOT NULL);
CREATE UNIQUE INDEX one_active ON reservation (locker) WHERE active = 1;
CREATE TABLE request (
    caller TEXT NOT NULL, key TEXT NOT NULL, locker TEXT NOT NULL, reservation INTEGER,
    PRIMARY KEY (caller, key)
);
"""


class KeyReused(Exception):
    """This key came before, with a different request."""


def reserve(db: sqlite3.Connection, caller: str, key: str, locker: str) -> Optional[int]:
    """Return the reservation, or None when the locker was taken. A repeat gets the first answer."""
    with db:
        claim = db.execute(
            "INSERT INTO request VALUES (?, ?, ?, NULL) ON CONFLICT DO NOTHING", (caller, key, locker)
        )
        if claim.rowcount == 0:
            first_locker, answer = db.execute(
                "SELECT locker, reservation FROM request WHERE caller = ? AND key = ?", (caller, key)
            ).fetchone()
            if first_locker != locker:
                raise KeyReused
            return answer
        made = db.execute(
            "INSERT INTO reservation (locker, active) VALUES (?, 1) ON CONFLICT DO NOTHING", (locker,)
        )
        answer = made.lastrowid if made.rowcount else None
        db.execute(
            "UPDATE request SET reservation = ? WHERE caller = ? AND key = ?", (answer, caller, key)
        )
        return answer
```

This table serves one kind of operation. With several kinds, the kind belongs in the primary key too.

When the effect is in another system, no transaction covers both. Commit the obligation with its key first, and let a worker send it. Here `refund` has the payment as its primary key, so every trigger finds the same row.

```python
import uuid


def owe_refund(db: sqlite3.Connection, payment_id: str, cents: int) -> str:
    """One payment, one refund, one key. Nothing is sent yet."""
    with db:
        db.execute(
            "INSERT INTO refund (payment_id, key, cents, state) VALUES (?, ?, ?, 'due') "
            "ON CONFLICT (payment_id) DO NOTHING",
            (payment_id, str(uuid.uuid4()), cents),
        )
        key, owed = db.execute("SELECT key, cents FROM refund WHERE payment_id = ?", (payment_id,)).fetchone()
    if owed != cents:
        raise KeyReused  # another amount is a conflict, not a repeat
    return key
```

Different repeats need different records:

| Who receives the repeat | What makes it the same | What to save |
| --- | --- | --- |
| Your own API | The caller, the kind of operation, and the caller's key | The checked request and its one answer |
| A consumer of messages | The consumer, and the event ID from the producer | A receipt, in the same commit as the local change |
| A handler of a provider's notifications | The verified account and the notification ID | A receipt, and a rule on the payment as well. Two notifications with different IDs can report the same payment |
| A provider that you call | The scope that the provider documents, and a key that you made and saved | One obligation with its key, its amount, and the result or "unknown" |

## Rules
- **One key names one intended operation, in the scope of one caller and one kind of operation.** Two equal requests can be two real orders, so the content alone proves nothing. Without the caller in the scope, one customer can get another customer's answer. When several channels can bring the same request, such as a website and a phone desk, the key counts for the person that the request is for, not for the channel or the employee. Check who is calling, and what they may do, before you look the key up.
- **Make the key before the first attempt, and save it.** It has to survive a repeat, a reload and a restart. A key made inside the retry loop gives every attempt an identity of its own.
- **Commit the key together with the effect, or together with a lasting record of the work that is still to do.** If the key is saved first and the process dies, the key blocks the one attempt that was needed. If the effect is saved first and the process dies, the repeat does it again.
- **Claim the key in one step.** A unique constraint inside the transaction does that. "Look it up, then insert" lets two requests through at the same moment.
- **The same key with a different request is a conflict. It never gets the earlier answer.** Compare the values that matter in one normal form, or a digest of them. Otherwise a changed order silently gets the answer to the old one.
- **Save refusals too, if a repeat is promised the same answer.** Otherwise the repeat of a refused request can succeed later, when nobody expects it. Trying again under new conditions is a new intention with a new key.
- **Answer a repeat with what happened then.** If the reservation has been canceled since, show that separately.
- **When the first request is still running, say so.** Don't start it a second time, and don't call it failed.
- **A provider's key protects you only when the provider promises to recognize it.** The promise has to cover this account, this operation, two requests at once, and the latest moment at which a request can arrive. A key that is only stored or sent back is a label.
- **Keep your own record longer than the provider keeps the key.** After that time, a repeat looks new to the provider. Only your record still shows that it was done.
- **An empty lookup is not permission to send. Either the receiver prevents duplicates, or only one sender can act and nothing earlier can still arrive.** Two workers can both look, both find nothing, and both send.

## Steps
Plan
1. Find where the same intention can arrive twice: buttons, retries, restarts, redelivered messages, a second trigger.
2. For each one, decide what makes it the same, who makes the key, and where the key is enforced.
3. Read the provider's contract on keys: which operations, how long, and what a changed request gets.
4. Put in the plan: the scope, the values that are compared, the answers that are kept, and for how long.

Build
5. Write the claim, the effect and the answer as one transaction.
6. For an effect in another system, commit the obligation and its key. Then send it with that key, from a worker that can resume.
7. Answer a conflict clearly, and don't show the earlier answer in it.

Hand over
8. Tell the design engineer the scope of the key, how long it's kept, and what a caller gets for a repeat, a conflict and a request that's still running.

## Tests that prove it
- Send the same request again: the same answer and one effect.
- Repeat a refused request after the locker has become free: still the same refusal. A new key gets a new decision.
- Use the same key with another locker: a conflict, and no hint about the first answer.
- Use the same key text as another caller: an answer of its own.
- Send the same key twice at the same moment, against the real database: one effect.
- Stop the process between the claim and the commit: nothing is saved, and the repeat works normally.
- Test the provider itself in its test environment. Lose the first reply on purpose, repeat with the same key, and count the effects there.

## What a break looks like
- `uuid4()` inside the retry loop.
- A `SELECT` for the key, and an `INSERT` some lines later without a constraint.
- The key is written to a log or a JSON field, and nobody checks it.
- A repeat with other values gets a friendly success.
- The key is there, and the effect never happened. Nothing resumes it.

## When to push back
- The provider doesn't promise to recognize the key for this operation, or not for long enough. Show its contract and the test with the lost reply.
- The design recognizes repeats by their content. Show two real and equal orders that would become one.
- The write can be repeated as it is. Show that, and offer to leave the key store out.
- The design promises "once", but no record joins the effect and the key. Show the crash that breaks the promise.

## Watch for
- A fake that honors keys, while the real provider ignores them. Compare the fake with the provider's contract.
- A message ID that is taken for the ID of the business fact. You need a check on both.
- Old keys that are deleted while old clients or attempts can still repeat them. The repeat then counts as new work.
- Saved answers that hold personal data. They need the same access rules as the original.

## Done when
- A repeat, a conflict, a refusal and a request that's still running each have a tested answer
- The key and the effect, or the key and the obligation, are in one commit
- For each provider call, a test shows what the provider really does with a repeated key

## Then open
- `cache/failure/retries.md` for who repeats, and when
- `cache/failure/transactional_outbox.md` when the obligation has to be sent after the commit
- `cache/failure/orchestrated_sagas.md` when the effect undoes an earlier step
- `cache/failure/endpoints.md` for the receiving end of a message
- `cache/language_models/tools_for_a_model.md` when a language model makes the call
