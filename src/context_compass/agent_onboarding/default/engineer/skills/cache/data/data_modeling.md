# Data modeling: coding version

Purpose
- Build tables, constraints and migrations that keep the agreed facts true for every program that writes them, and prove it with tests.

Use it when
- The design entry or the design ticket names data modeling, and your piece adds or changes tables, keys, constraints or stored values.
- A new writer, such as an import or a job, touches facts that other programs rely on.
- A migration changes what identifies a row, or moves a fact to another table.
- You find duplicates, lost rows or two values for one fact, and need the cause.

## Don't use it when
- One program owns the data, and the data is small, short-lived and unregulated. Let the tables follow the code. Still declare the keys, the references and the few rules that matter.
- A keyed schema and a short, checked operation pass the same tests. More tables add nothing.
- The change keeps every promise: an index, a view, a faster query, or a constraint for a rule that is already written. Do it as ordinary work.

Simpler code is enough when:
- All kinds of a thing have the same facts and relationships. Add a column for the kind, not a table for each kind.
- No measured read misses its target. Write a view, not a summary table, and add no index in advance.
- The design gives a fact no history. Keep only the current value.
- Facts depend on the same key, and none of them is protected. Leave them together. Tables with a key and one column, which every query joins back, are split too far.

## What it looks like in code

The design gives things, relationships and rules. Let the schema hold every rule that it can say. The rest goes into one place in the code, with a check that runs regularly.

| The rule says | What can hold it | Where that stops |
| --- | --- | --- |
| Values in one row fit together | `CHECK` | It sees only its own row. For a value from another table, carry a guarded copy (below) |
| No two are the same | Primary key or `UNIQUE` | Empty values may not count as equal, and then several get in. That's the default in PostgreSQL |
| No two are the same while they are open (a scoped key) | Partial unique index | A plain `UNIQUE` over all rows also refuses legal ones |
| It points at something real | Foreign key | It can't say that a row has to exist. A composite one may be skipped when one of its columns is empty |
| Two values must be an allowed pair | Composite foreign key to the table that lists the pairs | A pair that was used can't be deleted. Give it a withdrawal date that new writes check |
| No two overlap in time | Exclusion constraint, where the product has one. PostgreSQL does | Otherwise a trigger, for inserts and for updates. It looks and then writes, so rule 10 applies |
| At most N for each parent | One row for each place, and each place used at most once | Only for fixed, identical places. A trigger that counts looks and then writes, so rule 10 applies |
| At least one | Code and a data check | No foreign key can say it |
| It fits inside something in another table | Code that locks what it reads, and a data check | Every writer has to go through that code |

Several values for one thing, a many-to-many relationship, and a thing that is identified through its owner each get a table. Its key is made of the keys that it belongs to, plus its own part when it has one. This is a parcel service. Each comment says what its line is for:

```python
import sqlite3

SCHEMA = """
CREATE TABLE service (name TEXT PRIMARY KEY);
CREATE TABLE zone (name TEXT PRIMARY KEY);
CREATE TABLE service_in_zone (            -- the allowed pairs: which service is sold where
    service TEXT NOT NULL REFERENCES service (name),
    zone TEXT NOT NULL REFERENCES zone (name),
    withdrawn_on TEXT,                    -- a used pair can't be deleted, so it gets a date
    PRIMARY KEY (service, zone));
CREATE TABLE parcel (
    parcel_id INTEGER PRIMARY KEY,
    request_id TEXT NOT NULL UNIQUE,      -- the same request twice makes one parcel
    service TEXT NOT NULL,
    zone TEXT NOT NULL,
    price_cents INTEGER NOT NULL,         -- settled when accepted, never recomputed
    FOREIGN KEY (service, zone) REFERENCES service_in_zone (service, zone));
CREATE TABLE attempt (                    -- one row is one try, not one delivery
    parcel_id INTEGER NOT NULL REFERENCES parcel (parcel_id),
    tried_at TEXT NOT NULL,
    outcome TEXT NOT NULL,
    PRIMARY KEY (parcel_id, tried_at));   -- the parcel's key plus its own part
CREATE TABLE claim (
    claim_id INTEGER PRIMARY KEY,
    parcel_id INTEGER NOT NULL REFERENCES parcel (parcel_id),
    status TEXT NOT NULL CHECK (status IN ('open', 'closed')));
CREATE UNIQUE INDEX one_open_claim ON claim (parcel_id) WHERE status = 'open';  -- a scoped key
"""


def open_store(path: str) -> sqlite3.Connection:
    """Create the tables in a new store. SQLite checks references only when it's told to."""
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA)
    return db
```

