# Data-oriented design: design version

Purpose
- Decide where data should be shaped by how it is used, where rules should shape it instead, and when no special layout is needed at all.

Use it when
- The same simple work runs over many rows: a report, an import, a batch job, a busy screen, a cache or a simulation.
- A target for time or memory is missed, or will be missed as the data grows.
- Someone proposes a summary table, an in-memory index, packed columns or another "faster" layout. For a cache, open `cache/storage/stored_answers.md`.
- An operation reads protected fields that it doesn't need.
- The owner names data-oriented design, or an entity component system (a framework that keeps each kind of data in arrays and runs each step over whole arrays).

## Don't use it when

- The work handles one row at a time under many rules, such as accepting an order or approving a refund. Design that around the rules. Batches and columns gain nothing there.
- The target is met already. "No special layout is needed" is a complete result.
- Nobody has agreed on a target. Get one first, from the person who waits for the result.
- The time goes into waiting for another service, a disk or a person. A better layout shortens the wrong part.
- Rows appear, disappear or change shape all the time. A packed layout makes reads cheap and those changes expensive.
- Nobody will measure again later. The decision goes stale, and nothing shows it.

Only the first of these rules out all of it. The others rule out a special layout. Asking which fields an operation needs, and writing batch jobs as transforms, pay at any size.

**The plain way** is records that are loaded and saved through a data layer, with queries that read only the columns they need. For most business software it is enough. At a few hundred rows per run, every reasonable layout is fast.

"Data-driven" and "data-first" often mean something else. Ask which one is meant:

| They mean | Then open |
| --- | --- |
| Which facts exist, how they are identified and how they relate | `cache/data/data_modeling.md` |
| A program whose structure follows the structure of its input and output | `cache/data/data_centered.md` |
| Parts that work together through one shared store | `cache/communication/which_one_fits_integrating_parts_of_a_system.md` |
| Simple screens that create, read, update and delete records | `cache/domain/which_one_fits_modelling_a_crud_application.md` |

## Ask first

| Ask | What the answer points to |
| --- | --- |
| How long may it take, for whom, and up to which amount of data? Is that missed today? | No figure: agree on one before anything else. Met: stop, and take the simplest design. Missed: find out where the time goes |
| How many rows does each run read, and how often does it run? | One or a few rows: rules and a plain design. Many rows: a transform (code that turns one table into another). A yardstick for columns: one database engine uses them only when it expects to read more than about a thousand rows |
| Which fields does it need? | A few of many: read only those, or count in the database. Nearly all: keep the record together |
| What grows without a limit? | History, logs, and the reports over them. The answer will change there first. Data that is bounded by a day can stay plain |
| Is there a peak or a season? | Look at each one by itself. An average hides the peak, and the target is usually about the peak |
| How often do rows appear, disappear or change shape? | Often: test a packed layout against that load before you choose it |
| Which fields are protected, and who may see them? | Keep them out of the busy table, and out of every copy whose readers don't need them |
| What does it run on? | A language that controls memory gets speed from a layout. Python gets memory from it, and speed only from work on whole columns or in the database |
| Who measures again, and when? | Nobody: choose the plain design |

The owner answers the first, the peaks and the protected fields. Logs or a developer give the counts.

**When the config locks this method,** every part has its list of operations and its fields by group, with the figures, and the ten rules hold. A special layout isn't part of the lock. "None is needed" is still an answer, with the figures that show it. Where a part is mostly rules about one row at a time, say once that the method fits badly, with the reason, and let the owner decide.

## What it costs

| | Shaped by use (data-oriented) | Shaped by the thing (objects, or simple records) |
| --- | --- | --- |
| Speed and memory | Much better where many rows move. No visible difference at small scale | Enough for most business work. The cost shows when whole records get loaded for one field |
| Change | Each transform changes by itself. Copies can fall out of step, and someone has to know which step needs which data | Data and its rules sit together. They are harder to split when the data changes |
| Rules | A rule can end up spread over tables and transforms | The rule has one home and a guard |
| Tests | Table in, table out. Old and new can be compared directly | Rules on one object are easy to test. Objects with many helpers need more setup |
| Privacy | Declared columns limit what each step sees. Every copy spreads data | Loading whole records takes protected fields along |
| Upkeep | Measuring, figures with dates, reopened decisions | Little, and most people know it |
| Speed of delivery | Fast for batch jobs and reports. Slow as a habit everywhere | Fast for features with many rules and little data |

