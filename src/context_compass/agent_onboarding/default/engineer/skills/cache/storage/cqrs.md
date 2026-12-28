# CQRS: coding version

Purpose
- Build separate models for changing and for reading, so that a late or broken read model can't break a rule, and never passes off a wrong answer as a good one.

Use it when
- The design entry or the design ticket says that this part uses CQRS.
- A command is about to look at a list, a search or a report before it decides.
- You are about to add a read table, a view, a search index, a replica, or a process that keeps one up to date. For a cache, open `cache/storage/stored_answers.md`.
- A list shows what is gone or hides what is free, and you have to fix it.
- A query is about to change something.
- A client has to handle a timeout, a retry or a late answer to a change.

## Don't use it when

- Reading and changing have the same shape, such as a list of branches that people edit. Use one model. Command and query classes add nothing there.
- One query is slow. Try an index or a narrower query first.
- One class mixes questions and changes. Separate the methods: a question (`get_`, `is_`, `find_`) changes nothing that a caller can notice, and a change reports only its own outcome. That costs almost nothing, so do it by default. The exception is a check and a change that belong together, such as taking the last free place or the next job from a shared queue. One command does both.
- The design has no stored copy. Don't add one on your own. It changes how old an answer may be, and the owner decides that.

## What it looks like in code

A **command** asks for a change. The **write model** decides, and the command reports its **outcome**. A **query** answers from a **read model**, which has the shape that one group of readers needs. A **projection** is the code that derives a read model from the write side's data.

The design says where each read model lives:

| Place | What you build | How current |
| --- | --- | --- |
| **Same tables** | A function or a view that computes the shape when somebody asks | Current |
| **Same transaction** | A read table. The command calls its projection inside its own transaction, so a fault there refuses the whole change | Current |
| **After the commit** | A read table in the same database. A projector (a process that applies recorded changes in order) keeps it up to date, or a scheduled rebuild from a snapshot (the data as it stood at one moment) | Behind |
| **Second store** | The same, in another database, a search index or a cache | Behind |

"Current" means a read that starts after the commit, on the main database. A transaction that is already open, a connection that reuses an older snapshot, and a replica can still return old rows.

**Who may use what.** Let an import checker test this in the build.

- The write model and the command handlers import nothing from the queries. There is one exception: with "same transaction", the handler calls that one projection.
- Queries may read the write side's tables. They import no rules and no handlers, and they write nothing but the access log.
- Each query has its own result type, and borrows none from another query.
- A process that reacts to a change may read queries and recorded changes. It changes data only by sending a command.

**CQRS, or only the name**

| Look at | It is CQRS when | It is only the name when |
| --- | --- | --- |
| What screens read | They have their own result types, filled by queries or read tables | Queries load the write model's objects and convert them at the end |
| What commands load | A model in the shape that the rules need | The same classes and repositories that the queries use |
| The tables | A query, a view or a read table gives each screen its shape, and something fills the read tables | Each table is one object, and every screen joins them itself |
| The imports | Neither side uses the other's classes | Both sides import freely |

**The samples** book a loading door at a parcel depot. The connections are opened with `isolation_level=None`, so that only your own `BEGIN` opens a transaction.

```python
WRITE_SIDE = """
CREATE TABLE opening (door TEXT, slot TEXT, PRIMARY KEY (door, slot));
CREATE TABLE booking (id INTEGER PRIMARY KEY, request_key TEXT UNIQUE, carrier_id TEXT,
                      door TEXT, slot TEXT, status TEXT);
CREATE TABLE claim (door TEXT, slot TEXT, booking_id INTEGER, PRIMARY KEY (door, slot));
CREATE TABLE last_position (position INTEGER);
INSERT INTO last_position VALUES (0);
CREATE TABLE outbox (position INTEGER PRIMARY KEY, kind TEXT, door TEXT, slot TEXT);
"""
READ_SIDE = """
CREATE TABLE free_slot (door TEXT, slot TEXT, PRIMARY KEY (door, slot));
CREATE TABLE checkpoint (position INTEGER);
INSERT INTO checkpoint VALUES (0);
"""
```

