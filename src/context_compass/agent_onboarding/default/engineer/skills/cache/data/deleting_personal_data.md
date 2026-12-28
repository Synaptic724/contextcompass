# Deleting personal data: coding version

Purpose
- Build one operation that takes a person out of every copy, leaves what has to stay, and still holds after a backup was put back.

Use it when
- The design asks for a way to delete a person, or gives data about people an end date.
- You add a field, a message, a log line, an export or a supplier that carries something about a person.
- You are about to write `ON DELETE CASCADE` or a `deleted` flag for a person.
- You write the steps that put a backup back.

Don't use it when
- The design doesn't say what stays, and which copies there are. Ask the architect first, because a deletion can't be taken back.
- One table holds the details, nobody copies them, and nothing that has to stay points at them. Then delete the row, and do it again after a restore.

What it looks like in code

The samples belong together. The details have a table of their own, and what stays holds an identifier:

```python
SCHEMA = """
CREATE TABLE customer (id TEXT PRIMARY KEY);  -- a random value. It stays
CREATE TABLE contact (                        -- the home of the details
    customer_id TEXT PRIMARY KEY REFERENCES customer (id), name TEXT NOT NULL, phone TEXT NOT NULL);
CREATE TABLE purchase (                       -- has to be kept
    id INTEGER PRIMARY KEY, cents INTEGER NOT NULL,
    customer_id TEXT NOT NULL REFERENCES customer (id) ON DELETE RESTRICT);
CREATE TABLE packing_list (                   -- a copy for reading, on the design's list
    purchase_id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE message (                        -- no phone number: it's looked up when the message is sent
    id INTEGER PRIMARY KEY, customer_id TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'open');
"""
```

One operation reaches every copy in this database:

```python
import sqlite3
from collections.abc import Callable

def forget(db: sqlite3.Connection, customer_id: str, remember: Callable[[str], None]) -> None:
    """Take one customer out of every copy in this database. A second run changes nothing."""
    remember(customer_id)  # first, and outside this database, where a restore can't undo it
    with db:
        db.execute("UPDATE packing_list SET name = '[removed]' WHERE purchase_id IN "
                   "(SELECT id FROM purchase WHERE customer_id = ?)", (customer_id,))
        db.execute("UPDATE message SET status = 'not wanted' WHERE customer_id = ? AND status = 'open'",
                   (customer_id,))
        db.execute("DELETE FROM contact WHERE customer_id = ?", (customer_id,))
```

Rules
- **Personal data has a deletion plan for every copy before it's stored.** Nobody deletes a copy that nobody listed. When you find or need one that isn't on the design's list, tell the architect before you build it.
- **Everything outside the home of the details holds only a neutral identifier, unless the design lists it as a copy.** Then one deleted row is enough, and a late message or a rebuild can't bring the name back. Use a random value. An email address still leads to the person.
- **Records that must be kept never disappear with the thing they point at.** A cascading delete takes them silently. Refuse it, delete the details, and leave the identifier.
- **A mark that says "deleted" deletes nothing.** A flag, or an event called "forgotten", asks readers to look away. The name is still in the table, the views and the backups.
- **A restore repeats the deletions made since the backup.** The backup still has the person, and a list of deletions in the same database goes back in time with it. So keep that list elsewhere, with only the identifier and the time. Write to it first. Then a crash in between leaves a deletion to repeat, and not one that nobody knows of. After a restore, repeat the whole list, because a repeat changes nothing. Do it before anybody gets in, and before a worker sends anything.
- **The record of who looked stays when the person goes, unless the design says otherwise.** It's the proof that each look was proper, and the person's own complaint can need it.
- **A supplier gets only what its job needs.** You can't delete anything there. Its contract says how long it keeps things.
- **Logs, error reports and failed messages get the identifier and the kind of error, never the details.** Each is one more copy, with other readers and its own end date. A supplier's error can repeat the phone number, so don't store its text as it comes.

