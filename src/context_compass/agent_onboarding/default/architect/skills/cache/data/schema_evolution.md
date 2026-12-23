# Schema evolution: design version

Purpose
- Plan how stored data moves to a new shape, so that no running program breaks, a bad release can be undone, and old rows keep their meaning.

Use it when
- A design changes data that already exists: a column, a table, how a thing is identified, a rule on stored values, or a file or message that another system reads.
- Old and new code can meet the same data: during a rolling deployment (instances get replaced one at a time), after a rollback, or through a report, an import or another application with its own dates.
- The owner wants changes without downtime, or asks what a short outage would save.
- The contents of a document or a JSON field change. A store without a schema still has one, in the code that reads it.
- A plan or a pushback is about a migration, a backfill, or a column that gets renamed, required or dropped.

## Don't use it when

- Nothing is stored in the old shape yet. Change it in one migration and go on.
- The change only adds what old code can ignore, such as a new table or an optional column. One migration at any time is enough.
- The change is an index, or it restores a constraint that the design already requires. That is the developer's work and needs no design change.
- The open question is what the new shape should be. Settle that first. This skill is about getting there.
- The data is an event store. Past events are never rewritten, so backfills and contract steps don't apply to it.

**The plain way is one step in a planned outage:** stop the application, migrate, start the new release. For most changes in most small systems it is enough. Offer it when all of these hold:

- a short outage at a regular time is fine
- one application uses the data, and it is released as a whole
- old and new never run together
- the change fits the window

Keep rule 4 even then. It delays each removal by one release, and the way back stays a redeploy instead of a restored backup.

**Expand and contract** adds the new form beside the old one, moves everyone over, and then removes the old form. It earns its cost as soon as one of these is true: no outage is acceptable, other programs use the data on their own dates, or a table is too large for the window.

## Ask first

| Ask | What the answer points to |
| --- | --- |
| May the system be down for a short time? When, and for how long? | Yes, at a regular time: one step in an outage. No, users in many time zones, or a duty that forbids outages: expand and contract |
| When a release goes wrong, how fast does it have to be undone? May anything entered since then be lost? | In minutes, with nothing lost: removals wait a release, so that a redeploy is enough. A restored backup is acceptable: one step stays possible |
| Who else uses this data: reports, spreadsheets, exports, imports, other companies? When can each of them change? | Each one gets a step of its own before the old form goes. The slowest one sets the length of the transition |
| What do the odd old values mean? | Only the owner, or someone who knows the data, can say. The question comes up while old rows are being filled, so find out now who answers it |
| When do people need the new feature? | It doesn't have to wait for the last step. It can open when the steps that it needs are done and a rollback can read its data |
| Do an old and a new release ever run side by side? | Yes: every state of the schema has to work for both. No: the plan gets shorter |
| How large are the tables, and how fast do they grow? | Size decides about batches and windows. It makes nothing safe: a migration that waits for a lock stalls a table with one row too |
| Which database is it? | PostgreSQL and SQLite can undo a failed migration as a whole. MySQL and Oracle leave it half done, and someone repairs it by hand |

The owner answers the first five. A developer answers the last three. Reports and spreadsheets often don't show in the code, so ask the owner which ones exist.

## What it costs

| | One step in an outage | Expand and contract |
| --- | --- | --- |
| Availability | An outage for every breaking change | No planned outage |
| Way back | Code and schema go back together, often from a backup | Redeploy the last release, at every step |
| Work | One migration in one release | Several releases for one change, each with its own check |
| Complexity | One form of each fact | Two forms of the same fact until the last step. Every write does a little more |
| Testing | One state of the schema | Every state, with two releases on each |
| Large tables | Fails when the change outgrows the window | Works, with old rows filled in batches |
| Access | No new paths | Triggers, views and copies need the same access rules as the tables |
| How it goes wrong | The outage runs long | The last step gets postponed forever. The schema is then harder to understand than either the old or the new one |

Working without downtime takes two things. Every state of the schema works for the releases that run, and no step blocks people for long. It isn't free of risk either. It swaps one short, announced outage for more steps, and each of them can go wrong while people work.

Two kinds of tools change how a step is carried out. They don't replace the choice above:

- **An online schema change tool** copies a table into its new shape while the table stays in use, and then swaps the two. It spares people a long lock during one large change. Old code that uses the old name still breaks.
- **A declarative tool** takes the schema that you want and works out the change. It can't tell a rename from a drop and an add, so let it write a migration that gets reviewed. One that needs a live connection doesn't suit software that is installed where the team can't reach it.

## How it shapes the parts

