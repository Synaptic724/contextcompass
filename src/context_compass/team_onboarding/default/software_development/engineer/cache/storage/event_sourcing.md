# Event sourcing: coding version

Purpose
- Helps you build an event-sourced part whose history can be trusted: never edited, safe with two writers at once, harmless when something comes twice, and silent when it's replayed.

Use it when
- The design entry or the design ticket says that the part is event-sourced.
- You add or change an event, a command, a view, a snapshot or an outside effect in such a part.
- A message went out twice, a view shows an old state, or a retry was told "no" about something that it did itself.

## Don't use it when

- The design says current state with an audit log. Open `cache/storage/audit_log.md` instead.
- The events decide nothing. Ask: if every current-state table of this part were deleted, could it be rebuilt from the events? If not, they are an outbox, an audit log, published copies or activity data, and the tables are the record of truth.
- You only have to tell another part about a change. An outbox does that from ordinary tables.

Leave out what the design doesn't ask for. A snapshot pays off only when loading is measurably slow. A message broker and a second database aren't part of event sourcing. One table of events in an ordinary database is enough.

## What it looks like in code

One command goes like this: load the stream (the ordered events of one thing), replay it, decide, and save the events, the request key and the outbox rows in one transaction. Views and the relay, the process that sends outbox rows, pick it up later. The example is a ledger of gift cards, with one stream for each card.

| Table | Holds | What its key does |
| --- | --- | --- |
| `event` | position, stream, version, type, schema, data, occurrence time, recording time | Unique on stream and version, so a stale version is refused. The position gives all streams one order |
| `request` | key, what was asked, the answer | One answer for each request |
| `outbox` | message ID, payload, status, token, holder, end of the lease, attempt marker, provider's reference | One row for each piece of outside work |
| `checkpoint` | view, version of the view, position | How far each view has got |

The samples belong together, and each one uses names from the ones before. To stay short, they keep the event type inside `data`, and leave out the schema, the two times and the version of the view. They raise a refusal. In a part with a functional core, return it as a named result instead.

**Evolve** applies one accepted fact:

```python
from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class Card:
    version: int = 0
    balance: int = 0

def evolve(card: Card, event: dict[str, Any]) -> Card:
    """Apply one accepted fact. No rule, no clock, no lookup, nothing outside."""
    if event["version"] != card.version + 1:
        raise ValueError(f"version {event['version']} does not follow {card.version}")
    sign = {"CardIssued": 1, "CardRedeemed": -1, "RedemptionReversed": 1}[event["type"]]
    return Card(event["version"], card.balance + sign * event["cents"])
```

**Decide** holds every rule:

```python
LIMIT = 20_000  # cents. This rule came later, so older streams may break it

class Refused(Exception):
    """A rule says no. Nothing gets stored."""

def decide(card: Card, command: dict[str, Any]) -> list[dict[str, Any]]:
    """Check today's rules against the replayed state. Return new events, or refuse."""
    if command["cents"] > LIMIT:
        raise Refused("one payment takes at most 200.00 from a card")
    if command["cents"] > card.balance:
        raise Refused("not enough left on this card")
    return [{"type": "CardRedeemed", "cents": command["cents"], "order": command["order"]}]
```

**The store** loads a stream, and refuses a stale version:

```python
import json
import sqlite3
from functools import reduce

def load(db: sqlite3.Connection, stream: str) -> Card:
    """Replay the stream from its first event."""
    rows = db.execute("SELECT version, data FROM event WHERE stream = ? ORDER BY version", (stream,))
    return reduce(evolve, ({**json.loads(data), "version": version} for version, data in rows), Card())

def append(db: sqlite3.Connection, stream: str, read_version: int, events: list[dict[str, Any]]) -> None:
    """Runs in the caller's transaction. The unique key (stream, version) refuses a stale version."""
    rows = [(stream, version, json.dumps(event)) for version, event in enumerate(events, read_version + 1)]
    db.executemany("INSERT INTO event (stream, version, data) VALUES (?, ?, ?)", rows)
```

**Outbox rows** belong to the decision. Only the command handler calls this, never code that reads events:

```python
def receipts(stream: str, read_version: int, events: list[dict[str, Any]]) -> list[tuple[str, str]]:
    """Outbox rows for one decision. The ID names the decision: kind, stream and version."""
    return [(f"SendReceipt/{stream}/{version}", json.dumps(event))
            for version, event in enumerate(events, read_version + 1) if event["type"] == "CardRedeemed"]
```