**A guarded copy.** Chilled cargo needs a chilled van, and a `CHECK` can't look into the van table. So the trip carries the kind of its van, and a composite reference keeps that copy equal to the original. The copy puts this table below third normal form, so it goes on the list of exceptions.

```python
TRIPS = """
CREATE TABLE van (van_id INTEGER PRIMARY KEY, kind TEXT NOT NULL,
    UNIQUE (van_id, kind));                              -- lets a copy refer to the pair
CREATE TABLE trip (
    trip_id INTEGER PRIMARY KEY,                         -- the generated key
    van_id INTEGER NOT NULL, van_kind TEXT NOT NULL,     -- van_kind is the copy
    cargo TEXT NOT NULL,
    departs_at TEXT NOT NULL,
    returns_at TEXT NOT NULL CHECK (returns_at > departs_at),
    UNIQUE (van_id, departs_at),                         -- the natural key, still declared
    CHECK (cargo <> 'chilled' OR van_kind = 'chilled'),  -- the rule that needs the copy
    FOREIGN KEY (van_id, van_kind) REFERENCES van (van_id, kind));  -- the guard
"""
```

- When a row may move to another original, change the reference and the copy together, in one update.
- The same pattern ties optional columns to a kind. Carry the kind, guard it, and let a `CHECK` say which columns that kind needs.

**No overlap.** Two periods overlap when `a.departs_at < b.returns_at AND b.departs_at < a.returns_at`.
- In PostgreSQL the rule is one line in the table: `EXCLUDE USING gist (van_id WITH =, during WITH &&) WHERE (status <> 'cancelled')`. It needs the `btree_gist` extension and a range column, here `during`.
- The `WHERE` keeps canceled trips from blocking the van.
- Write one constraint for each resource. The van and the driver can each be booked twice on their own.

**History.**
- For valid time, the row gets the start and the end of the period in which it's true. The key includes the start, and an overlap rule keeps it to one value at a time.
- For recorded time, one row is one version: what the store held for a while. `trip` gets `recorded_from` and `recorded_to`. An empty `recorded_to` means "held now", and `trip_id` names one version.
- With both, the natural key becomes `(van_id, departs_at, recorded_from)`, and the rule becomes "no two rows of a van overlap in both periods".
- A question about the past has two moments: the one that you ask about, and the one at which it was known.

```python
import sqlite3


def correct_return(db: sqlite3.Connection, trip_id: int, returns_at: str, now: str) -> None:
    """Close this version of a trip and add the corrected one. Never edit a version."""
    with db:  # both rows change, or neither does
        closed = db.execute("UPDATE trip SET recorded_to = ? WHERE trip_id = ? AND recorded_to IS NULL",
                            (now, trip_id))
        if closed.rowcount != 1:
            raise LookupError(f"version {trip_id} isn't the current one")
        db.execute("INSERT INTO trip (van_id, van_kind, cargo, departs_at, returns_at, recorded_from)"
                   " SELECT van_id, van_kind, cargo, departs_at, ?, ? FROM trip WHERE trip_id = ?",
                   (returns_at, now, trip_id))
```

- A parcel points at its trip with a `trip_id` that stays empty until it's planned. After a correction it still points at the closed version. List those parcels, and move them or tell somebody. Keep a record of each move, or nobody can explain the old promise.

## Rules
The architect works with the same rules, in the same words and under the same numbers. When you want to break one, argue with its reason.

