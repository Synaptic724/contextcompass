# Unit of Work: coding version

Purpose
- Collect the changes of one operation, write them together, and give one clear answer when they conflict.

Use it when
- One operation changes several objects, and the caller has to remember a growing list of saves and their order.
- The design entry or the design ticket names Unit of Work for this part.
- A failure in the middle of an operation leaves half of it stored.

## Don't use it when
- The writes are known in advance. One short transaction with its statements written out does the same with less.
- Your mapping tool already tracks changes, and its boundaries fit the operation. Use that, and don't build a second tracker beside it.

Without this pattern you still need the transaction. Leaving out the tracking is fine. Leaving out the "all or nothing" isn't.

## What it looks like in code
Decide in memory, register each change, and commit once. The commit checks that every row is still the one that the decision was based on.

```python
import sqlite3
from dataclasses import dataclass
from typing import List, Tuple


@dataclass(frozen=True)
class Shelf:
    code: str
    units: int
    version: int


class StaleShelf(Exception):
    """The shelf changed after it was read. Load it again and decide again."""


class StockWork:
    """The unit of work for one stock move. It collects the changes and writes them once."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db
        self._changed: List[Tuple[int, str, int]] = []
        self._moves: List[Tuple[str, str, int]] = []

    def set_units(self, shelf: Shelf, units: int) -> None:
        self._changed.append((units, shelf.code, shelf.version))

    def log_move(self, origin: str, target: str, units: int) -> None:
        self._moves.append((origin, target, units))

    def commit(self) -> None:
        with self._db:
            self._db.execute("BEGIN IMMEDIATE")
            for change in self._changed:
                written = self._db.execute(
                    "UPDATE shelves SET units = ?, version = version + 1 WHERE code = ? AND version = ?", change
                )
                if written.rowcount != 1:
                    raise StaleShelf(change[1])
            self._db.executemany("INSERT INTO moves (origin, target, units) VALUES (?, ?, ?)", self._moves)
```

```python
def move_stock(db: sqlite3.Connection, origin: Shelf, target: Shelf, units: int) -> bool:
    """Decide in memory, register the changes, commit once."""
    if origin.code == target.code or not 0 < units <= origin.units:
        return False
    work = StockWork(db)
    work.set_units(origin, origin.units - units)
    work.set_units(target, target.units + units)
    work.log_move(origin.code, target.code, units)
    work.commit()
    return True
```

- `AND version = ?` is a version check. The update succeeds only while the stored version is the one that was read.
- When the second shelf is stale, the first one goes back as well. Nothing of the move stays.
- Both shelves change here, so both get checked. When a decision also rests on something that you only read, check its version in the same transaction. It can still change before you commit, on PostgreSQL at its default isolation level too. So keep it locked until the commit, such as with `SELECT ... FOR SHARE`.
- Here the operation registers its changes. A tool can also find them, by comparing each object with a copy of how it was loaded.
- In Python's `sqlite3`, `with db:` commits or rolls back a transaction that is open. It doesn't open one. That is why `BEGIN` is there.

Flush and commit are two things. Flush sends the pending statements inside the transaction. Commit accepts them. When a query in the middle has to see your changes, flush before it. A constraint error can then show up at that point, not at the end.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| One owner tracks the changes, orders the writes and handles the conflict. | Otherwise every caller has to know every save and its order. | One forgotten save, and the stock no longer adds up. |
| Nothing inside the operation saves or commits on its own. | A rollback can't take back what is already committed. | The move fails and half of it stays. The promised rollback was never real. |
| Check how many rows each update and delete has changed. | A statement that finds no row isn't an error for the database. | A stale change passes as a success. |
| Check what the decision rested on, also when you only read it. | The facts can change between the reading and the writing. | The change is saved, and the reason for it is gone. |
| On a conflict, drop the attempt and decide again on fresh facts. | The old decision was made for a state that no longer exists. | A blind retry stores a decision that nobody would make now. |
| No transaction stays open while a person decides. | A person needs minutes. Others wait that long, or meet a conflict that is costly to solve. | A form that somebody left open blocks the shelf. |
| An effect outside the database is never part of the commit. Record it as work to do in the same transaction. | A provider can fail, and a rollback doesn't reach it. | A message goes out for a move that never happened. |

## Steps
Plan:
1. Follow one use case. List what is read, new, changed and removed.
2. Decide which effects have to be saved together, and in which order.
3. Say who opens the work, who commits, how a rival change is refused, and what the caller hears.
4. Check whether your mapping tool already does this.

Build:
5. Load, decide, register, commit. Keep the transaction as small as the work that it protects.
6. Take every `save` and `commit` out of the code that the operation calls.
7. Record outside effects as work to do, inside the same transaction.

Hand over:
8. Say on the design ticket what is saved together, what a conflict looks like to the caller, and what a worker does afterward.

## Tests that prove it
- Before the commit, nothing is stored.
- A failure after an early write. Let the last write fail, and reload everything. All rows are as before.
- A stale version is refused, and the caller hears that it has to decide again.
- Two real connections change the same shelf. Look at what was finally committed. A test on one connection can't show this.
- All of it once more through the normal entry point, not only on the class.

## What a break looks like
- A helper inside the operation calls `save` or `commit`.
- A second unit of work or a second transaction opens during a save.
- After a conflict, the code takes the new version number and sends the same change again.
- The transaction starts when the form opens.
- A mail or a provider call stands between two writes.
- Your own tracker works beside the one of the mapping tool.

## When to push back
The design fixes one owner for tracking, order and conflicts. How changes are found, which mapper is used and how the transaction works are yours to choose.

- All changes are known in advance. Show the few statements in one transaction, and that they pass the same failure tests.
- The design puts a provider's work in the same commit. Show the case where the commit succeeds and the provider fails, or the other way around.
- The mapping tool already does it. Before you remove your own tracker, show through the normal entry point that registration, order and failures come out the same.

## Watch for
- **Auto-commit.** When the connection commits each statement by itself, there is no rollback at all.
- **An edit that was described wrongly.** Where it matters, check the old value together with the version. Then a move from the wrong starting place can't leave the old claim behind.
- **An error at a surprising place.** After a flush, the constraint error comes from the query in the middle. Catch it where you can still drop the attempt.

## Done when
- One place commits, and nothing that the operation calls can do it.
- A failure after the first write leaves everything as it was, and a test shows it.
- Two real connections were tested against each other.
- Every outside effect is recorded as work to do, and reports its own result.

## Then open
- `cache/storage/transaction_script.md`: a few known writes are all there is.
- `cache/storage/identity_map.md`: the same object can be loaded twice in one unit.
- `cache/storage/repository.md`: the objects come from named questions.
- `cache/failure/transactional_outbox.md`: you record outgoing work with the change.
- `subjects/rules_that_must_never_break.md`: you choose how the write refuses a conflict.
- `cache/storage/two_changes_at_once.md`: you have to know what your database does at its level, and what a refusal looks like.
