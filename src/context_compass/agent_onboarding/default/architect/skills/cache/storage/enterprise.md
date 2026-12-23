# Enterprise application patterns: design version

Purpose
- Decide where the rules, the operations and the storage work of a part belong, with the smallest design that keeps its promises.

Use it when
- A part keeps data and decides about it, and the design has to say who owns those decisions.
- A plan, a ticket or the owner names Transaction Script, Domain Model, Table Module, Service Layer, Active Record, Data Mapper, Repository, Unit of Work, Identity Map or Lazy Load.
- The objects and the tables want different shapes.
- The same rule sits in several paths, or two paths give different answers.
- Several kinds of callers need the same operation with the same follow-up.

## Don't use it when
- One caller runs a few checks and one write. One procedure with a guarded write is the plain way, and it is enough. A guarded write is a save that refuses a conflicting change, through a constraint, a condition in the statement, or a lock that's held from the read to the save.
- The worry is that two people take the same thing. None of these patterns prevents that. The guarded write does.
- The question is one application or several. The patterns fit both. What changes is how a write that crosses two stores can be kept whole.

## Ask first
Choose for each operation, not for the whole system. Ask the owner about callers, results and refusals in everyday words. Ask the developer for the rest.

| Ask | The small answer | The bigger one, and when |
| --- | --- | --- |
| Owner: who can ask for this, and what has to follow? | A function, for one caller and one effect | **Service Layer**, when several kinds of callers need it, or several effects belong together |
| Owner: which decisions have to come out the same, whoever asks? | **Transaction Script**: one procedure, with a helper for a small common part | **Domain Model**, when rules about states, types and resources combine across several operations |
| Owner: do people work on a list of rows? | A direct query, when they only look at it | **Table Module**, when several decisions apply to the same rows |
| Code: which shapes have to change apart? Look at past changes of the tables | **Active Record**, for rules about one row | **Data Mapper**, when the model has another structure, or has to stay independent for good |
| Code: do callers rebuild the same selection? | One finder, which is a query with a name | **Repository**, when many real queries ask for the same objects |
| Code: does one operation change several objects? | One short transaction, with its statements written out | **Unit of Work**, when tracking and ordering the changes becomes work of its own |
| Code: can one object arrive by two paths in the same operation? | Load it once and pass it along | **Identity Map**, when several paths keep needing the same editable object |
| Code: how often does a path need the related data? | Select the known fields, or load them in one batch when most rows need them | **Lazy Load**, when a path rarely needs them |

Ask the owner two more things, whatever the pattern:
- What does the second person hear, when two want the same thing? The answer is a promise, and the guarded write keeps it. `cache/storage/two_changes_at_once.md` has the four answers to choose from.
- Who may see or change what, and what has to be logged? A small procedure has to do this just like a rich model.

## What it costs
The price is always the same kind: more names, more translation, and more state to learn and test. It pays when the pattern has real work to do. More layers add no capacity on their own. A narrow query fetches just what a screen needs. Measure on the real path.

| Pattern | What you pay | Not worth it for |
| --- | --- | --- |
| Transaction Script | Pieces of the rules get copied as they grow | Rules that combine across several operations |
| Domain Model | More classes, and conversions for tools that expect rows | A few checks that one function shows more clearly |
| Table Module | Relations, and rules that differ by type, are hard to express | Rows that are only shown, or one workflow that a few functions can serve |
| Service Layer | One more boundary, and results to keep agreed with every caller | One kind of caller with a simple answer |
| Active Record | The class follows the table, so a new layout changes both | Tables that change on their own, or many relations |
| Data Mapper | A layer that translates both ways, and can lose a fact on the way | One table-shaped object with a few stable rules |
| Repository | A meaning for each query, to be tested on the real database | One consumer with one question, or one repository for each table |
| Unit of Work | Tracking, and errors that only show up at the write | A few writes that are known in advance |
| Identity Map | A scope, a key, and rules for refresh, removal and rollback | One object that can be loaded once and passed along |
| Lazy Load | Hidden reads, late failures, and one query for each row when a list touches it | Data that the path always uses |

## How it shapes the parts
The patterns answer five separate questions: who owns the rules, what callers can ask for, how objects become records, how objects are found, and how one operation keeps its changes together. You can change one answer and keep the others. A Service Layer can call a procedure for one operation and a Domain Model for the next. A list can come from a direct query while changes go through the model.

Four of them change what others can rely on: Service Layer, Repository, Unit of Work and Lazy Load. Settle those with the most care.