**A command.** It locks before its first check, and lets a key in the database refuse a clash. It recognizes a repeated request by its request key, an idempotency key that the sender chooses.

```python
import sqlite3
from dataclasses import dataclass
from typing import Union

@dataclass(frozen=True)
class BookDoor:
    request_key: str
    carrier_id: str
    door: str
    slot: str

@dataclass(frozen=True)
class Booked:
    booking_id: int

@dataclass(frozen=True)
class Refused:
    reason: str

def handle_book(db: sqlite3.Connection, cmd: BookDoor) -> Union[Booked, Refused]:
    """Needs a connection that was opened with isolation_level=None."""
    asked = (cmd.carrier_id, cmd.door, cmd.slot)
    with db:  # commits at the end, and rolls back when something raises
        db.execute("BEGIN IMMEDIATE")  # take the write lock before the first check
        done = db.execute("SELECT id, carrier_id, door, slot FROM booking"
                          " WHERE request_key = ?", (cmd.request_key,)).fetchone()
        if done is not None:  # a repeat gets its original outcome
            return Booked(done[0]) if done[1:] == asked else Refused("request key already used")
        if db.execute("SELECT 1 FROM opening WHERE door = ? AND slot = ?",
                      (cmd.door, cmd.slot)).fetchone() is None:
            return Refused("the door is closed at that time")
        booking_id = db.execute(
            "INSERT INTO booking (request_key, carrier_id, door, slot, status)"
            " VALUES (?, ?, ?, ?, 'booked') RETURNING id", (cmd.request_key, *asked)).fetchone()[0]
        try:  # the key (door, slot) is the only constraint that this insert can break
            db.execute("INSERT INTO claim VALUES (?, ?, ?)", (cmd.door, cmd.slot, booking_id))
        except sqlite3.IntegrityError:
            db.rollback()  # a refusal leaves nothing behind
            return Refused("that time is no longer free")
        return Booked(booking_id)
```

**A read model on the same tables.** It has its own type, and nothing in it tells who holds the other times.

```python
import sqlite3
from dataclasses import dataclass

@dataclass(frozen=True)
class FreeSlot:
    door: str
    slot: str

def find_free_slots(db: sqlite3.Connection, door: str) -> list[FreeSlot]:
    rows = db.execute(
        "SELECT o.door, o.slot FROM opening o LEFT JOIN claim c ON c.door = o.door"
        " AND c.slot = o.slot WHERE o.door = ? AND c.door IS NULL ORDER BY o.slot", (door,))
    return [FreeSlot(*row) for row in rows]
```

**A recorded change.** When something has to act after the commit, the command calls this inside its transaction. The row goes into an outbox, the table that a relay (a separate process) delivers from. The position comes from one row, so it follows the order of commits, and a rollback takes it back.

```python
import sqlite3

def record_change(db: sqlite3.Connection, kind: str, door: str, slot: str) -> int:
    """Return the position of the change, a number that grows with every commit."""
    db.execute("UPDATE last_position SET position = position + 1")
    position = db.execute("SELECT position FROM last_position").fetchone()[0]
    db.execute("INSERT INTO outbox VALUES (?, ?, ?, ?)", (position, kind, door, slot))
    return position
```

**A projector.** The **checkpoint** is the last position that the read model has applied.

```python
import sqlite3

UPDATES = {"SlotTaken": "DELETE FROM free_slot WHERE door = ? AND slot = ?",
           "SlotOpened": "INSERT OR IGNORE INTO free_slot VALUES (?, ?)"}

def apply_change(read: sqlite3.Connection, position: int, kind: str, door: str, slot: str) -> bool:
    """Apply one recorded change. False means that an earlier one is missing: stop and wait."""
    with read:  # the data and the checkpoint are saved together, or not at all
        read.execute("BEGIN IMMEDIATE")
        seen = read.execute("SELECT position FROM checkpoint").fetchone()[0]
        if position == seen + 1:
            read.execute(UPDATES[kind], (door, slot))  # an unknown kind raises, and nothing moves
            read.execute("UPDATE checkpoint SET position = ?", (position,))
    return position <= seen + 1  # a repeat changes nothing, and is fine
```

