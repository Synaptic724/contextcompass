# Two changes at once: coding version

Purpose
- Know what your database really does when two transactions meet, and what your program has to do when it's refused.

Use it when
- "It's all in one transaction", and two people still got the same seat.
- An error says "deadlock", "could not serialize access", "lock wait timeout" or "database is locked".
- The guard is chosen, and you have to build it in PostgreSQL, MySQL, MariaDB, SQL Server or SQLite.
- The tests run on another database than the live one, or the code moves to another one.
- Several workers take jobs from the same table.

## Don't use it when
- The guard isn't chosen yet. `subjects/rules_that_must_never_break.md` comes first.
- One statement holds the whole rule, and reads only the row that it changes: `UPDATE seat SET taken_by = ? WHERE id = ? AND taken_by IS NULL`. That's right in all five, at their default level. Check the number of rows, and you're done.

## What a transaction really protects
It saves everything or nothing. Whether it also notices somebody else depends on the isolation level, and the same name means different things in each database. Here, both read first, and then both write, and there is no unique rule:

| Database and level | Both change the row that they read | Nothing was there, and both insert | Each changes a row of its own, and one rule spans both |
| --- | --- | --- | --- |
| PostgreSQL, Read Committed (default) | **The first change is lost** | **Both get in** | **Both get through** |
| PostgreSQL, Repeatable Read | Refused, 40001 | **Both get in** | **Both get through** |
| PostgreSQL, Serializable | Refused, 40001 | Refused, 40001 | Refused, 40001 |
| MySQL, Repeatable Read (default) | **The first change is lost** | **Both get in** | **Both get through** |
| MySQL, Serializable | Deadlock, 1213 | Deadlock, 1213 | Deadlock, 1213 |
| SQL Server, Read Committed (default) | **The first change is lost** | **Both get in** | **Both get through** |
| SQL Server, Snapshot | Refused, 3960 | **Both get in** | **Both get through** |
| SQL Server, Serializable | Deadlock, 1205 | Deadlock, 1205 | Deadlock, 1205 |
| SQLite, with the read after `BEGIN` | "Database is locked" | "Database is locked" | "Database is locked" |

- A lost change makes no noise. Both programs hear "one row changed".
- With a unique rule, the second insert is refused at every level.
- The last column is the one that people miss. At least one of two guards has to stay. Both read "two on duty", and both sign off.
- A deadlock is a refusal too: one of the two is rolled back. Only SQL Server lets you say which one (`SET DEADLOCK_PRIORITY`).
- MariaDB refuses the first case at Repeatable Read since 11.6.2, with error 1020. MySQL doesn't.

**Ask your own database.** The server, the driver and the framework can each set another level. Run this in a test place, with the product and the settings of the live one. It shows the first column:

```python
import sqlite3

Refused = sqlite3.OperationalError  # your driver's class for the codes above

def fate_of_the_second(first: sqlite3.Connection, second: sqlite3.Connection) -> str:
    """Both read the stock, and both take one. The first one commits first."""
    seen = []
    for db in (first, second):
        db.execute("BEGIN")  # only if your program says it too
        seen.append(db.execute("SELECT free FROM shelf WHERE id = 1").fetchone()[0])
    try:
        for db, free in zip((first, second), seen):
            db.execute("UPDATE shelf SET free = ? WHERE id = 1", (free - 1,))
            db.commit()
    except Refused:
        first.rollback()
        second.rollback()
        return "refused"
    return "lost"  # two were sold, and the stock went down by one
```

Open both connections the way your program does. Set a short limit for lock waits first. Where reading takes a lock, the first one waits for the second, and without a limit this program hangs.

## When you're refused

| Guard | What comes back | What to do |
| --- | --- | --- |
| A condition or a version in the `UPDATE` | 0 rows. In PostgreSQL from Repeatable Read on, 40001 instead. In MariaDB, 1020 when the transaction has read before | Read the row in a new transaction: gone, taken, or already yours? At MySQL's default level, the old one still shows it as it was. Then answer, or decide again |
| A unique rule | A constraint error. In PostgreSQL, the transaction is over, and refuses every further command. Elsewhere, usually only this statement is taken back | Answer "taken". Try again only when the program picked the value itself |
| A lock on the row | You wait, and then see the new state | Decide on that state, not on what you read before |
| The strictest level (Serializable), or a deadlock | PostgreSQL: 40001, 40P01. MySQL: 1213. MariaDB: 1213, 1020. SQL Server: 1205, and 3960 at Snapshot | Run all of it again |

