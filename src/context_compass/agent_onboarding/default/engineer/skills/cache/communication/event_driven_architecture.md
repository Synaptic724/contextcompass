# Event-driven architecture: coding version

Purpose
- Publish and handle events so that a crash, a repeat, a delay, the wrong order or an old version can't lose or double an effect

Use it when
- An event goes from one program to another. Inside one program, `cache/contracts/event_driven.md` is enough
- The design ticket says that the part uses `communication/event_driven_architecture`
- You change what an event carries or what it means
- Something didn't happen, happened twice, or happened for a thing that was canceled
- An outside service calls you (a webhook), and several parts of your system react to it. When only one does, `cache/failure/endpoints.md` is enough

## Don't use it when

- **The caller needs the result.** Call the part, and use its answer
- **The rule has to hold now.** Put it into the same transaction
- **One known job follows later.** Write a work row in the same transaction, and let one worker do it. An effect outside still needs its key and a check after a crash
- **You need only the latest state.** Ask the part that has it
- **It is a callback inside one program.** That is an object pattern: `cache/objects/observer.md`

If the design asks for an event in one of these cases, see "When to push back".

## What it looks like in code

The path of one event: the change and an outbox row in one transaction, then the relay, then the event log, then the consumer's work and its new position in one transaction, and last the effect outside, with a key.

- **The event** is a fixed record with a name in the past tense. It carries an identifier, its type, its schema version, the time, the key that decides what it stays in order with, the payload, and a record version (its revision) that counts the changes to that one record. It also carries a correlation identifier, which all messages of one piece of work share, and the identifier of the message that caused it
- **The outbox** is a table beside the business tables. The event goes into it together with the change
- **The relay** is one process that copies each committed outbox row to the event log and marks it as sent
- **The event log** keeps the events and numbers them. A broker can take its place
- **A consumer** has its own name, its own tables, and its own position: the next number that it will read
- **Its measures** are the age of the oldest event that it hasn't handled, and whether its real work gets done

In code with ports, publishing is a driven port. A handler is a driving adapter: it reads the event and calls the application, and the rules stay there.

Save the event with the change. SQLite stands in for your database, and the time and the cause are left out to keep it short:

```python
import sqlite3

def cancel_delivery(db: sqlite3.Connection, delivery_id: str, request_id: str) -> None:
    with db:  # one transaction: both writes commit, or neither does
        changed = db.execute("UPDATE delivery SET status = 'cancelled', version = version + 1"
                             " WHERE id = ? AND status = 'planned'", (delivery_id,))
        if changed.rowcount == 0:
            raise ValueError(f"delivery {delivery_id} is not planned")
        version, payload = db.execute("SELECT version, json_object('day', day, 'slot', slot)"
                                      " FROM delivery WHERE id = ?", (delivery_id,)).fetchone()
        db.execute("INSERT INTO outbox (event_id, type, schema_version, correlation_id, delivery_id,"
                   " version, payload) VALUES (?, 'DeliveryCancelled', 2, ?, ?, ?, ?)",
                   (f"{delivery_id}-v{version}", request_id, delivery_id, version, payload))
```

Read one event at a time. Save the work and the position together, and set aside what will never work:

```python
import sqlite3
from typing import Callable, NamedTuple

class Event(NamedTuple):
    position: int  # its number in the event log
    event_id: str
    type: str
    schema_version: int
    delivery_id: str
    version: int  # counts the changes to this one delivery
    payload: str

class LastingFailure(Exception):
    """This event will fail every time."""

Handler = Callable[[sqlite3.Connection, Event], None]

def save_position(db: sqlite3.Connection, consumer: str, event: Event) -> None:
    db.execute("UPDATE progress SET position = ? WHERE consumer = ?", (event.position + 1, consumer))

def consume(db: sqlite3.Connection, consumer: str, readable: set[int], handler: Handler) -> None:
    """Handle the new events one by one. The work and the new position commit together."""
    (start,) = db.execute("SELECT position FROM progress WHERE consumer = ?", (consumer,)).fetchone()
    rows = db.execute("SELECT position, event_id, type, schema_version, delivery_id, version, payload"
                      " FROM event_log WHERE position >= ? ORDER BY position", (start,)).fetchall()
    for row in rows:
        event = Event(*row)
        try:
            with db:  # any other error undoes both and ends this run, so the event comes again
                if event.schema_version not in readable:
                    raise LastingFailure(f"schema version {event.schema_version} is unknown")
                handler(db, event)
                save_position(db, consumer, event)
        except LastingFailure as failure:
            with db:  # somebody has to be told about each new row
                db.execute("INSERT INTO set_aside (consumer, event_id, reason) VALUES (?, ?, ?)"
                           " ON CONFLICT DO NOTHING", (consumer, event.event_id, str(failure)))
                save_position(db, consumer, event)
```

