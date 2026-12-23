# Active Record: coding version

Purpose
- Keep the rules about one row and the storage of that row together, in one small object.

Use it when
- An object matches one row of a table or view, and its rules need only that row.
- The design entry or the design ticket names Active Record for this part.
- Several procedures repeat the same check on the same kind of row.

## Don't use it when
- One route edits one field under one short rule that nobody else needs. A procedure with an update statement is enough.
- A rule needs several objects, or the objects have complex relations. Use a Domain Model with a Data Mapper.
- The tables have to change without the rules, or the rules without the tables. Active Record ties them together.
- The object would have no rules at all. Then it is a Row Data Gateway, which only reads and writes its row. That can be right too, but it isn't this pattern.

## What it looks like in code
The class has the fields of the row, a way to find it, the rules about it, and a way to save it.

```python
import sqlite3
from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    """One row of `products`, with the rules that need only this row."""

    sku: str
    price_cents: int
    on_sale: bool

    @classmethod
    def find(cls, db: sqlite3.Connection, sku: str) -> Optional["Product"]:
        row = db.execute("SELECT sku, price_cents, on_sale FROM products WHERE sku = ?", (sku,)).fetchone()
        return None if row is None else cls(row[0], row[1], bool(row[2]))

    def put_on_sale(self) -> bool:
        if self.price_cents <= 0:
            return False
        self.on_sale = True
        return True

    def take_off_sale(self) -> None:
        self.on_sale = False

    def change_price(self, price_cents: int) -> bool:
        if price_cents < 0 or (self.on_sale and price_cents == 0):
            return False
        self.price_cents = price_cents
        return True

    def save(self, db: sqlite3.Connection) -> None:
        """Write the row. The operation that called this commits."""
        db.execute(
            "UPDATE products SET price_cents = ?, on_sale = ? WHERE sku = ?",
            (self.price_cents, self.on_sale, self.sku),
        )
```

- The rule is "a product on sale has a price". `put_on_sale` and `change_price` both touch it, so both keep it.
- A change is in memory until `save`, and durable only when the caller commits.
- `find` is a finder, which is a query with a name. It can also be a separate object. That makes it easier to swap the storage in a test.

When two records change together, the operation around them owns the transaction:

```python
def replace_on_sale(db: sqlite3.Connection, old: Product, new: Product) -> bool:
    """Take one product off sale and put another one on sale, or do neither."""
    if not new.put_on_sale():
        return False
    old.take_off_sale()
    with db:
        db.execute("BEGIN")
        old.save(db)
        new.save(db)
    return True
```

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| A rule belongs on the record only when that one row has all the facts for it. | The object sees one row. Other rows change without it knowing. | The record starts to load other records, and decides on old facts. |
| Every operation that touches a field of a rule keeps the rule. | The rule is about the row, not about one method. | `put_on_sale` checks the price, and a later price change to zero gets through. |
| `save` writes the row. The operation that called it commits. | Only the operation knows what else has to change. | The second save fails, and the first one is already committed. |
| Each rule has one owner, and every path that writes the data goes through it. | The record can't stop an SQL statement somewhere else. | The next load hands out a product on sale without a price. |
| A finder loads what its name says, and no more. | Callers read the name, not the query. | Looking up one product pulls a whole tree of objects into memory. |

## Steps
Plan:
1. Name the table or view, the key of the row, and the decisions that need only that row.
2. Write one example from start to end: load, change, save, load again.
3. List everything else that writes this table.
4. If an operation changes more than one record, say which code owns the transaction.

Build:
5. Write the finder, the rules and `save`. Keep `commit` out of the class.
6. Check each field of a rule against every method that can change it.
7. Move the other writers onto the record, or list them.

Hand over:
8. Say on the design ticket which rules moved from procedures into the record, and which writers still go around it.

## Tests that prove it
- Load, change, save, and load a fresh record. Check that nothing was stored before `save`.
- A refused change, followed by a `save`. The stored row is as it was.
- Each field of a rule, changed through each method that can reach it.
- A row that already breaks the rule, written by something else. Decide what the record does with it, and test that.
- Two records in one operation. Let the second save fail, and then reload both.

## What a break looks like
- `save` commits.
- A record holds a global connection, saves to several tables, and has query methods for other objects.
- Some fields exist only because the table has those columns.
- The class has a finder and a `save`, and the callers make every decision.
- Another file updates the same table with its own SQL.

## When to push back
The design fixes that the object mirrors a row, and holds its rules and its storage. Where the finders live and how the transaction is opened are yours to choose.

- The object and the table are pulling apart. Show the rules that need several objects, the fields that exist only for the columns, or the table change that forced a change in a rule. Propose a Data Mapper.
- One short update got wrapped in a class. Show the procedure with its update statement, and that it keeps the same rule.

When you move to a Data Mapper, let one storage path own each kind of record at any time. Compare records that were really reloaded, with empty optional fields and old rows among them. Then remove the old path.

## Watch for
- **Two people who edit the same row.** `save` writes back every column that it loaded, so it can undo the other person's change. When that can happen, add a version check: an update that succeeds only while the stored version is the one you read.
- **Personal data in the row.** The access check and the logging belong where the data enters and leaves the application. The record doesn't know who is asking.
- **A record inside a larger operation.** It can sit behind a Transaction Script or a Service Layer. The row's rules stay on the record, and the sequence stays in the operation.

## Done when
- Every rule on the record needs only its own row, and every method that touches it keeps it.
- No method of the record commits.
- A test loads, changes, saves and loads again on the real table.
- Every other writer of the table is moved, or is on the design ticket.

## Then open
- `cache/storage/data_mapper.md`: the object and the table have to change apart.
- `cache/storage/domain_model.md`: rules need several objects.
- `cache/storage/transaction_script.md`: one short procedure is enough.
- `cache/storage/unit_of_work.md`: one operation saves many records.
