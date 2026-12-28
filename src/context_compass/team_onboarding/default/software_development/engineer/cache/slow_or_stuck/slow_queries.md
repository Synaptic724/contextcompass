# Slow queries: coding version

Purpose
- Read the plan of a slow query, change the one thing that it shows, and know what an index costs everybody else

Use it when
- You have split the wait into its parts (`subjects/make_it_faster.md`), and one query takes most of the time
- You're about to write `CREATE INDEX`
- There is an index on that column, and the database doesn't use it
- A query was quick until last night's import, and nobody has changed the code
- It's quick in the console, and slow from the program
- "The database is at its limit", and nobody knows which statement does it

## Don't use it when
- The same short query goes out once for every row. The plan of each one is fine. Open `cache/storage/lazy_load.md`.
- It's quick most of the time, and now and then it doesn't come back. Then it probably waits for a lock. Open `cache/slow_or_stuck/a_process_that_hangs.md`.
- It really needs most of the rows. No index helps with that. Open `cache/data/data_oriented.md`.
- The table is small, and stays small.

## What it looks like in code
**Get the plan:**

| | PostgreSQL | MySQL | SQLite |
| --- | --- | --- | --- |
| Only plans | `EXPLAIN` | `EXPLAIN` | `EXPLAIN QUERY PLAN` |
| **Runs it,** and measures | `EXPLAIN ANALYZE` | `EXPLAIN ANALYZE` | Nothing. See "Tests that prove it" |
| Reads the whole table | `Seq Scan` | `type: ALL` | `SCAN` |
| Which statements take the most time together | `pg_stat_statements` | `sys.statement_analysis` | Time them in the program |
| Renews the statistics, which are samples of the data | `ANALYZE orders` | `ANALYZE TABLE orders` | `PRAGMA optimize=0x10002`, or `ANALYZE orders` before 3.46. Without the number, a new connection skips each table that has some already |

`EXPLAIN ANALYZE` on a `DELETE` deletes. Do it in the test place, between `BEGIN` and `ROLLBACK`. The rows stay locked until then. A rollback takes back rows, and not the numbers that a sequence gave out, or what a function did outside the database. Before PostgreSQL 18, write `EXPLAIN (ANALYZE, BUFFERS)`, or the pages are missing.

**This one wants the first 20 lost orders.** It uses an index, and it's slow:

```
Limit (cost=0.42..415.26 rows=20) (actual time=31.426..31.432 rows=20 loops=1)
  -> Index Scan using orders_pkey on orders (cost=0.42..20742.42 rows=1000) (actual time=31.425..31.429 rows=20 loops=1)
       Filter: (status = 'lost')
       Rows Removed by Filter: 399000
```

It walked through the orders by number, and threw 399,000 of them away. With an index on `(status, id)`, it takes 0.05 milliseconds.

**Read a plan in this order:**
1. **Rows expected against rows found.** Go to the deepest step where they're far apart, such as 2 expected and 800 found. Everything above it was planned with a wrong number. Below a `LIMIT`, a step stops early, so there it's no mistake.
2. **Rows that were read and thrown away.** Many of them, for a few that stay, mean that the index doesn't fit the question.
3. **`loops`.** Time and rows are for one run. 0.008 milliseconds in 50,000 loops are 0.4 seconds.
4. **Pages** (`Buffers`). Time changes with what is in memory, and the number of pages hardly does. So compare two versions by their pages.
5. **Sorting.** In PostgreSQL, `Disk` behind "Sort Method" means that it didn't fit into memory. SQLite writes `USE TEMP B-TREE`, and MySQL `Using filesort`, for every sort that no index saves, also for one in memory.

**"Index Scan" isn't a good mark by itself.** One town and seven months took 7 pages with an index on (town, time), and 1,173 with one on (time, town). Both plans named an index, and listed the same conditions. In MySQL, `type: index` reads the whole index. In SQLite, `SCAN ... USING INDEX` does. Only `SEARCH` reads a part.