1. **Say what one of each thing stands for before you list its facts.** Why: facts that change at different times overwrite each other in one row. Breaks: a "delivery" row that is updated on every try loses the first failure, and its status means something else after each step.
2. **Each fact has one home and one authority. A second copy needs a guard, or a source, a refresh and an owner.** The home is the one place that stores it. The authority is the person or the system whose word counts. A guard is a declared reference that keeps a copy equal to its original. Why: copies drift apart, and then nobody can say which one is right. Breaks: a customer gets called on an old number.
3. **A key comes from a rule that holds at every moment, never from the rows you have today.** Why: what happens to be unique now stops being unique when the data grows. Breaks: the second customer with the same name is refused.
4. **A generated key adds an identity. It doesn't replace the natural one. Where a natural key exists, declare both.** Why: the database takes the same trip twice and gives each its own number. Breaks: duplicates that differ only in that number.
5. **When people follow a thing through a change, its identity can't depend on what changes.** Why: messages, history and other rows hold on to the identity. Breaks: a moved parcel turns into a canceled one and a new one, and its messages stay with the wrong row.
6. **Decide each end of a relationship on its own, with a minimum and a maximum.** Together these are its bounds. Why: they are separate rules, and either can change alone. The minimum on the "many" side decides `NOT NULL`. A minimum of one on the other side can't be declared at all. Breaks: a reference that is empty for no stated reason, or a required one that blocks real work.
7. **Keep a three-way fact whole when only some combinations are allowed. Store the pairs when every combination is allowed.** Why: pairs that are each true can combine into something false. The other way around, one new fact takes several rows. Breaks: a join returns combinations that nobody approved.
8. **Bring the logical model to third normal form at least. Go on to Boyce-Codd normal form, unless the split leaves a rule that no key can hold. Then stay in third normal form and guard the copy.** Third normal form: every column is a fact about the key, the whole key and nothing but the key. Boyce-Codd: whatever determines another column is itself a key. Why: facts that change independently contradict each other when they share a row. A split too far leaves a rule that only a join can check, on every change. Breaks: one row gets the new phone number and the other keeps the old one.
9. **Every rule names what enforces it and what checks it. Use a declared constraint wherever one can say the rule.** Why: the database checks a constraint for every program, also for those that nobody has written yet. Code protects only its own path. Breaks: the import skips the check, or two handlers check the same rule differently.
10. **A check in code holds only when no other writer can change what it read before it commits. A transaction alone doesn't promise that.** Why: two writers can both look before either one writes. Each check passes, and together they break the rule. So let every writer lock the same row before it reads, such as the van's, and hold the lock until the commit. Locking only what you found isn't enough, because a clashing row may not exist yet. Or run every writer of those facts at a stricter isolation level and retry the one that fails. Keep a data check for what slips through. Breaks: the timetable import shortens a trip while the desk plans a parcel into its last hour.
11. **Compute what can be computed. Store it only when a measured read misses its target, or when a constraint needs the value in the same row.** Why: a stored result is a copy. It slows every write, and it's wrong until the next refresh. Breaks: a summary table without a source, a refresh or an owner.
12. **Every fact has a time policy: current only, valid time, recorded time, or both. Keep history only where somebody will ask about the past.** Valid time is when a fact is true in the world. Recorded time, also called transaction time, is when the system held it. Why: an update destroys the old value, and history makes every query and reference harder. Breaks: nobody can explain a past decision, or simple queries need date conditions for no reason.
13. **When a later change must not reach back, store the value with what happened, and never recompute it.** Why: what was agreed then is a fact of its own. Breaks: old orders change their total when the price list changes.
14. **A reference to something with history names the version that it means.** Why: a reference to "the trip" silently means today's trip. Breaks: you can't say what the customer was promised.
15. **A period includes its start and excludes its end.** Why: neighbors then meet without overlapping, and exactly one of them applies at each moment. Breaks: back-to-back trips clash, or two prices apply on the day of the change.
16. **An empty value has one written meaning.** Why: the next program can't ask you what you meant. Breaks: code that tests for empty and then guesses.
17. **A new kind of thing, a new copy of a fact, or a changed relationship, bound, key, meaning, rule or time policy is a design change. Agree on it before the schema changes.** An index, a view, or a constraint for a rule that is already written is ordinary work. Why: programs and people that you can't see from your piece rely on the promise. Breaks: the schema says one thing and the design another, and nobody knows which one is meant.
18. **Fill existing rows only with what was already true. Hold what can't be matched, and compare by key, not by count.** Why: once it's in the table, a guess looks like a fact. Equal counts can hide one lost row and one doubled row. Breaks: a parcel ends up with whichever customer seemed likely.
19. **One legal example disproves a key, a bound or a dependency. No number of rows proves one.** A dependency says that one fact determines another, such as service and day determine price. Why: rows can fit a rule by chance. Breaks: a key that was taken from a sample, on the day the sample grows.
20. **A constraint keeps the data consistent. It can't make it true.** Why: a reference proves that a row exists, not that the thing happened. Breaks: a report that counts "message sent" as "message received". Store the provider's own delivery report as a fact of its own.