This loop fits a consumer that keeps the latest state or counts. One that needs every step also has to hold the key of an event that was set aside.

The next three samples go with this loop and its `Event`. Read old events as new ones:

```python
import json

def read_payload(event: Event) -> dict[str, str]:
    """Return the payload in the shape of schema version 2. The stored event stays as it is."""
    data: dict[str, str] = json.loads(event.payload)
    if event.schema_version == 1:
        data["slot"] = "all day"  # right for every version 1 event: there were no time slots then
    return data
```

A copy of the latest state needs a version guard. It drops repeats and older events:

```python
import sqlite3

def show_on_board(db: sqlite3.Connection, event: Event) -> None:
    data = read_payload(event)
    db.execute("INSERT INTO board (delivery_id, version, state, day, slot) VALUES (?, ?, ?, ?, ?)"
               " ON CONFLICT (delivery_id) DO UPDATE SET version = excluded.version, state = excluded.state,"
               " day = excluded.day, slot = excluded.slot WHERE excluded.version > board.version",  # the guard
               (event.delivery_id, event.version, event.type, data["day"], data["slot"]))
```

A total needs a receipt, because adding one twice isn't harmless:

```python
import sqlite3

def count_cancellation(db: sqlite3.Connection, event: Event) -> None:
    receipt = db.execute("INSERT INTO handled (consumer, event_id) VALUES ('report', ?)"
                         " ON CONFLICT DO NOTHING", (event.event_id,))
    if receipt.rowcount == 1 and event.type == "DeliveryCancelled":
        db.execute("UPDATE report SET cancelled = cancelled + 1")
```

## Rules

| # | Rule | Why | What breaks without it |
| --- | --- | --- | --- |
| 1 | An event reports a fact that has already happened. Exactly one part owns each kind of event and publishes it | Consumers can react to a fact, but they can't refuse it. One part answers for what it means | An instruction that nobody can turn down, and two parts that each say what the event means |
| 2 | The producer is never wrong because of what a consumer does or doesn't do. If it would be, the message is a command | The producer doesn't know who reacts, or whether anybody does | The screen says "notified", and nobody was |
| 3 | A rule that must hold at the moment of a decision is enforced inside that decision, never by a consumer afterward | The consumer comes later. Until then, the broken state is real | Two decisions both go through, and a handler has to take one back from a customer |
| 4 | An event is published if, and only if, the change it reports commits | Saving and publishing are two writes. After a crash between them, one is done and the other isn't | A change that nobody hears of, or a reaction to a change that never happened |
| 5 | Every consumer is idempotent: a repeated event leaves the same result as one | A crash, a second sending and a replay all bring events back | Two texts, two refunds, a total that is too high |
| 6 | Every consumer states the order it needs, and copes with any order that the channel doesn't promise | Order holds only among events with the same key, and only while a consumer handles them one by one and sets none aside | A canceled delivery comes back to life, because the older change was applied last |
| 7 | Every event carries its schema version. An incompatible change gets a new version, and the readers move before the writer, unless the writer keeps publishing the old version beside it | Kept events are older than the code. During a release, old and new processes run side by side | A reader sets aside what it can't read, and one delivery is silently missing from a screen |
| 8 | Every event carries an identifier and a correlation identifier. Every consumer reports how late it is, and the outcome it is responsible for is measured | A failed call raises an error. A consumer that stopped raises none | You hear of it from customers, and nobody can say which request led to which effect |
| 9 | Each destination has its own subscription. Copies of one consumer share it. Different consumers never do | In a shared one, each event reaches only one of them | Each of the two misses what the other one got |
| 10 | An event carries only what its consumers need. Data whose reads have to be limited or logged doesn't travel | Every subscriber and every place that keeps events gets a copy, and no copy records who reads it | A phone number in the event log, in the traces and in the list of failed events |
| 11 | Every process of several steps whose outcome matters has an owner who can see its state: a mediator, or a named person with a list | With reactions alone, nobody can say what is still open | A refund stops halfway, and nobody knows |
| 12 | The event catalog, the contracts and the subscription table match the code. A difference is settled by a decision, never by a quiet edit | They are the only place where the flow is written down | Somebody changes a field and breaks a reader that they never heard of |