Its gains belong to one load and one kind of hardware. Both change.

## How it shapes the parts

It pays most where the same simple step runs over many items, and least where many different rules run over a few. **Take as much of it as the facts support:**

| How much | When |
| --- | --- |
| Only the questions: which fields, how many rows, how often | Always worth it where data is large, growing or protected |
| Batch jobs, imports and reports written as transforms | At any size. It buys reruns, simple tests and fewer fields read, not speed |
| A special layout for one busy operation | A target is missed, and a measurement shows that moving many rows is the cause |
| The whole part as tables and transforms | Nearly all its work is the same simple step over many items, as in a simulation, a cache or an analytics engine |

- **Sort the operations by how many rows they see.** One row at a time goes with the rules, in the part that owns them. A batch at a time becomes a transform. Both can work on the same tables.
- **Run a transform where the data lives.** Counting in the database returns a few rows, where loading returns them all. This often saves more than any layout.
- **Let a batch job replace its output in one step.** Then it can run again after a failure. A job that edits rows in place can stop half way and leave a mixture.
- **Keep a table of what is done, or of what needs work, instead of a flag on every row.** After an outage, the next run finds what is missing by itself.
- **Say for every table whether it is an authority or derived.** An authority holds facts that exist nowhere else. Test: could you throw the table away and rebuild it from the authority alone? A count of late parcels passes, so it is derived. A list of notices sent fails, because the parcels can't tell you what went out. It is an authority, and needs a backup like one.
- **Give other parts ids, never positions.** A packed table moves its rows. Don't give callers write access to packed columns either, because that goes around the checks of the part that owns them.
- **Design for the inputs that are most likely.** Find out what those are, and keep the design simple enough to replace. Add a special case when it really turns up.
- **The rule wins over the layout.** When a rule has to see several fields together at the moment of change, don't split them.

**It combines with other methods, and each keeps its own question:**

| With | How they share the work |
| --- | --- |
| A domain model, or objects with responsibilities | The model keeps the rules and the work on single rows. Transforms do the bulk work on the same data, behind the same owning part |
| Functional design | A transform is a pure function from tables to tables. They clash when a step reuses a buffer in place while someone still reads it |
| Component-based design | Components that hand out references into their data clash with packed tables, which move rows. Hand out ids |
| Event-driven design | Events can be collected and handled in batches. They also say when a derived table has to be refreshed |
| CQRS and event sourcing | A read model is a derived table. With event sourcing, the log is the authority |

**Group the fields by use.** Make a table with the fields down and the operations across. Mark R where an operation reads a field, and W where it changes it on an existing row. Then apply these tests in order:

| Group | Test | Where it goes |
| --- | --- | --- |
| Hot | More than half of the operations read it, or it changes on most rows after they are created | The compact table that the busy operations read |
| Warm | Not hot, and at least two operations read it | With the hot fields, until a measurement shows that the busy operations pay for it |
| Cold | One operation reads it, or none, and it changes on few rows | Apart, above all when it is large or protected |

Two values that only mean something together, such as a start and an end, stay together. They go where the busier one goes.

## Rules

1. **Every layout decision names the operations it serves, the workload it was chosen for, and the measurement behind it.** Without them, nobody can check it or reopen it.
2. **The meaning stays fixed while the layout changes. Old and new give the same answers on the same data.** This holds for a migration to a new layout too.
3. **Data and transforms stay apart. Each transform declares the columns it reads and the table it makes.** Someone has to know which step needs which data. The declaration is that knowledge.
4. **Each fact has one authoritative home. Every copy that the application keeps is derived, and has an authority, a refresh rule, a rebuild and a probe.** The refresh rule says when it is updated and by whom. The rebuild makes it again from the authority. The probe rebuilds it and compares. An index that the database updates in the same transaction as its table needs none of this.
5. **A copy may guard a rule that must never break only when it changes in the same transaction as its authority, or when the check is repeated against the authority at commit.** Otherwise the guard asks the authority itself.
6. **Identity is not position. A reference that has to survive a change uses a stable id.** A stored position keeps working after the row has moved. It just points at something else.
7. **Order that matters is stored as a value, not as a position.** For example, the time at which each customer joined a waiting list.
8. **Keep together what is used together. Split only for a measured access pattern.** An access pattern is which fields an operation reads and writes, in what order, for how many rows and how often.
9. **Each operation reads only what it needs.** This serves speed where data is large, and privacy at any size.
10. **A claim of improvement carries its measurement: the operation, the workload, the unit, the layer and the spread of the runs.** The layer is where it was measured: one step in isolation, or the whole system.

