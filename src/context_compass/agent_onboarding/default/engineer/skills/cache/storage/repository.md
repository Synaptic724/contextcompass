# Repository: coding version

Purpose
- Give callers domain objects through named questions, so that one place decides what each question means.

Use it when
- Several callers ask the same question about domain objects, and each one builds its own filter.
- The design entry or the design ticket names Repository for this part.
- The model has many classes, or the queries behind it are long and many.

## Don't use it when
- One consumer has one question. A single finder on the mapper, or one read function, is enough. A finder is a query with a name.
- A screen shows a few columns. A direct query that returns those fields costs less than loading objects.
- Every table would get the same generic class with `get`, `list` and `update`. That only forwards calls, and it shows the layout of the tables to every caller.

## What it looks like in code
To its callers, a repository looks like a collection of domain objects. They ask in the words of the business. The query, the tables and the mapping stay behind it.

```python
import sqlite3
from dataclasses import dataclass
from typing import List, Optional

HOLDS_VAN = ("planned", "on the road")


@dataclass(frozen=True)
class Trip:
    reference: str
    van: str
    driver: str
    starts: int
    ends: int
    status: str


class TripRepository:
    """The trips of the parcel service. Callers ask in its words and get trips back."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db

    def occupying(
        self, van: str, driver: str, starts: int, ends: int, *, moving: Optional[str] = None
    ) -> List[Trip]:
        """Trips that need this van or this driver at some moment of the period, except the moving one."""
        rows = self._db.execute(
            "SELECT reference, van, driver, starts, ends, status FROM trips "
            "WHERE status IN (?, ?) AND (van = ? OR driver = ?) "
            "AND starts < ? AND ? < ends AND reference IS NOT ? ORDER BY starts",
            (*HOLDS_VAN, van, driver, ends, starts, moving),
        )
        return [Trip(*row) for row in rows]
```

- The query compares whole periods. It finds a trip that started earlier and is still running. A trip that ends exactly when the new one starts isn't a conflict.
- It covers both resources. The same driver in another van is a conflict too.
- The states that hold a van stand once, in `HOLDS_VAN`.
- The filter runs in the database. A stand-in for tests has to keep the same meaning.
- When the tables have another shape than `Trip`, a Data Mapper builds the objects behind the repository.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| A query is named after the question it answers, in the words of the domain, and returns domain objects. | The caller says what it needs, and one place decides what that means. | Every caller builds its own filter, and one of them forgets a status. |
| Settle the whole meaning: which states count, which resources, and what happens at the edges. | Callers trust the name. They can't see the filter. | A van that is on the road shows up as free. |
| To check a move, leave out only the thing that moves, by its reference. | Its own old place isn't a conflict. Every other claim is. | Leaving out by the old time or van can also hide somebody else's trip. |
| Say for each operation when a query sees the change, and when the change is durable. | "Added" can mean saved now, kept for a later commit, or checked by the write. | A caller counts on something that was never committed. |
| `add` is for something new. A change gets its own operation. | The two need different checks. | Adding an existing reference overwrites the stored trip. |
| When a Unit of Work owns the operation, the repository never commits. | The unit promises to save everything or nothing. | A failure later on leaves the first part saved. |
| A check before the write is only a preview. The write itself refuses the conflict. | Somebody can take the van after the query ran. | Two trips get the same van. |

## Steps
Plan:
1. Collect the real callers and the question that each of them asks. The same meaning becomes one operation. Two meanings stay two, even when the filters look alike.
2. Write down each question with its edges: the states that count, the resources, periods that touch, and what happens to missing, canceled and edited things.
3. Count. With one consumer and one question, write a finder and stop here.
4. Say when a query sees a change, and who commits.

Build:
5. Write named operations for a few stable questions. Build a language for criteria only when callers really combine them in many ways.
6. Move each caller onto the shared operation, and remove its own filter.
7. Give canceling its own operation. A canceled trip stays on record and frees its van. `remove` is for things that the business really deletes.

Hand over:
8. Put each question with its meaning on the design ticket, and which callers use it now.

## Tests that prove it
- Run the cases on the real database, and the same cases on every stand-in that other tests rely on.
- The edges: a trip that started earlier, a trip that ends when the new one starts, a canceled trip, the same driver in another van.
- A move that overlaps its own old period and one other trip. The answer is the other trip only.
- An `add` with a reference that exists. It is refused, and the stored trip is as it was.
- What a caller may not see doesn't come back.
- A query in the middle of an edit. The answer matches what the design says about unsaved changes.

## What a break looks like
- Callers pass column names, conditions or SQL.
- A method returns rows or a cursor.
- There is one repository for each table, and callers join the halves of one object.
- A repository method commits while another part of the operation is still open.
- A screen loads whole objects to show three columns.

## When to push back
The design fixes the questions in domain words, and that the mapping stays hidden. SQL, an object query or another store behind it is yours to choose.

- One consumer and one question are all there is. Show the finder.
- The last shared question is gone. Move the finder that is left to the place that uses it, check that it still means the same, and remove the layer.
- The design doesn't say whether a query sees unsaved changes. Show the operation where both answers are possible, and ask for the promise.

## Watch for
- **The same syntax with another meaning.** "Trips today" can include canceled ones on one screen and leave them out on the next. Compare what the callers do with the answer.
- **Domain-Driven Design.** There, a repository usually serves aggregate roots, which are the objects that own the changes to a group. The pattern itself doesn't demand that.
- **A list of objects as proof that something is free.** It is an early check. The guarded write decides.

## Done when
- Each shared question has one operation with a written meaning, and no caller has its own filter for it.
- The edge cases pass on the real database.
- It is written down when a query sees a change and when the change is durable.
- No layout of tables shows in the interface.

## Then open
- `cache/storage/data_mapper.md`: the stored shape differs from the objects.
- `cache/storage/unit_of_work.md`: one operation changes several objects.
- `cache/storage/identity_map.md`: a lookup and a list reach the same editable object.
- `cache/storage/which_one_fits_separate_reads_and_writes.md`: screens ask for shapes that the model doesn't have.
- `subjects/rules_that_must_never_break.md`: you choose the guarded write.
