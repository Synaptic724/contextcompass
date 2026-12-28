# Data Mapper: coding version

Purpose
- Translate between objects and tables in one place, so that the rules and the storage can change apart.

Use it when
- The model has another structure than the tables, or an old schema has to stay as it is.
- The design entry or the design ticket names Data Mapper for this part.
- A change to a table keeps forcing changes in the rules, or a new rule needs a new column only to be expressed.

## Don't use it when
- One object matches one table, its few rules are stable, and the same people control both. An Active Record or a function costs less.
- A screen or a report only shows some fields. Select those fields directly, and skip the objects.
- A mapping tool already does the translation, and the model stays independent of it. Then the tool is the mapper, and you don't write one.

## What it looks like in code
The model says what a delivery is. It doesn't know that two tables hold it, or that one of them stores a length instead of an end.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    start: int
    end: int


@dataclass(frozen=True)
class Delivery:
    reference: str
    window: Window
    may_leave_outside: bool
```

```python
import sqlite3
from typing import Optional


class BrokenDelivery(Exception):
    """The stored rows don't make a whole delivery."""


class DeliveryMapper:
    """Two tables on one side, one `Delivery` on the other. The caller owns the transaction."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db

    def load(self, reference: str) -> Optional[Delivery]:
        stop = self._db.execute("SELECT start, minutes FROM stops WHERE reference = ?", (reference,)).fetchone()
        if stop is None:
            return None
        answer = self._db.execute("SELECT outside FROM answers WHERE reference = ?", (reference,)).fetchone()
        if answer is None:
            raise BrokenDelivery(f"{reference} has no stored answer")
        return Delivery(reference, Window(stop[0], stop[0] + stop[1]), bool(answer[0]))

    def save(self, delivery: Delivery) -> None:
        start, minutes = delivery.window.start, delivery.window.end - delivery.window.start
        stop = self._db.execute(
            "UPDATE stops SET start = ?, minutes = ? WHERE reference = ?", (start, minutes, delivery.reference)
        )
        answer = self._db.execute(
            "UPDATE answers SET outside = ? WHERE reference = ?", (delivery.may_leave_outside, delivery.reference)
        )
        if stop.rowcount != 1 or answer.rowcount != 1:
            raise BrokenDelivery(f"{delivery.reference} is missing a row")
```

- A stored `False` means that the customer said no. A missing row means that nobody knows. The mapper keeps the two apart.
- The units change on the way: a start and an end in the model, a start and a length in the table.
- The mapper checks whether the rows make a whole object. It doesn't check whether a change is allowed.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| The model knows nothing about tables, columns or the mapper. | Only then can the rules and the tables change apart. | A new table layout forces changes in the rules. |
| One storage path writes each kind of editable object. | A second path doesn't know what the mapping takes for granted. | It writes half an object, or puts old values back. |
| A missing row is never read as a stored "no". | "They said no" and "we don't know" are two facts. | A default hides the gap, and the next save turns the guess into a fact. |
| Decide for broken data: repair it, report it or refuse it. | Old and incomplete rows exist, and the mapper meets them first. | Every caller handles them in its own way. |
| Business decisions stay out of the mapper. | It converts. Whether a change is allowed is a question for the model. | The rule exists twice, and only one of them gets changed. |
| When one object lives in several rows, they are saved in one transaction. | A failure can come between two writes. | The new time is stored with the old answer. |

## Steps
Plan:
1. Write one example of the object, and two stored examples: the layout of today and an older one that still exists.
2. Write the mapping as a table: identity, relations, units, missing values and states. Say for each fact where it lives on both sides.
3. Decide what happens to broken data.
4. Find every other path that writes these tables.

Build:
5. Write `load` and `save` from the table in step 2. Mapping code and a description that drives a tool are both fine.
6. Leave the transaction to the caller.
7. Move the other writers onto the mapper.

Hand over:
8. Put the mapping table on the design ticket. Say what happens to broken and to older rows.

## Tests that prove it
- The round trip. Load, save, and load again with a fresh mapper. The objects are equal in every field.
- A save without a change leaves every stored fact as it was.
- A stored "no" and a missing row, in two separate tests.
- Each unit that gets converted, with a value that shows a mistake.
- An older record that you still support.
- A failure between two writes. Both rows are as before.

```python
def test_a_stored_no_is_not_a_missing_answer(db: sqlite3.Connection) -> None:
    mapper = DeliveryMapper(db)
    kept = mapper.load("P-7")
    assert kept is not None and kept.may_leave_outside is False
    db.execute("DELETE FROM answers WHERE reference = 'P-7'")
    try:
        mapper.load("P-7")
    except BrokenDelivery:
        return
    raise AssertionError("a missing answer has to be reported")
```

## What a break looks like
- The model imports the database package, or names a column.
- `load` fills in a default for a row that isn't there.
- An Active Record or a script saves the same kind of object next to the mapper.
- The mapper refuses to load an order because of a business rule.
- Both shapes have the same fields, and nobody plans to change that.

## When to push back
The design fixes that the model stays independent of the schema, the database and the mapper. Hand-written code or metadata, the shape of the queries and the transactions are yours to choose.

- There is nothing to translate. Put the object and the table side by side, and propose an Active Record or a function. If the design promises that both can change apart, the architect has to change that promise first.
- A list for display has to go through the model. Show the direct query that returns the same permitted fields.
- A tool forces storage calls into the model. Show the call. It breaks the promise of an independent model.

## Watch for
- **Annotations that hide the work.** With a mapping tool, the queries, the tracking of changes and the loads still run somewhere. Look at the real statements.
- **The same object loaded twice.** When objects can be edited, two loads in one operation give two versions of one thing. An Identity Map settles that.
- **Different storage for different parts.** That is fine, as long as each kind of editable object has one path that writes it.

## Done when
- The model has no import from storage, and its tests run without a database.
- The round trip passes with today's rows and with the older ones that still exist.
- Broken data gets the treatment that the design ticket says.
- Nothing else writes these tables, or the design ticket says what does.

## Then open
- `cache/storage/active_record.md`: the two shapes turn out to be one.
- `cache/storage/repository.md`: several callers ask the same questions about these objects.
- `cache/storage/identity_map.md`: one operation reaches the same object by several paths.
- `cache/storage/unit_of_work.md`: one operation saves several mapped objects.
- `cache/data/schema_evolution.md`: a table changes while old records and old code are still in use.
