# Table Module: coding version

Purpose
- Keep the rules for a set of rows in one module that works on the rows as they are.

Use it when
- Screens, jobs and tools already work on a set of rows, and several decisions apply to those rows.
- The design entry or the design ticket names Table Module for this part.
- A caller selects one day, one list or one batch, and then runs several operations on it.

## Don't use it when
- People only look at the rows. One query that returns the columns they need is enough.
- One workflow already has the rows and does one thing with them. Plain functions that take the rows keep the same rules with less setup.
- The rules differ by type and state, and other operations need them on several paths. That calls for a Domain Model. The flat list can stay for display.
- You need relations between named things, or another version of an operation for each type. Both are hard to express on rows.

## What it looks like in code
One class holds the rows of one selection and the decisions about them. A row is found by its key.

```python
from typing import Dict, List, TypedDict


class LoadRow(TypedDict):
    status: str
    due: int


class LoadingList:
    """The rules for the parcels of one van on one day. One instance serves one request."""

    def __init__(self, rows: Dict[str, LoadRow]) -> None:
        self._rows = rows

    def still_expected(self) -> List[str]:
        return [reference for reference, row in self._rows.items() if row["status"] == "expected"]

    def scan_in(self, reference: str) -> bool:
        row = self._rows[reference]
        if row["status"] != "expected":
            return False
        row["status"] = "loaded"
        return True

    def mark_missing(self, reference: str, now: int) -> bool:
        row = self._rows[reference]
        if row["status"] != "expected" or now < row["due"]:
            return False
        row["status"] = "missing"
        return True
```

- Both operations depend on the current status, and that rule stands in one class.
- The time is passed in, so a test can choose it.
- The caller made the selection in the open: one van, one day.

The module changes rows in memory. A gateway stores them. A gateway is an object or function that finds and updates the rows of a table, and decides nothing about them.

```python
import sqlite3


def save_status(db: sqlite3.Connection, reference: str, old: str, new: str) -> bool:
    """A gateway function. It writes only while the stored status is still the old one."""
    written = db.execute(
        "UPDATE loading SET status = ? WHERE reference = ? AND status = ?", (new, reference, old)
    )
    return written.rowcount == 1
```

The module decided on `loaded`. The write refuses it when another scanner was faster.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| The module decides. The gateway only reads and writes rows. | If the callers of a gateway decide, the rules have no home. | A second feature uses the gateway alone and skips the rules. |
| An instance that holds rows belongs to one request. | Its rows change while it works. Only logic without rows can be shared. | An instance for the whole process answers from what an earlier caller did. |
| Say which rows are in the set: one day, one list, one batch. | An operation can reach every row that it was given. | A row that nobody selected gets changed. |
| Each rule has one owner, and every path that writes the data goes through it. | Whoever holds the raw rows can change them without the rules. | A canceled parcel gets loaded. |
| A check before the write is only a preview. The write itself refuses the conflict. | The rows in memory are a copy. Another request can change the stored row meanwhile. | The last save wins, and a loaded parcel turns into a missing one. |

## Steps
Plan:
1. Start from the set of rows that the screen or the job already has. Name the table or view, the key and the selection.
2. List the decisions that apply to those rows, and which of them share a rule.
3. Try plain functions first. If one workflow has the rows at hand and calls one operation, stop there. The module earns its setup when a caller runs several operations on the same selection.
4. Say who stores the accepted changes, and how a competing change is refused.

Build:
5. Move the decisions into the module. Leave the queries in the gateway.
6. Give callers results, not the raw rows.
7. Run a refused and an accepted change through the old path and the new one. Then remove the old writer.

Hand over:
8. On the design ticket, name the module, the rows it covers, and every path that still writes the table without it.

## Tests that prove it
- A small set in memory: one row that may change, one that is already done, one that is canceled. Run each operation on each row.
- The edge of time: one moment too early, and exactly on time.
- The same examples against plain functions. When they pass with less setup, keep the functions.
- Two instances with two sets. A change in one never shows up in the other.
- The stored result: reload the row. Then let two requests change the same row, and check that one is refused.

## What a break looks like
- The class only wraps SQL, and its callers decide. That is a gateway, whatever its name says.
- Each row object has its own rules and a `save`. That is closer to Active Record.
- One instance with rows lives as long as the process.
- A caller takes the raw rows and sets a status.
- Every operation branches by the type of the row.

## When to push back
The design fixes that the rules are grouped by table or view. How long an instance lives within its request, how the rows are fetched and how many are loaded are yours to choose.

- The rules have outgrown rows. Show the branches by type, and the second path that needs the same rule. Propose a Domain Model for those decisions, and keep the flat list for display.
- One workflow is all there is. Show the plain functions with the same examples.
- The things and the tables still line up one to one, and each rule needs one row. Propose Active Records. They are a close rival here.

## Watch for
- **Two owners for one rule.** Hard decisions can live in a Domain Model while the desk works on rows. Settle for each status who may set it.
- **A view as the set.** Its rows come from several tables. Writing them back can need a separate writer for each table.
- **A selection that is wider than the screen.** The user sees one day, and the module holds a week.
- **An instance made for one call.** It adds a class and saves nothing. Use a function.

## Done when
- Every decision about these rows stands in the module. The gateway has none.
- No instance with rows outlives its request.
- Stale changes are refused when they are stored, and a test shows it.
- The old writer is gone, or the design ticket says who still uses it.

## Then open
- `cache/storage/domain_model.md`: the rules differ by type and state on several paths.
- `cache/storage/active_record.md`: each rule needs only its own row.
- `cache/storage/service_layer.md`: several kinds of callers need the same operation on these rows.
- `cache/domain/which_one_fits_structuring_business_logic.md`: you prepare a pushback about where the rules belong.