It has to read every recorded change, also those that are meant for somebody else. It moves the checkpoint past them and leaves the data alone. Name those kinds in the code, so that a kind you don't know still stops it.

**A rebuild.** It reads the data and its position at one moment, and then replaces everything in one step. A read that fails raises, so nothing gets published. Every command has to raise the position. Otherwise an old rebuild passes for a new one, and puts taken times back. With a projector, each raised position needs its recorded change too, or the projector stops at a gap.

```python
import sqlite3

def load_snapshot(db: sqlite3.Connection) -> tuple[list[tuple[str, str]], int]:
    with db:
        db.execute("BEGIN")  # one read transaction: both reads see the same moment
        free = db.execute("SELECT door, slot FROM opening EXCEPT"
                          " SELECT door, slot FROM claim").fetchall()
        position = db.execute("SELECT position FROM last_position").fetchone()[0]
    return free, position
```

```python
import sqlite3

def publish(read: sqlite3.Connection, free: list[tuple[str, str]], position: int) -> bool:
    """Replace the read model. False means that it already holds newer data."""
    with read:  # readers keep the old version until this commits
        read.execute("BEGIN IMMEDIATE")
        if position < read.execute("SELECT position FROM checkpoint").fetchone()[0]:
            return False
        read.execute("DELETE FROM free_slot")
        read.executemany("INSERT INTO free_slot VALUES (?, ?)", free)
        read.execute("UPDATE checkpoint SET position = ?", (position,))
    return True
```

You can also build the new version beside the old one, check it, and then switch the readers with one small update.

**On the screen**

- Refuse clearly, and offer the next step, such as other free times. Never book something else on a person's behalf.
- Say how old the answer is when it can be more than a few seconds behind: "as of", with the moment when the snapshot was read, not when the copy was ready.
- Show people their own changes at once. The simplest way is to show the command's outcome. The next is to read their own items from the write side's tables. The last is to wait until the checkpoint has reached the newest position that the screen knows. Keep that wait short, and then read from the write side.
- Where a lost chance costs something, don't switch off a button because a read model says "full". Show it as advice, and let the command decide.
- After a timeout, say that the outcome is unknown. Find it with the same request key: ask what became of it, or send it again. "Nothing under this key" is no failure yet, because the request may still be on its way. Sending it again settles it.
- Give every status the position of its change, and never replace a newer one with an older one. "Booked" can arrive after "canceled".
- When the read store is down or too far behind, say so. Never show "none free". Commands go on. If the page falls back to the write side, keep it narrow: one door and one day, limited in rate, and commands go first.

## Rules

The architect has rules 1 to 16 in the same words. When one doesn't fit, argue about its reason.

**Always**

1. **Every change to business data goes through a command.** Imports, admin screens and repair scripts too. Why: only the write model checks the rules. A side door skips them, and a stored read model never hears about the change.
2. **The write model decides from its own data, checked inside the transaction that makes the change. It never asks a read model.** Why: a read model can be late, and even a current one was only true before your transaction began. Two senders both see "free", and both book.
3. **A query changes no business data.** It may write to an access log, and nothing else. Why: callers have to be able to ask as often as they like, in any order. Otherwise a second look, a debugger or a log line changes the answer.
4. **Each read model has one shape for one group of readers, and holds nothing that they may not see.** Why: a page can't leak what its read model doesn't hold, whatever happens to its code. A view with every field ends up behind a public page.
5. **Each read model says how old its answer may be.** Why: the code doesn't show it. Somebody adds a cache, every test passes, and people act on older answers than anybody agreed to.
6. **A command reports the outcome of its own action: done, with an identity, or refused, with a reason.** It returns no query results. Why: screens come to depend on whatever a command returns, and then the write model serves screens again.
7. **A command that changes an existing thing names it by its identity, and is refused when that thing is no longer in the state it needs.** Why: commands arrive late. "Cancel door 3 at 9:00" releases the booking of whoever took that time since.
8. **A retry keeps its request key.** The same key with the same request gets the original outcome, if that request was accepted. The same key with a different request is refused. Why: after a lost reply, nobody knows whether the change was made. With a new key, the sender gets two bookings, or hears that their own time is taken.