Leave the rest to the developer: the containers, batch sizes, sort orders, objects at the edges, and indexes that the database keeps.

## Steps

1. **List the operations.** For each: runs per period, rows per run, fields read and fields written. Take the figures from logs, or estimate them with the owner, and mark which is which.
   - Choose a period that fits the work: a day for a business system, a run for a batch job, a frame for a game.
   - Count the rows in every table that the operation reads.
   - List a step that repeats many times inside one run as an operation of its own. It can be the busiest reader, and nobody ever names it.
2. **Read four things off the list.** Multiply runs by rows.
   - Which operation reads most? It is often not the one that people talk about.
   - Is even that one small?
   - Which fields are hot, which are cold, and which are protected?
   - What grows without a limit?
3. **Agree on the target.** Write down who waits, for what, how long is acceptable, for how much data, on which hardware, and what must not be read. Leave the solution out of it.
4. **Have a developer measure what exists,** several times, with the amount of data that the target names.
5. **List the candidates from small to large:** change nothing, read fewer columns, add a database index, do the work in the database, change the layout, keep a derived table. A derived table is right when results are read far more often than the data changes, or when there is too much history to scan.
6. **Ask for a prediction for each candidate before anyone runs it.** Afterward, every result looks expected.
7. **Choose the simplest candidate that gives the same answers and meets the target.** Then stop.
8. **Write the decision down** with the load that it was made for, the load where it loses, and what reopens it.
9. **Set a date for the next measurement.** This kind of design goes out of date while the code stays the same. A check can compare the live figures with the range that a decision was made for, and report when one is outside. A missing figure counts as outside.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | Which parts are shaped by use, which aren't, and the targets |
| SDD of the part, or the HLD when there is none | The operations, with every figure marked as estimated or measured, and dated. The fields by group. The transforms, the authorities and derived tables, and the decisions. Open questions, each with an owner |
| Design entry | What must stay true, with the target and the load that it holds for. "The late report is ready within 3 seconds, with up to 3 million parcels." "The late report reads status, depot and due date, and nothing else." "The import replaces the whole route table, and can run again." "The late count is derived from the parcels, and nothing is decided by it." Its line "Details" says where the rest is, because the developer builds from it |

- **For each transform:** its input tables and columns, its output table and what one row of it stands for, whether it replaces or changes that table, and whether a rerun gives the same result.
- **For each derived table:** its authority, refresh rule, rebuild and probe.
- **For each layout decision:** the operations, the measurement, the workload envelope (the range of load that it was made for), the counter-workload (the load where it loses), and what reopens it.

Name data-oriented design in the design entry. The project manager copies it to the design ticket, and that opens the versions of the other roles.

Some changes are design changes, and others aren't:

| Change | Design change? | Why |
| --- | --- | --- |
| A faster inner loop with the same inputs, outputs and answers | No | Every promise holds |
| Another layout inside the load that a decision was made for | No, but update its measurements | The decision stands |
| An index that the database keeps in the same transaction | No | No code path can forget it |
| A new or changed target | Yes | The design has to reach something else |
| A copy that the application keeps | Yes | Something new has to be kept in step, rebuilt and checked |
| A transform that starts to read a protected field | Yes | Someone new sees protected data |
| Reversing or narrowing a recorded decision | Yes, a small one | A sentence in the design becomes false |
| A new shape of the data, such as a second location | Yes | The operations, the groups and the loads all change |

## What to look for in a plan

| Look at | Send it back when |
| --- | --- |
| The target | The piece is about speed and names no target, or the target is met already |
| The cause | No measurement shows that the time goes into reading or moving many rows |
| The answers | No test shows that old and new agree on the same data |
| The figures | There is one run, or no spread, or a test in isolation stands in for the whole system |
| The simpler ways | Reading fewer columns, a database index, or doing the work in the database wasn't tried first |
| Each new copy | Its authority, refresh rule, rebuild or probe is missing. Or it guards a rule that must never break without rule 5 |
| References | A row number is kept and used later, and nothing notices when its row was reused |
| Fields | It reads, caches or copies a field that no one uses there, above all a protected one |
| Splits | Two values that are always used together end up apart |
| Rows that come and go | A packed layout meets constant inserts and deletes, and nobody tested that load |
| The language | Python code that still visits every value is expected to get faster from columns |