## Rules
- **Look at the plan before and after.** The database may not use your index, and every write pays for it all the same. Without the second plan, nobody notices.
- **When the expected rows are wrong, repair the numbers first, and not the query.** Renew the statistics. When two columns go together, such as town and postal code, the database expects far too few rows: 2 instead of 800 in one run. In PostgreSQL, `CREATE STATISTICS` on both repairs that, but only after the next `ANALYZE`. Otherwise you force a plan that is wrong again after the next import.
- **In an index, the columns with an equal sign come first, and then the one with a range or the order.** After a range, further columns only filter. The plan looks the same, and reads a hundred times as much.
- **With `ORDER BY` and `LIMIT`, let the index give the order too.** Then the database stops after the first rows. Otherwise it collects all of them, or walks along the wrong index, as above.
- **Leave the column alone, and change the other side.** Once a function or another type is around it, the ordinary index is out.
- **Every index is paid for at every new row, and at many updates.** 100,000 new rows took 0.5 seconds with one index, and 5 with six. So first see whether one that exists can get another column. An index on (a, b) also serves a alone. Then the old one can go.
- **Use as many rows as the live system has, with the same mix.** PostgreSQL nearly always reads a table whole when it fits on one page, whatever you build.
- **Don't fix a plan for good just because it helps today.** The data changes, and the plan doesn't. `SET enable_seqscan = off` is a question in your own session: if it still reads everything, the condition most likely doesn't fit the index.

## On the live system
- `EXPLAIN` alone only plans. MySQL has an exception: it can run a stored function that stands in a subquery, and that one may change data. Three things need the owner's yes, or a line in `live_system.md` that covers them: `EXPLAIN ANALYZE`, because it runs the query with all its load, renewing the statistics, because it changes everybody's plans (in MySQL, `ANALYZE TABLE` also locks the table against writing while it runs), and an index.
- So does switching on something that collects. `pg_stat_statements` takes a restart to put it in, and another one to take it out. The database that you ask also needs `CREATE EXTENSION pg_stat_statements`.
- Set a limit for your own session first, such as `SET statement_timeout = '30s'`.
- `auto_explain` with `log_analyze` measures every statement, also the quick ones, and can slow down everything.
- A log of slow queries holds the values that people typed. Treat it as private data.

## Steps
Plan
1. Take the real statement with its real values from the program or the log. A version typed by hand can get another plan.
2. Get the plan in a place with as much data as the live system. Write down rows expected, rows found, pages and time.
3. List candidates from small to large: fetch less, turn the condition around, renew the statistics, add a column to an index, build a new one. Say what you expect from each.

Build

4. Change one thing. Compare the rows first, and then the pages and the time.
5. Build an index so that people can go on working. `cache/data/schema_evolution.md` has the way for PostgreSQL. In MySQL (InnoDB), reading and writing go on, but one open transaction holds up the start and the end, with everybody behind it. In SQLite, every other writer waits, and gives up at its limit, which is 5 seconds in Python. Outside WAL mode, that can hit the readers too.
6. Look whether it's used. An index on an expression needs `ANALYZE` first. Until old transactions have ended, a new one can stay unused.

Hand over

7. Both plans, the reason in one sentence, the pages and the time, what the index costs at a write, and which one can go.

## Tests that prove it
A clock is a bad test for this, because a small table is always quick. Count the work, once for a small table and once for a large one. For SQLite:

```python
import sqlite3
from typing import Sequence


def effort(db: sqlite3.Connection, query: str, values: Sequence[object] = ()) -> int:
    """Count how much SQLite does for a query, in tens of instructions. No clock is involved."""
    ticks = 0

    def tick() -> int:
        nonlocal ticks
        ticks += 1
        return 0  # anything else would stop the query

    db.set_progress_handler(tick, 10)
    try:
        db.execute(query, tuple(values)).fetchall()
    finally:
        db.set_progress_handler(None, 0)
    return ticks


def test_the_work_does_not_grow_with_the_table() -> None:
    query = "SELECT id FROM orders WHERE customer = ? ORDER BY placed DESC LIMIT 5"
    small, large = (effort(shop(orders), query, (7,)) for orders in (1_000, 20_000))
    assert large <= small * 2
```

