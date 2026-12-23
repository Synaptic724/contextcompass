# Schema evolution: coding version

Purpose
- Change stored data in steps that no running program notices, with a way back at every step and proof that no row was lost or changed its meaning.

Use it when
- You are about to write a migration or a backfill, or code that reads or writes a column that is being replaced.
- A piece renames, drops, splits, retypes or requires something that is already stored.
- A file or message that another system makes or reads changes its shape.
- The contents of a document or a JSON field change. A store without a schema still has one, in the code that reads it.
- A migration failed, stalled the application or left rows behind.
- One code means two things, such as type 3: a return at first, and a pickup since May.

## Don't use it when

- Nothing is stored in the old shape yet, or the change only adds what old code can ignore. One migration is enough. Rules 1 to 3 and 9 still hold.
- An outage is agreed, one application uses the data, and old and new never run together. Do it in one step, and remove the old form one release after the code has stopped using it.
- The data is an event store. Past events are never rewritten.
- The table is small and quiet. Then leave out batches, saved positions and pauses. One `UPDATE` will do. Don't leave out the lock timeout, the order against old writers or the check by value. Those don't depend on size.

## What it looks like in code

**One breaking change is several releases.** Here a parcel's depot is stored by name in `depot`, and becomes `depot_id`:

| Release | Migration | The code | Way back |
| --- | --- | --- | --- |
| 1 | | Writes and reads `depot` | |
| 2, expand | Add `depot_id`, empty. Add its foreign key without checking old rows. Build its index | Writes both. Reads `depot` | Release 1 ignores the new column |
| 2, when no release 1 runs any more | Backfill, then verify | No change | Run it again. Nothing reads `depot_id` yet |
| 3, migrate | Check the foreign key on old rows. Require `depot_id`. Let `depot` be empty | Writes both. Reads `depot_id` | Release 2. Release 1 can't store parcels any more |
| 4, migrate | Move reports and other readers | Writes and reads only `depot_id`. Tells the database layer to ignore `depot` | Release 3 |
| 5, contract | Check that nothing uses `depot`. Drop it | No change. The ignore rule goes a release later | Release 4 |

- Release 3 still writes both, because a rollback returns to release 2, which reads `depot`. Keep writing a form until no release that you could go back to reads it.
- With an agreed outage it takes three releases. The first adds, fills and verifies while nothing old runs. It writes both and reads `depot_id`. The second runs the backfill again, in case the first was rolled back. Then it requires `depot_id`, lets `depot` be empty and stops writing it. Reports have to move before this second one, because new rows get no `depot` from then on. The third drops `depot`.

**Every path that writes the old form also writes the new one, in the same transaction.** That goes for updates as well as inserts:

```python
import sqlite3


def move_to_depot(db: sqlite3.Connection, parcel_id: int, depot_id: int) -> None:
    """Write both forms in one statement, so that they can't disagree. The contract step drops `depot`."""
    with db:
        db.execute(
            "UPDATE parcels SET depot_id = ?, depot = (SELECT name FROM depots WHERE id = ?) WHERE id = ?",
            (depot_id, depot_id, parcel_id),
        )
```

**A backfill saves its position with each batch, and can go over everything once more:**

```python
import sqlite3

DEPOT = "SELECT id FROM depots WHERE name = parcels.depot"


def fill_next(db: sqlite3.Connection, size: int = 500, final: bool = False) -> bool:
    """Give the next range of parcels their depot_id. Return False after the last range.

    The first run fills only empty values. The final pass runs when no old release is left. It also
    corrects values that an old release made stale. A name that matches no depot is left alone.
    """
    wrong = f"depot_id IS NOT ({DEPOT})" if final else "depot_id IS NULL"
    with db:  # the rows and the saved position commit together, or neither does
        saved = db.execute("SELECT last_id FROM backfill_progress WHERE job = 'depot_id'").fetchone()
        start = saved[0] if saved else 0
        db.execute(
            f"UPDATE parcels SET depot_id = ({DEPOT}) WHERE id > ? AND id <= ? AND EXISTS ({DEPOT}) AND {wrong}",
            (start, start + size),
        )
        db.execute(
            "INSERT INTO backfill_progress (job, last_id) VALUES ('depot_id', ?) "
            "ON CONFLICT (job) DO UPDATE SET last_id = excluded.last_id",
            (start + size,),
        )
    highest = db.execute("SELECT coalesce(max(id), 0) FROM parcels").fetchone()[0]
    return start + size < highest


def disagreeing(db: sqlite3.Connection) -> list[tuple[str, int]]:
    """Count, by old name, the parcels whose depot_id is empty or names another depot."""
    return db.execute(
        "SELECT p.depot, count(*) FROM parcels p LEFT JOIN depots d ON d.id = p.depot_id "
        "WHERE d.id IS NULL OR d.name <> p.depot GROUP BY p.depot ORDER BY p.depot"
    ).fetchall()
```