## Watch for

- **A speed claim without its layer.** Ask: faster at what, measured where? One step can get 20 times faster in isolation, and the whole query 2 to 4 times, because the rest of the work stays. The same goes for memory. An entry can shrink by more than half, and the process by less, because it holds other things too.
- **A figure from another situation.** Generated data with another mix, a warm cache or other hardware can all flatter a new layout. Have it measured on your own load.
- **Bytes presented as time.** Reading a third of the bytes doesn't make it three times faster.
- **Work that was dropped.** A result can look faster because some work was skipped, refused or put off.
- **Several changes at once.** Then nobody knows which one helped.
- **Rules that creep into transforms.** When a batch job collects more and more rules, move them to the part that owns them.
- **A new case without a value.** A parcel without a depot needs its own value for "none". A zero would look like a real depot. The meaning of the field changes, and every transform that reads it has to handle that, so it is a design change.
- **A fact that hides in a number.** "Depots 1 to 8 are in the west" is a rule that the data doesn't show. It breaks when a depot gets a new number. Store the region.
- **A framework in place of the questions.** Adopting a "data-oriented" package without a list of your own operations skips the method.
- **Late or repeated events.** When events refresh a derived table, neither may corrupt it.

## Example

A parcel service handles 2,000 parcels a day, 300 days a year. The owner wants a weekly report of late parcels for each of the eight depots.

| Operation | Runs a day | Rows per run | Fields it reads |
| --- | --- | --- | --- |
| Hand a parcel over | 8,000 | 1 | status, depot |
| Show customers their parcel | 5,000 | 1 | status, depot, due date |
| Depot screen, every 30 seconds | 11,520 | 250 | status, depot, due date, size |
| Plan the routes at night | 1 | 2,000 | status, depot, size, address |
| Late report | Once a week | Every parcel: 600,000 after a year | status, depot, due date |

- The depot screen reads the most by far, 2.9 million rows a day. That is still only about 70 rows a second, so it needs nothing special.
- Status, depot and due date are hot. Size is warm. The address is cold and protected, so it goes into a table of its own.
- Only the report grows without a limit.

**Target, agreed with the owner:** ready within 3 seconds, on the current server, with five years of parcels, without reading addresses.

| Candidate | Measured with 3 million rows | Verdict |
| --- | --- | --- |
| A. Load whole parcels and count | 5.0 to 5.9 seconds | Misses the target, and reads every address |
| B. Read the three columns | 1.4 to 1.9 seconds | Meets it |
| C. Count in the database | 0.9 to 1.4 seconds | Meets it with the most room and the least code. Chosen |
| D. Keep a count for each depot | Not built | One more copy that every handover has to keep in step. Not needed |

- **Made for:** up to 5,000 parcels a day and 3 million rows, asked for a few times a day at most.
- **Loses when:** many people open it at the same time, all day. That would favor D.
- **Reopen when:** the rows pass 3 million, the report moves to a screen that refreshes by itself, it takes more than 2 seconds on the live system, or nobody has measured it for three months.

## Done when

- Every operation on data that is large, growing or protected has its runs, rows and fields, marked as estimated or measured.
- The target is agreed on, with the amount of data that it holds for.
- It is written down which parts are shaped by rules, which by use, and why.
- Every table is an authority, or is derived and has its four parts.
- The simplest candidate that meets the target was chosen, and it gives the same answers.
- The decision says which load it was made for and what reopens it. The next measurement has a date.
- Or the list shows that no special layout is needed. That is done too.

## Then open

- `cache/data/which_one_fits_designing_around_data.md`: it isn't clear yet which way of designing around data fits
- `cache/risk/attribute_driven.md`: it isn't clear yet whether speed or memory should drive the design at all
- `cache/judging/quality_scenarios.md`: write the target so that it can be checked
- `cache/domain/domain_driven.md`: the part turns out to be about rules and meanings
- `cache/data/functional.md`: the transforms should have no side effects
- `cache/storage/cqrs.md`: one screen needs a read model of its own, which is a derived table
- `cache/processing/pipes_and_filters.md`: transforms form a chain across parts
- `cache/data/schema_evolution.md`: stored data has to move to the new layout
- `cache/describing/decision_records.md`: write the decision down with its load
