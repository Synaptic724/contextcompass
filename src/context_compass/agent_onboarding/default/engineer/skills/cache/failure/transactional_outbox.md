# Transactional outbox: coding version

Purpose
- Save a change together with the duty to act on it elsewhere, so that a crash can't lose one of them

Use it when
- Code saves something and then tells another system about it
- The design entry or the design ticket says that something is always sent, told or done after a change
- A restart can lose a message that people rely on
- `publish()` or a provider call stands right next to `commit()`

## Don't use it when
- The receiver's data is in the same database. Update both in one transaction.
- The duty can always be worked out from the saved state. A due time and a "done" mark on the row itself need no extra table. This stops working when several receivers each need every change, because the latest state hides what happened in between.
- Losing the message does no harm.

The smallest outbox is a table of due rows that one worker of the same application reads directly. It needs no relay, no broker and no inbox. Add those when separate receivers really need them.

## What it looks like in code
The change and the duty are one commit. Workers claim rows with a lease, which is a claim that ends.

```python
import sqlite3

SCHEMA = """
CREATE TABLE orders (id TEXT PRIMARY KEY, version INTEGER NOT NULL);
CREATE TABLE outbox (
    event TEXT PRIMARY KEY, order_id TEXT NOT NULL, version INTEGER NOT NULL, due_at REAL NOT NULL,
    claim INTEGER NOT NULL DEFAULT 0, claim_ends REAL NOT NULL DEFAULT 0, state TEXT NOT NULL DEFAULT 'due'
);
"""


def place_order(db: sqlite3.Connection, order_id: str, due_at: float) -> None:
    with db:  # both rows, or neither
        db.execute("INSERT INTO orders VALUES (?, 1)", (order_id,))
        db.execute(
            "INSERT INTO outbox (event, order_id, version, due_at) VALUES (?, ?, 1, ?)",
            (f"pack {order_id} v1", order_id, due_at),
        )


def take(db: sqlite3.Connection, event: str, seen: int, now: float, lease: float) -> bool:
    """Claim the row under the next number. `seen` is the number that this worker read."""
    with db:
        return db.execute(
            "UPDATE outbox SET claim = ?, claim_ends = ? "
            "WHERE event = ? AND claim = ? AND claim_ends <= ? AND state = 'due'",
            (seen + 1, now + lease, event, seen, now),
        ).rowcount == 1


def finish(db: sqlite3.Connection, event: str, mine: int, state: str) -> bool:
    """False means that another worker took over, and its record stays as it is."""
    with db:
        return db.execute(
            "UPDATE outbox SET state = ? WHERE event = ? AND claim = ?", (state, event, mine)
        ).rowcount == 1
```

The relay hands over first and writes it down afterward. A row about an old version of the order goes stale and isn't sent. This short version stops at the first row that fails. Yours has to go on with the others, and set a row aside that keeps failing.

```python
from typing import Callable


def relay_once(db: sqlite3.Connection, publish: Callable[[str, str], None], now: float) -> None:
    due = db.execute(
        "SELECT event, order_id, claim, orders.version > outbox.version FROM outbox "
        "JOIN orders ON orders.id = order_id WHERE state = 'due' AND due_at <= ? ORDER BY due_at", (now,)
    ).fetchall()
    for event, order_id, seen, is_stale in due:
        if take(db, event, seen, now, lease=60.0):
            if not is_stale:
                publish(event, order_id)  # a crash after this line sends the same event again
            finish(db, event, seen + 1, "stale" if is_stale else "handed over")
```

The receiver keeps an inbox: one row for each event that it has applied. The primary key of `inbox` is the consumer and the event.

```python
def on_order_placed(db: sqlite3.Connection, event: str, order_id: str) -> None:
    with db:  # the receipt and the local effect are one commit
        receipt = db.execute("INSERT INTO inbox VALUES ('packing', ?) ON CONFLICT DO NOTHING", (event,))
        if receipt.rowcount:  # zero means that this event was applied before
            db.execute("INSERT INTO packing_job VALUES (?)", (order_id,))
    # Acknowledge the delivery only here, after the commit.
```

