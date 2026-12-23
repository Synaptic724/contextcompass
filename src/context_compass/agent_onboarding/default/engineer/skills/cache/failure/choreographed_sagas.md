# Choreographed sagas: coding version

Purpose
- Let parts finish or undo shared work by reacting to each other's facts, without losing track of who decides

Use it when
- The design says that parts react to each other's events, and that no coordinator directs them
- The design entry or the design ticket names choreography, or a fact that another part waits for
- You write or change a handler that sells, pays back or releases something because of an event
- A shared process is stuck, and nobody can say at which part

## Don't use it when
- Every update fits in one transaction.
- Someone has to see and time the whole process. A saved coordinator shows it in one place.
- One change of a policy keeps touching several handlers. Give that decision to one named owner.
- The sequence is long, or it runs in a circle. Reactions work best with a few parts that have different owners, already publish stable facts, and form a short chain.

With one database, let named handlers read the outbox directly. You don't need a broker for that.

## What it looks like in code
A shop holds stock while the buyer pays. Payments publishes `PaymentCaptured`. Stock sells the hold or declines, and publishes that. Payments refunds after a decline. Write the map before the handlers:

| Fact | Who publishes it | Who has to react | What is checked | What is saved in one commit |
| --- | --- | --- | --- | --- |
| `PaymentCaptured` | Payments | Stock | The hold is still held and hasn't ended | The receipt, the decision, and `OrderPlaced` or `OrderDeclined` |
| `OrderPlaced` | Stock | Payments and Shipping | It fits what this part already knows about the payment | The receipt. In Shipping, the job too |
| `OrderDeclined` | Stock | Payments | The same | The receipt, and one refund that is due |
| `RefundCompleted` | Payments | Nobody. Screens may listen | | |

A handler does all of its work in one commit.

```python
import json
import sqlite3

SCHEMA = """
CREATE TABLE hold (id TEXT PRIMARY KEY, state TEXT NOT NULL, ends_at REAL NOT NULL);
CREATE TABLE receipt (event TEXT PRIMARY KEY, content TEXT NOT NULL);
CREATE TABLE decision (payment_id TEXT PRIMARY KEY, content TEXT NOT NULL, fact TEXT NOT NULL);
CREATE TABLE dispute (payment_id TEXT, event TEXT, content TEXT, open INTEGER, PRIMARY KEY (event, content));
CREATE TABLE outbox (event TEXT PRIMARY KEY, fact TEXT NOT NULL, content TEXT NOT NULL);
"""


def on_payment_captured(db: sqlite3.Connection, event: str, hold_id: str, payment_id: str, now: float) -> None:
    content = json.dumps([hold_id, payment_id])
    with db:
        new = db.execute("INSERT INTO receipt VALUES (?, ?) ON CONFLICT DO NOTHING", (event, content))
        if new.rowcount:  # a new event can still be about a payment that was decided before
            earlier = db.execute("SELECT content FROM decision WHERE payment_id = ?", (payment_id,)).fetchone()
        else:
            earlier = db.execute("SELECT content FROM receipt WHERE event = ?", (event,)).fetchone()
        if earlier:
            if earlier[0] != content:
                db.execute(
                    "INSERT INTO dispute VALUES (?, ?, ?, 1) ON CONFLICT DO NOTHING", (payment_id, event, content)
                )
            return
        sold = db.execute(
            "UPDATE hold SET state = 'sold' WHERE id = ? AND state = 'held' AND ? < ends_at", (hold_id, now)
        ).rowcount
        fact = "OrderPlaced" if sold else "OrderDeclined"
        db.execute("INSERT INTO decision VALUES (?, ?, ?)", (payment_id, content, fact))
        db.execute("INSERT INTO outbox VALUES (?, ?, ?)", (f"decision on {payment_id}", fact, content))
```

Payments has a `dispute` table of the same shape. The check for open disputes and the start of the refund are one write.

```python
def may_send_refund(db: sqlite3.Connection, payment_id: str) -> bool:
    """True only once. From then on the refund counts as possibly sent."""
    with db:
        return db.execute(
            "UPDATE refund SET state = 'sent, result unknown' WHERE payment_id = ? AND state = 'due' AND NOT EXISTS "
            "(SELECT 1 FROM dispute WHERE dispute.payment_id = refund.payment_id AND dispute.open = 1)",
            (payment_id,),
        ).rowcount == 1
```

