# Data-oriented design: coding version

Purpose
- Build steps over many rows that read little, can run again and prove their answers, and change a layout only when a measurement asks for it.

Use it when
- You build a report, an import, a batch job or a screen that reads many rows.
- A design entry names a transform, a derived table, a packed table, or a target for time or memory.
- You are about to add a summary table, an in-memory index or a "done" flag. For a cache, open `cache/storage/stored_answers.md`.
- You have measured what takes too long (`subjects/make_it_faster.md`), and the time goes into very many rows.

## Don't use it when

- The step handles one row under many rules. Write the rules plainly, in the part that owns them.
- The plain version meets the target. Keep it. A search that gets three times faster and saves a few microseconds is a loss, because nobody notices the gain and the code is harder to read.
- The time goes into waiting for another service, a disk or a person. A layout shortens the wrong part.
- There is no target. Ask for one before you optimize.

Three things pay at any size: reading only the columns that you need, writing batch jobs as transforms, and checking that answers agree. Special layouts pay only for large data.

## What it looks like in code

When you see several of these together, the part was shaped this way on purpose. Read its design entry before you tidy anything:

- functions that take whole tables and return new ones
- several arrays of the same length, with one row number for all of them
- a small table with the busy fields and another one with the rest, linked by id
- a table of what needs work, or of what is done, where you would expect a flag
- events that are collected in a table and handled together
- components, archetypes and systems, in an entity component system

**A transform takes tables and returns a new one.** It names the columns that it reads, and the same input gives the same output:

```python
from datetime import datetime
from typing import Any

Table = dict[str, list[Any]]  # one list for each column, all in the same row order


def notices_due(parcels: Table, sent: set[int], now: datetime) -> Table:
    """Read id, due_at and status. Return the late parcels that got no notice yet."""
    rows = zip(parcels["id"], parcels["due_at"], parcels["status"])
    late = [parcel for parcel, due_at, status in rows if status == "on the way" and due_at < now]
    return {"id": [parcel for parcel in late if parcel not in sent]}
```

- `sent` is a table of what is done. It replaces a flag on every parcel. When the mail provider was down, the next run finds the missing notices by itself. Being in `sent` means that a notice was handed over, not that it arrived.
- Nothing is changed in place, so the step can run again after a failure. Store the new table in one step.

**Before you change a layout, try not to move the rows at all:**

```python
import sqlite3


def late_per_depot(db: sqlite3.Connection, now: str) -> dict[str, int]:
    """Count where the rows live. One row comes back for each depot with late parcels, and no address is read."""
    late = "status = 'on the way' AND due_at < ?"
    return dict(db.execute(f"SELECT depot, count(*) FROM parcels WHERE {late} GROUP BY depot", (now,)))
```

**Then choose a layout by how the fields are used:**

| Layout | Good for | Bad for |
| --- | --- | --- |
| Array of structures (AoS): one record after another. The default | Work on one item that needs most of its fields | Reading one field of very many items |
| Structure of arrays (SoA): one array for each field | One or two fields over very many rows, and work on whole columns | Many inserts and deletes. Each one touches every array |
| Hot/cold split: the busy fields in one table, the rest in another, with the same id | A few busy fields next to large or protected ones | Fields that are always read together |

- Give a field its own array only when an important operation reads it without its neighbors, over many rows.
- When you can't find out how the fields are used, and a change would be costly later, choose the layout that is easiest to read.
- A value that you can calculate from loaded fields is often cheaper than one that you store and fetch.
- When a rare kind of row is much larger than the others, store it elsewhere and keep its id. The common rows stay small, and the rare ones get a little slower.
- A summary that is kept up to date is fast because the counting was done in advance, not because of its layout. It is a derived table, with everything that rule 4 asks for.

**A packed table has to deal with gaps.** There are two ways to delete a row:

| Way | Keeps | Costs |
| --- | --- | --- |
| Move the last row into the gap | Dense rows and simple loops | Positions and order change |
| Leave a hole and reuse it later (a free list) | Positions, until the hole is reused | Every loop has to skip holes |