One place turns your driver's codes into one exception, and repeats:

```python
import random
import time
from typing import Callable

class LostTheRace(Exception): ...  # refused because of another transaction, and nothing is saved

def until_saved(whole: Callable[[], str]) -> str:
    """`whole` opens the transaction, reads, decides, writes and commits. Each try starts from nothing."""
    for longest in (0.1, 0.2):  # seconds
        try:
            return whole()
        except LostTheRace:
            time.sleep(random.uniform(0, longest))  # so that the two don't meet again
    return whole()  # the last refusal goes to the caller
```

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **A value that the program worked out never goes back unchecked.** Write `SET free = free - 1 ... AND free > 0`, or name the old value in the `WHERE` | A bare `SET free = 4` fits any row | Two sales, and one less on the shelf |
| **One statement isn't enough when it counts other rows.** Lock a row that all of them share, or use the strictest level | At PostgreSQL's default level, only the row that gets changed is looked at again. A count inside an `INSERT` is as old as its start | Both count nine of ten places, and eleven get in |
| **`FOR UPDATE` can't keep a row for you that isn't there yet.** Use a unique rule for it, or lock what exists, such as the day or the customer | When it finds nothing, PostgreSQL locks nothing. At its default level, MySQL lets both lock the gap, and then both inserts wait for each other | Two rows, or a deadlock |
| **After a refusal, start from nothing.** That includes the reading and the decision | The decision was made for a state that's gone | The last statement alone is repeated. It saves an old decision, or is refused forever |
| **After a wait that took too long, roll back yourself.** | MySQL (1205, which is a deadlock in SQL Server) and SQL Server (1222) take back only that one statement. The transaction stays open | The next commit saves half |
| **Everybody takes locks in the same order,** such as by rising ID | Two that start at different ends wait for each other | A move from A to B meets one from B to A |
| **Nothing slow stands between the first lock and the commit:** no other service, no mail, no person | Everybody else waits just as long | One supplier that takes 30 seconds stops the whole shop |
| **Every wait has a limit.** | PostgreSQL and SQL Server wait forever by default, and MySQL 50 seconds | One forgotten session stops the rest |
| **The level belongs to the transaction, and not to the connection.** | A pool hands the connection on | The next user runs at a level that nobody chose |
| **The strictest level protects only when everybody uses it.** | It watches those that take part | One import at the default level breaks the rule |

- To call another service, save "asked" and commit. Then call. Save the answer in a second transaction (`cache/failure/idempotency_keys.md`).
- In PostgreSQL, the limits are `lock_timeout`, `idle_in_transaction_session_timeout` and, from 17 on, `transaction_timeout`. Set them for your program, and not for the whole server. An open transaction also keeps old rows from being cleaned up.
- In SQL Server, `WITH (UPDLOCK, HOLDLOCK)` takes the place of `FOR UPDATE`, and covers a missing row too.
- To insert a row, or get the one that's there: from PostgreSQL 19 on, `INSERT ... ON CONFLICT ... DO SELECT ... RETURNING`. `DO NOTHING` returns nothing for a row that exists.
- Overlapping periods: from PostgreSQL 18 on, `UNIQUE (room, during WITHOUT OVERLAPS)` refuses them. A plain column beside the period needs the extension `btree_gist`.

## SQLite with several writers
One connection writes at a time, for the whole file. The others stand in line, and that's fine while each write takes milliseconds.

```python
def open_shop(path: str) -> sqlite3.Connection:
    db = sqlite3.connect(path, timeout=5.0, isolation_level=None)  # only your own BEGIN opens a transaction
    db.execute("PRAGMA journal_mode = WAL")  # people read while one writes. It stays in the file
    db.execute("PRAGMA foreign_keys = ON")  # needed on every connection
    return db

def take_seat(db: sqlite3.Connection, seat: int, buyer: str) -> bool:
    with db:  # commits at the end, and rolls back when something raises
        db.execute("BEGIN IMMEDIATE")  # the write lock comes before the first read
        row = db.execute("SELECT taken_by FROM seat WHERE id = ?", (seat,)).fetchone()
        if row is None or row[0] is not None:
            return False
        db.execute("UPDATE seat SET taken_by = ? WHERE id = ?", (buyer, seat))
        return True
```