- Start when the last old instance has stopped, and call `fill_next` until it returns False.
- Did it start earlier, or did an old instance come back? Then delete the saved position and run it again with `final=True`. Never do that once the code has stopped writing `depot`. The name is then the stale one, and the pass would undo every move since.
- After that, `disagreeing` may only list names that the owner has explained.
- On a busy database, pause between batches while the load is high.

**On PostgreSQL, choose the form that lets people work:**

| You want to | This holds people up | Write this |
| --- | --- | --- |
| Add a column | A default that is computed for each row, a stored generated column or an identity column. The whole table gets rewritten | No default, or a constant one. A constant is stored once and old rows get it too, so it can replace a backfill |
| Add a check or a foreign key | `ADD CONSTRAINT` alone. It scans every row under its lock | `ADD CONSTRAINT ... NOT VALID`, then `VALIDATE CONSTRAINT` in the next transaction. New rows are checked at once. The scan lets reads and writes through. A foreign key locks both tables for a moment |
| Require a value | `SET NOT NULL` alone. It scans the table while even reads wait | 1. `ADD CONSTRAINT ... CHECK (depot_id IS NOT NULL) NOT VALID`. 2. `VALIDATE CONSTRAINT`. 3. `SET NOT NULL`, then drop the check. Each number is a transaction. The valid check replaces the scan. From version 18 on, the not-null constraint itself can be added as `NOT VALID` |
| Add an index | `CREATE INDEX`. Writes wait until it is built | `CREATE INDEX CONCURRENTLY`, alone in a migration that runs outside a transaction. When it fails, it leaves an invalid index that still slows down writes. Remove that one |
| Change a type | `ALTER COLUMN ... TYPE`. It normally rewrites the table and its indexes | A new column, through the releases above |
| Rename | `RENAME`. Running code still asks for the old name | A new column, through the releases above. For a table that others only read: rename it and leave a view under the old name |

**Locks queue up:**

- Most forms of `ALTER TABLE` take the strictest lock. It blocks even plain reads, and it is held until the transaction ends.
- A request waits when it clashes with a lock that is held, or with a request that is waiting ahead of it. So one forgotten open transaction comes first, then your `ALTER TABLE`, and then every user stands in line. The size of the table doesn't matter.
- Start the migration's transaction with `SET LOCAL lock_timeout = '100ms'`. Use a plain `SET` for a statement that runs outside a transaction. Never set it for the whole server, because it would hit every session.
- Try several times. Each failed try leaves the line, and the requests behind it get through.
- When every try fails, nothing has changed. Find the transaction that holds the lock.
- `CREATE INDEX CONCURRENTLY` is an exception to rule 9. It waits for older transactions, but no read and no write queues behind it. A short limit only leaves an invalid index. So give it a much longer limit than the other statements, after a try on a real database.

**On MySQL,** what blocks depends on the version and on the change, so look the statement up first. When it blocks and the table is large, use an online schema change tool, which fills a copy and swaps it in. It does nothing for old code that uses the old name.

**Moving a column into a table of its own** follows the same releases, with three differences:

- The double write touches two tables. Put both in one transaction.
- The backfill inserts rows that may exist already. Make it an upsert (insert, or update when the row is there) on the new table's key.
- No column constraint can require that the second row exists. Code that always writes it, and a check by value, take its place.

**An import checks the whole file before it stores anything:**

```python
import csv
import io

REQUIRED = ("parcel_id", "weight")


def problems_in(text: str) -> list[str]:
    """Check a partner's file against contract 1.1. An empty list means: load it."""
    reader = csv.DictReader(io.StringIO(text))
    missing = [name for name in REQUIRED if name not in (reader.fieldnames or ())]
    if missing:
        return [f"missing column {name}" for name in missing]
    units = ((reader.line_num, row.get("unit") or "kg") for row in reader)  # absent means kg
    return [f"line {line}: unknown unit {unit!r}" for line, unit in units if unit not in ("kg", "lb")]
```

