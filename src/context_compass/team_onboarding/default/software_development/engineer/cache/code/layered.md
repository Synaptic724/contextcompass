# Layered architecture: coding version

Purpose
- Put each rule where every caller reaches it, and never build a path around a permission check, a log or a guard.

Use it when
- The design entry or the ticket for this part names layers
- You add a route, a job, an import or an export to code that is grouped in layers
- You are about to read data directly, because the way through the layers seems pointless
- A rule, a storage format or an outcome turns up in the wrong layer

## Don't use it when
- One short function can check, save and answer, and no other caller needs the rule. Write that function. Pull the rule out when a second operation has to agree with it.
- When the design names layers and they don't pay here, don't drop them on your own. Collect the proof and push back.

Three things to leave out, while the rest still counts:
- A class that only passes the call on. First ask what it protects. See rule 10.
- The same fields, copied through four classes. One stable value may cross several layers when all of them mean the same thing by it. Make a separate result where some fields have to stay behind.
- An interface that only makes something easy to mock. It earns its place when a test can use it to try something that matters, such as a late or a lost reply.

## What it looks like in code

The outcomes, in the application layer. They say what every layer below has to keep apart:

```python
from enum import Enum

class Outcome(Enum):
    """What the caller can act on."""
    BOOKED = "booked"
    NOT_ALLOWED = "not allowed"  # refused: this caller may not do it
    TOO_HEAVY = "too heavy"  # refused: change the parcel
    VAN_TAKEN = "van taken"  # refused: choose another window
    NOT_SAVED = "not saved"  # failed for certain: try again
    UNKNOWN = "unknown"  # may be saved: look up the first attempt
```

The rules, in the domain layer. No storage, no screen:

```python
MAX_GRAMS = 30_000  # the heaviest parcel that a driver may lift

def windows_clash(starts: int, ends: int, other_starts: int, other_ends: int) -> bool:
    """Say whether two windows overlap. A window excludes its end, so two may touch."""
    return starts < other_ends and other_starts < ends
```

Data access and the application operation. They are two packages, shown in one block. Only the application needs the two `parcels` imports:

```python
import sqlite3
from dataclasses import dataclass

from parcels.application.outcomes import Outcome
from parcels.domain.pickups import MAX_GRAMS

class PickupStore:
    """Data access: the only code that knows the tables. Times are UTC seconds."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db

    def save(self, customer_id: int, van: str, starts: int, ends: int) -> bool:
        """Save the pickup with the driver's notice, or return False when the van is taken."""
        with self._db:  # commits both rows, or neither
            self._db.execute("BEGIN IMMEDIATE")  # the write lock comes before the check
            if self._db.execute("SELECT 1 FROM pickup WHERE van = ? AND starts < ? AND ? < ends",
                                (van, ends, starts)).fetchone():
                return False
            row = self._db.execute("INSERT INTO pickup (customer_id, van, starts, ends) VALUES (?, ?, ?, ?)",
                                   (customer_id, van, starts, ends))
            self._db.execute("INSERT INTO driver_notice (pickup_id) VALUES (?)", (row.lastrowid,))
        return True

@dataclass(frozen=True)
class Caller:
    """Who is asking, as the sign-in established it."""
    person_id: int
    is_staff: bool

def book_pickup(store: PickupStore, caller: Caller, customer_id: int, van: str,
                starts: int, ends: int, grams: int) -> Outcome:
    """Application: the one operation behind the website, the counter and the nightly file."""
    if not caller.is_staff and caller.person_id != customer_id:
        return Outcome.NOT_ALLOWED
    if grams > MAX_GRAMS:
        return Outcome.TOO_HEAVY
    return Outcome.BOOKED if store.save(customer_id, van, starts, ends) else Outcome.VAN_TAKEN
```

- Presentation isn't shown. It reads the time and the weight, refuses a time without an offset, takes the caller from the sign-in, calls `book_pickup`, and puts the outcome into words. The nightly file calls the same operation.
- The list of free windows uses `windows_clash`. The condition in the SQL says the same thing once more. It has to be there too, because only the store sees the facts at the moment of the write. Run both against the same cases, so that they can't drift apart.
- `save` commits by itself, because this operation needs no other data method. With several, the operation opens the transaction, and none of them commits. A method that does would commit or undo half of the operation.
- Storage failures are left out here. In this design, data access isn't allowed to import `Outcome`, so it reports them with a result of its own. The application turns a failure before the commit into `NOT_SAVED`, and a connection that breaks during the commit into `UNKNOWN`.

A protected read, in data access. The application operation in front of it checks who is asking:

```python
import sqlite3

class StopStore:
    """Data access for the stops of one day."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db

    def read_and_record(self, reader_id: int, day: str) -> list[tuple[str, str]]:
        """Return the time and the street of each stop. Without a record, nothing goes out."""
        with self._db:
            rows = self._db.execute("SELECT id, time, street FROM stop WHERE day = ?", (day,)).fetchall()
            self._db.executemany("INSERT INTO access_log VALUES (?, ?)", [(reader_id, row[0]) for row in rows])
        return [(time, street) for _, time, street in rows]
```

- A direct read of the table loses three things at once: the permission check, the record, and the choice of fields. The phone number stays behind here.
- A job that reads protected data to prepare a result is a reader too.

A mapper, in data access. Old rows and new rows give the same value, and nobody above knows that there are two kinds:

```python
from typing import Union

GRAMS_PER_POUND = 453.59237

def decode_grams(unit: str, stored: Union[int, str]) -> int:
    """Turn a stored weight into grams, whichever release wrote the row."""
    if unit == "g" and isinstance(stored, int):
        return stored
    if unit == "lb" and isinstance(stored, str):
        return round(float(stored) * GRAMS_PER_POUND)
    raise ValueError(f"unknown weight format: {unit!r}")
```

## Rules
The bold words are the same in the design version.

1. **Each layer decides one kind of thing. Presentation handles the channel, application runs the use case, domain defines the business rules, data access hides the storage.**
   - Why: new words on a screen, a new limit and a new column come at different times, for different reasons.
   - What breaks: a tidy-up of the screen changes a business rule.
2. **A business rule lives where every caller reaches it. Jobs, imports, links and replies are callers too.**
   - Why: a rule in one screen holds for that screen only.
   - What breaks: the web form refuses 45 kg, and the nightly file brings it in.
3. **Permission is decided in the application, from a verified identity. Never from a field that the caller sends, and never only in a screen.**
   - Why: anybody can send `role=staff`. And a field that the browser hides has already been sent.
   - What breaks: every route calls the right operation, the import check is green, and a customer acts as staff.
4. **A layer uses only what the design lets it use. Every allowed skip is named: one caller, one operation, one result.**
   - Why: a skip is an exception to the table of allowed uses. When it opens a whole package, everything in there gets through.
   - What breaks: the skip for the public list of drop-off points gets reused for customer addresses.
5. **A skip never passes by a permission check, a log or a guard. It ends when its result starts to promise more.**
   - Why: the layer that you skip is the place where these happen. A guard is the check that is made in one step with the write. See rule 6.
   - What breaks: a fast export hands out phone numbers, and nobody can say who saw them.
6. **A rule that two requests can break at the same moment is enforced at the write. The domain says what the rule means, and the store makes it hold.**
   - Why: the domain can be right about facts that are already old.
   - What breaks: two requests both see a free van, and both save.
7. **What belongs together commits together, under one application operation. Not one commit for each data method.**
   - Why: the second save can fail when the first one already counts.
   - What breaks: the pickup is saved, and no driver hears of it. A test that only runs the good case passes.
8. **Storage formats stay inside data access. No rows, column names or open queries travel up.**
   - Why: a new format then changes one mapper.
   - What breaks: an object looks harmless, and calls the database when a screen reads one of its fields.
9. **Every outcome keeps its meaning on the way up. Unreadable input, a refusal, a failure and "we don't know" are four different answers.**
   - Why: the caller does something else each time: correct the input, choose again, try again, or look up the first attempt.
   - What breaks: a failed read comes back as an empty list, and a full day looks free.
10. **A layer that only forwards has to earn its place. It stays when it checks, translates, commits or keeps callers independent of the storage.**
    - Why: a step that adds nothing is one more stop in every change. But one line can be what keeps the storage format away from the callers.
    - What breaks: take the wrong step out, and a permission check is gone. Keep them all, and every new field passes through four files.

## Steps

Plan:
1. List every way into this operation: routes, links, replies, jobs, imports and scripts. Say which of them the change reaches.
2. For each new rule, say where it is defined, where it is enforced, and that every way in reaches it.
3. For each new read, say who may see it, which fields go out, and whether the look gets recorded. When you use a skip, name the line in the design that allows it.
4. Say what commits together, and what is left when it fails.
5. List the outcomes, with what the caller can do about each one.
6. Say what the design doesn't allow yet. Then wait for the architect's answer:

| Change | Design first? |
| --- | --- |
| A faster query behind the same operation | No, as long as the contract stays the same |
| A new skip, another caller for a skip, or more fields from it | Yes |
| A layer that is added, removed or merged | Yes |
| An operation that promises something else | Yes |
| Code that goes around the design | No. Fix the code. Don't redraw the table to fit it |

Build:
1. Build one thin route first. Start it the way the release starts, and go from the real entry point to the real store.
2. Put the rule into the domain or the application. Let the second way in use it. Then do the rest.
3. Write the check and the save as one guarded step, with the follow-up work in the same commit. Messages go out after the commit.
4. Turn storage formats into values, and storage errors into results that keep their meaning, inside data access.
5. Add the tests, and an import check with the named skips.

Before you take out a step that only forwards:
1. Hold the short way against the long one: the input, the fields that come back, the side effects, the failures and the promises.
2. Think of one likely change, such as another store or a field that has to go. Who would notice it on the short way?
3. If nothing gets lost, ask for a named skip, or for the step to go. The design changes first.

Hand over:
- Tell the design engineer which ways in, which uses between layers and which skips are new, and where each new rule is enforced.
- **Flag every shortcut past a permission check, a log or a guard,** also when it has nothing to do with your ticket. Write down the route, what it passes by, and which fields get out.

## Tests that prove it

| Test | What it proves, and what it doesn't |
| --- | --- |
| The rule with plain values: the same van, another van, windows that touch | The rule is right for these facts. Not that two requests at once are safe |
| The operation with a stand-in store that refuses or fails | Every outcome, and that a failed change leaves the old state. Not that the real store acts like the stand-in |
| The real store: two bookings at once, a forced failure, a repeated request | The guard, the commit and the repeat. Not the paths that don't use this store operation |
| Every way in, with the wiring of the release | The right parts are connected, and the value arrives as it was sent. Not the requests that you didn't try |
| The whole answer, for allowed and for refused callers | Fields that shouldn't be there, and looks that weren't recorded. Caches and exports need the same test |

- **Look at the work, not only at the answer.** After a cancellation by link, the van has to be free and the follow-up work saved. A test that only reads the new status passes while the rest is missing.
- **Force the race.** Try to get both reads in before either write. A good guard doesn't allow it. Two threads that only start together can pass by luck.
- **Force the failure:**

```python
import sqlite3

import pytest

from parcels.data.pickups import PickupStore

def test_no_pickup_without_its_driver_notice(db: sqlite3.Connection) -> None:
    """When the second write fails, the first one has to be gone too."""
    db.execute("DROP TABLE driver_notice")
    with pytest.raises(sqlite3.OperationalError):
        PickupStore(db).save(customer_id=7, van="van 2", starts=1_000, ends=2_000)
    assert db.execute("SELECT COUNT(*) FROM pickup").fetchone() == (0,)
```

- **A rule that is written twice faces the same cases twice:**

```python
import sqlite3

import pytest

from parcels.data.pickups import PickupStore
from parcels.domain.pickups import windows_clash

@pytest.mark.parametrize("starts, ends, clash", [(0, 10, True), (9, 20, True), (10, 20, False)])
def test_domain_and_store_agree(db: sqlite3.Connection, starts: int, ends: int, clash: bool) -> None:
    """The domain says what a clash is, and the store has to agree."""
    assert PickupStore(db).save(1, "van 2", 0, 10)
    assert windows_clash(0, 10, starts, ends) == clash
    assert PickupStore(db).save(2, "van 2", starts, ends) == (not clash)
```

The fixture `db` opens an empty database with the real tables.

The import check, with each skip as one exact pair:

```python
ALLOWED: dict[str, set[str]] = {
    "presentation": {"application"},
    "application": {"domain", "data"},
    "domain": set(),
    "data": set(),
}
SKIPS = {("presentation.drop_off_points", "data.drop_off_points")}

def breaks_the_table(importer: str, imported: str) -> bool:
    """Check one import between modules, such as "application.pickups" and "data.pickups"."""
    source, target = importer.split(".")[0], imported.split(".")[0]
    return source != target and target not in ALLOWED[source] and (importer, imported) not in SKIPS
```

- This is the classic table, in which data access offers its interface. When the design lets the application own that interface, as with hexagonal, clean or onion, the line turns around: `application` loses `data`, and `data` may use `application`. The design says which one holds.
- Give the open read a module of its own. Then the pair opens nothing else.
- A package that the table doesn't know never passes. As the importer it raises a `KeyError`, and as the imported one it breaks the table. That is on purpose.
- So check only the imports between your own modules with this table. Outside packages need a rule of their own, such as "only data access imports the database driver".
- Resolve relative and grouped imports first, and follow helpers. A harmless-looking helper can import the database driver.
- An allowed use that nobody uses is no mistake.