**A repeat** is recognized by its request key:

```python
from typing import Optional

class Busy(Exception):
    """Others won every try. The caller can send the same key again."""

def answer_for(db: sqlite3.Connection, key: str, asked: str) -> Optional[str]:
    """What the caller was told under this key, if the key was used before."""
    row = db.execute("SELECT asked, answer FROM request WHERE key = ?", (key,)).fetchone()
    if row is None:
        return None
    if row[0] != asked:
        raise Refused("this request key belongs to a different request")
    return row[1]
```

**The handler** puts it together:

```python
def handle(db: sqlite3.Connection, stream: str, key: str, command: dict[str, Any]) -> str:
    """Load, decide and append. A repeat gets the answer that the first request got."""
    asked = json.dumps([stream, command], sort_keys=True)
    for _ in range(3):
        answer = answer_for(db, key, asked)                 # the key comes before any version
        if answer is not None:
            return answer
        card = load(db, stream)
        try:
            events = decide(card, command)
        except Refused:
            answer = answer_for(db, key, asked)             # refused because of its own first try?
            if answer is None:
                raise
            return answer
        answer = f"accepted at version {card.version + len(events)}"
        try:
            with db:                                        # all of it commits, or none of it
                db.execute("INSERT INTO request (key, asked, answer) VALUES (?, ?, ?)", (key, asked, answer))
                append(db, stream, card.version, events)
                db.executemany("INSERT INTO outbox (message_id, payload) VALUES (?, ?)",
                               receipts(stream, card.version, events))
            return answer
        except sqlite3.IntegrityError:
            continue                                        # the key or the version was taken: look again
    answer = answer_for(db, key, asked)
    if answer is None:
        raise Busy(stream)
    return answer
```

So a command ends in one of four ways: accepted, refused by a rule, busy because others kept winning, or no reply at all. After no reply, nobody knows. The caller sends the same key again.

**A view** (a projection) follows the positions. Call this for every event, also for those that the view ignores, or each of them looks like a gap:

```python
from collections.abc import Callable

class Gap(Exception):
    """An event is missing. Stop and report it."""

def project(db: sqlite3.Connection, view: str, position: int, change: Callable[[], None]) -> None:
    """Apply one event to one view, once and in order. The change and the checkpoint commit together."""
    with db:
        moved = db.execute("UPDATE checkpoint SET position = ? WHERE view = ? AND position = ?",
                           (position, view, position - 1)).rowcount
        if moved == 1:
            change()                                        # does nothing for an event the view ignores
        elif position > db.execute("SELECT position FROM checkpoint WHERE view = ?", (view,)).fetchone()[0]:
            raise Gap(f"{view} has not seen the event before {position}")
```

This way fits a view that may lag. Change a view that must never be behind in the handler's own transaction. It then needs no position, but when it's slow or broken, so is every command.

**A worker** takes outside work with a lease (a claim that runs out) and a fencing token (a number that grows with each claim). `RETURNING` needs SQLite 3.35 or later:

```python
def claim(db: sqlite3.Connection, message_id: str, worker: str, now: int, lease: int = 30) -> Optional[int]:
    """Take open work and get a new token, or None. One statement checks and grants."""
    with db:
        granted = db.execute(
            "UPDATE outbox SET token = token + 1, holder = ?, lease_until = ? WHERE message_id = ? "
            "AND status = 'pending' AND (holder IS NULL OR lease_until <= ?) RETURNING token",
            (worker, now + lease, message_id, now)).fetchall()
    return granted[0][0] if granted else None
```

**An upcaster** reads an old event in today's form. Each step says which fact makes it true. `load` and every view pass their events through `upcast` first, so the rest of the code knows only one form:

```python
def redeemed_1_to_2(data: dict[str, Any]) -> dict[str, Any]:
    """Schema 1 counted whole dollars. It dates from before the web shop, so every payment was at a till."""
    kept = {name: value for name, value in data.items() if name != "dollars"}
    return {**kept, "cents": data["dollars"] * 100, "channel": "till"}

UPCASTERS = {("CardRedeemed", 1): redeemed_1_to_2}
CURRENT = {"CardIssued": 1, "CardRedeemed": 2, "RedemptionReversed": 1}
```