**When people act on terms that can change, such as a price**

9. **The command carries the terms that the person agreed to, and the write model checks them when it commits.** Why: an old amount on a screen is not a yes to a new one. Without the check, you sell at the old price, or charge one that nobody saw.

**When something has to happen after a change**

10. **Whatever has to happen after a change is recorded in the same transaction as the change.** Why: a crash between the commit and the message loses the message, and nothing shows that it is missing.

**When a read model is stored**

11. **Only its projection writes a stored read model, and it can be rebuilt from the write side's data at any time.** Why: a hand edit hides the fault for a while, and the next rebuild removes the edit.

**When it is updated after the commit.** A position is a number that grows with every committed change. The projector is the process that applies the recorded changes, and the checkpoint is the last position that it has applied.

12. **A read model that can lag says how far behind it is, by the position it includes and not by a clock.** Why: a rebuild that started at 8:30 can have read older data. Only the position shows which changes are in it.
13. **A failed read is never an empty result.** The last good version stays in use, with its honest position. Why: "couldn't read the bookings" turns into "nothing is booked". Every taken time is offered, the job reports success, and each refusal looks like bad luck.
14. **The checkpoint is saved in the same transaction as the data.** Why: a crash between two saves repeats a change or skips one.
15. **A change that was already applied is skipped, and a missing change stops the projector.** The checkpoint never moves past a change that was not applied. Why: deliveries repeat, and overtake each other. An old "opened" that comes again puts a taken time back into the search.
16. **A rebuild reads the data and its position at one moment, and never replaces newer data with older data.** Why: a change that commits between two separate reads is in neither the copy nor the changes that follow it, and stays lost. And an old rebuild that finishes late would turn the answers back.

**Only in the code**

- **Take the lock before the first check.** Some database drivers open the transaction at the first write, so your checks run outside it. A retry then finds no key, a moment before its original commits.
- **Let the database refuse a clash.** Insert the claim, and let a unique key refuse the second one. Where times can overlap in any way, use a constraint on ranges, if the database has one. "Read, then decide" leaves a gap between the two.
- **Enforce a limit in one statement.** Use `UPDATE van SET loaded = loaded + 1 WHERE id = ? AND loaded < places`, and check that one row changed. When you count first and insert afterward, two requests see the same count, and both get in.
- **Catch a constraint error only where one constraint can fail.** One `except` around the whole command turns a repeated key into "no longer free". The sender hears that a booking failed, and they have it.
- **Remember only what was accepted, unless the design says that refusals are saved too.** A refused request that comes again is then decided again, because the time can be free by now.
- **Don't use an automatic row number as a position** until you have shown that it follows the order of commits. If a later transaction commits first, a projector that doesn't stop at gaps moves past the earlier one for good. If a number is handed out and its transaction rolls back, a projector that does stop waits forever. One row that every write transaction raises solves both, but writers queue for it. The other way is to wait a few seconds at a gap, check that no open transaction can still commit that position, record the hole as empty, and raise an alert when holes become frequent.
- **Stop at a change that fails every time.** Set it aside, raise an alert, and show the read model as behind. Endless retries block everything after it. Skipping it silently leaves the read model wrong while it looks healthy.
- **Keep a position for each input.** If one input is at today and another still at yesterday, the read model shows a mix that never existed. Publish when all of them have reached the same point, or show the read model as behind.

**Four answers that must not be mixed up**

| What happened | What it means | What the sender hears |
| --- | --- | --- |
| **Refusal** | The write model decided on current data, and the rules forbid it. Nothing changed | The reason. The same request may succeed later |
| **Repeat** | The same key with the same request was accepted before | The original outcome |
| **Version conflict** | The data under the decision changed before the write. Nothing is decided | Nothing yet. Read again and decide again, a few times. After that "not decided yet, send the same request again", never "taken" |
| **Timeout** | No answer came. The change may be made, on its way or lost | "We don't know yet", and then the outcome under the same key |