## Rules
- **Commit the business change and its obligation in the same local transaction.** With two separate writes, a crash in between leaves an order that nobody packs. Sending first is no better: it tells the warehouse about an order that was never saved.
- **Hand over only what is committed, and write down the progress afterward.** A crash in between repeats the message, and a receiver can deal with that. The other way around loses it.
- **The same message can arrive more than once, so every receiver has to recognize a repeat.** The relay can stop after the receiver accepted, and the acknowledgement can get lost. So one saved event can lead to two deliveries.
- **Save the receipt and the local effect in one commit, and acknowledge after that.** A receipt without its effect hides work that was never done.
- **Claim with a lease and a number, and record progress only while the number is still yours.** The lease lets another worker take over from one that died. The number keeps the old worker from overwriting the new one's record. Neither one stops a call that the old worker had already started, so the receiver still has to recognize repeats.
- **Keep one identity for the whole life of an event.** That covers retries, rows that were set aside, and a move to another relay. With a new ID, a repeat looks like new work.
- **Tie the obligation to a version of the thing it's about.** A change makes a new obligation, and the old one goes stale. Compare the versions before you act, and record "stale" instead of sending. A message that was already on its way can still arrive late, so the action behind it checks the current version as well.
- **Say which ordering you promise.** Usually that's the ordering of events about one item, not across all items. A sequence number only makes it visible. The relay or the receiver has to check it.
- **Set a bad row aside, with its identity and the reason.** Otherwise one broken row stops the batch again and again. Hold back later events about the same item if they depend on it. Let all other items go on.
- **Watch the age of the oldest due work. A relay can be alive and still get nothing done.** Count claimed, delayed and unresolved rows too, from their original due time. Watch the last successful handoff as well.
- **Read "accepted" as the end of your handoff, and no more.** Whether the receiver applied it, or a person got it, needs evidence of its own. Watch the gap between accepted and applied.

## Steps
Plan
1. List each change that owes something to another system. Write down what is lost if the process dies right after the commit.
2. Try the smallest form first: a due field, then a due row with one worker, then a relay and a broker.
3. Put in the plan: the event's ID, the version it's tied to, the lease, the ordering you promise, and what happens to a bad row.
4. Check that every receiver can take a repeat. If one can't, solve that before you build.

Build
5. Write the obligation in the same transaction as the change, in every path that makes this change.
6. Leave personal details out of the message. Let the receiver fetch them through the protected path when it needs them.
7. Record attempts, the next time, and the reason of the last failure for each row.

Hand over
8. Tell the design engineer what is saved together, who relays, which ordering holds, and which number shows that it's stuck.

## Tests that prove it
- Fail between the two inserts: neither row exists.
- Stop the relay after `publish` and before `finish`: the event goes out twice, and the receiver has one effect.
- Let two workers claim the same row at the same moment, against the real database: one wins.
- Let a lease run out, let another worker take over, and then let the first one finish: its update changes nothing.
- Change the order before the relay runs: the old row is recorded as stale and isn't sent.
- Put one broken row in the middle: other orders go on, and later rows of the same order wait.
- Leave the relay running, but let it get nothing done: the alarm on the oldest due age goes off.

## What a break looks like
- A provider call inside the business transaction, or right after it with no saved row.
- A row is marked as sent before it was handed over.
- One path that changes the order, such as an import or an admin screen, writes no outbox row.
- Two relays read the same rows without a claim.
- The monitor shows a healthy process and a short line, while one order is hours late.

## When to push back
- The design promises that a message arrives exactly once. Show the crash between the handoff and the record. Offer "at least once", with receivers that recognize a repeat.
- The design asks for a broker, and one worker of the same application is the only receiver. Show that a due row meets the same time and the same recovery.
- The design wants one ordering across everything. Ask which rule needs it. Offer an ordering for each item.
- A receiver can't recognize a repeat. Show the double effect in a test.

## Watch for
- Reading the database's change stream instead of polling the table. It saves scans when traffic grows. It adds settings, a saved position, and a time limit. A relay that was down for longer than the stream is kept needs a way to repair the gap.
- Retention that's shorter than an outage. Rows, broker and receipts all have to outlive it.
- A swap to another relay or broker. Drain or move the open work without new identities, and keep one responsible relay for each row.

## Done when
- No path can save the change without the obligation, or the obligation without the change
- A crash at every point in between leads to a repeat at worst, and a test shows that the repeat has no second effect
- The age of the oldest due work is measured, and somebody gets told when it's too high

## Then open
- `cache/failure/idempotency_keys.md` for receivers that recognize a repeat
- `cache/storage/two_changes_at_once.md` when several workers take rows from the same table
- `cache/failure/retries.md` for the attempts of the relay
- `cache/failure/mail_that_arrives.md` when what goes out is a mail
- `cache/failure/dead_letters.md` for rows that were set aside
- `cache/failure/publish_and_subscribe.md` when several receivers need the same event
- `cache/failure/choreographed_sagas.md` when the receivers answer with events of their own