**Publishing**
- No order of the two writes and no retry closes the gap between them. Only one transaction does
- When the event log is in the same database, the relay copies the row and marks it in one transaction. When it sends to a broker, those are two writes again, and some events go out twice. The event keeps its identifier, so that consumers can tell
- Let the event log number the events. A database sequence can hand out its numbers at insert, not at commit, as PostgreSQL's does. If 11 commits before 10, a reader that has moved past 11 never sees 10. So run one relay. It takes every committed row that isn't marked, lowest number first, however old that number is. Nothing else writes to the event log, and no consumer reads the outbox
- The events of one record still come out in order when each change updates the same row, because the second change waits for the first one to commit

**Handling**
- Save the position after the work. If you save it before, a crash loses the event. If you save it after, a crash repeats it. When both are in one database, save them in one transaction
- Expect repeats even then. An effect outside can't join the transaction, a replay repeats on purpose, and a later broker brings repeats back
- Pick the protection by what the consumer does:

| The consumer | Its protection |
| --- | --- |
| Keeps the latest state of each record | A version guard: apply only what is newer than what you hold. That covers repeats and older events that come late. Note a gap in the record versions. One that never closes means that an event was lost or set aside on the way |
| Counts, adds or creates something for each event | A receipt: the event's identifier, saved in the same transaction as the work. It stops the same event. It doesn't stop an older one that comes late, because that is another event |
| Needs every step, such as an audit | A receipt and a check for gaps. When a record version is missing, hold all later events with that key until it comes, or fetch it from the producer. Go on with the other keys |
| Does something outside, such as sending a text | An idempotency key that the outside service recognizes, and a check right before the call that the effect is still due |
| Works across keys, such as offering a free place on a van | Take the event only as a signal, and ask the part that decides what is true now. Without an answer, try again later. Don't guess |

**Order**
- Write every handler as if any order could come, even when today's channel keeps all events in one line
- Each producer numbers its own events, so keep one guard for each producer. Under a shared one, one producer's event hides the other's
- Choose the partition (a part of the event log that keeps its own order) with a stable hash of the key. Python's `hash()` gives another number for the same text in another process. `zlib.crc32` doesn't
- Work in parallel only across keys. Save the position only up to the first event that isn't finished. When 101 and 102 are done and 100 isn't, it stays at 100
- Later events with the same key overtake one that was set aside. That is harmless behind a version guard. A consumer that needs every step has to hold the key

**An effect outside**
1. Save the attempt with an idempotency key, and commit. One key stands for one intended effect, such as this text for this version of this delivery. It stays the same on every retry. It isn't the key that decides the order
2. Check that the effect is still due
3. Call the service with the key, while no transaction is open
4. Save that it was accepted

- After a crash between 3 and 4, you don't know whether it happened. If the service recognizes keys, call again with the same one. If it can be asked, ask. If neither, do what the design says: the owner chose between twice and not at all. Never try again with a new key
- A cancellation can still slip in between the check and the call, and nothing local can take back what has gone out. When that matters, claim the send in one transaction, under the same guard that a cancellation uses
- When a decision needs the effect before it can commit, such as a payment: save the attempt, call with the key, then save the decision and its event in one transaction, and check the rules again. A job asks about every attempt that didn't finish, and gives back what was taken for nothing. Without that job, the steps aren't safe

**Changing an event**