- Check the rest of the contract in the same place: types, duplicates, and rules between two fields.
- Decode the file as agreed. One that a spreadsheet has saved can begin with an invisible mark (BOM). Read as `utf-8`, its first column then counts as missing, and `utf-8-sig` takes the mark away.
- Ignore fields that you don't use. A reader that refuses everything unknown stops the other side from adding anything. But tell somebody when a new one turns up. A new "currency" changes what the amount beside it means. Whether a new one is ignored or refused stands on the page that you agreed on with the sender (`cache/data/files_in_and_out.md`).
- Replace the stored rows in one transaction, and only when the list is empty. Otherwise keep yesterday's rows and raise an alarm. When other rows point at them, add and correct rows instead of replacing them.
- All or nothing is right for rows that only make sense together, such as a schedule. When each row stands alone, such as a price, set the bad one aside and load the others (`subjects/errors_and_logs.md`, step 2). The design says which of the two it is.

## Rules

Every change is one of four kinds. The kind decides when it can go out.

| Kind | Examples | Old writers | Old readers | When it can go out |
| --- | --- | --- | --- | --- |
| **Additive** | New table, optional column, column with a default, index | Work, as long as nothing new is required of them | Work. They don't see the new parts | Any time |
| **Tightening** | Required value, unique, check, foreign key, narrower type | Fail when they write what the new rule forbids | Work | When every writer obeys the rule and every existing row complies |
| **Relaxing** | Value no longer required or unique, wider type, new allowed value | Work | May meet what they don't expect: empty fields, duplicates, new codes | When every reader copes with what is newly allowed |
| **Destructive** | Drop, rename, change a type, split or merge tables | Fail | Fail | When nothing uses the old form any more: expand and contract |

1. **Every change to the database, schema or data, is a migration in version control with the code. Nobody changes a shared database by hand.** This includes reference data and repairs of live rows. Why: only then does the same history give the same database on a laptop, in a test and in production. Breaks: the next migration meets a state that nobody planned for.
2. **Automation applies migrations in order, exactly once, and the database records which ones have run.** Why: every release can start the tool without harm. Breaks: one copy misses a step, and another gets it twice.
3. **Never edit a migration that has run anywhere permanent. Write a new one and roll forward.** Why: databases that ran the old text would differ from those that run the new one. Breaks: it works on a fresh copy and fails in production. A checksum in the history catches it.
4. **Every state of the schema works for every release that can meet it: the new one, the last one beside it, and the last one again after a rollback.** Why: the way back is then a redeploy. A reverse migration is no way back, because a dropped column comes back empty. Breaks: writes fail during the rollout, or the rollback fails when it is needed.
5. **Each step either only adds, or waits until every program that it would break has gone.** Why: old code doesn't see what gets added. Everything else hits someone. Breaks: `NOT NULL` ships with the code that starts to fill the column, and the last release can't insert.
6. **When old and new code can meet the same data, a breaking change goes through expand, migrate and contract. The old form goes last, when nothing uses it.** Why: no single step breaks anyone, and a drop can't be undone by a redeploy. Breaks: the release that still uses the column fails at once.
7. **New kinds of data stay behind a flag until the release that a rollback returns to can read them.** Why: old code may run on the new schema and still misread the new rows. Breaks: after a rollback, parcels of the second North depot show up at the first one.
8. **A backfill can run twice with the same result, catches what old code writes meanwhile, and is verified by value before anything relies on it.** Why: old code adds rows without the new form while you fill, and it can change a row that you have already filled. Breaks: a few rows are empty or wrong, and nothing reports an error.
9. **No migration waits long for a lock. It sets a short lock timeout and is tried again.** Why: while it waits, every request behind it waits too. Breaks: the whole application stands still behind one forgotten transaction.
10. **Every transition has a last step and a date. The change stays open until that step has run.** Why: two forms of the same fact drift apart, and every later change has to handle both. Breaks: nobody knows which column is right.
11. **A generated migration is a draft. Review and correct it before it runs.** Why: a generator only sees two schemas. It writes a rename as a drop and an add. Breaks: everything in the column is gone.
12. **Each table has one owning part. Everyone else reads through an interface, a view or a contract.** Why: then you know what a change can break. Breaks: a change for one application takes down another.
13. **Data shared with another system has a versioned contract. The direction of its compatibility decides who upgrades first.** Why: the other side ships on its own dates. Breaks: a field gets renamed over there, and your import fails at night.
14. **Check the whole input before you change any data. When the check fails, keep the last good state.** Why: an import that deletes first can't go back when a later line turns out wrong. Breaks: half a result, which looks like a whole one.
15. **Old rows keep their meaning. Only the owner decides to change it.** Why: a report about last year has to give the same answer after the change. Breaks: records change, and nobody decided it.