- **One part owns each table and is the only one that writes it.** Then a change has a known list of users. In a database that several applications share, every change needs the release plan of all of them, and a transition lasts as long as the slowest one.
- **Refer to a thing by its id, not by its name.** Names repeat and get changed. Packing the region into the name ("West: North depot") hides data in a text that every reader has to take apart.
- **Rows that share a rule share a table.** Two tables, one for each region, hide a clash between them, such as a driver with two routes at the same time. Add a column that says which group a row belongs to.
- **Reports read a view or an interface,** so that the table behind it can change.
- **The owning part reads and writes its table in one place.** Then writing two forms, or switching the reads, is one small change.
- **A flag separates "the schema is ready" from "people can use it".**
- **The schema stays inside one deployable until a split is really needed.** Between services, every schema change turns into a contract change between teams.

**While two forms exist, something keeps them in step.** Choose where:

| Where | Use it when | Price |
| --- | --- | --- |
| The code writes both forms (dual write) | Only your application writes the data | Covers only the writers that you own. It shows up in review and is easy to test |
| A trigger in the database (code that runs on every write) | Programs that you don't control write it too | Catches every writer. People forget that it is there, and it runs inside every write |
| A view under the old name or shape | The others only read | One more thing to remove at the end |

**Data contracts.** A data contract is the written, versioned agreement about data that one system makes and another one uses. Write one wherever data crosses to a system that you don't release yourself. It names:

- who makes the data, who uses it, and who owns the agreement: the person who answers for what depends on it
- each field: its meaning, its type, whether it is required, and what an absent value means
- the rules for the values: what is allowed, what counts as a duplicate, what holds between two fields
- how often it comes and by when, in which time zone
- its version

How to use it:

- Put in what the consumers rely on, and nothing else. The rest may change freely. A new consumer adds its own needs.
- Let consumers check what they rely on and ignore other fields. When they refuse everything that they don't know, the other side can't add anything.
- Send a new version to the other side before it takes effect. Before an optional field becomes required, agree on a time in which every row already carries it.
- Old data can stay around, such as messages in a queue or files in an archive. Then a new reader has to read every version that is still there, not only the last one.

Compatibility has a direction, and the direction decides who upgrades first:

| Change | New reader, old data | Old reader, new data | Upgrade first |
| --- | --- | --- | --- |
| Add an optional field that only adds detail | Works | Works, and ignores it | Either |
| Add an optional field that changes how an old one is read, such as `unit` beside `weight` | Works: absent means kilograms | No error, but pounds get read as kilograms | The reader |
| Remove a field | Works | Breaks when it relied on the field | The reader |
| Make an optional field required | Refuses old data | Works | The writer |
| Rename a field | Breaks | Breaks | Neither can. Send both names for a time: expand and contract |

A change that makes valid data invalid gets a new major version, and the rest a minor one. The number doesn't say who goes first. Write that beside it.

## Rules

Every change is one of four kinds. The kind decides when it can go out.

| Kind | Examples | Old writers | Old readers | When it can go out |
| --- | --- | --- | --- | --- |
| **Additive** | New table, optional column, column with a default, index | Work, as long as nothing new is required of them | Work. They don't see the new parts | Any time |
| **Tightening** | Required value, unique, check, foreign key, narrower type | Fail when they write what the new rule forbids | Work | When every writer obeys the rule and every existing row complies |
| **Relaxing** | Value no longer required or unique, wider type, new allowed value | Work | May meet what they don't expect: empty fields, duplicates, new codes | When every reader copes with what is newly allowed |
| **Destructive** | Drop, rename, change a type, split or merge tables | Fail | Fail | When nothing uses the old form any more: expand and contract |

1. **Every change to the database, schema or data, is a migration in version control with the code. Nobody changes a shared database by hand.** A migration is a script that takes a database from one known state to the next. Only then can every copy be brought to the same state.
2. **Automation applies migrations in order, exactly once, and the database records which ones have run.** A second run then does nothing, so every release can start one.
3. **Never edit a migration that has run anywhere permanent. Write a new one and roll forward.** Otherwise two databases with the same history differ.
4. **Every state of the schema works for every release that can meet it: the new one, the last one beside it, and the last one again after a rollback.** The way back is then a redeploy. A reverse migration can't bring back what was destroyed. A dropped column comes back empty.
5. **Each step either only adds, or waits until every program that it would break has gone.** A breaking change is safe when no single step breaks anyone.
6. **When old and new code can meet the same data, a breaking change goes through expand, migrate and contract. The old form goes last, when nothing uses it.** Expand: add the new form beside the old one. Migrate: write both, read the new one, then write only the new one. Contract: remove the old form. An outage lets the first two happen together. It doesn't let the removal come sooner, because the last release has to stay a way back.
7. **New kinds of data stay behind a flag until the release that a rollback returns to can read them.** Old code may run on the new schema and still misread the new rows.
8. **A backfill can run twice with the same result, catches what old code writes meanwhile, and is verified by value before anything relies on it.** A backfill brings existing rows into the new shape. This holds at any size. Batches, saved positions and pauses are only for large or busy tables.
9. **No migration waits long for a lock. It sets a short lock timeout and is tried again.** While it waits, every request behind it waits too. Building an index next to running work is the exception, because nobody queues behind it. It gets a much longer limit.
10. **Every transition has a last step and a date. The change stays open until that step has run.** Otherwise two forms of the same fact stay, and drift apart.
11. **A generated migration is a draft. Review and correct it before it runs.** A generator sees two schemas. It doesn't see what else is running.
12. **Each table has one owning part. Everyone else reads through an interface, a view or a contract.** Then it is known, and short, what a change can break.
13. **Data shared with another system has a versioned contract. The direction of its compatibility decides who upgrades first.** The other side ships on its own dates.
14. **Check the whole input before you change any data. When the check fails, keep the last good state.** Yesterday's data, complete, beats half of today's.
15. **Old rows keep their meaning. Only the owner decides to change it.** A migration must not rewrite history as a side effect.