- **A plain `BEGIN` locks nothing.** When somebody writes between your read and your write, you're refused at once, whatever the time limit says. The same statement never gets through. Only a new transaction does.
- **In Python's default mode, a `SELECT` opens no transaction.** The read stands outside, and the first change is lost, as in the other databases.
- **Use SQLite 3.51.3 or later.** Before that, WAL mode with several connections could, in rare cases, damage the file. 3.50.7 and 3.44.6 have the repair too. Python on Windows brings its own SQLite, and on Linux it's often the system's. So look at `sqlite3.sqlite_version`. Python 3.14.0 for Windows has 3.50.4, without the repair.
- WAL mode needs a disk in the same machine, and not a network drive. Let one connection open a new file before the others start. When two switch it to WAL at the same moment, one is refused at once, whatever the time limit says.

## A table as a queue
In PostgreSQL, several workers take jobs without waiting for each other:

```sql
WITH picked AS (
    SELECT id FROM job
    WHERE done_at IS NULL AND due_at <= now() AND (taken_until IS NULL OR taken_until < now())
    ORDER BY due_at LIMIT 1 FOR UPDATE SKIP LOCKED
)
UPDATE job SET taken_until = now() + interval '5 minutes', claim = claim + 1
FROM picked WHERE job.id = picked.id RETURNING job.id, job.claim;
```

- Commit at once, and do the work outside. Otherwise the transaction is as long as the job. Finish it with the claim number (`cache/failure/transactional_outbox.md`).
- MySQL has `SKIP LOCKED` too. SQL Server has `READPAST`, together with `UPDLOCK`. In SQLite, `BEGIN IMMEDIATE` is enough.
- It leaves rows out without a word. Never use it for a list or a sum.

## Steps
1. **Plan.** Ask the running program's connection for its level: `SHOW transaction_isolation` in PostgreSQL, `SELECT @@transaction_isolation` in MySQL, `DBCC USEROPTIONS` in SQL Server.
2. Write down for each guard what comes back, how often it's repeated, and what the caller hears after that.
3. **Build.** Put the limits, the repeating and the translation of codes in one place. Find out whether your library repeats by itself.
4. **Hand over.** The database with its version, the level and who sets it, the limits, and the result of the test above.

## Tests that prove it
The test with two callers at once stands in `subjects/rules_that_must_never_break.md`. These come on top, on the product and version of the release:
- `fate_of_the_second`, with the two statements of each column that your rule depends on.
- Two transactions lock two rows in opposite order. One is refused and repeated, and both results are right.
- Another connection holds the lock. Your code comes back within its limit, and nothing is half saved.
- The row doesn't exist yet, and two want to create it.

## What a break looks like
- A `SELECT`, some `if`, and an `UPDATE` with a value from the program.
- The tests run on SQLite, and the program on PostgreSQL. Some tools leave `FOR UPDATE` out there without an error, so all of them are green.
- "Deadlock" every night at the same time. Two jobs lock in different orders.
- 0 rows, and nothing was wrong. MySQL doesn't count a row that already had the value.

## When to push back
- One rule spans several rows, and the design has a check on one. Show both getting through.
- Everybody waits for one row, such as one counter for all orders. Show the waits under the expected load.
- The design wants numbers without gaps from a sequence. A rollback doesn't give a number back.

## Watch for
- **The reply to a commit gets lost.** Then nobody knows whether it was saved, and a library that repeats by itself does it twice. Look for your key first.
- **A copy of the database for reading.** The strictest level doesn't reach it. Decide on the main one.
- **SQL Server on your machine, and in Azure.** Several defaults differ. Test where it runs.
- **Another level or limit on the live database.** That's a change there, for every program that uses it. It takes the owner's yes, or a line in `live_system.md` that covers it.

## Done when
- You have seen, on the real database, what happens to the second one.
- Every refusal is answered, or repeated from the start, and the number of tries has an end.
- No lock is held while something else is being asked.

## Then open
- `cache/storage/unit_of_work.md`: when one operation changes several objects
- `cache/failure/retries.md`: when something else on the way repeats too
- `cache/slow_or_stuck/a_process_that_hangs.md`: when it waits right now, and nobody knows for whom
- `cache/risk/formal_specification.md`: when there are more orders than you can test