## What a break looks like

| In the code | What has happened | Do this |
| --- | --- | --- |
| The handler for a link or a text reply writes the row itself | The status is right, and the follow-up work is missing | Call the application operation |
| The same limit or duration is worked out in a screen and in an import | One rule with two versions, and different defaults | One function in the domain, for both |
| `role`, `is_staff` or the caller's own number is read from the request | Anybody can be anybody | Take it from the sign-in |
| An export or a report reads the tables directly | It passes by the check, the log and the choice of fields. "Read-only" doesn't make that harmless | Flag it. Then send it through an operation with the same protection |
| A `commit()` at the end of each data method | Half of an operation can stay saved | One commit for the whole operation |
| A result calls the database when a screen reads a field | A query has traveled up, hidden in an object | Read the value first, and pass that on. Test with the connection closed |
| `return []` or `None` after a storage error | A failure looks like "nothing there" | An outcome of its own |
| The same status number or a loose dictionary in several packages | The storage format has leaked, and the import check stays green | Translate it in data access |
| A page or a `LIMIT` first, and the permission check after it | Short pages, wrong totals, and callers who think that this was all | Put the condition into the query, before the page and the count |
| A cache in front of the operation | A hit skips the check and the log, or serves yesterday's rule | Protect what the cache gives out, or take it away |

## When to push back
Bring the proof, not only the opinion.

| The design says | Push back when | The proof |
| --- | --- | --- |
| This request goes through every layer | A step checks, translates and commits nothing | One real request, with what goes in and out at each step. And one likely change that the step wouldn't soften |
| This skip is allowed | It returns a protected field, or its result now promises something | The whole answer, with every field, and who relies on it |
| The rule lives here | A way in doesn't reach it | The route or the job, and a case that comes out differently there |
| The domain checks this rule | Two requests can break it together | A forced race with two winners |
| Strict layers | The domain would have to pass storage operations on | The methods that it would get and never use itself |
| Layers | Every feature change crosses all of them, and nothing shared changes | The last ten feature changes, with the files that each one touched |

- Code that has left the design doesn't show that the design is wrong. First make sure that you look at the same version. Then open a pushback that quotes both, and let the architect say whether the code gets fixed.

## Watch for
- **A unique key on the start time is no guard for windows.** A booking that starts 15 minutes later still clashes. Test the overlap, for each thing that can be taken. A search that finds nothing also gives you no row to lock.
- **PostgreSQL's default level, Read Committed,** lets two requests both see a free van. Use an exclusion constraint on the range. Or lock a row that stands for the van itself, in the same order in every writer.
- **An old form.** Somebody opens a pickup, it gets canceled, and then the form is saved. When the whole record is written back, the pickup is alive again. Send the version that the form was based on, and refuse when it has changed.
- **A lost reply.** "Not saved" is only true when the failure came before the commit. In every other case, the answer is "unknown". The caller then asks for the outcome, or sends exactly the same request again with its first request key, as long as that key is valid. Look for the recorded outcome before you look for a van. A recorded refusal stays, and a new try needs a new key. The same key with other input is an error.
- **An outside system.** Your commit can't cover a message or a payment. Save the open work in the commit, and do it afterward. Data access never sends anything in silence.
- **A value that can be read in two ways:** a time without an offset, a weight without a unit. Refuse it. Don't guess from the digits.
- **A green import check.** It says which names are used. It doesn't see an object that is connected at startup, raw SQL in a job, or what a skip returns.
- **A slow request.** Measure queries, conversions and waiting. The number of layers says little.
- **An easy way to green.** Don't widen a skip, and don't teach a stand-in to accept more, just to get a test to pass.

## Done when
- Every way in uses the same operation, and a test goes through each one
- Every rule that two requests can break holds in a forced race on the real store
- A forced failure in the middle leaves nothing behind
- No import breaks the table, and every skip that you use is named in the design
- Protected fields go out only after the check, and every look is recorded
- You have flagged every shortcut that you saw

## Then open
- `cache/storage/service_layer.md` when you write an application operation
- `cache/storage/domain_model.md` when the rules outgrow a few functions
- `cache/storage/data_mapper.md` when stored rows and values differ
- `cache/failure/transactional_outbox.md` when work follows a commit
- `cache/failure/idempotency_keys.md` when a request can be sent twice
- `cache/dependencies/hexagonal.md` when a store or a provider has to vary, or has to fail on command in a test
- `cache/judging/conformance.md` when you write the import check