Where a position has to be stored, store a generation number with it. The number changes whenever the place is reused, so an old reference gets noticed. In this sample the last row moves, ids find the row, and the order is stored as a value:

```python
from typing import Optional


class WaitingParcels:
    """Parcels that wait for a van, as dense columns. Callers get ids, never row numbers."""

    def __init__(self) -> None:
        self._ids: list[int] = []
        self._joined: list[int] = []  # the order is a value, because rows move
        self._row_of: dict[int, int] = {}

    def add(self, parcel: int, joined: int) -> None:
        """Append one row to every column."""
        self._row_of[parcel] = len(self._ids)
        self._ids.append(parcel)
        self._joined.append(joined)

    def remove(self, parcel: int) -> None:
        """Fill the gap with the last row, in every column together."""
        row = self._row_of.pop(parcel)
        for column in (self._ids, self._joined):
            column[row] = column[-1]
            column.pop()
        if row < len(self._ids):
            self._row_of[self._ids[row]] = row

    def longest_waiting(self) -> Optional[int]:
        """Return the id that joined first, or None when nothing waits."""
        return self._ids[self._joined.index(min(self._joined))] if self._ids else None

    def is_sound(self) -> bool:
        """Every id points at the row that holds it, and all columns have the same length."""
        same_length = len(self._ids) == len(self._joined) == len(self._row_of)
        return same_length and all(self._ids[row] == parcel for parcel, row in self._row_of.items())
```

**When memory is the target,** try these one at a time, and measure each one by itself:

- Drop the spare room of collections that never change.
- Merge several small lists into one, with offsets.
- Leave out a stored value that you can rebuild from the lookup key.
- Pack whole records into one buffer. That also puts them next to each other.

**What to expect in Python.** These figures are for 340,000 rows with eight small fields. Yours will differ:

- As objects with slots the rows take about 73 MiB. As packed columns (`array`, `bytearray`) they take about 6 MiB.
- A Python loop over the columns is no faster than a loop over the objects. The interpreter's work on each step hides the layout.
- `Counter(zip(depot, status))` over two columns takes a quarter to a third less time. It still makes a pair for each row.
- `status.count(LATE)` on a `bytearray` is more than 20 times faster. It makes no object for a row.
- Reading two of eight columns from the database takes about a third of the time that loading whole records takes. Counting in the database is faster again.

So in Python a new layout saves memory. Speed comes from one call over a whole column, or from the database.

**When the order in memory matters.** The working set is the data that one run touches. Compare it with the caches of one processor core, its L1 and its share of the L2:

- Look the sizes up on the machine that will run it. Some tools show the L2 as one total for all cores. Divide it.
- Well under them: layout and order make no difference.
- Larger than the largest cache: reads that jump around, each depending on the one before, cost several times more than reads in order.
- In between: measure it, on the machine that will run it, with its usual load. A few hundred Python objects can already take a couple of hundred kilobytes.

**Other shapes that fit bulk work:**

- Join two tables that are sorted by the same key by walking through both once. Feed the pairs into the next step, without writing a new table.
- Cut down the candidates first, so that every later step does less.
- After a filter over columns, pass on the numbers of the rows that are left (a selection vector). Build whole rows only at the end.
- Collect events in a table and handle them together, instead of in a callback for each one.
- Split a sum or a count over workers. The parts can be added in any grouping. A median can't be split, because each part's median has thrown away the values that the whole needs. Let each worker return a count for each value instead.
- When nobody knows how many rows come out, let each worker collect its own, and join the parts afterward.

## Rules

