# Event-driven design: coding version

Purpose
- Build publishers that never lose or invent a fact, and consumers that stay right when events come twice, late or in the wrong order.

Use it when
- The design entry or the design ticket says that your part publishes events or reacts to them.
- You are about to add a publish call, a consumer, or a field on an event.
- Something happens twice, or an old event undoes a newer one.
- A message has to go out if, and only if, a change was saved.
- You have to change an event that other parts already read.

## Don't use it when
- The change and everything that follows fit in one transaction, and nothing else reacts. One function that checks, saves and commits is shorter, and its promise is stronger. Say so in your plan.
- The caller needs an answer now. Call the part that can give it.
- The reaction must be true at the same moment as the change. Put it in the same transaction, which usually means the same module.
- Slow work has to leave the caller's path, and nothing else reacts. Save a row for the work in the same transaction, and let a scheduled job do it.

None of this needs a broker. Inside one application, a function call or a loop over saved events is enough to deliver them.

## What it looks like in code
- **Command handler.** It checks the rule, saves the change and saves the event, all in one transaction. It answers the sender with the result or the refusal.
- **Outbox.** A table of events that's written in that same transaction.
- **Relay.** A loop for each consumer. It takes the committed events of the types that this consumer subscribed to, in the order they were saved. It hands each one to the handler, and then records the delivery.
- **Consumer's handler.** It saves its effect and the fact that it handled the event, in one transaction.
- **Coordinator.** Only where the design gives a process one. Its state is saved, and so is the identity of each request that it sends.

Publishing. The check and the change are one guarded write, so two orders for the last item can't both pass:

```python
import json
import sqlite3


def place_order(db: sqlite3.Connection, order_id: int, sku: str, ship_on: str) -> None:
    """Take the item, save the order and save its event, or do none of it."""
    with db:  # commits at the end, rolls back on an exception
        taken = db.execute("UPDATE stock SET free = free - 1 WHERE sku = ? AND free > 0", (sku,))
        if taken.rowcount != 1:
            raise ValueError("sold out")  # a reply to the sender, not an event
        db.execute("INSERT INTO orders VALUES (?, ?, ?, 1)", (order_id, sku, ship_on))
        data = json.dumps({"order_id": order_id, "revision": 1, "sku": sku, "ship_on": ship_on})
        db.execute("INSERT INTO outbox VALUES (?, 'order.placed.v1', ?)", (f"order-{order_id}-1", data))
```

Sending. Each consumer has its own progress:

```python
import json
import sqlite3
from typing import Any, Callable


def relay(db: sqlite3.Connection, consumer: str, types: set[str],
          handle: Callable[[dict[str, Any]], object]) -> None:
    """Hand one consumer every saved event of its types that it hasn't finished yet, oldest first."""
    waiting = db.execute("SELECT event_id, type, data FROM outbox WHERE event_id NOT IN "
                         "(SELECT event_id FROM deliveries WHERE consumer = ?) ORDER BY rowid", (consumer,))
    for event_id, kind, data in [row for row in waiting if row[1] in types]:
        handle({"id": event_id, "type": kind, "data": json.loads(data)})
        with db:  # a stop before this line causes a repeat, never a loss
            db.execute("INSERT INTO deliveries VALUES (?, ?)", (event_id, consumer))
```

Consuming. Packing keeps the current state of each order:

```python
import sqlite3
from typing import Any, Mapping

SCHEMA = """
CREATE TABLE handled (event_id TEXT PRIMARY KEY);
CREATE TABLE packing (order_id INTEGER PRIMARY KEY, revision INTEGER NOT NULL,
                      ship_on TEXT, status TEXT NOT NULL);
"""
STATUS = {
    "order.placed.v1": "to pack",
    "order.ship_date_changed.v1": "to pack",
    "order.canceled.v1": "canceled",
}


def on_order_event(db: sqlite3.Connection, event: Mapping[str, Any]) -> str:
    """Leave the newest known state of the order, however its events arrive."""
    data = event["data"]
    status = STATUS[event["type"]]  # an unknown type raises KeyError. It's never skipped
    with db:  # the effect and the record of the event are saved together
        new = db.execute("INSERT OR IGNORE INTO handled VALUES (?)", (event["id"],)).rowcount
        if new == 0:
            return "repeat"
        known = db.execute("SELECT revision FROM packing WHERE order_id = ?",
                           (data["order_id"],)).fetchone()
        if known is not None and known[0] >= data["revision"]:
            return "older"
        ship_on = data["ship_on"] if status == "to pack" else None
        # A canceled order keeps its row. The row is the tombstone.
        db.execute("INSERT OR REPLACE INTO packing VALUES (?, ?, ?, ?)",
                   (data["order_id"], data["revision"], ship_on, status))
    return status
```