| Pattern | What it settles | Does it change a promise? | What stays free for the developer |
| --- | --- | --- | --- |
| Transaction Script | One procedure owns a request | No | Helpers, row-shaped objects, a boundary above it |
| Domain Model | Objects own the decisions of this part | No | How the objects are stored, if you leave that open |
| Table Module | One module owns the rules for a set of rows | No | How long an instance lives within its request, how rows are fetched, how many are loaded |
| Service Layer | Callers meet at named operations | **Yes.** The operations and their results are what callers rely on | Framework, class layout, how the transaction is made |
| Active Record | One object holds the rules and the storage of a row | No. But a new table layout becomes a change to the rules | Where the finders live, how the transaction is opened |
| Data Mapper | The model and the tables change apart | Inside only: the rules survive a new layout, and broken data gets an agreed treatment | Hand-written code or metadata, queries, transactions |
| Repository | One place answers the questions about a set of objects | **Yes.** What a question means, when it sees a change, and when a change is durable | The query and the store behind it |
| Unit of Work | One owner for all changes of an operation | **Yes.** What is saved together, and what the caller hears on a conflict | How changes are found, the mapper, the transaction mechanism |
| Identity Map | One stored thing is one editable object | Only inside one operation | Where the map lives |
| Lazy Load | Related data is read on first use, within a stated lifetime | **Yes.** A read can fail or be refused later than the call that returned the object | The form, the query, the batching |

## Rules
The developer builds by the same rules, in the same words.

For every pattern:
- A check before the write is only a preview. The write itself refuses the conflict. Why: two requests can read the same state before either of them saves.
- Each rule has one owner, and every path that writes the data goes through it. Why: imports, jobs and support scripts write as well.
- Settle a rule that exists twice as soon as its meaning is clear. Why: two copies can already disagree. A general tool can wait for a third real use, which shows what the uses have in common.

For one pattern:
- **Transaction Script.** One procedure owns the whole request, from its input to its result. Callers with the same intent call the same procedure. Why: the order of checks and writes stays visible, and a new policy lands in one place.
- **Domain Model.** Each decision lives on the object that has the facts for it. Nothing changes a protected field except a supported operation. Why: every caller gets the same answer, an import included.
- **Table Module.** The module decides. The gateway only reads and writes rows. An instance that holds rows belongs to one request. Why: callers who use the gateway alone skip the rules, and shared rows carry one caller's changes to the next.
- **Service Layer.** Each operation is named after what the caller wants, and lists every result the caller can get. The layer coordinates. The rules stay in the component behind it. When the design promises several effects together, they commit in one transaction. Why: callers build on the results, a second copy of a rule drifts away, and a failure can come between two writes.
- **Active Record.** A rule belongs on the record only when that one row has all the facts for it. `save` writes the row. The operation that called it commits. Why: a record sees one row, and doesn't know what else has to change.
- **Data Mapper.** The model knows nothing about tables, columns or the mapper. One storage path writes each kind of editable object. A missing row is never read as a stored "no". Why: only then can both sides change apart, without losing a fact.
- **Repository.** A query is named after the question it answers, in the words of the domain, and returns domain objects. Say for each operation when a query sees the change, and when the change is durable. Why: callers trust the name, and "added" can mean saved now or saved later.
- **Unit of Work.** One owner tracks the changes, orders the writes and handles the conflict. Nothing inside the operation saves or commits on its own. On a conflict, drop the attempt and decide again on fresh facts. No transaction stays open while a person decides. An effect outside the database is never part of the commit. Record it as work to do in the same transaction. Why: a rollback can't take back an inner commit or a message that is already out.
- **Identity Map.** Every path that hands out an editable object asks the map first. The map ends with the request or the unit of work that it serves. Why: one path that builds its own object loses an edit, and a map that lives longer shares unsaved edits.
- **Lazy Load.** "Not loaded" and "loaded and empty" are different values. A deferred read happens while its session is open, checks access, and can report a failure. A path that uses the data for most rows loads it in one batch. Why: the read comes later, from another place, and once for each row.

## Steps
1. Write down the operation and its promises: who asks, every result, and what is saved together.
2. Find where it hurts: the rule, the operation that callers share, or the way to the data. Name a pattern only after that.
3. Check the plain way against every promise: one procedure with a guarded write.
4. Add a pattern only for a difficulty that you can point at, such as a copied rule, a caller that skips a step, or a table change that broke a rule. Leave the rest for later. That works only while the design stays easy to change.
5. Compare only designs that keep the same promises. One that stops at the preview isn't cheaper. It promises less.
6. Check the combination against "Watch for".
7. Show the owner your proposal beside the plain way, as consequences: who hears what, what can go wrong, and what a later change costs.

## What to write in the design
- **In the design entry:** the pattern, what it covers, and what must stay true. No files and no classes. The project manager copies the pattern names to the design ticket. The developer has a skill for each of the ten, and the name on the ticket opens it.
- **In the HLD or the SDD:** the reason, the smaller way that you turned down, and what would turn the choice around, such as more rules that combine or a measured query problem.
- **Left open:** what the last column of the table in "How it shapes the parts" leaves free. Don't fix it without a reason.