Only in code:
- **Store an order that matters, and sort by it.** Rows have no position, and the index that happened to sort them can be dropped.
- **Join on the whole key.** On a part of it, rows pair up that never belonged together, and `DISTINCT` only hides it.
- **Put a condition on the optional side of an outer join into `ON`.** In `WHERE` it runs after the join, and drops every row without a match.
- **Split a table only on columns that are a key of one of the pieces.** Otherwise joining them back makes rows that were never true. Declare the reference between the pieces, or rows disappear from the join.
- **Decide what a half-empty composite reference means.** By default, PostgreSQL skips the check as soon as one column is empty. With `MATCH FULL` it skips it only when all of them are.
- **Guard updates like inserts.** Moving a booking is an update.
- **Refuse to delete or renumber what kept records point at.** A delete that cascades from a customer takes the history with it.
- **A job that generates records may add and correct them, and never rebuild them.** Rebuilding breaks the references, or it undoes changes that people made.
- **Keep protected facts in a table of their own.** Then access is given fact by fact, and an ordinary list never touches them. Write the access record in the same transaction as the read or the change.

## Steps

Plan
1. Read what the design promises: identities, bounds, rules, time policies, and who else writes these facts.
2. Write the rule map for your piece: each rule, what enforces it, what checks it. An empty cell is a rule that nobody enforces.
3. Test each new column. Is it a fact about the key, the whole key and nothing but the key?
4. For each rule in code, list its writers: screens, imports, jobs, corrections by hand. Say what stops two of them from looking at the same moment and both writing.
5. Say what happens on delete, what each empty value means, and which facts are protected.
6. For a changed key, list everything that it reaches: every table that points at it, every program that looks it up, and every rule that compares it.
7. For existing data, say what old rows get and why it was already true, what is held for a person, and which programs still use the old form. Name the point from which there is no way back. It comes when the new tables hold something that the old ones can't.
8. Stop at a design change (rule 17), and take it to the architect.

Build
1. Turn every allowed and every forbidden example of the design into a test.
2. Declare keys, references and constraints. Name each constraint after its rule.
3. Put a rule that code enforces into one place, and send every writer through it.
4. Migrate in stages: add the new structures, fill them, check them, move the programs, remove the old structures last. When every program can stop together, a rehearsed direct migration is enough. When the product can't change a key in place, rebuild the tables in one transaction and check every reference afterward.
5. After the point of no return, repair forward. Going back would lose data.
6. Run the schema check on every schema change, and the data checks on a schedule.

Hand over, so that the design engineer can update the docs
1. For each table: what one row stands for, its keys with their rules, scoped keys with their condition, references with what happens on delete, and what each empty value means.
2. The rule map, and every copy with its guard or its source, refresh and owner.
3. Which checks ran, on which database product, and what they found. Say what they can't show.
4. The rows that are held, and who decides about them.

## Tests that prove it
- **Use a test store of the same product that production uses,** and never production itself. Constraints, empty values and locking differ between products.
- **Each key and bound:** one allowed set of rows goes in, and one forbidden set is refused.
- **Overlap:** back-to-back is accepted, overlapping is refused, a canceled one doesn't block. Then the same by moving a row that exists. A refused move leaves the old placement as it was.
- **Two writers at once:** start two clashing writes on two connections to that test store. One is accepted and the other is refused. Do this for every path that writes, also the import and the correction by hand. A test on one connection shows nothing here.
- **A scoped key:** the second open one is refused, and a new one is accepted once the first is closed. The schema check sees that an index is partial, but not what its condition says.
- **A settled value:** change the price list, and read an old parcel. Its price is the same.
- **History:** ask about the same moment as it was known before the correction and after it. Both answers are right, and they differ.
- **Schema check:** write the keys, scoped keys and references of the design as data, and compare them with the catalog of the database. List scoped keys apart from the others, so that a swap is caught. Read primary keys from the table itself too, because a product may list no index for them.
- **Data check:** `SELECT parcel_id FROM notice GROUP BY parcel_id HAVING COUNT(DISTINCT phone) > 1` finds parcels with two phone numbers. It finds breaks, and never proves the rule. Run one for every rule that only code enforces.
- **Migration:** every old row is unchanged and still valid, compared one by one by key. Every reference still points at something.
- **Access:** every read of a protected fact leaves its record, also when the read ends in an error.

