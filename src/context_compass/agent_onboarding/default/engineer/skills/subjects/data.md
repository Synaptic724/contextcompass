# Data: coding version

Purpose
- Store data so that wrong data is refused, and change its form while the software runs.

Use it when
- A piece adds or changes stored data.
- You are about to rename, drop, split or retype a column, make one required, or give old rows a new value.
- A file or message from outside ends up in the database.
- You are about to store a value that exists elsewhere or can be computed.

Don't use it when
- Everything that uses the data can stop together, and the owner accepts the outage. Then skip the steps, not the rules: one rehearsed migration is enough. Still compare the old rows.

What it looks like in code

```python
SCHEMA = """
CREATE TABLE teacher (id INTEGER PRIMARY KEY);
CREATE TABLE room_fits_subject (room TEXT NOT NULL, subject TEXT NOT NULL, PRIMARY KEY (room, subject));
CREATE TABLE lesson (
    id INTEGER PRIMARY KEY,
    teacher_id INTEGER NOT NULL REFERENCES teacher (id) ON DELETE RESTRICT,
    room TEXT NOT NULL, subject TEXT NOT NULL,
    starts_at TEXT NOT NULL,
    ends_at TEXT NOT NULL CHECK (ends_at > starts_at),
    cancelled_at TEXT,  -- empty means: not cancelled
    FOREIGN KEY (room, subject) REFERENCES room_fits_subject (room, subject)
);
CREATE UNIQUE INDEX one_start ON lesson (teacher_id, starts_at) WHERE cancelled_at IS NULL;
"""
```

| Must never be stored | Refused by | Where it stops |
| --- | --- | --- |
| A bad value in one row | `NOT NULL`, `CHECK` | It can't look at other rows |
| The same thing twice | `UNIQUE` on the natural key | PostgreSQL lets several empty values through by default |
| The same thing twice in one state | A unique index with a condition | Without the condition, a canceled lesson blocks its time for good |
| A pointer at nothing | A foreign key | It can't enforce "at least one". SQLite ignores foreign keys unless the connection has run `PRAGMA foreign_keys = ON` |
| A pair that isn't allowed, or a copy that differs from its source | A foreign key on both columns together | PostgreSQL skips a half-empty pair by default |
| Two that overlap | An exclusion constraint in PostgreSQL, a trigger elsewhere | A unique start doesn't do it. A trigger must cover updates, and two writers at once |
| More than N | One row for each place, and a unique reference to it | Only for fixed, identical places |
| Anything else | Code that locks what it read, and a regular data check | A writer can go around the code |

Rules
- **Let the database refuse what must never be in it.** It checks every writer, even the import and the one nobody has written yet. Code that looks and then writes lets two writers through when both look first. One transaction doesn't close that gap by itself. When a rule needs code, lock a row that every writer reads first, or use a stricter isolation level and retry.
- **A key comes from a rule that holds at every moment, not from today's data.** A name is unique until the data grows.
- **A generated number adds an identity. It doesn't replace the natural one.** Without it, the same lesson gets in twice under two numbers. A request needs a unique identifier too, or a second tap orders twice.
- **Each fact has one home. A copy has a source, a refresh and somebody who answers for it, or a reference that keeps it equal.** Otherwise the two drift apart. So every column says something about its row's key, the whole key and nothing but the key (third normal form). Before you copy for speed, measure, and try an index or a view.
- **A value as it was then is a fact of its own, not a copy.** An order keeps the price it was placed at. Look it up in today's price list, and old orders change.
- **Give each empty value one documented meaning.** Otherwise code tests for empty and guesses why.
- **A period includes its start and excludes its end.** Otherwise two lessons that meet at ten overlap.
- **Refuse a time without a zone, unless the design names one.** Compare moments, show local time, and read the clock once per decision. Test in UTC too.
- **Money is whole cents or `Decimal`, rounded once, as the owner agreed,** or two totals differ (`cache/data/numbers_that_disagree.md`).
- **Records that must be kept never disappear with the thing they point at.** A cascading delete takes them silently. Refuse it, and record the end of the thing as a date.
- **Keep the shape outside apart from the shape inside.** Write down the fields you rely on, and turn the input into your own form where it comes in. Check all of it before you change anything. An import that deletes first and then fails leaves half a schedule. Ignore an unknown field only when it can't change what the others mean: a new "currency" changes every price. Give reports a view, so that the table can change under it.
- **Every change to the database is a migration,** kept with the code and applied by a tool, in order, once. Never change a database by hand, and never edit a migration that has run anywhere permanent. Otherwise two databases with the same version differ. A migration uses the schema of its own step, never today's classes, because it runs again on empty databases later.
- **After every migration, the release before it still runs.** Then the way back is that release. A reverse migration can't bring dropped data back. That release must also read what the new one wrote, so keep a new kind of data switched off until it can.
- **Remove nothing while any running program still uses it.** That program breaks at once. Reports, imports and the release you would go back to count too. A database layer may still ask for a column that your code no longer uses. Tell it to ignore the column one release earlier.