```python
class UnknownSchema(Exception):
    """A newer release wrote this event. Set the stream aside and report it."""

def upcast(kind: str, schema: int, data: dict[str, Any]) -> dict[str, Any]:
    """Read an old event in today's form. What is stored stays as it is."""
    if schema > CURRENT[kind]:
        raise UnknownSchema(f"{kind} schema {schema}")
    while schema < CURRENT[kind]:
        data = UPCASTERS[(kind, schema)](data)
        schema += 1
    return data
```

## Rules

The architect's version has the same rules under the same numbers.

1. **The events are the record of truth. Every other copy of this part's state can be deleted and rebuilt from them.**
   - Why: two records that both count drift apart, and then nobody knows which one to believe.
   - What breaks: someone fixes a view by hand, and the next rebuild undoes it. An object-relational mapper that saves changed objects makes the state the truth, so use one for views only.

2. **Events are appended, never edited or deleted. A mistake gets a correction event. The only exceptions are the ones that the design names.**
   - Why: people acted on what the history said. A report from before the correction makes sense only while the mistake is still there.
   - Give the application's database account no right to update or delete events. A written rule makes an edit less likely. A missing permission stops it.
   - A stored time is part of the event. A fact that turns up late is a new event, recorded now, that carries the time it's about.

3. **Rules are checked when a command is decided, never when events are replayed.**
   - Why: rules change, and history doesn't. Put a new limit into evolve, and every old stream that went over it stops loading on the day of the release.
   - Evolve refuses only what can't be a valid history: an event that isn't the next version, or a type that it doesn't know. Without the version check, a replay that starts one event too early counts a payment twice, and nobody notices.

4. **Replaying the same events always gives the same state. Everything that the replay needs is in the events.**
   - Why: the state is computed again next year, with next year's clock and next year's price list.
   - No clock, no lookup and no outside call in evolve. The code around it reads the clock, and the time comes in with the command.
   - Compare a cutoff with the time when the thing happened, which the command carries, not with the time when your code got to it. Otherwise a queue that is an hour behind refuses customers who were in time.
   - Replay in version order, also for a report about the past. "As known then" takes the events that were recorded by the cutoff. "As now understood" takes all of them and selects by occurrence time. Never sort by occurrence time. A correction would come before the thing that it corrects.
   - A selection by occurrence time can leave out a version in the middle. Then `evolve` refuses the next one, and rightly so. Give such a report a replay of its own, without the version check, and never use its result for a decision.

5. **Every rule that must never break is checked inside one stream, or by a guard across streams that the design names.**
   - Why: the version check sees one stream. Two commands on two streams can each be right, and break the rule together.
   - What breaks: nothing in a quiet test. Under load, two customers get the same thing.
   - For a claim table, write the claim in the same transaction as the events, and let its unique key refuse the second one. For a transfer, append to both streams in one transaction, each at its own version. If the claims are built from the events, repair them from the events before you accept new commands.

6. **Every append names the version that it was decided on, and the store refuses a stale one.**
   - Why: someone can append between your read and your write. An `if version == expected` in your own code doesn't stop that, because they also fit between that line and the next. This is optimistic concurrency: nobody waits for a lock, and the loser tries again.
   - After a conflict, load, replay and decide again, a few times at most. People get a business answer, never "conflict".
   - A version that is ahead of the stream has to be refused too. It leaves a hole that no replay can explain. The handler above can't produce one, because its version comes from its own replay. An append that takes a version from a caller can.
   - A caller may send the version that its screen showed, when the person's choice depended on the whole screen. That is a second check with its own answer: "this has changed, please look again".

7. **Every command that can be repeated carries a request key, tied to what it asked for, and stored in the same transaction as its events.**
   - Why: replies get lost and callers retry, sometimes while the first try is still running. A missing reply proves neither success nor failure.
   - Look up the key before you check any version. Otherwise a late retry is told "conflict" about its own success.
   - Look it up again before you report a refusal or a failure. The first try may have committed in between, and then the retry is refused because of itself.
   - The second look has to see the newest commits. If your database shows a transaction only what was committed before it began, look in a new transaction. Or hold the stream's write lock from the first look to the write (in SQLite, with `BEGIN IMMEDIATE`).
   - Refuse a known key with a different request. The old answer would confirm something that nobody asked for.
   - Use one key for a request and all its retries. A command that a message causes takes its key from the message's ID.
   - These samples don't store refusals, so the same request can succeed later. Check which way the design wants it, and how long keys are kept.