1. **Every layout decision names the operations it serves, the workload it was chosen for, and the measurement behind it.** Why: a layout is only good for some use. Breaks: the load changes, and nobody can tell whether the layout still fits.
2. **The meaning stays fixed while the layout changes. Old and new give the same answers on the same data.** Why: a faster report with other numbers is a different report. Breaks: it is quick and wrong, and nobody looks for that.
3. **Data and transforms stay apart. Each transform declares the columns it reads and the table it makes.** Why: someone has to know which step needs which data. Breaks: a column changes, and nobody knows which steps read it.
4. **Each fact has one authoritative home. Every copy that the application keeps is derived, and has an authority, a refresh rule, a rebuild and a probe.** Why: separate copies fall out of step, and the rebuild is also the repair. Breaks: marking a parcel as lost updates the count, and undoing it doesn't. An index that the database updates in the same transaction is no such copy.
5. **A copy may guard a rule that must never break only when it changes in the same transaction as its authority, or when the check is repeated against the authority at commit.** Why: a copy can be stale at the moment of the decision. Breaks: a list of free vans still shows one that was just taken, and it gets booked twice.
6. **Identity is not position. A reference that has to survive a change uses a stable id.** Why: packed tables move rows. Breaks: a saved row number shows another customer's parcel. No error appears, and private data leaks.
7. **Order that matters is stored as a value, not as a position.** Why: filling a gap with the last row changes the order. Breaks: the parcel that came last leaves first.
8. **Keep together what is used together. Split only for a measured access pattern.** Why: with a start and an end in two arrays, every overlap check reads two places. Breaks: the split makes the work slower and the code harder to read.
9. **Each operation reads only what it needs.** Why: moving data usually costs more than computing with it, and fields that aren't read can't leak. Breaks: a count of late parcels loads every address.
10. **A claim of improvement carries its measurement: the operation, the workload, the unit, the layer and the spread of the runs.** Why: a figure from one layer says nothing about another. Breaks: "20 times faster" in a benchmark, and the people who wait notice nothing.

## Steps

**Plan**

1. Find the target, the columns and the load in the design entry. When the piece is about speed and there is no target, ask for one.
2. Measure what exists, several times, with the amount of data that the target names. Find out where the time goes.
3. List candidates from small to large: change nothing, read fewer columns, add a database index, do the work in the database, change the layout, keep a derived table.
4. Write down what you expect from each one before you run it. Afterward, a chance result looks like proof.

**Build**

5. Write the plain version first. It is the reference for the answers.
6. Try a candidate as a local experiment. Compare answers first, and time it second.
7. Take the simplest one that meets the target, and stop.
8. Measure again in the whole system. A gain that shows only in isolation doesn't count.

**Hand over**

9. Report the operation, the amount of data, the machine, the number of runs and their spread, and the case where the new version loses.
10. List each new copy with its authority, refresh rule, rebuild and probe. List each column that a step now reads and didn't read before. The design engineer needs both.
11. Keep the program that measures, so that the next person can run it again.

## Tests that prove it

**Compare answers before you time anything:**

```python
import timeit
from functools import partial
from typing import Any, Callable


def compare(candidates: dict[str, Callable[..., Any]], *args: Any) -> dict[str, list[float]]:
    """Refuse to time candidates that disagree. Return seven sorted times in seconds for each candidate."""
    answers = [run(*args) for run in candidates.values()]
    if any(answer != answers[0] for answer in answers):
        raise ValueError("the candidates give different answers")
    return {name: sorted(timeit.repeat(partial(run, *args), repeat=7, number=1))
            for name, run in candidates.items()}
```

Report the smallest, the middle and the largest time. One figure hides how much the runs vary.

**A probe rebuilds a derived table and compares it with the one that the application keeps:**

```python
from collections import Counter


def drift(kept: Counter[str], rebuilt: Counter[str]) -> dict[str, tuple[int, int]]:
    """Return every key whose kept count differs from the rebuilt one. Empty means that they agree."""
    return {key: (kept[key], rebuilt[key]) for key in set(kept).union(rebuilt) if kept[key] != rebuilt[key]}
```

1. **Same answers.** Old and new agree on the same data.
2. **Rerun.** The same input gives the same output twice. A run that stops half way leaves the old table whole.
3. **Declared columns.** Hand the transform only the columns that it declares. When it needs another one, the test fails.
4. **Packed table.** After every add and remove, each id points at the row that holds it.
5. **Derived table.** Run the probe after every kind of change, and above all after an undo or a correction. Run it on a schedule in production too.
6. **Guard.** Make the copy stale on purpose. The rule still holds, because the authority decides.
7. **Split work.** The parts give the same result in another grouping, and the same as one pass over everything.
8. **The load where it loses.** Run the inserts and deletes, or the many readers at once, that the new version is bad at.