Leave these to the developer: the tool, the style of the files, whether reverse migrations get written, and the format of a contract. The Open Data Contract Standard is one such format.

## Steps

1. **List everyone who reads or writes the data.** For each: what it uses, and when it changes. Include background jobs, reports, imports, exports, other applications, and the last release after a rollback.
2. **Give every change a line of its own, and a kind.** Most features turn out to hold one or two changes that need a plan. The rest can go out any time, or simply wait until the code that depends on the old rule has gone.
3. **Choose the route with the owner.** Put the outage and expand and contract side by side, with the number of releases and what can go wrong. Say which one you would take, and why.
4. **Lay out the windows of each breaking change.** Write one row for each release: the schema, what the code writes and reads, what runs beside it, the way back. Ask three things about every row, and count the release that a rollback returns to as running:
   - Does a program use a column that is gone?
   - Does a writer leave out a value that is now required?
   - Does a reader rely on a column that another running writer leaves empty?
5. **Settle what old rows become.** Write down the rule, what happens to values that match nothing, and who decides about those.
6. **Choose where the two forms are kept in step:** code, trigger or view.
7. **Set the order with other systems** from the direction of compatibility.
8. **Name the evidence before the work starts.** For example: no row without the new value, no row whose new value contradicts the old one, the same answer about last year before and after, and the last release's tests pass on the new schema. When a lot depends on the data, let the code read both forms for a while and report every difference, before the reads are switched.
9. **Say when it takes effect.** People get the new feature when the steps that it needs are verified, and the release that a rollback returns to can read the new data.
10. **Put the last step in the plan, with a date.**
11. **Write down what the code doesn't show, where the developer will read it:** which releases run side by side, which reports read the data, what odd values mean, and which step has to wait. A developer who sees only the code and the schema turns "rename the column" into one correct-looking migration.

## What to write in the design

| Where | What |
| --- | --- |
| HLD, once for the system | How stored data gets changed here: outage or not, how long a removal waits, and who decides what old data means. Also what would change the answer: releases during working hours, a second application that writes, tables that outgrow the window |
| SDD, or the HLD when there is none, for each breaking change | Before and after, the options with the smallest one among them, what happens to existing rows, the list of programs, the windows, the evidence, and when it takes effect |
| Design entry | What must stay true. "A parcel names its depot by id." "A depot's name is unique within its region." "Only this part writes parcels." "From release 3 until the code stops writing the name, name and id agree on every parcel." Its line "Details" says where the windows are, because the developer plans from them |
| Design ticket, for each step | Its row of the windows, who else uses the data, what odd old values mean, and what the step waits for |
| Data contract | The fields and promises, the version, and who upgrades first |

- An example for the HLD: "We change stored data in one step during the Sunday outage. A removal waits one release. We go over to expand and contract when releases move into working hours, when a second application writes this data, or when a change no longer fits the outage."
- The list of open transitions is the project manager's tickets for the removals. Each one says what changes, which step ends it, and the date. Look at them at every release.
- Name schema evolution in the design entry. The project manager copies it to the design ticket, and that opens the versions of the other roles.

Some schema changes are design changes, and others aren't:

| Change | Design change? | Why |
| --- | --- | --- |
| An index, or a restored constraint that the design already asks for | No | No promise changes |
| How something is identified, such as id instead of name | Yes | Other rules rest on it |
| A new version of a file or message for another system | Yes | Someone outside is affected |
| A value that every writer now has to give | Yes | It changes what others must send |
| An odd old value that gets mapped and keeps its meaning | No, but record who confirmed it | The meaning stays |
| Old rows that will mean something else | Yes, and the owner decides | It changes records |

Three questions settle the rest. Would a sentence in the design become false? Would someone who knows the design be surprised by the code? Would going back take coordinated work, or affect people outside the team? One yes makes it a design change.