## Rules
- **Write down who reacts to each fact, and who owns each required decision.** No single place in the code shows the whole flow. A fact without a working subscriber stops the process, while the bus looks healthy.
- **Save the receipt, the local outcome and the next fact in one commit.** A crash between them leaves a decision that nobody hears about, or a fact without a decision.
- **Never change a published fact. Correct it with a new fact that points to the old one.** Others have acted on the first one. Each receiver keeps the content, or enough of it to compare a repeat.
- **When an event ID comes again, compare the content.** The same ID with other content is a conflict. Keep both, and treat the second as disputed. A plain "seen before, skip" hides it.
- **Check the identity of the business fact too, not only the event ID.** Two events with different IDs can be about the same payment. Without this check, the second one sells or refunds again.
- **Look at your own current state before you act.** Events come late and out of order. A payment that arrives after the end of a hold gives no right to it, whatever arrived first.
- **When a missing event is needed to understand a later one, wait, repair the gap, or ask its owner.** Otherwise your guess becomes the next published fact.
- **While facts contradict each other, start no new compensation until the owner of the decision has answered.** If the latest event simply wins, you can refund an order that is being shipped. Save the contradiction. A repeat of the same event doesn't lift the block. An answer covers only the contradictions that its owner has looked at, so a new one blocks again.
- **Leave alone what is already sent or settled.** A refund on its way keeps its key, and you ask about it. A refund that is done stays in the record. The dispute gets an entry of its own.
- **Give each required step an age and an owner.** Every handler can be correct, and the process can still be stuck between two of them.

The rules of every saga hold here too:
- **Compensation amends the one effect it belongs to, and leaves alone what others changed in the meantime.** A refund for a late payment doesn't take the stock back from its new owner.
- **Compensate only after a verified business refusal. After silence, ask first.** `OrderDeclined` is a refusal. A missing answer isn't.
- **An empty lookup is not permission to send. Either the receiver prevents duplicates, or only one sender can act and nothing earlier can still arrive.** The guard above stops a second start in your own database. It doesn't stop a request that is already on its way.
- **Give each state in between an owner, a meaning that people can see, and a way out.** No coordinator shows them here, so each part has to show its own.

## Steps
Plan
1. Take the map from the design, or draw it. Mark which reactions the process needs, and which listeners are optional.
2. Find your place in it: the facts you receive, what you decide, and the fact that you publish.
3. For each fact that comes in, answer: what if it comes twice, late, before its predecessor, or with other content?
4. Put in the plan who settles contradicting facts, and how your part learns the answer.

Build
5. Write the receipt, the decision and the outbox row in one transaction.
6. Put the guard on the current state into the write itself.
7. Give every fact the ID of the hold and of the payment, so that people can trace one purchase. Leave personal details out.

Hand over
8. Tell the design engineer which facts you consume and publish, what you decide, and how a step that waits too long shows up.

## Tests that prove it
- Deliver the same event twice: one decision and one new fact.
- Report the same payment under a second event ID: still one decision.
- Repeat an event ID with other content: the first content stays, and the second is saved as disputed.
- Let the payment arrive after the hold has ended and the stock was sold again: declined, and the new owner keeps the stock.
- After the end of a hold, swap the order of "hold ended" and "payment captured": the result is the same.
- Deliver an old "hold ended" again, after the stock was sold to someone else: nothing changes for the new owner.
- Deliver "placed" and "declined" for one payment: no refund starts until the owner has answered. Deliver both again: still none.
- Bring in a contradiction while a refund is on its way: no second refund starts, and the first keeps its key.
- Settle a dispute after the refund is done: the record of the money doesn't change.
- Switch one subscriber off: the age of the waiting step shows it.

## What a break looks like
- A handler publishes after its commit, and no outbox row exists.
- The only check against repeats is the event ID.
- The latest event overwrites the decision.
- A report that only listened has become a step that the process needs, and nobody wrote it down.
- The meaning of a fact was changed for one consumer.

## When to push back
- A change of one policy needs edits in several handlers. List them, and offer one owner for the decision.
- People ask where a purchase stands. Show what you would have to read to answer that. A coordinator answers it from one record.
- The map has a circle, or a deadline that belongs to nobody. Show it on the map.
- Two facts can contradict each other, and the design names nobody who settles that.
- One team with one release runs everything. Show that a small saved coordinator keeps the same promises with fewer hidden dependencies.

## Watch for
- Weighing the two styles under different promises. The deadlines, the refunds and what people can see have to be the same in both.
- A correlation ID that's taken for protection. It connects the records of one purchase. It doesn't recognize a repeat.
- An event or a consumer that you want to remove. First finish the open work, and move every writer to the replacement.

## Done when
- The map names every fact, who has to react and who decides, and the code matches it
- Tests combine repeated, late, reordered and contradicting events
- No refund can start while a dispute is open, and a test shows it
- A purchase that's stuck shows up by its age, with an owner

## Then open
- `cache/failure/orchestrated_sagas.md` when someone has to see and time the whole process
- `cache/failure/transactional_outbox.md` for publishing the next fact
- `cache/failure/idempotency_keys.md` for sending the refund itself
- `cache/failure/publish_and_subscribe.md` for how the facts travel
