# Identity Map: coding version

Purpose
- Make sure that one stored thing is one editable object, however often one operation looks it up.

Use it when
- One operation reaches the same editable object by several paths, such as a lookup, a list and a relation.
- The design entry or the design ticket names Identity Map for this part.
- An edit gets lost inside one operation, or two parts of it see different values of the same thing.

## Don't use it when
- The operation can load the object once and pass it along. That is the plain way, and usually enough.
- Callers only read. Copies that can't change do no harm.
- Your mapping tool already gives back the same object for the same key in one session.
- You want speed. A map can save some reads, but that isn't its job. A cache for many requests has its own rules for age, access and removal (`cache/storage/stored_answers.md`).

## What it looks like in code
Every read path ends in the same small step. If the object is already loaded, hand it out. If not, build it and keep it.

```python
import sqlite3
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple


@dataclass(eq=False)
class Product:
    sku: str
    aisle: str
    price_cents: int


class ProductReads:
    """All product reads of one operation. The next operation makes a new one."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db
        self._loaded: Dict[str, Product] = {}

    def by_sku(self, sku: str) -> Optional[Product]:
        if sku in self._loaded:
            return self._loaded[sku]
        row = self._db.execute("SELECT sku, aisle, price_cents FROM products WHERE sku = ?", (sku,)).fetchone()
        return None if row is None else self._resolve(row)

    def in_aisle(self, aisle: str) -> List[Product]:
        rows = self._db.execute("SELECT sku, aisle, price_cents FROM products WHERE aisle = ?", (aisle,))
        return [self._resolve(row) for row in rows]

    def _resolve(self, row: Tuple[str, str, int]) -> Product:
        """The object that is already loaded wins over the row."""
        if row[0] not in self._loaded:
            self._loaded[row[0]] = Product(*row)
        return self._loaded[row[0]]
```

- `in_aisle` still asks the database which rows match. The map only decides which object stands for each row.
- The key is the SKU alone, because this map holds products of one shop. A shared map needs the type in the key as well.

**What a list shows after an edit.** A query and the map answer two different questions. The database compares stored values, so it doesn't know about your unsaved edits.

Say that a lamp moves from aisle A to aisle B, and nothing is saved yet. `in_aisle("A")` still returns the lamp, and the object says aisle B. `in_aisle("B")` misses it. Handing out the loaded object for each row doesn't repair that. Choose one way, and write it down:

1. Run the query before you edit.
2. Flush, which sends the pending writes inside the same transaction, and then query. A constraint error can show up at that point.
3. Take the stored result, drop everything that this operation has edited, and add the edited objects that match now.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Every path that hands out an editable object asks the map first. | One path that builds its own object is enough to break the promise. | Two objects stand for one row. Both get edited, and one edit is lost. |
| The map ends with the request or the unit of work that it serves. | A longer life shares unsaved edits with work that has nothing to do with them. | A later request sees old values, or somebody's half-finished change. |
| The key holds everything that makes the thing unique: the type, the reference, and the tenant or store when references repeat. | Two things can have the same number. | One customer gets the record of another. |
| Never refresh an edited object in silence. | The fresh values replace what the user wanted to keep. | The change is gone, and nobody hears about it. |
| Decide what a removal, a rollback and a failed load do to the entry. | The map outlives the moment in which it was right. | It hands out something that isn't stored any more. |
| A check before the write is only a preview. The write itself refuses the conflict. | The map knows one operation. Another request has its own objects. | Two requests overwrite each other, and each of them looked fine. |

## Steps
Plan:
1. List every path in the operation that returns this object: lookups, lists, relations, deferred loads.
2. Check if one load and one passed reference would do.
3. Choose the key and the lifetime. Name what starts the map and what ends it.
4. Say what a query promises while edits are unsaved.

Build:
5. Put one resolve step behind all read paths.
6. Give a new object its key before anybody can look it up.
7. Handle removal, rollback, refresh and a failed load.

Hand over:
8. Write the scope, the key and the promise from step 4 on the design ticket.

## Tests that prove it
- Load by key and through a list. Compare with `is`. Equal fields prove nothing, because two objects can have the same values.
- Edit through one path, and read the edit through the other.
- A new scope after a commit sees the new value. A new scope after a rollback sees the old one.
- An edit that changes which list the object belongs to. The list shows what you promised in step 4.

```python
def test_two_lookups_give_one_object(db: sqlite3.Connection) -> None:
    reads = ProductReads(db)
    by_sku = reads.by_sku("lamp")
    by_aisle = reads.in_aisle("A")[0]
    assert by_sku is not None and by_sku is by_aisle
    by_sku.price_cents = 1900
    assert by_aisle.price_cents == 1900
    assert ProductReads(db).by_sku("lamp") is not by_sku
```

## What a break looks like
- A finder builds objects itself, without the shared resolve step.
- The map is a global or a class attribute, and lives as long as the process.
- The key is a bare number, and the map holds several types.
- An object from one scope is passed into another scope and edited there.
- Somebody calls it a cache and asks how long the entries should live.

## When to push back
The design fixes that lookups which work together in one scope return the same object for the same thing. A mapper, a session or an object of its own can hold the map.

- One load is enough. Show the operation with one lookup and the reference passed along.
- The tool already does it. Show a lookup and a list that return the same object.
- The map is meant to stop two users from overwriting each other. Show two requests with a map each. The protection has to come from the write.

## Watch for
- **The path that was added later.** A report, a deferred load or a new finder skips the map, and everything else still passes.
- **An object that passes for current.** The map returns what this operation has loaded, not what is stored now.

## Done when
- Every path that returns the object goes through the same resolve step.
- The scope has a clear start and a clear end.
- The tests compare with `is`, across at least two different lookups, with a real unsaved edit.
- It is written down what a query shows while edits are unsaved.

## Then open
- `cache/storage/unit_of_work.md`: the scope that usually owns the map.
- `cache/storage/data_mapper.md`: the place that builds the objects.
- `cache/storage/lazy_load.md`: a deferred load can reach the same object.
- `subjects/rules_that_must_never_break.md`: two requests compete for the same thing.
