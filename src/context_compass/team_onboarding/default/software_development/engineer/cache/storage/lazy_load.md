# Lazy Load: coding version

Purpose
- Fetch related data on first use where that saves work, and notice where it multiplies the queries.

Use it when
- A path that runs all the time rarely needs some related data, and loading it always costs too much.
- The design entry or the design ticket names Lazy Load for a relation.
- A list got slow, and the same query runs once for each row.

## Don't use it when
- The path always uses the data, such as a table, an export, or a serializer that turns many objects into a response. Load the data up front, or in one batch.
- The caller needs a few known fields. Select them, with a join if necessary.
- The object outlives its session. A session is the time in which a connection or a mapping tool still reads for this operation. Load earlier, return plain values, or offer the details as an operation of their own.
- The screen can ask for the details with a separate request. Then the list stays light without any lazy field.

## What it looks like in code
A marker says "nobody has read this yet". The first access reads, and later ones reuse the value. A path that needs all rows skips the property and reads once.

```python
import sqlite3
from typing import Dict, List, Sequence, Tuple, Union

Scans = Tuple[str, ...]


class _Unloaded:
    """Nobody has read the scans yet. An empty tuple means: read, and there are none."""


class ScanReads:
    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db

    def many(self, references: Sequence[str]) -> Dict[str, Scans]:
        """One query, however many parcels there are."""
        found: Dict[str, List[str]] = {reference: [] for reference in references}
        if found:
            marks = ", ".join("?" for _ in found)
            query = f"SELECT reference, place FROM scans WHERE reference IN ({marks}) ORDER BY at"
            for reference, place in self._db.execute(query, tuple(found)):
                found[reference].append(place)
        return {reference: tuple(places) for reference, places in found.items()}


class Parcel:
    def __init__(self, reference: str, reads: ScanReads) -> None:
        self.reference = reference
        self._reads = reads
        self._scans: Union[Scans, _Unloaded] = _Unloaded()

    @property
    def scans(self) -> Scans:
        if isinstance(self._scans, _Unloaded):
            self._scans = self._reads.many([self.reference])[self.reference]
        return self._scans
```

- The list of parcels never touches `scans`, so it costs one query.
- The detail page touches `scans` once, and pays one more.
- A report with the scans of every parcel calls `many` with all references. Through the property, it would send one query for each row.
- The sample has no access check. Protected data needs one in the property, because that is where the read happens.

There are four forms. Choose by how visible the load should be.

| Form | What starts the load | What the caller sees |
| --- | --- | --- |
| Lazy Initialization | A read finds the marker | A normal field |
| Virtual Proxy | The caller asks a stand-in to do something | The interface of the real object |
| Value Holder | The caller asks the holder for its value | An extra step in the code, such as `parcel.scans.get()` |
| Ghost | The caller uses the real object before its fields are filled | The real object, which loads itself |

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| "Not loaded" and "loaded and empty" are different values. | Empty is an answer. | A parcel without scans sends a query at every access. |
| A deferred read happens while its session is open, checks access, and can report a failure. | It runs later than the first read, and from another place. | The page breaks halfway, or shows data that this reader may not see. |
| A path that uses the data for most rows loads it in one batch. | One access for each row is one query for each row. | A list of 200 parcels sends 201 queries. |
| Make a load visible where it is called when it is slow or can fail. | A property looks like a value that is already there. | Nobody expects a wait or an error at that line. |
| A call to another system is a named operation, never a lazy field. | The caller has to handle its failures. | An outage appears in the middle of a screen. |

## Steps
Plan:
1. List the paths that touch the relation: lists, details, exports, serializers, jobs.
2. Decide for each path. Never needed: leave it out. Rarely needed: defer it. Needed for most rows: load it in a batch or with a join.
3. Say how long the object lives, and whether the session is still open at the first use.
4. Choose the form.

Build:
5. Write the batch read first. The single read can use it.
6. Check access in the deferred read itself.
7. Look at what the serializer touches. It reads fields that no developer asked for.

Hand over:
8. Name the relation, its lifetime, and the paths that load it in a batch on the design ticket.

## Tests that prove it
- Count the queries of the ordinary list with 3 rows and with 30. The number is the same.
- Read an empty relation twice. That is one query.
- Build the real response, and look at both the queries and the fields that leave the application.
- The first use after the session has closed. The result is a clear error, or a value that was loaded before.
- A reader without access gets a refusal at the first use, not the data.

```python
from typing import Callable, List


def queries_of(db: sqlite3.Connection, work: Callable[[], object]) -> int:
    """Count the statements that a piece of work really sends."""
    seen: List[str] = []
    db.set_trace_callback(seen.append)
    try:
        work()
    finally:
        db.set_trace_callback(None)
    return len(seen)
```

## What a break looks like
- A loop or a template reads a lazy field for each row.
- The marker for "not loaded" is `None` or an empty list, and that is also a real answer.
- An object with a lazy field is returned from an operation whose session is closed.
- A response contains data that nobody asked for, because the serializer touched it.
- A plain field access calls another service.

## When to push back
The design fixes that this relation is deferred, and for how long. The form, the query and the batching are yours to choose.

- The ordinary path uses the data every time. Show the number of queries with the lazy field and with a batch, on the real path.
- The design gives the object to a caller that outlives the session. Show the failure at the first use. Propose an earlier load, plain values, or an operation for the details.
- The deferred data is protected, and the design has no access check at that point. Ask who may read it.

## Watch for
- **A small test set.** With three rows, one query for each row looks harmless. Count queries, and don't trust the clock.
- **A related object that is already loaded.** Where edits matter, a deferred load has to return the object that the operation already has. That is the job of an Identity Map.
- **A batch that is still too much.** Many rows with long histories can be a heavy result in one query as well. Measure on the real path.

## Done when
- The ordinary list sends the same number of queries for any number of rows.
- Empty and not loaded are told apart, and a test shows it.
- Every deferred read has an open session, an access check and a way to report a failure.
- No path reads the lazy field for most of its rows.

## Then open
- `cache/storage/identity_map.md`: a deferred load can reach an object that is being edited.
- `cache/storage/data_mapper.md`: the mapper arranges the deferred load.
- `cache/storage/which_one_fits_separate_reads_and_writes.md`: the list wants a shape of its own.
- `cache/slow_or_stuck/slow_queries.md`: only one query is left, and that one is slow.
- `cache/objects/proxy.md`: the stand-in also controls access or calls another system.