Steps: plan
1. Follow each detail from where it comes in: tables, views, caches, snapshots, waiting and failed messages, files, logs, exports, suppliers, backups. Compare with the design's list.
2. Write next to each copy: deleted now, rebuilt, purged on a date, or out of reach.
3. Say what each reader does when it finds nobody. A list shows "[removed]". The code that sends closes the message, and doesn't try again.

Steps: build
1. Change all copies in one database in one transaction. For a copy elsewhere, such as a search index, save a row of work in that transaction, and repeat the call until the other side confirms.
2. Withdraw messages that nobody has tried to send. One that may have gone out keeps its key until you know what became of it.
3. When the design seals a detail with a key for each person, destroy the key in the same transaction. A backup of the keys still has it, so the restore repeats that too.
4. Write a job for each end date, and a check on the oldest row. A job that was never written looks just like one that works.

Steps: hand over
- On the design ticket: each copy, what happens to it, and when the last one is gone. Write the identifier, never a name.
- For "Running It": how to delete one person, where the list of deletions is, and when a restore repeats it.
- On the live system, each deletion takes the owner's yes, or a line in `live_system.md` that covers it.

Tests that prove it

Let a made-up customer with an unusual name do everything once: order, get a message, cause an error. Then look for them everywhere:

```python
def places_with(db: sqlite3.Connection, value: str) -> set[str]:
    """Every column that holds the value, also in tables that somebody adds later."""
    found: set[str] = set()
    for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall():
        for column in [row[1] for row in db.execute(f'PRAGMA table_info("{table}")')]:
            if db.execute(f'SELECT 1 FROM "{table}" WHERE instr("{column}", ?) > 0', (value,)).fetchone():
                found.add(f"{table}.{column}")
    return found
```

```python
def test_a_deleted_customer_is_nowhere(shop: sqlite3.Connection) -> None:
    """The first line also fails when somebody adds a copy that the design doesn't list."""
    assert places_with(shop, "Zebulon") == {"contact.name", "packing_list.name"}
    kept = shop.execute("SELECT COUNT(*), SUM(cents) FROM purchase").fetchone()
    forget(shop, "c-1", remember=lambda customer_id: None)
    assert places_with(shop, "Zebulon") == set()
    assert shop.execute("SELECT COUNT(*), SUM(cents) FROM purchase").fetchone() == kept
```

- This finds plain text. Where a copy encodes the value, search for that form too.
- Search the logs, the exports and the stand-in for the supplier in the same way, also for the phone number.
- Back up, delete, put the backup back, run the restore steps, and search again.
- Run it twice, and once after a crash between the list and the transaction. The result is the same.
- Other customers keep their names. A message to somebody who is gone gets closed.

What a break looks like

| What you see | What is wrong |
| --- | --- |
| A name in a list, days after the deletion | A copy that no step reaches |
| Fewer orders than before | A cascading delete |
| Rows from the first day, and a design that says "one month" | The job was never written, or it has stopped |
| Somebody who was deleted gets a message after a restore | The workers started before the deletions were repeated |

When to push back
- A copy isn't on the design's list. Bring the place, and what it holds.
- The design says "at once", and a backup or a supplier can't do that. Bring the day on which it's really gone.
- What stays still leads to the person. Bring the two rows that show it.

Watch for
- Free text. People write names and numbers into any field.
- Exports that somebody saved, and test data made from real people.

Done when
- Before the deletion, the search finds the person exactly where the design says. Afterward, it finds them only in copies that go later.
- You have seen that a restored backup brings nobody back.
- The ticket names those copies, and the ones that are out of reach, each with the day when it's gone.

Then open
- `cache/storage/event_sourcing.md` when the detail stands in events, or the design seals it.
- `cache/running/recovery.md` for putting a backup back.
- `cache/running/requests.md` when somebody has asked to be deleted.
- `cache/failure/transactional_outbox.md` for a copy outside the database.
- `cache/language_models/answers_from_your_own_documents.md` when the copy is an index that a language model searches.
- `cache/language_models/what_it_remembers.md` when a model keeps notes about people.
- `cache/data/schema_evolution.md` to move the details into their own table while the software runs.
- `subjects/errors_and_logs.md` for what a log may hold, and `cache/storage/audit_log.md` for the record of who did what.