A version conflict only happens with optimistic concurrency, when a command reads before it holds the lock. It notes the version that it read, and writes only if that version is still there. Inside the transaction, check the request key first, then the version, then the rules. A refusal that comes before the version check can rest on old data.

## Steps

**Plan**

1. Take from the design, for each read model: who may see it, how old it may be, and how to rebuild it. For each command: what it checks, and what it can report. When one is missing, ask the architect. Don't fill it in yourself.
2. For each rule that always has to hold, name its guard in the database: a key, a constraint, a conditional update or a lock.
3. Keep each read model where the design puts it. A new read table, cache, replica or store changes the design. Say so in the plan, with the measurement behind it.
4. For a copy, add up the lag budget, the longest time that a change can take to reach a reader. For a scheduled rebuild, that is almost one whole period, plus the build, plus the switch. Each failed run adds a period, and a cache adds its expiry. Set it against the promise.

**Build**

1. The commands, with their guards in the database.
2. The queries, each with its own type and its access rule, and the access log where the design asks for one.
3. The recorded changes, and what reacts to them. A reaction sends a command that names the position it reacts to, and the write model accepts one result for each position.
4. For a copy: the rebuild, the projector if there is one, the fallback, and three measures:
   - the newest position minus the checkpoint
   - the age of the oldest change that isn't published yet, because the promise is written in that
   - a probe: a scheduled test booking on a test door, looked up through the page that people use. Only this finds a cache that still gives the old answer

**Hand over**

1. Tell the design engineer, for each read model: who may see it, how old it may be, and how to rebuild it. Add which changes are recorded, and who reads them.
2. Show the test results. For a copy, show the measured delay beside the promise.
3. Say what your tests leave open.

**Repair a read model that is wrong**

1. Look at the write side first. It is the truth. If it is wrong itself, such as after a half-finished import, repair it with a command.
2. Don't edit the read table. Don't change the write side to make the copy look right either: no placeholder booking, and no moved one. That makes the real data wrong.
3. Find the fault in the projection, and fix it there.
4. Rebuild from a snapshot, and switch the readers.
5. Look through the page that people use, and only then say that it is fixed. "The rebuild started" shows only that somebody tried. "The snapshot is complete" doesn't show that a reader sees it. "The readers are switched" says nothing about caches and open pages.

## Tests that prove it

| Test | What it proves | What it leaves open |
| --- | --- | --- |
| Each command, on a small database | The rules hold. A refusal leaves nothing behind. A repeat gets its original outcome, and a reused key is refused. A late cancellation is refused, and a later booking of that time stays. An old price is not accepted | Two requests at the same instant |
| Two bookings for one time at once, on the engine that runs in production | The database refuses the second one, not only your code | The real load |
| A retry while its original is still running, on that engine | The retry gets the original booking, not "no longer free" | Whether the client retries sensibly |
| A cancellation, and a refused command | The first one records its change in the same transaction. The second one records nothing | Whether the relay delivers |
| A recorded change that reaches its reaction twice | One result, even when the list changed in between | Whether the message arrives |
| Each query | Its shape, its access rule, one row in the access log, and no field that its readers may not see | Its speed |
| A load check with realistic data | Reads and changes stay fast together | Growth |

For a read model that is updated after the commit, show also that:

- a booking from an old list gets a clear refusal
- a freed time shows up within the promise
- an old change that comes again changes nothing
- a change that comes too early waits for the missing one
- a failed read leaves the old version and its old position in use
- an older rebuild is refused
- a change that commits in the middle of a rebuild is not lost

Take each guard out once. Its test has to fail. A test that still passes proves nothing about that guard.

## What a break looks like

In the code:

- a query or a read table inside a command handler, such as `if slot in find_free_slots(...)`
- an `except` in a projection that goes on with an empty list, or an "updated" time that moves on after a failed run
- a commit, and after it a call that sends a message
- `cancel(door, slot)`, or a reply that is matched to "the next booking"
- a "get" that marks something as seen, holds a place, or creates a missing row
- a script beside the projection that writes to the read table