Every check of the shape can pass, and the change can still break a reader. Look up what each reader does with the field before you call a change compatible.

| Change | Can old readers read it? | Do they get it right? |
| --- | --- | --- |
| A new optional field | Yes | Not when ignoring it is wrong. A text that ignores a new `depot` sends people to the old one |
| A new allowed value | Perhaps | Not when they assume that they know them all |
| A new name, or a required field that may now be missing | No | No |
| The same field with a new meaning, such as local time that becomes UTC | Yes | No, and no check of the shape notices |
| A field removed | Perhaps | Not the readers that used it |

- Move in this order (parallel change: expand, migrate, contract). Every reader learns the new version, reads old events as new ones, and sets aside versions it doesn't know. Then the writer changes. The new behavior opens when every reader has read the new version in production with nothing set aside. The old form goes last, when no kept event and no reader needs it
- The writer can go first only when it keeps publishing the old version beside the new one. Then one fact comes twice, and a reader has to know it by the record and its record version, not by the event's identifier
- One release for everything doesn't save you from this. Kept events are older than the release, and old and new processes overlap while it rolls out
- Read only the fields that you need, and ignore the rest. Then a new field can't break your parser. That says nothing about its meaning
- Give a new meaning a new name: a new field, or a new event
- Never change a stored event. Convert it while you read it (upcasting), and write down the assumption that makes the conversion right. If the assumption was wrong, fix the conversion and read the events again
- Keep the conversion as long as the event log can hold such an event. A compacted log keeps the last event for each key, however old, so there it may have to stay

**Failures**
- A failure that can pass, such as an outage: try again, with a delay that grows each time. Don't move the position past the event until it works
- A failure that lasts, such as an unknown schema version: set the event aside with the reason (a dead-letter queue), raise an alert, and go on. Trying forever blocks everything behind it
- A failure that makes no sound: a job that never ran publishes nothing. Let a check expect the event by a certain time
- To rebuild, fill a new table from the kept events with no sender attached. Compare it with the data of the part that decides, switch over, and keep the old table until the new one is confirmed. When you need data older than the kept events, start from a copy of the current state and replay only what came after

**A mediator** keeps the state of each process in a table, not in an object, so that a restart goes on where it stopped. A second trigger for the same process changes nothing. After a fixed number of failed tries, and for anything unexpected, it sets "needs attention" for a person.

## Steps

Plan
1. Read the contract of the event, and every row of the subscription table that names it. The design entry says where they are. The code doesn't show who else reads it
2. Write in the plan where the event is saved, what each consumer that you touch does with a repeat, an older event, a gap and an unknown schema version, which effects go outside and with which key, and what measures the outcome
3. When you change an event, write what each reader does with each field that changes, and in which order the parts go out
4. A missing row or an empty cell is a question to the architect, before the code. For the consumer that you build, propose the answer

Build
5. Write the change and its event in one transaction
6. Let a handler write only to its own tables. Do the effect outside in a separate step, from your own table of due work. Then an outage outside doesn't block your reading, and a replay sends nothing
7. Put the correlation identifier into everything that you log. Log identifiers, never private data
8. Build the tests below together with the handler

Hand over
9. List the events that are published, the handlers that are registered, the schema versions that are read and written, and how long events are kept. The design engineer can't see the flow in the code either
10. Show the outcome and not the lag: the text was accepted, the board shows the new day

## Tests that prove it

| Do this | It must show |
| --- | --- |
| Let the transaction fail at its very end | No change and no event |
| Stop the relay after it sent and before it marked | The event comes twice, and every consumer ends up as if it came once |
| Deliver the same event twice | One effect |
| Stop the consumer between its work and saving its position | One effect after the restart |
| Deliver record version 3, and then 2 | Version 3 stays |
| Leave out record version 2 | A consumer of the latest state applies 3 and notes the gap. One that needs every step holds that key and goes on with the others |
| Send an unknown schema version | It is set aside with an alert, and the next event is handled |
| Read one event of each schema version that the event log can still hold | The right result, and the stored event unchanged |
| Take the outside service down, and bring it back | Nothing is lost. What is no longer due is dropped, not sent late |
| Let the outside service accept, and lose its reply | The same key goes out again, and there is one effect |
| Replay the whole event log into an empty table | The same data, and nothing was sent |
| Leave out an event that is expected by a certain time | The check raises an alert |
| Run two different consumers | Each one gets every event |
| Put a protected field into a payload | The producer's test refuses it. It knows names only, so a phone number in a note gets through |