Two more, for the code only:

16. **A migration uses the schema as it was at its own step, and never today's application code.** Why: it has to mean the same thing when someone builds a fresh database in two years. Breaks: it works today and fails on the next new installation.
17. **Schema steps and data steps are separate migrations.** Why: a lock is held until the transaction ends, so a backfill in the same transaction keeps the strict lock for its whole run. Breaks: a quick change turns into an outage.

**Who upgrades first** follows from two questions:

- Can the new reader read old data? Then the readers can go first.
- Can the old reader read new data, and still understand it? Then the writers can go first.
- Both: either side can. Neither: send both forms for a time.
- An old reader that ignores an unknown field is safe only when that field adds detail. When `unit` appears beside `weight`, it takes pounds for kilograms and reports no error. Then the readers have to go first.
- Does old data stay around, in a queue or an archive? Then the new reader has to read every version that is still there, not only the last one.

## Steps

**Plan**

1. Collect what the code doesn't show: which releases run side by side, which one a rollback returns to, who else reads or writes the table, what odd values mean, and whether a step may wait for a release. When it isn't in the design entry, the context docs or the ticket, ask. Don't assume.
2. Give every change its kind. Find the row of the release table that your piece covers, and plan only that row. Ask three things about it, and count the release that a rollback returns to as running:
   - Does a program use a column that is gone?
   - Does a writer leave out a value that is now required?
   - Does a reader rely on a column that another running writer leaves empty?
3. Look at the real values: empty ones, duplicates, names that match nothing. They decide whether a constraint can hold and a backfill can work.
4. Write down the way back, and what your step waits for.

**Build**

5. Write the migration: one step, under a lock timeout, in the form that lets people work.
6. Change the code to write and read what this release writes and reads, and nothing further.
7. Write a backfill together with its check.
8. Run the tests below on a database of your own, with rows in it. Never try a draft on a shared one.

**Hand over**

9. Say which forms exist now, who writes and who reads each of them, and which step comes next. The design engineer needs this for the context docs.
10. Record the backfill: the rule, when it ran and what else was running, what matched nothing, who decided about that, what the final pass changed, and the result of the check. Leave personal data out.
11. Before a removal, name the check that showed that no release, job or report uses the old form. Searching the code isn't enough, because reports can live outside it.

## Tests that prove it

1. **Build from nothing.** Run every migration on an empty database. This catches a wrong order and a migration that leans on today's code.
2. **Upgrade with rows in it.** Use realistic amounts and awkward values: empty fields, duplicates, old spellings. An empty database never shows these.
3. **Last release on the new schema.** Apply the new migrations and run the last release's tests. This proves rule 4, and nothing in the current code would show it.
4. **Backfill.** Stop it half way and start it again. Let old code add a row and change a filled one while it runs, and check that the final pass repairs both. Run it once more, and check that nothing changes. Put in a value that matches nothing, and check that it is reported and not guessed.
5. **Both reads side by side.** When a lot depends on the data, let production read both forms before you switch. Use the old answer and report every difference. Switch when there are none.
6. **Contract.** An old file still loads, with the old meaning. A new file loads. A renamed column, an unknown value and a duplicate are refused, and the stored rows are unchanged afterward. Give this check to the other side too, so that they can run it before they ship.
7. **History.** Ask the same question about last year before and after. The answers are equal.
8. **Drift.** Build a schema from the migrations and compare it with production's, on a schedule. A difference is a change by hand.

A script that scans each migration for `DROP COLUMN`, `RENAME`, `SET NOT NULL`, a plain `CREATE INDEX` and a missing lock timeout is cheap and useful. It finds questions, not answers. A clean result says nothing about the last release.

## What a break looks like