In use:

| You see | Look for |
| --- | --- |
| The search offers a time, and every try is refused | A failed read published as empty. An old "opened" that was applied again. A projector that stands still |
| A free time doesn't show, and nobody complains | A cancellation applied before its booking. A snapshot whose position was read after its data |
| A sender hears "taken", and they hold the time themselves | A retry with a new key. A constraint error with the wrong reason |
| A sender hears "taken" about a time that was just freed | A version conflict reported as a refusal |
| Two bookings for one time | A command that decided from a read model. A count before an insert |
| Somebody's booking is gone | A late cancellation that named a time |
| "Canceled" turns back into "booked" on a screen | A late answer that carried no position |
| The read model stands still | A gap that never fills. A change that fails every time |
| Every measure is healthy, and the page is wrong | A cache in front of it, and no probe through the page |

When you find several, fix first what can break a rule. Then what makes a read model silently wrong, then what shows data to the wrong people, then missing promises and positions.

## When to push back

Bring the proof with it.

- **The read models have the same fields as the write model.** Show them side by side, and propose one model for this part.
- **The design has a second store, a broker or event sourcing, and the only need is another shape for a screen.** Show the query on the same tables, and its time under load.
- **Reads slow down changes, and the design keeps them on the same tables.** Show the numbers at the busiest hour, with an index and with a narrower query. This is what the design waits for before it moves a read model.
- **The promise can't be kept.** Show the delay, added up or measured. The owner relaxes the promise, or pays for capacity.
- **Every answer has to be current, and the design has a copy that is updated after the commit.** Both can't hold for the same read model. Show an old answer in the time between.
- **A rule that always has to hold is checked against a copy.** Show two requests that both get through.
- **The design says that commands return nothing, so callers have to ask first and act afterward.** Show two callers who both hear "free", and both act.

A wrong list is no reason to let the command look at the list. Repair the list.

## Watch for

- **An outbox is not a history of events.** The tables are the truth. Its rows can go when every reader has applied them, but keep the last position.
- **A message that goes out twice.** A relay can deliver a row again after a restart. If the provider takes an idempotency key, pass the row's position, so that it can drop the second one.
- **A message sent from the command.** Then an outage at the provider stops bookings. Let a relay send it from the recorded change.
- **A changed shape.** On the same tables, it is an ordinary change. For a stored read model, build the new shape beside the old one, compare the two, and switch. For clients that can't all be updated on one day, add fields, and keep the old ones until those clients are gone.
- **A receipt shown as the current state.** "Booked at 8:30" is true history. To show the state now, read it from the write side's tables.
- **A copy that gets taken out.** Build the new way to read beside it, and compare both answers for the same positions. Move the readers in groups, and stop the projector when nobody reads the copy anymore. Keep the request keys, because a retry can still come the next day. Keep the shapes that hid private data, and the "as of" answers that older clients rely on.

## Done when

- No command reads a read model, and the build checks the imports.
- Every rule that always has to hold has a guard in the database, and a test with two requests at once on the real engine.
- Every query has its own type, and a test for what its readers may not see.
- Senders can tell done, refused, not decided yet and unknown apart.
- Every stored read model has been rebuilt from the write side's data at least once.
- For a copy, the measured delay is within the promise, the fallback works, and a probe goes through the page that people use.
- The design engineer knows for each read model who may see it, how old it may be, and how to rebuild it.

## Then open

- `cache/failure/transactional_outbox.md`: something has to happen after a commit
- `cache/failure/idempotency_keys.md`: a request can arrive twice
- `cache/failure/dead_letters.md`: a change fails every time
- `subjects/work_in_the_background.md`: a projector, a relay or a rebuild runs beside the program
- `subjects/rules_that_must_never_break.md`: to choose the guard for a rule
- `cache/storage/event_sourcing.md`: the design says that the write side stores events
- `cache/judging/conformance.md`: to check the imports in the build
- `cache/language_models/answers_from_your_own_documents.md`: the second store is an index that a language model searches
- `cache/storage/which_one_fits_separate_reads_and_writes.md`: you doubt that the split is worth it
