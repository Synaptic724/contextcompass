# Audit log beside current state: coding version

Purpose
- Save every change together with who made it, when, why, and what the row looked like before and after, while the current rows stay the truth.

Use it when
- The design entry or the design ticket names an audit log for this part.
- Somebody will ask who changed a record, when, and from what to what.
- You add a job, an import, an admin screen or a repair script that changes data with an audit log.
- A log of changes exists, and some changes are missing from it.

## Don't use it when
- You have to show who read something, what was refused, or what happened at a provider. Each of those needs a log of its own. For reads, open "A read that has to be logged" in `cache/deployment/modular_monolith.md`.
- Another part has to hear about the change. Open `cache/failure/transactional_outbox.md`.
- The history itself decides what happens next. Open `cache/storage/event_sourcing.md`.

Begin with the first release. History that nobody recorded can't be recovered later.

## What it looks like in code
One shared operation saves the change and its audit row in one transaction. Here a shop keeps the history of its prices:

```python
import json
import sqlite3
from datetime import datetime
from typing import Callable, Optional

SCHEMA = """
CREATE TABLE product (sku TEXT PRIMARY KEY, cents INTEGER NOT NULL);
CREATE TABLE audit (seq INTEGER PRIMARY KEY, at TEXT NOT NULL, actor TEXT NOT NULL, why TEXT NOT NULL,
                    sku TEXT NOT NULL, before TEXT NOT NULL, after TEXT NOT NULL);
"""


def stored(db: sqlite3.Connection, sku: str) -> Optional[dict[str, object]]:
    row = db.execute("SELECT sku, cents FROM product WHERE sku = ?", (sku,)).fetchone()
    return {"sku": row[0], "cents": row[1]} if row else None


def change(db: sqlite3.Connection, sku: str, actor: str, why: str, now: datetime, apply: Callable[[], object]) -> None:
    """The only way to change a product. The change and its audit row are both saved, or neither is."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        before = stored(db, sku)
        apply()
        entry = (now.isoformat(), actor, why, sku, json.dumps(before), json.dumps(stored(db, sku)))
        db.execute("INSERT INTO audit (at, actor, why, sku, before, after) VALUES (?, ?, ?, ?, ?, ?)", entry)


def set_price(db: sqlite3.Connection, sku: str, cents: int, actor: str, why: str, now: datetime) -> None:
    def apply() -> None:
        if db.execute("UPDATE product SET cents = ? WHERE sku = ?", (cents, sku)).rowcount != 1:
            raise LookupError(sku)

    change(db, sku, actor, why, now, apply)
```

- When `apply` raises, nothing is saved.
- The lock comes before the first read. Otherwise `before` can be a row that somebody else has changed since. On PostgreSQL, read the row with `SELECT ... FOR UPDATE`.
- For something new, `before` is null. For something removed, `after` is null.

| The audit row holds | So that |
| --- | --- |
| When it was recorded. If the change counts from another day, that day too | You can tell what was known at the time from what was true |
| The person or the job, and the way in, such as "office: Kim" or "nightly import" | "Who was that?" has an answer |
| The reason | A correction can be told from a normal change |
| The whole row before and after, not only the field that changed | You can show the thing as it was at any moment |

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| One shared operation saves the change and its audit row. Every path uses it: pages, jobs, imports, admin screens and repairs. | The log is only as complete as the paths that go through it. | The rows are right, the past has holes, and nothing shows it. |
| Both are saved in one transaction. | A crash can come between two. | A change that nobody made, or an entry about a change that never happened. |
| The current rows decide. Nothing reads the log to decide. | Two records that both decide drift apart. | The two disagree, and nobody knows which one is right. |
| A correction is a new row. Only a deletion that the design asks for touches an old one. | What people believed before is part of the answer. | Nobody can explain last month's report. |
| The log is one more copy of the data. It has access rules and an end, and a deletion reaches it too. | Whoever is taken out of the table is still in every `before` and `after`. | A deleted address lives on in the log. |

## Steps
Plan:
1. List every path that writes the table.
2. Take from the design which questions the log has to answer, and how long it's kept. If it doesn't say, ask the architect.

Build:
3. Write the shared operation, and move every path onto it.
4. When the table has rows already, write an opening row for each one. Otherwise the check below takes it for a hole.
5. Where the database can do it, let only the role of this part write the table.

Hand over:
6. Tell the design engineer which operation writes the log, what a row holds, how long it's kept, and which paths still go around it.

## Tests that prove it
- Run every way in against one database. Then `changed_around_the_log` has to find nothing:

```python
def changed_around_the_log(db: sqlite3.Connection) -> list[str]:
    """Every product whose stored row isn't what its last audit row says."""
    found = []
    for (sku,) in db.execute("SELECT sku FROM product UNION SELECT sku FROM audit ORDER BY 1").fetchall():
        last = db.execute("SELECT after FROM audit WHERE sku = ? ORDER BY seq DESC LIMIT 1", (sku,)).fetchone()
        if last is None or json.loads(last[0]) != stored(db, sku):
            found.append(sku)
    return found


def test_a_path_around_the_log_shows() -> None:
    db, now = sqlite3.connect(":memory:"), datetime(2030, 3, 4, 9, 0)
    db.executescript(SCHEMA)
    change(db, "mug", "office: Kim", "new", now, lambda: db.execute("INSERT INTO product VALUES ('mug', 900)"))
    set_price(db, "mug", 950, "nightly import", "new price list", now)
    assert changed_around_the_log(db) == []
    db.execute("UPDATE product SET cents = 1 WHERE sku = 'mug'")
    assert changed_around_the_log(db) == ["mug"]
```

- Refuse one change, and stop another before its audit row is written. Neither leaves anything behind.

## What a break looks like
- An `UPDATE` on the table outside the shared operation.
- An audit row that's written after the commit, or in a transaction of its own.
- A `before` that isn't the `after` of the entry above it. Something went around the log in between.

## When to push back
**Event sourcing is worth it instead** when somebody needs one of these again and again. Bring the real question:
- How many records looked together at one past moment. The log has to rebuild every row.
- Something that nobody thought of at the start. The log knows it only if it happened to record it.
- A complete history, whoever made the change. A fix by hand leaves a hole in the log. In an event-sourced part, a change that skips the events changes nothing.

Signs in the code are a third history table or "as of" report for the same records, conditions on an earlier status, and a nightly job that reconciles a balance. For money there's a step in between: a table of movements that only grows, checked against the balance.

**The other way around,** the design asks for event sourcing, and the log answers every question that was really asked. Show the answers.

## Watch for
- **A fix by hand, a bulk import or a new script that writes the table directly.** No test of your code sees those. Run the same check on the live data regularly. It shows the hole, but not who made it or why.

## Done when
- Every path that writes the table uses the shared operation, or the design ticket says why not.
- The check finds nothing after every way in has run, and it names a change that you planted.

## Then open
- `cache/storage/which_one_fits_history_or_current_state.md`: you prepare a pushback about which record should decide.
- `cache/storage/unit_of_work.md`: one operation changes many objects, each with an audit row.