Words that a design entry can use:
- Service Layer: "Every caller cancels through one operation. It answers: canceled, already canceled, changed since you saw it, unknown, refused. The status, the stock and the refund task are saved together."
- Data Mapper: "The rules don't depend on how a delivery is stored. A delivery with a missing answer is reported, never guessed."
- Repository: "One question tells which trips hold a van in a period. It doesn't see trips that aren't saved yet."
- Unit of Work: "All changes of a stock move are saved together, or none. A conflict is decided again on fresh facts."
- Lazy Load: "The list never reads the scan history. It is read when somebody opens a parcel, while that request is still running, with its own access check."

## What to look for in a plan
Whatever pattern it names, the plan shows:
- each promise of the design, with the code path that keeps it
- every path that writes this data, with imports, jobs and support scripts
- the write that refuses a conflict, and what the caller then hears
- a test that fails when the rule is skipped, and a race between two real connections
- what the code does. A class called Repository proves nothing by its name

| Pattern | Ask |
| --- | --- |
| Transaction Script | Which other procedures answer the same question? |
| Domain Model | Which decisions stay outside the model, and why? Who can still set the fields? |
| Table Module | Which rows are in the set? Who else gets the raw rows? |
| Service Layer | What does a caller get for a late, a repeated and an unknown request? What is left to a worker? |
| Active Record | Which rules need more than this row? Who commits when two records change? |
| Data Mapper | What happens to a missing row, an old row and a stored "no"? What else writes these tables? |
| Repository | Which callers share the question? Does it see unsaved changes? Is it tested on the real database? |
| Unit of Work | Who commits? Can anything inside save by itself? What happens after a conflict? |
| Identity Map | What is the key? When does the map end? Which read path doesn't ask it? |
| Lazy Load | How many queries does the ordinary list send? Is the session open, and access checked, at the first use? |

A plan can bring a pattern that the design doesn't name. If it changes no promise, it is the developer's choice, and you only check that it has real work to do. If it changes a promise, settle the promise first and write it in the design.

## Watch for
- **Two writers for the same data.** An Active Record beside a Data Mapper, or a screen that uses the gateway without the module. They read states differently, or undo each other's edits.
- **A layer that repeats the rules behind it.** Then the policy exists twice.
- **A second commit inside a unit of work.** A repository commits on its own, or a save opens another unit.
- **A list that walks the editable objects.** It sends one query after another. Give the list a direct query.
- **A lazy object that leaves its operation.** Its session is closed at the first use.
- **A question asked in the middle of an edit.** The database answers from what is stored. Say whether the answer has to include unsaved changes.
- **An independent model with a tool that puts storage into it.** One of the two has to go. An Active Record can stay, if it is kept behind the storage adapter.
- **A pattern that has lost its work.** A model without decisions, a repository with one question, a layer that only passes calls on. Take it out, after a check that the results stay the same.

## Example
A shop takes returns on its website and at the service desk. The item goes back into stock, and the customer gets the money back.

- Two kinds of callers and two effects: one operation for both, a Service Layer. Its results are accepted, already accepted, changed since you saw it, unknown, too late and already used.
- The rule is short: within 30 days, and unused. A procedure is enough, so there is no Domain Model.
- The writes are known: the return, the stock and the refund task. One transaction with three statements, so there is no Unit of Work.
- The desk's list shows four columns. A direct query, so there is no Repository and no Lazy Load.
- Paying the money back happens later. The transaction records it as work to do, and a worker reports the result.
- What would turn it around: exchanges, repairs and part returns arrive, and share rules about the state of an item. Then a Domain Model owns those rules. The operation and its results stay as they are.

## Done when
- Every operation has its results, its refusals, and what is saved together.
- Every rule has one owner, and you can name each path that writes its data.
- Every pattern in the design answers a difficulty that you can point at, with the smaller way beside it.
- The design entry says what must stay true, and names no file and no class.

## Then open
- `cache/domain/which_one_fits_structuring_business_logic.md`: the choice is between a procedure, objects and pure functions.
- `cache/storage/which_one_fits_separate_reads_and_writes.md`: screens and rules want different models.
- `cache/storage/which_one_fits_keeping_logic_pure.md`: decisions have to be repeatable without storage.
- `cache/dependencies/hexagonal.md`: the model has to stay independent of storage and tools.
- `cache/domain/domain_driven.md`: the model needs an agreed language and clear boundaries.
- `subjects/rules_that_must_never_break.md`: you design the guarded write.
- `subjects/work_in_the_background.md`: the follow-up goes to a worker.