8. **Outside effects come only from outbox rows that were written with the decision. Replaying sends nothing.**
   - Why: a call beside the append is two writes without a shared transaction. A crash between them loses the message, or sends one for something that never happened. Code that reacts to passing events sends everything again at the next rebuild or import.
   - Make the message ID from the decision, not from the content. Something that is moved away and back has the same content again, and its message would be taken for a repeat and lost. There is one exception. When something may happen only once for good, such as the one refund of a deposit, the ID names that thing.
   - The relay marks a row after the provider has answered. So it sends at least once, and sometimes twice. Pass the message ID to the provider as its idempotency key.
   - When a later decision makes an unsent row pointless, mark it as not wanted in that decision's transaction. The relay checks the mark, and whether the message is still worth sending.
   - When the design wants messages for one receiver in order, number the rows from one counter as they are written. Send a row only after every earlier one for that receiver was handled. A refused one counts as handled, once it's on the list that a person looks at.
   - If the store can't share a transaction with the outbox, the design names a work scanner. It records the work first and moves its own position second. Never reset that position, or last year's messages go out again.

9. **Every claim of "exactly once" names its boundary.**
   - Why: inside one transaction, once is real. At a provider, it depends on what the provider checks, and for how long.
   - The boundary has five parts: the effect and its key, where a repeat is caught, for how long, what a repeat has to match, and how the work gets finished. The design has that statement. Make the code match it.
   - A lease alone isn't enough. A worker can pause for longer than its lease, wake up, and pay after another worker has paid.
   - A token protects only the places that check it. Your own table refuses the late result. Most providers can't check your token, so their idempotency key has to catch the second payment.
   - Once the provider has forgotten a key, the same key is a new payment. Ask before you send.

10. **Every view says how far it has got, and every snapshot proves what it holds.**
    - Why: if the change is saved without the position, it's applied twice. If the position is saved without the change, the event is lost.
    - Skip a repeat by its identity (position, or stream and version), never by its content. A customer who joins a list, leaves and joins again sends two equal events, and both count.
    - Stop and report when a version is missing, or when two events claim the same one. Don't pick one.
    - Positions are safe to follow only when they are given out in the order of the commits. SQLite does that, because one connection writes at a time. Where several transactions append at once, 12 can commit before 11, and a view that has passed 11 never sees it. A number that was rolled back never comes, so waiting forever is no answer either. Give out positions under a lock that covers the append. Or wait at a hole for longer than an append may take, make sure that nothing can still commit there, and then go on.
    - Rebuild a view beside the live one. Fill a new table with its own position from zero, let it catch up, and switch the readers in one transaction.

11. **Every schema that is still in the store can be read. An unknown one is set aside and reported, never guessed.**
    - Why: events outlive the code that wrote them. A reader that takes a newer schema for the current one silently loses a field.
    - Never write the upcast result back. A wrong upcaster can be fixed. An overwritten event can't.
    - Convert the meaning, not the name: 12 dollars are 1200 cents.
    - If an old field could have meant two things, no upcaster is honest. Stop and ask the architect.

12. **Personal data has a deletion plan for every copy before the first event is stored.**
    - Why: an event can't be cleaned up later, short of rewriting the store.
    - Check every new field against the plan. Events and outbox rows carry a neutral identifier. Look up the phone number when you send.
    - If the design seals a field with a key for each person, use a vetted package with authenticated encryption. Keep the unsealed value out of logs, exports and error reports. Reading it is an access that gets logged. Once the key is gone, every replay finds the field empty, so evolve and the views have to cope with that.
    - After a deletion, rebuild the views that showed the data and delete the snapshots. An event that says "forgotten" erases nothing.

**If the design asks for snapshots,** each one stores five things, and the loader checks all of them:

| Stored | The loader checks | Without it |
| --- | --- | --- |
| The stream | It looks up by stream | The state of another stream is used |
| The version | It isn't later than the cutoff, if the question has one | An answer about March includes April |
| The position of its last event | The event with that version has that position | A wrong label skips events or counts them twice |
| The snapshot's own schema | It equals the code's | A field is missing, and decide skips a rule |
| The evolve version, a number that goes up when the results of evolve change, and not when the code is only tidied | It equals the code's | A fixed bug lives on in old snapshots |

When a check fails, ignore the snapshot and replay from the first event. That is always right, only slower. Test that both ways give the same state, also after a correction and for a cutoff in the past.

## Steps