Close the change when its last transition has ended, not when the feature opens.

## What to look for in a plan

| Look at | Send it back when |
| --- | --- |
| The programs that use the data | It lists only the code. Reports, jobs, imports or the last release after a rollback are missing |
| Each removal or rename | It ships in the same release that stops using the old form |
| Each required value or new constraint | It ships in the same release that starts to fill the value |
| Each relaxed rule | Nobody checked the readers. A lookup by name finds two rows once names may repeat |
| The backfill | It starts while old code still writes, and has no final pass. It guesses at values that match nothing. Or "the job finished" is the only check |
| The way back at each step | It is a reverse migration for a step that destroyed data |
| Locks | There is no lock timeout, or a full scan sits in the same transaction as a strict lock |
| Data migrations | They call today's application code. That code will be different when a new installation runs them |
| Shared files and messages | The order of upgrading is missing, or the import stores before it has checked |
| The last step | It has no date |
| The size of the plan | It takes five releases for a small table, and the owner accepts a night outage |

## Watch for

- **"Backward compatible" without a viewpoint.** For a database it means that old code works on the new schema. For messages it means that a new reader can read old data. Removing a field passes the second test and fails the first. Say who reads what, written by whom: "The last release can still store a parcel." That can be checked.
- **The reader that isn't in the code.** A report that someone runs by hand once a month breaks when the old column goes. Nobody thinks of it before that.
- **A relaxed rule that looks harmless.** Names that may repeat break every reader that finds a thing by its name.
- **New values are a change too.** The schema fits the last release, and its code still misreads a status that it has never met. Rule 7 is for that.
- **A promise that the database can't keep.** When a column moves into a table of its own, no column constraint can require that the second row exists. Say in the design who guarantees it.
- **Last year's numbers change.** When the same question about old data gets another answer after the change, the change altered records.
- **Open transitions pile up.** Count them before you start another one.

## Example

A parcel service stores the depot of each parcel by name. It takes over a second region that also has a depot called North. The name no longer says which depot is meant.

Parcels are used by the application (rolling deployment), by its label job, by a monthly report that reads the table directly, and by the last release after a rollback.

| Change | Kind | When |
| --- | --- | --- |
| Add regions. Every depot gets one, by default the first | Additive | Any time |
| A parcel names its depot by id, not by name | Destructive | Expand and contract, below |
| Depot names are unique per region, not overall | Relaxing | When no code and no report finds a depot by its name alone |
| Every new depot has to state its region | Tightening | Last, when every writer does |

Only one of the four needs a plan:

| Release | Schema | The code | Runs beside it | Way back |
| --- | --- | --- | --- | --- |
| 2 | Add the id, empty | Writes both, reads the name | Release 1, which writes only the name | Release 1 ignores the id |
| 2, when release 1 is gone | Fill the id on old rows, and verify | No change | Only release 2 | Run it again |
| 3 | Require the id. Let the name be empty | Writes both, reads the id | Release 2, which writes both | Release 2. Release 1 can't store parcels any more |
| 4 | Move the report to a view by id | Writes and reads only the id | Release 3, which reads the id | Release 3 |
| 5 | Drop the name | No change | Release 4, which ignores the name | Release 4. Older ones can't run any more |

Every parcel so far belongs to the first region. Forty of them say "Harbour". The owner confirms that this is the old spelling of the Harbor depot, and that gets written down.

The second region opens when names are unique per region, and when the release that a rollback returns to finds depots by id.

With a night outage, three releases are enough:

1. Add, fill and verify while nothing old is running. The code writes both and reads the id.
2. Move the report first, because new parcels get no name from here on. Run the backfill again, in case the first release was rolled back. Require the id, let the name be empty, and stop writing it.
3. Drop the name.

## Done when

- Every program that uses the data is on the list, with the moment it moves.
- Every change has a kind. Each breaking one has its windows, with a way back for each.
- The owner chose between the outage and the longer route, and knows what each one costs.
- It is settled what old rows become, and who answers for the odd values.
- Every transition has its last step and its date.
- The evidence and the moment that it takes effect are written down.

## Then open

- `cache/data/data_modeling.md`: the new shape itself is still open
- `subjects/changing_what_exists.md`: the change reaches further than the data
- `cache/contracts/contract_first.md`: an API or a message format changes. The same three phases work there
- `cache/deployment/modular_monolith.md`: several parts write the same tables, and each table needs one owner
- `cache/storage/event_sourcing.md`: the data is a store of events
- `cache/data/copies_that_meet_again.md`: devices save without a connection, and come back with an old form
- `cache/describing/design_models_and_patches.md`: a sentence in the design becomes false
- `cache/describing/decision_records.md`: write down which route was chosen, and why
- `cache/practices/which_one_fits_release_frequency_and_control.md`: how often to release is still open