Steps: plan
1. List everything that reads or writes the data: the running release, the one you would go back to, workers, reports, imports.
2. Find each change in this table.
3. For each step, write down which programs run and what the way back is.

| The change | Breaks | Can ship |
| --- | --- | --- |
| Adds: a table, an optional column, a column with a default | Nobody | Any time |
| Tightens: required, unique, a narrower type | Old writers | When every writer obeys and every old row fits |
| Relaxes: may be empty, may repeat, a new code | Old readers | When every reader copes |
| Destroys: rename, drop, retype, split | Both | In the steps below |

Steps: build a change that destroys something (expand and contract)
1. Add the new form next to the old one, empty and optional.
2. Release code that writes both and reads the old one. Use a trigger for writers that you don't own.
3. When the last program that writes only the old form has stopped, fill the old rows (a backfill). Compare values, not only gaps.
4. Make the new form required, and let the old one be empty. Release code that reads the new one and still writes both. If you stop writing the old form here, the release you would go back to finds it empty.
5. Move reports and imports. Release code that writes only the new one.
6. Remove the old form when nothing uses it. Give this step a date.

A change that stops halfway leaves something that still works. When the new form is its own table, write both in one transaction. No constraint can make it required, so compare values yourself.

The backfill
- A second run changes nothing. Work in batches, save the place with each batch, and pause when the database is busy. For a small table one statement is enough, but step 3 still holds.
- If it ran while an old program was still writing, run it again once that program has stopped, and correct values that differ too. The program may have changed the old form after you filled the new one.
- Leave rows that match nothing, and ask what they mean.
- If every old row gets the same value, use a constant default instead.

In PostgreSQL
- Set a short `lock_timeout` in every migration, and retry. A migration that waits for a lock holds up every request behind it, however small the table.
- Add a check or a foreign key as `NOT VALID`, and run `VALIDATE CONSTRAINT` in a later transaction, because a lock lasts until its transaction ends.
- Build an index with `CONCURRENTLY`, outside a transaction, or writers wait.

Steps: hand over
- On the design ticket: which step has run, which old rows didn't fit and who decided, what you compared, and the date of the last step.

Tests that prove it
- For each constraint, a row it accepts and a row it refuses.
- Two writers at the same moment, on the real database product, through every way in. Only one succeeds.
- The migration over realistic rows with gaps, duplicates and old codes. An empty database hides them.
- The previous release's reads and writes on the new schema.
- The backfill stopped halfway, restarted, and run once more.
- An import with a renamed field. The data stays as it was, and the error names the field.
- On every schema change, the declared keys, conditions and references against the design's.

What a break looks like
- Duplicates that differ only in their generated number: the natural key isn't declared.
- A drop and an add of similar columns in one migration: a generated rename that loses the data.

When to push back
- Real rows break a rule of the design. Show them. One real case proves a rule wrong.
- The design looks up a value that should stay as it was. Show the old order that changes.
- This database can't declare a rule. Show two writers getting through, and bring a form that it can enforce.
- The design wants the new form in one release. Show which running program breaks.

Watch for
- "It's backward compatible." Say who reads what, written by whom.
- "We have `updated_at`." The earlier states are gone. For history, close the old row and add a new one.

Done when
- Every rule names what enforces it and what checks it.
- The old rows are compared by value.
- The old form is gone, or its removal has a date.

Then open
- `cache/data/schema_evolution.md` when a change takes several releases or the table is busy.
- `cache/data/data_modeling.md` when the ticket names it, or a rule spans several rows.
- `cache/data/data_centered.md` when a file has groups, or you are about to keep a `previous_key`.
- `cache/data/deleting_personal_data.md` to delete a person.
- `cache/incidents/repair_wrong_data.md` for wrong rows.
- `subjects/rules_that_must_never_break.md` when a rule needs code and a lock.
- `subjects/contracts_between_parts.md` when another system sends or reads the data.