**Plan**
1. Name the stream of each command and the rule that it protects. Check that every event the rule needs is in that stream.
2. Compare new and changed events with the design's event list.
3. For each command, say where its request key comes from and what counts as the same request.
4. For each outside effect, say what its row's ID names, and what you do when the answer is lost.
5. For each view, say whether it's written with the events or later.
6. Check each new field against the deletion plan.

**Build**
1. Write decide and evolve first, as plain functions of their inputs. Storage, clock, keys and providers stay in the code around them.
2. Save the events, the request key and the outbox rows in one transaction.
3. Put the store, the relay and each provider behind an interface, so that tests can use a stand-in.
4. Give each view a rebuild from position zero.

**Change an event**

| What changes | What to do |
| --- | --- |
| Extra information that a reader may ignore | A new schema with an optional field. Old events read as "unknown" |
| Something that was always true becomes a field | An upcaster that fills in what was always true |
| A field gets another meaning or unit | A new field name, and an upcaster that converts the value |
| The two forms mean different things, and no conversion is true | Code for each form, in evolve and in every view |
| A new kind of fact | A new event type |
| Something was recorded wrongly | A correction event. This isn't a schema change |

1. First release: the code reads both forms, and still writes the old one.
2. Second release: the code writes the new form. Do this only when everything in production can read it, nightly jobs and the release that you would roll back to included.
3. Remove old writing code. Keep the upcaster for as long as such events exist.
4. When a view's content changes, raise the version of the view. Code that finds another version stored beside the position rebuilds the view instead of going on. When the results of evolve change, raise the evolve version, so that old snapshots are ignored.

**Call a provider that moves money**
1. Claim the row and get a token.
2. Save an attempt marker, if your token is still the newest and the row is still open. Commit it before the call. In an open transaction, it would be lost with the process.
3. Call with the row's key.
4. Save the result, if your token is still the newest.
5. Without a clear answer, look here:

| What you find | What you may do |
| --- | --- |
| An open row without a marker | Send. Nobody has called, as long as every worker saves its marker first |
| An open row with a marker and no result | Ask the provider about the key. Or repeat with the same key while the provider still remembers it. A crash and a lost reply look the same from here |
| The provider knows nothing, but its records can lag | Keep the row open and ask again later, or repeat as above. This proves nothing yet |
| The provider is sure that nothing happened, and that nothing can still come from the first call | Send with the same key |
| The provider reports the payment | Save it. Don't send |
| After a restore, a row that was open at the backup | Ask first, even without a marker |

Withdraw work only while its row is open and has no marker, in one conditional update. Once it has a marker, ask the provider instead. Money that has moved comes back only through a new outside action, with its own key and someone's approval.

When the design has an attempt that waits for a payment, complete it and close it with the same kind of conditional update, allowed only while it's open. Whoever changes no row has lost, and does nothing. A late payment then gives the thing or an amount owed back, never both.

**Hand over**
- Give the design engineer each new or changed event with its schema number and the fact behind its upcaster, and each view with its version.
- Answer this for the whole part: could every current-state table be rebuilt from the events alone?
- When an event changed, put both releases on the ticket.

## Tests that prove it

Most tests need no database. Given these events, when this command, then these events or this refusal:

```python
from functools import reduce
import pytest

def test_a_new_limit_leaves_old_streams_readable() -> None:
    """Given a stream from before the limit, when a payment breaks it today, then it is refused."""
    old = [{"version": 1, "type": "CardIssued", "cents": 90_000},
           {"version": 2, "type": "CardRedeemed", "cents": 30_000, "order": "o-7"}]
    card = reduce(evolve, old, Card())
    assert card.balance == 60_000
    with pytest.raises(Refused):
        decide(card, {"cents": 30_000, "order": "o-8"})
```

| What | How |
| --- | --- |
| Two writers | Hold both at a barrier after they have decided and before they append. One wins, and the other decides again. Without the barrier, the test passes by luck |
| A repeat | The same key twice gives one answer and one set of events. The same key with another request is refused |
| A retry against its first try | Let the first try commit after the retry has looked up the key, and before it loads the stream. The retry gets the first answer. The barrier test never opens this gap |
| A crash | Between the events and the outbox row: neither is stored. Between the call and the mark: the row goes out again under the same ID |
| A rebuild | It gives the same rows as the live view, and a stand-in provider counts no calls |
| Two workers | Both claim the same row at once. One gets a token, and the other gets nothing. A late result with an old token is refused |
| Withdrawing | It works before the marker, and is refused after it |
| Old schemas | Every build reads a stored sample of every schema that was ever written |
| Late news | Something that happened before the cutoff and is handled after it counts as in time. A payment that comes too late gives the thing or an amount owed back, never both |
| Reports | After a correction, the report as sent can still be rebuilt, and the corrected one shows the correction at the time it's about |
| A restore | On a restored copy, the check finds every gap, and no worker starts before the open rows were asked about |