| You see | What it means |
| --- | --- |
| A diff that changes an old migration, or a tool that reports a wrong checksum | Someone edited history. Put the old text back and write a new migration |
| A drop and an add of similar columns in one migration | A generated rename. The data would be lost |
| `DROP COLUMN` beside the code change that stops using the column | The running release still uses it. So does a database layer that read the list of columns at start-up |
| A required column without a default, or `SET NOT NULL`, beside the code that starts to fill it | The last release can't insert |
| Every request on one table hangs from the moment a migration starts | It waits for a lock, and everyone queues behind it |
| `VALIDATE CONSTRAINT` in the same transaction as `ADD CONSTRAINT` | The strict lock lasts for the whole scan |
| The backfill finished, and a few rows are empty | Old code wrote them during the run |
| A field that is empty for some rows during a rollout | Two releases that fill different columns run side by side. The release that writes both is missing between them |
| A new value that contradicts the old one | Old code changed a row that was already filled. A pass that fills only gaps never repairs it |
| An old data migration that fails on a new installation | It imports application code that has changed since |
| Old columns, triggers or double writes that nobody can explain | A transition without an end |
| Half a day's data after a failed import | It deleted before it checked |

## When to push back

Bring proof: a failing test, a count or a measured time.

- **The design changes or removes something in one step while old code still runs.** Show the last release's tests failing on the new schema.
- **The real values don't fit what the design assumes.** Show the values and the number of rows. Never map them by a guess. The owner says what they mean.
- **A reader or a writer turns up that the design doesn't list.** Show where it touches the table.
- **The design counts on a constraint that the database can't give,** such as "every parcel has an address row". Show an insert that gets through without the second row. Offer code that always writes both, and a check.
- **A step doesn't fit the agreed window.** Show its time on a realistic amount of data.
- **The plan is heavier than the situation.** One application, small tables, and the owner accepts an outage. Offer one step, with the removal a release later.
- **A transition has no last step or no date.** Ask for both before you start it.

## Watch for

- **The one-step diff.** "Rename this column" looks like one migration. It is one only when nothing else uses the old name.
- **A rollback in the middle.** Old code writes only the old form again. Run the backfill once more before the next step relies on the new form.
- **A column that the database layer remembers.** Many layers read the list of columns once, at start-up. Ship a release that ignores the column, then drop it, then remove the ignore rule.
- **"Backward compatible" as an argument.** People use it in two ways that can contradict each other. Say who reads what, written by whom.
- **Copying a row when it is next updated.** It spreads the work. Meanwhile every reader has to handle both forms, and rows that nobody touches still need a backfill.
- **Personal data in a backfill.** Read and write only the two columns that it needs. Then no log and no record names a person.
- **One code with two meanings.** Type 3 was a return, and since May it's a pickup. Find where the meaning changes: a day, a version, or the program that wrote the row. Check that against a second fact in the same rows. Then give each meaning a value of its own. Rows that fit neither wait for somebody who knows.
- **Two branches with the same migration number.** Merge often, or put a timestamp in the version.
- **Combining old migrations into one.** Do it only after every environment has run them. Keep them able to run until then.
- **MySQL and Oracle.** They can't undo a failed migration as a whole. Someone repairs it by hand before the next try.

## Done when

- The migrations run from nothing, and on a database with rows in it.
- The last release's tests pass on the new schema.
- Every row has the new form, and it agrees with the old one. The owner has decided about the exceptions.
- No migration that people queue behind can wait long for a lock.
- The next step is on the ticket, with its date and what it waits for.
- After the last step, no old column, double write, trigger, view or ignore rule is left.

## Then open

- `cache/practices/ci_cd.md`: the pipeline doesn't apply migrations or build a fresh database yet
- `cache/practices/trunk_based.md`: branches live long, or a new kind of data waits behind a flag
- `cache/storage/repository.md`: reads and writes of the table are spread over the code
- `cache/contracts/contract_first.md`: an API or a message format changes in the same way
- `cache/slow_or_stuck/slow_queries.md`: nobody has checked whether the new index will be used
- `cache/failure/transactional_outbox.md`: messages in the old format are still waiting to be sent
- `cache/storage/event_sourcing.md`: the data is a store of events
- `cache/data/data_modeling.md`: the new shape itself is in doubt
- `cache/data/copies_that_meet_again.md`: an old version of an app comes back after months, with unsent work in the old form