```python
import sqlite3

import pytest


def test_a_parcel_has_one_open_claim(db: sqlite3.Connection) -> None:  # db: a fixture whose store has parcel 7
    claim = "INSERT INTO claim (parcel_id, status) VALUES (7, 'open')"
    db.execute(claim)
    with pytest.raises(sqlite3.IntegrityError):  # forbidden: a second open claim
        db.execute(claim)
    db.execute("UPDATE claim SET status = 'closed' WHERE parcel_id = 7")
    db.execute(claim)  # allowed: a new claim once the old one is closed
```

## What a break looks like

| What you see | What is wrong |
| --- | --- |
| Rows that differ only in their generated number | The natural key isn't declared |
| A report that needs `DISTINCT` to look right | A join on part of a key, or a split that can't be joined back |
| A list that loses rows | A reference that isn't declared, or an outer join with its condition in `WHERE` |
| Two values for one fact, or a job that "fixes" them | A copy without a guard or a refresh |
| `phone1` and `phone2`, a table for each month, commas inside a value | Values that should be rows |
| Code that takes an identifier apart to read something from it | A fact is hidden in the key. Give it a column |
| A status whose meaning depends on how far a process got | Two things in one row |
| Old records that change when a price list changes | A settled value is recomputed |
| Nobody can say why a booking was accepted | History was overwritten. `updated_at` keeps only the latest change |
| Two values in force on one day | A period without an overlap rule |
| Adding one fact takes several rows | Independent facts in one table |
| Every check passed, and the rule is broken | Two writers looked before either one wrote |
| A customer can't do something legal a second time | A scoped key was declared over all rows |

## When to push back
Bring rows, not opinions: an allowed set that the design refuses, or a forbidden set that it accepts.

- **A key or a bound refuses something that really happens.** One example is enough.
- **A split leaves a rule that no key can hold.** Show the rows that each table accepts and that break the rule together. Offer the guarded copy.
- **The design says "always", and no constraint can say it.** Show what a lock costs, and what a data check would catch and when. Ask how strict it has to be.
- **A required reference blocks real work.** People will enter a made-up value. That is a false fact, and other rules trip over it.
- **History that no question needs.** Show the query with it and without it.
- **A stored copy without a measurement.** Show that the view or the index meets the target.
- **The design recomputes something that was settled.** Show the old record that would change.
- **A model where a keyed schema would do.** Show that the plain one passes the same tests.

Two things aren't proof: "all our rows fit", and "the code checks it".

## Watch for
- **Tables in the shape of a screen.** Start from the design's catalog. With only a screen in front of you, you'll copy facts from other tables into one wide row.
- **A join on columns that happen to have the same name.** Follow the declared reference.
- **A migration that quietly drops a key, a reference or a constraint.** Compare the schema before and after.
- **"Latest" taken for "current".** A correction can be stored after a later fact. Ask for the row that is valid, not for the newest one.
- **One time for two moments.** The scanner reports at 9:20 what happened at 9:01. Keep both, or either the report or the audit is wrong.
- **An import that ends normally and lost its last group.** Missing isn't the same as empty. Check that the delivery is complete, and check it against live bookings again when it goes live.
- **A change to a part of the identity.** When the design says that another van makes it another trip, add that trip and move the parcels. Don't edit the old one.
- **A new use that reads protected facts.** A message that now carries a door code makes its job a reader of protected data, with a log.
- **A drawing read the wrong way around.** A (min, max) pair beside a thing says how often that thing takes part. A crow's foot beside a thing says how many of it go with one at the other end. The same rule sits at opposite ends. Test it on a relationship that you know.

## Done when
- The rule map has no empty cell.
- Every allowed example goes in, and every forbidden one is refused, for inserts and for updates.
- Two writers at once were tried for each rule that they could break together.
- The schema check and the data checks run without you.
- Existing rows were compared by key, and what couldn't be matched is on a list with a name.
- Every copy has its guard, or its source, refresh and owner.
- No design change went in without the architect.

## Then open
- `cache/data/schema_evolution.md` when old and new programs overlap during the migration.
- `cache/storage/data_mapper.md` when objects and tables stop having the same shape.
- `cache/storage/unit_of_work.md` when one operation changes several rows that belong together.
- `cache/failure/idempotency_keys.md` when requests can be repeated.
- `cache/data/data_oriented.md` when a read misses its target after an index and a view.
- `subjects/rules_that_must_never_break.md` for a rule that two writers can break together.