- `shop(n)` builds a table with that many made-up orders, and the same few for each customer. With an index on `(customer, placed)`, the work is 3 both times. With `customer + 0 = ?`, it's about 400 and 8,000.
- In PostgreSQL, add up `Shared Hit Blocks` and `Shared Read Blocks` of the top step, from `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)`.
- Old and new return the same rows in the same order, also for the largest customer, and for one without orders.
- The import, or whatever writes most, still meets its target.

## What a break looks like
**The index is there, and the plan reads everything:**

| In the query | Why | What to do |
| --- | --- | --- |
| `lower(email) = ?`, or `placed_at::date = ?` | The index holds the column, and not the result | For the day, `placed_at >= ? AND placed_at < ?`. For `lower(email)`, an index on exactly that expression |
| A whole number compared with `7.0` (PostgreSQL), or text with a number (MySQL) | The column gets converted, row by row | Pass the type that the column has. A `Decimal` or a `float` in the program is enough to cause it |
| `LIKE 'abc%'` | The index is sorted by the rules of a language, or by case | PostgreSQL: one more index with `text_pattern_ops`. SQLite: one with `COLLATE NOCASE`. MySQL can use the ordinary one |
| `LIKE '%abc'` | An ordinary index doesn't know where to start. One over pieces of three letters does: `pg_trgm` in PostgreSQL, FTS5 with `trigram` in SQLite | That's a search. Ask whether it's needed. If it is, open `cache/storage/search_box.md` |
| Only the second column of the index | It's sorted by the first one. PostgreSQL may name the index all the same, and read all of it | An index that starts with it. When the first one has few values, the database can jump: PostgreSQL from 18 on, SQLite after `ANALYZE`, and MySQL in some cases |
| A value that many rows have. In PostgreSQL, a few percent can be enough | Reading everything is cheaper. In one run, SQLite went through the index all the same | Nothing, that's right. For the rare value, PostgreSQL and SQLite have an index with a condition (partial index) |
| A partial index, and the value comes as a parameter | One plan for all values can't use it, and in PostgreSQL that plan can come after five calls. So a short test looks fine. SQLite used it in one run | Write the condition of the index into the query, as fixed text. Never paste in what a person typed |

**It's quick in the console, and slow from the program:**
- The program sends another type, or fetches every row and column. The way to the program isn't in the plan.
- PostgreSQL may use one plan for all values after five calls of a prepared statement. `EXPLAIN (GENERIC_PLAN)` shows it, from version 16 on.

**It got slow overnight:** the statistics are from before the import. In one run, 972 rows were expected, and 200,000 came.

## When to push back
- No index can answer it: an order that is worked out from other tables, or a count of everything at every visit. Bring the plan, and ask what people really need to see.
- The index makes the writes miss their target. Show both figures.

## Watch for
- Statistics that nobody renews. PostgreSQL does it by itself, but not for a partitioned table as a whole, or for temporary tables. SQLite never does.
- An index that failed while it was built with `CONCURRENTLY`. It stays, it's no use, and every write pays for it.
- "Nobody uses this index." The count in `pg_stat_user_indexes` starts at the last reset, and each replica has its own. A unique index guards a rule, also when nobody searches with it. In MySQL, make an index invisible before you drop it.
- The wording of plans, which changes with the version. As of December 2026, the current ones are PostgreSQL 19, MySQL 9.7 with long support, and SQLite 3.55. Look yours up.

## Done when
- Both plans are on the ticket, with one sentence that says why it was slow.
- The same rows come back, and a test shows that the work doesn't grow with the table.
- The cost at a write is known, and an index that isn't needed any more has a day on which it goes.

## Then open
- `cache/data/schema_evolution.md`: you build the index on a busy table
- `cache/storage/stored_answers.md`: the query is as good as it gets, and many people ask the same thing
- `cache/storage/which_one_fits_separate_reads_and_writes.md`: a report wants the data in another form
- `cache/storage/two_changes_at_once.md`: it waits for somebody else's change