## What a break looks like

| You see | What it means |
| --- | --- |
| A loop over whole records that uses one or two fields | It moves data that it doesn't need, perhaps protected fields too |
| A loop over everything that asks `if not parcel.notified` | A flag scan. The result also depends on every path that sets the flag. For expensive work, keep a table of the items that need it. Cheap work can simply run for every row, which can cost less than checking |
| An overridable method that is called for each of thousands of items | A dispatch for each item. Group the items by kind, and run one loop for each kind |
| Bulk data as small objects that point at each other | Each hop can land far away in memory. Pack the data, and refer by id |
| Two arrays that are always read together | A split without a reason |
| A lot of general code for inputs that never come, and no count of those that do | It was built for every case. Measure the mix, build for the likely one, and keep it easy to replace |
| A saved row number that is used later | It may point at another item by now |
| A summary that one path updates and another doesn't | Drift. Rebuild it from the authority, then fix the path |
| Packed columns that a Python loop reads one by one | It saves memory and no time |
| A whole code base in columns, without a list of operations or a benchmark | A habit, not a decision |
| "It reads a third of the bytes, so it is three times faster" | Bytes aren't time |

## When to push back

Bring a measurement or a failing test.

- **The design asks for a special layout or a cache, and the plain version meets the target.** Show the plain version's times at the amount of data in the target.
- **The design lets a copy guard a rule that must never break.** Show a test where the copy is stale and the rule breaks.
- **The design splits values that every operation reads together.** Show the operations that read them.
- **The load isn't what the design assumes.** Show the figures from the logs, with their dates.
- **Rules keep arriving in a batch transform.** Show the same rule in two transforms, and ask which part owns it.
- **You need a column that the design entry doesn't list.** Don't just read it. It may be protected, and a new reader of a protected field is a design change.
- **You want to add a copy that the application keeps.** That is a design change too, even when it is called an index or a cache.

## Watch for

- **"None" in a packed column of numbers.** A zero looks like a real value. Choose a value that no real row can have, write it down, and handle it in every step that reads the column.
- **A buffer that is reused in place** while another step still reads its old contents.
- **The step inside the loop.** A check that runs for every candidate can be the busiest reader in the system.
- **The same loop written out for each type.** Generate the versions from one template, or the next change misses one.
- **Averages.** Test at the peak, not at the daily average.
- **Which bytes.** The bytes that a step needs, loads, allocates or moves, and those that the whole process holds, are five different figures. A change can lower one and raise another. Say which one you measured.
- **Cold and warm.** After a restart, every cache is empty. Say which of the two a figure is for.
- **Several changes in one measurement.** Then nobody knows which one helped.
- **Work that was skipped.** A faster result over the requests that finished says nothing about those that were refused or put off.
- **A cache with more fields than its readers show.** It spreads protected data to more places.
- **Late or repeated events.** When events refresh a derived table, neither may corrupt it.

## Done when

- The target is met in the whole system, and the simplest candidate that meets it is the one that stays.
- A test shows that old and new give the same answers.
- Every transform declares its columns and can run again.
- Every copy has its four parts, and the probe runs.
- No row number outlives the run that made it, unless a generation number goes with it.
- The figures can be produced again, and the handover says what the change is bad at.

## Then open

- `cache/data/functional.md`: write the transforms without side effects
- `cache/construction/test_driven.md`: build a transform from its input and output tables
- `cache/domain/domain_driven.md`: the step turns out to be about rules
- `cache/storage/cqrs.md`: the derived table is a read model for a screen
- `cache/storage/event_sourcing.md`: the authority is a log of events, and every view is rebuilt from it
- `cache/processing/pipes_and_filters.md`: transforms run as a chain
- `cache/data/schema_evolution.md`: stored data has to move to the new layout
- `cache/slow_or_stuck/slow_queries.md`: one query is slow, and nobody has looked at its plan