Then break the code on purpose, and see the tests fail. Drop the unique key. Check a version before the key. Skip the second look. Put the limit into evolve.

## What a break looks like

| What you see | What is wrong | Fix |
| --- | --- | --- |
| Events named `...Updated`, `...Changed` or `...Set` | A change to a row was stored, so nobody can tell a correction from a normal step | Name the business fact |
| Events named like orders, such as `RedeemCard` | Requests are stored, and a replay runs today's rules on them | Store what was decided |
| Old streams stop loading after a release | A rule went into evolve, or an upcaster was removed | Move the rule to decide. Bring the upcaster back |
| A worker reads the token, adds one and writes it back | Two workers get the same token | One conditional update, as in `claim` |
| Every failed insert is reported as "not enough left" | One error can have several reasons | Look up the key again |
| Each retry makes a new ID | One lost reply becomes two payments | One key for the request and all its retries |
| A script updates stored events | The history is being rewritten | A correction event, or an upcaster |
| Messages about last year go out after a rebuild or an import | An effect hangs on reading events | Outbox rows only |
| Another part reads the event table or a view | Every change inside breaks it | Separate events for others, through the outbox |

## When to push back

"A table would be easier" is no proof. That price was part of the decision. These are reasons, with the proof to bring:

| Reason | Proof |
| --- | --- |
| A rule needs two streams, and the design names no guard | A barrier test in which both commands are accepted and the rule is broken |
| An event has to say something that the part can't know, such as "the refund was paid" | The step where nobody has asked the provider yet |
| "Exactly once" at a provider that keeps no keys, forgets them early, or can't look one up | What its contract says |
| An old field could have meant two things | Stored events that show both meanings |
| A field is personal, and the deletion plan doesn't cover it | The field, and every copy that it would reach |
| Retries run out because one stream is too busy | The conflicts and retries that you counted |
| A snapshot or a second database for a short stream | The load time that you measured |
| Nobody asks this part about its past | The questions it did get, and an audit log that answers each one |

## Watch for

- Three habits from ordinary tables break this quietly: fixing a wrong value with an update, putting a new rule where the state is built, and making a new ID for each retry.
- A view that looks wrong. Read the stream first. If the event isn't there, no rebuild will help. Then compare the view's position with the newest event, because it may have stopped at a gap. Then look at what the view's code does with that event. Fix the code and rebuild. Never fix the row.
- A replay and a snapshot that agree. That shows that the code agrees with itself, not that everything was recorded.
- An import. Mark each imported event as imported. Write outbox rows only for the ones that the design names.
- A provider that is down. The rows wait, and then all go out at once, some of them too late to be useful. Check the owner's rule for late messages before each send, and raise an alert on the age of the oldest unsent row.
- A restore. Never turn a snapshot or a view into events to fill a gap. Rebuild every view whose position is ahead of the store.

## Done when

- The store itself refuses a stale version, and the application can't edit an event.
- The race, the repeat and the retry against its first try are tested, and each test has failed once on purpose.
- Deleting every view and rebuilding it changes nothing and sends nothing.
- After every unclear answer, the code asks the provider, repeats with the same key while the provider still remembers it, or puts the row on a list. It never retries blindly.
- Every schema in the store has a stored sample that the build reads.
- The design's event list and your events are the same.

## Then open

- `cache/failure/transactional_outbox.md` - to build the outbox and its relay
- `cache/failure/idempotency_keys.md` - for request keys in depth
- `cache/failure/retries.md` - for what to do after an unclear answer
- `cache/storage/cqrs.md` - when views become read models of their own
- `cache/storage/functional_core.md` - to keep decide and evolve free of storage and clocks
- `cache/data/schema_evolution.md` - to change an ordinary table beside the events, such as the outbox. It doesn't cover changed events
- `cache/dependencies/hexagonal.md` - to put the store and the providers behind ports
- `cache/storage/unit_of_work.md` - when a part keeps current state, and one operation saves several rows with their audit rows
- `cache/storage/which_one_fits_history_or_current_state.md` - before you argue that a part shouldn't be event-sourced