It leaves out two things that the rules ask for: a fingerprint of the content, and a place for events that can't be handled.

## Rules
Rules 1 to 11 are the architect's rules too, with the same words and numbers.

1. **An event is a fact.** Name it in the past tense, in the words of the business. Never edit it once it's published. Correct it with a new event that names the one it corrects.
   Why: consumers have already acted on it. What breaks: an edit rewrites what others did.
2. **Every event has one owner: the part with the authority to make it true.** Only the owner publishes it.
   Why: two publishers of one fact end up disagreeing about it. What breaks: consumers can't tell which one is right.
3. **A rule is checked where the command is handled, before the event exists.**
   Why: nobody can refuse an event. A consumer that sees the clash afterward can only report it. What breaks: the last item is sold twice.
4. **A part that owes a result sends a command and waits for a reply that names the same piece of work.** A part that owes only an accurate fact publishes an event.
   Why: an event that was published, or even delivered, doesn't show that anyone kept a promise. What breaks: a refund that nobody makes, and no part notices.
5. **An event that goes to other parts is saved in the same transaction as its change, and sent only after the commit.**
   Why: two separate writes lose facts or invent them. What breaks: send first, and consumers act on an order that was refused. Save first and then send, and a crash in between means that nobody ever hears of the order.
6. **Every consumer that reacts after the commit copes with events that come twice, late or in the wrong order.**
   Why: delivery repeats, and errors change the order. What breaks: two texts to one customer, or a canceled order that gets packed.
7. **A published field never changes its meaning.** A new optional field is fine, as long as the contract says what a missing value means. To remove a field, make it optional or change its meaning, publish a new type. It goes out beside the old one until no consumer reads the old one. Or the consumers move first, and then it can replace the old one at once. The design says which.
   Why: consumers change at different times, and stored events are read long afterward. What breaks: every consumer still reads the field, and every consumer is now wrong.
8. **Every event that goes to other parts has a contract, and the catalog lists every consumer.**
   Why: nothing else shows what sets off what. What breaks: a small, local edit makes the chain longer, and nobody reviewed it.
9. **Protected data stays out of events that go to other parts.** Such an event carries only the fields that its contract names.
   Why: assume that every part can see every event. What breaks: a field that's added to the record later leaks by itself.
10. **Every process with several steps has a recorded decision: whether one part coordinates it, who holds the state, and what happens on failure and on silence.**
    Why: otherwise nobody owns a stuck case. What breaks: goods stay on hold forever.
11. **Silence means unknown, not failed.** Ask what happened to that request before you send it again or undo anything. If the receiver recognizes repeats, you may send it again under the same identity instead.
    Why: a lost reply and a failed action look the same to the sender. What breaks: a customer who paid loses the item.

These rules are only about the code.

Publishing
- **Give the event its `id` when you save it.** A resend keeps the `id`. A new fact gets a new one, and an `id` is never used again. Consumers use it to spot a repeat.
- **Keep a delivery record for each event and consumer,** not one "sent" flag for each event. Otherwise a consumer that crashes makes the others wait or repeat.
- **Record the delivery after the handler has finished.** A stop in between causes a repeat, and the consumer can deal with that. Record it before, and the event is lost.
- **Pass the correlation ID on.** Copy it from the command into every event and every command that follows. Otherwise nobody can trace one case through several parts.

Consuming
- **Save the event's `id` in the same transaction as the effect.** If only the effect is saved, a restart does it again. If only the `id` is saved, the event is lost. An `id` is unique only within its `source`, so save both when you read from more than one.
- **Give each consumer its own rule for old events.** One that keeps the current state ignores a revision that isn't newer than its own. One that keeps a history takes every distinct fact, however old. The same deliveries rightly lead to different results, so share the decoding, but never the rule.
- **Leave a tombstone when something is removed.** A tombstone is a marker that stays, with the revision. Leave one even for an order that you have never heard of. Without it, a late and older event looks like news and brings the order back.
- **Set a value, don't add to it.** Setting the ship date twice does no harm. Adding one twice does.
- **Keep each `id` for as long as a repeat can still arrive,** including any replay that the design allows. Keep revisions and tombstones for as long as a late fact can still arrive. Write both periods down. Delete them too early, and the old failure is back. A consumer that checks revisions can drop an `id` sooner, because the check catches a late repeat. A history can't.
- **A known `id` with different content isn't a repeat.** Keep a fingerprint of the content beside the `id`. When they differ, record a conflict and raise it with the owner of the event. You can't tell which one is true.
- **Try again after a failure that can pass,** such as a locked database. **Set aside an event that fails every time.** After a few tries, save it with the reason and mark it as handled, in one transaction. Alert a person, and go on with the next one. Otherwise one bad event holds up all the later ones. Before a person sends it again, take its `id` off the handled ones, or it counts as a repeat. The revision check then treats it as the old fact that it is.
- **A consumer that can't skip a fact,** because it applies one change on top of another, holds back the later facts about that one subject until a person decides. The other subjects go on.
- **Raise an error on a type that you don't know.** A consumer that skips it quietly looks healthy while it misses every new order.
- **Turn every version into one internal shape, in one function.** The rules then deal with one shape, and dropping the old version means deleting one branch.
- **While two versions of an event are published, know a fact by its subject and revision,** not by the message's `id`. Each version has its own `id`, so one order would count twice.