## What a break looks like

| Sign in the code | What it means |
| --- | --- |
| A commit and a `publish` or `send` in the same function, in either order | A crash between them loses an event, or announces a change that never happened |
| A handler that inserts, adds or sends, with no receipt, guard or key | Doubled effects |
| Progress saved before the handler runs, or on a timer | Lost events |
| The same group name in two different consumers | Each misses what the other got |
| A partition chosen with `hash()`, a random value or the event type | The events of one record lose their order |
| `SendText` or `NotifyBilling` as an event, or a producer that waits for a consumer | A command that nobody answers |
| A handler that undoes another part's decision | A rule that is enforced too late |
| Several handlers that each publish the next event, and no table with the state | A chain that nobody owns |
| A status "done" or "notified" right after publishing | Published isn't done |
| A "request" event, and a wait for a "response" event | A query that takes the long way around |

When something didn't happen, walk down this list and stop at the first line that you can't prove. Look there:
1. The change is saved. The decision was made
2. The event is in the event log. It was published
3. The consumer's position is past it. It was read, but it may have been set aside
4. The consumer's own data is right. It was applied
5. The outside service accepted it, or the screen shows it. It got out

## When to push back

Bring a test or a trace that shows it:
- **The event is a command.** Show what goes wrong for the producer when nobody reacts
- **A rule sits in a consumer.** Show two decisions that both go through before the consumer runs
- **"Exactly once" for something outside.** Stop the process after the service accepted and before you saved it. If the service has no keys and can't be asked, the owner has to choose the risk
- **The consumer acts on data that the event brought along.** Change the record between the event and the reaction, and show the wrong effect
- **"It's only an optional field."** Run an old reader on the new event, and show what it gets wrong
- **Nobody owns the chain.** Stop it in the middle, and ask which processes are open
- **The delay can't be kept.** Add up the time between two polls and the measured work. Waiting for the poll is part of every delay
- **Events cost more than they bring.** Show that a direct call or a work row passes the same tests with less code
- **Nobody can trace the failures.** Propose to write the reader's table in the producer's transaction, and to keep events only where outside services are involved

## Watch for

- Nothing waits, and nothing goes out. The consumer has read every event while its real work fails. Lag counts waiting events, age says how late you are, and only the outcome says whether the work gets done
- Lag as "last number minus position" counts events only when the numbers have no gaps
- Only one copy of a consumer may read a partition at a time. With one partition, a second copy has nothing to share. It only stands by
- After an outage, check each waiting effect again before you send it. A reminder for yesterday helps nobody
- The job that deletes old events can stop, and nothing fails. Watch the age of the oldest row
- Events that were set aside, and a list that nobody reads

## Done when

- The change and its event commit together, and a test shows it
- Every handler has the protection that its work needs, and passes the tests for a repeat, a late older event and an unknown schema version
- Every effect outside has a key and an answer to "did it happen?"
- The outcome is measured, and somebody hears of it when it is late
- The rows in the subscription table and the handlers in the code are the same

## Then open

- `cache/failure/transactional_outbox.md` to build the publishing side
- `cache/failure/publish_and_subscribe.md` to decide who must not miss an event
- `cache/failure/idempotency_keys.md` for an effect in an outside service
- `cache/failure/retries.md` and `cache/failure/dead_letters.md` for events that fail
- `cache/failure/orchestrated_sagas.md` for a mediator, and `cache/failure/choreographed_sagas.md` for a chain without one
- `cache/failure/watching_and_changing.md` for measures, and for changes to a flow that is running
- `cache/data/schema_evolution.md` when kept events or tables change their shape
- `cache/failure/commands_documents_events.md` when you aren't sure that it is an event
- `cache/storage/cqrs.md` when events feed a separate model for reading, and `cache/storage/event_sourcing.md` only when the design says that the events are the record