Commands and outside effects
- **A command carries an identity that the sender picks before the first try and keeps on every resend.** Save it with the effect, in the same transaction. A resend then gets the first answer, and a sender that lost the reply has something to ask about. A refused command leaves nothing behind, so a resend is decided again, unless the contract says that refusals are saved too.
- **Your own records don't protect an effect outside your database.** A text is safe to repeat only if the provider honors a repeated identity, or can tell you what happened to it. If it can do neither, the design says which risk to take: a duplicate or a gap. Don't choose that yourself.

Coordinating
- **Save the state and each step's request identity in the same transaction as the command that goes out.** A restart then goes on where it stopped.
- **Check the state before you act on a reply.** Replies repeat too.
- **Use one correlation ID for the whole case, and a separate request identity for each step.** A provider that honors identities would answer a refund under the payment's identity with the payment's old result, and pay nothing back.
- **At the deadline, ask before you undo.** If the provider can't say, "unknown" is a state of its own. Keep the hold, and hand the case to a person.

## Steps
Plan
1. Find the event in the catalog. The design entry says where that is. Read its meaning, owner, fields and order. If it isn't there, it isn't agreed, so ask the architect before you build.
2. For each event that you publish, name the command's handler, the rule, and the transaction that saves the change and the event.
3. For each event that you consume, write the handling rule: what counts as a repeat, what happens to an older revision, what stays after a removal, how long you keep the records, and who gets an event that can't be handled.
4. For each effect outside your database, say which identity it carries, and what the design says about no reply.

Build
1. Turn the specifications into tests. For a command: given these facts, when it comes, then this event or this refusal. For a view: given these facts, then it shows this.
2. Build the command handler with the rule, the change and the event in one transaction.
3. Build each consumer by itself, against the contract.
4. Run the whole flow in one process. Deliver repeats, wrong order and a bad event on purpose.

Hand over
1. List every event and every consumer that you added, changed or removed, so that the catalog stays true.
2. Name the records that grow, how long they're kept, and what alerts a person.

To change an event that others read
1. Publish the new type beside the old one. Send the old one only for cases that it can still describe.
2. Move the consumers one at a time. Until a consumer subscribes to the new type, it doesn't get it.
3. Stop the old type when no consumer reads it. A consumer that keeps old events has to understand the old type for as long as it keeps them.

The design may name the other order. Move every consumer first, so that it reads both types. Then the new type can replace the old one at once, and no fact comes twice.

## Tests that prove it
Run the relay and the handlers one after the other in one process, with in-memory stores. Check what a person would see, such as the orders to pack, not the messages that were sent. This test uses the handler from above:

```python
def test_a_late_change_does_not_bring_back_a_canceled_order() -> None:
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    canceled = {"id": "order-7-3", "type": "order.canceled.v1", "data": {"order_id": 7, "revision": 3}}
    moved = {"id": "order-7-2", "type": "order.ship_date_changed.v1",
             "data": {"order_id": 7, "revision": 2, "ship_on": "2027-03-04"}}
    results = [on_order_event(db, event) for event in (canceled, moved, moved)]
    assert results == ["canceled", "older", "repeat"]
    assert db.execute("SELECT status FROM packing").fetchall() == [("canceled",)]
```

| Do this in a test | It has to end like this |
| --- | --- |
| Send a command that breaks the rule | A refusal, no change and no event |
| Send two commands for the last item at the same time | One accepted, one refused, one event |
| Stop after the commit, before the relay runs | The event goes out after a restart |
| Stop the relay after the handler, before the delivery is recorded | The event comes twice, and its effect is there once. The other consumers got it once |
| Deliver the newest event, then an older one, then the older one again | The newest state. A history holds two facts |
| Deliver one fact in both versions | One effect |
| Deliver an unknown type, and an event with a missing field | Both are set aside with the reason, a person is alerted, and the next event is handled |
| Deliver a known `id` with other content | A recorded conflict, and no change |
| Build an event from a record that holds protected fields | None of them is in the message |
| Give a coordinator the same reply twice, and then a reply for another case | No second step, and this case doesn't move |
| Lose a reply, and let the provider say that the payment was taken | The order is confirmed |
| Lose a reply, and make the provider unreachable | The state is "unknown", and nothing was undone |

A test proves only the cases that it delivers. In production, watch the promise itself, such as orders that are due and haven't shipped.

## What a break looks like
| In the code | What it means | Fix |
| --- | --- | --- |
| A publish call before the commit, or outside the transaction | Consumers act on a change that may not exist, or never hear of one that does | Save the event with the change |
| A publish call, then a wait for one particular event | A command in disguise. The sender owes the result | Send a command to the part that can do it, and expect a reply |
| A request and its answer as two events, with a timeout between them | A question in disguise | Call the part that can answer it |
| A handler that publishes "order rejected" after "order placed" | A rule in the wrong place | Check it in the command's handler |
| A handler that sends or inserts on every delivery | It repeats its effect | Record handled events. Set, don't add |
| A handler that saves whatever came last, or deletes without a marker | It trusts the order of arrival | Compare revisions, and leave a tombstone |
| `OrderUpdated`, `RowInserted` | An event named after a table | Name what happened |
| A payload that copies the whole record | Protected fields leak | Copy the contract's fields one by one |
| Consumers registered all over the code, and missing from the catalog | A chain that nobody can see | List them. Where somebody owes the result, ask for a coordinator |
| A save, then a chain of calls to other modules | A failure halfway leaves some of the work done | One transaction, or an event that's saved with the change |
| A pause, or a check on the wrong key, to cure duplicates | The symptom is hidden | Decide what a repeat is, and record that key |

## When to push back
Bring proof, such as a failing test, a trace or the provider's terms.
- **The design publishes an event, but your part has to know that it worked.** It owes a result. Show the place where the code would have to wait.
- **The design lets a consumer check a rule.** Show two commands that both pass before the consumer sees either.
- **The event doesn't carry what the consumer needs, or says only what changed.** Show a consumer that missed the event before.
- **The design promises exactly one message, and the provider can't honor that.** Show its terms. The owner then has to choose between a duplicate and a gap.
- **A change is called compatible, but a field goes away, becomes optional or means something else.** Name the consumer that breaks.
- **Everything fits in one transaction, and nothing else reacts.** Show both versions side by side.

## Watch for
- **What a success proves.** A broker's acknowledgment proves that the channel took the event. A delivery record proves that one handler finished. Neither proves that the text went out, or that the event was right.
- **Order that nobody promised.** Rely on it only where the contract says so. A consumer that needs every step has to notice a missing one and recover it.
- **Facts from two owners.** Revisions put the facts of one owner in order. A fact from another part carries the revision that it refers to. Never order the two by arrival.
- **Two times in one event.** One says when the fact became true. The other is the business time that it's about, and due dates count from that one.
- **A simple dispatcher.** It calls the handlers one after the other. If one fails, the ones after it never run.
- **Three tables that look alike.** One holds events that wait to be sent, one is a history for people, and one is the stored record that the state is rebuilt from. Find out which one you have before you change it.

## Done when
- Every rule is checked in a command's handler, and a refused command leaves no event.
- Every event is saved in the same transaction as its change.
- Every consumer has passed tests with a repeat, an older event, and an event that it can't handle.
- Every outside effect has an identity of its own and an agreed answer to silence.
- Every new or changed event and consumer is in your handover.
- Someone is alerted when the promise isn't kept, not only when the queue is.

## Then open
- `cache/failure/transactional_outbox.md` - to build the outbox and the relay
- `cache/failure/idempotency_keys.md` - when a command or an outside call can repeat
- `cache/failure/dead_letters.md` - for events that a consumer can't handle
- `cache/failure/orchestrated_sagas.md` - when the design gives a process a coordinator
- `cache/failure/choreographed_sagas.md` - when several parts finish a process by reacting to each other
- `cache/failure/publish_and_subscribe.md` - when events go through a channel or a broker
- `cache/data/schema_evolution.md` - when a stored shape has to change while it's in use
- `cache/storage/event_sourcing.md` - when the events are the stored record
- `cache/communication/event_driven_architecture.md` - when producers and consumers run as separate programs
