# Modular monolith: design version

Purpose
- Cut one application into modules by business work, so that every rule and every fact belongs to one module while everything still ships as one release.

Use it when
- One team ships one application, and its business areas have their own rules and change for their own reasons.
- Some rules span those areas and must hold at once, so one database transaction has to cover them.
- The same rule lives in several places, such as a screen, a link in an email and a nightly job, and nobody can say which one is right.
- The boundaries between the areas still move. Inside one application they are cheap to move.
- One module asks for its own release, and you have to decide whether it leaves.
- The owner names this style, or the config locks it.

## Don't use it when

- **The system is small and simple.** Take an internal tool with one maintainer, one screen and a model that rarely changes. A plain monolith serves it better: one function for the key rule, a database constraint behind it, and a durable queue for slow work. Come back when several people change the same code for different business reasons.
- **A part needs something that modules can't give.** All modules share one release, one crash and one database. A part with a proven need for its own release, runtime or failure boundary may have to be a service.
- **A requirement asks for isolation.** A module isn't a security boundary. Code in the same process can reach whatever the process can reach.

## Ask first

| Ask | What the answer decides |
| --- | --- |
| "Show me a normal case, and one that went wrong. Who decides each result?" | The decisions, who makes them, and the words that people use |
| "What has to be true at the moment when the customer gets an answer? What may follow a little later?" | The first belongs in one transaction. The second follows as a saved job or an event |
| "Who else changes this data? Think of imports, nightly jobs, scripts and support." | Everyone on this list has to go through the module that owns the data |
| "Which changes do you already expect?" | Try each cut on them. A good cut keeps most changes inside one module |
| "What makes a release slow today?" | Manual steps and slow checks: automate them. Unrelated work that still blocks one part after that: a sign for a service |
| "Is there heavy work in the background, or heavy reading?" | Heavy work: a worker process from the same release. Heavy reading that may lag: a read-only copy |
| "Must anything be kept apart? Would separate access rights be enough?" | Enough: modules with narrow database roles. Not enough: a service with its own store |
| "Which data is sensitive? Must every access to it be recorded?" | One module hands it out, for a stated purpose, and records the access before it happens |

## What it costs

- **Against a plain monolith:** a module map, interfaces, a dependency check in the build, database roles and more tests. The first release takes a little more work.
- **Shared fate:** a crash or a memory leak in one module stops them all. Timeouts and worker processes limit the damage. They don't remove it.
- **Upkeep:** a boundary holds only as long as something checks it.
- **Response time:** a local call costs almost nothing. A page that asks five modules one after the other can still be slow, and so can one busy database behind all of them.
- **Two versions for a while:** in a rolling deployment, new copies replace old ones step by step, and both use the same database. Both have to understand what is stored.

In return you keep one transaction for coupled rules, one thing to deploy and watch, and boundaries that you can still move. That pays even if no module ever becomes a service.

## How it shapes the parts

**A module covers business work.** The owner recognizes its purpose. It makes certain decisions, it alone changes certain facts, it offers certain operations, and it may use certain other modules. "Promise a unit to an order" is business work. "Access the database" is a kind of code. When all the rules sit in one package and all the database code in another, every business change crosses both. Layers are fine inside a module.

**A word with two meanings points to two modules.** To the catalog, "available" means that the shop sells the item. To the warehouse, it means that a unit can still be promised.

**Compare every split with a merged module.**

| What you see | What to do |
| --- | --- |
| Two parts change together, because one decision is being redefined | Put that decision in one module |
| Two parts change together, because one of them reads the other's private status | Keep them apart, and fix the interface |
| Most operations need both to commit together, and the same person sets both rules | Merge them. This saves an interface and a shared transaction |
| Each has its own rules, and they change at different times | Split them. Decide what happens when a change in one would break a promise of the other |
| A part has no rules of its own yet | Leave it inside the other one until it does |
| The cut follows places or tables | Look for what spans them. One stock that serves two shops needs one module |

**Decide five boundaries, one at a time.** A drawing with one box hides them. One repository or one database settles none of them.

| Boundary | The question | The usual answer here |
| --- | --- | --- |
| Code | Which module may name which? | Only the public interfaces on its list |
| Process | What shares memory and a crash? | Copies of the web application and the workers run as separate processes |
| Deployment | What ships together? | Everything |
| Transaction | What is saved as one decision? | The change, its event and any required log entry |
| Data | Who decides what a fact means, and may change it? | One module for each fact |

**An interface is a promise.** For each operation, decide:
- who may call it, and for what purpose
- every outcome in business words, including each refusal
- whether a repeat is safe, and how a caller finds out what happened after a lost reply
- how old a read may be. A list of free units is a view. Only the write decides who gets one

`reserve(order, item, count)` keeps the rule inside. `update_stock(row)` hands the rule to the caller and makes the table part of the promise.

**Connect modules by what the answer depends on.**

| What is needed | What to choose |
| --- | --- |
| The answer depends on it | A direct call to the module that owns it, in the same transaction |
| One known job can follow a saved change | A row that is saved with the change, and a worker that does the job after the commit |
| Several modules react to a saved change | An event, saved with the change and delivered after the commit. Each consumer keeps its own progress, so one that is down doesn't hold up the others |
| A screen or a report needs facts from several modules | Ask each module, or keep a read-only view that they approve. Say how old it may be. Nobody makes a promise from a view |
| A job has to respect another module's facts | The job coordinates. It lets the owning module lock its record, asks the other module, and lets the owning module decide, all in one transaction |
| It happens outside, such as a payment or a text message | Save the duty with its own key, and act after the commit. Keep "asked for", "accepted by the provider" and "done" apart. Say "refund on its way" when the duty is saved, and "refunded" only when the provider confirms it |

**Know what is fixed and what is free.** Rules 1 to 6 below make it a modular monolith. When the config locks this style, they hold everywhere. Rules 7 to 9 are choices, and they bind once they are in the design. The developer is free to choose the folder layout, the data access, the number of workers and the inside of a module. When the locked style fits badly, say so once, with the reason. The owner decides, and the design changes before the code does.

## Rules

The developer has the same rules, in the same words.

1. **One release carries everything: the web application, the workers, the scheduled jobs and the migrations.** When a part can't live with that, decide about a service. Don't give it a second pipeline over the same tables.
2. **A module groups business work, not a kind of code.** Inside a module, layers or slices are fine.
3. **Each fact belongs to one module. Only that module's operations change it.** This means one way to decide, not one machine. Many processes can run the operation at the same time.
4. **Other modules use the public interface only. Nobody else touches a module's tables, not even from a script.** This covers imports, reports, repairs and triggers. When a report needs a join, let the owning modules approve a read-only view.
5. **The public interface gives business outcomes and immutable values. Rows, live objects and technology errors stay inside.** A dictionary with the table's column names breaks this too.
6. **A rule that must hold at once stays in one module, and that module checks it in the write itself.** When one request has to change facts of two modules, one of them coordinates, and both operations commit in one transaction. When that is the normal case, merge the two.
7. **Modules form no cycles. Callbacks and event listeners count.** To break a cycle, pass a value or a reference instead of a call, move the sequence into an operation above both, or merge two modules that share one decision.
8. **What the answer depends on commits in one transaction. What can follow is saved in that transaction: as a row for a worker when it's one known job, and as an event when several parts react to the fact.** A record that someone requires, such as the log entry for a protected read, never goes out as an event.
9. **Processes that do different work use different database roles, each with only the rights that it needs.** The role that runs migrations and repairs is never the role of the running application.

## Steps

1. Follow real work. Walk through ordinary cases and exceptions with the people who do them, and write down who decides each result. Start from the work, not from screens or tables.
2. List the facts and the rules. For each fact, name what it means and who may change it. Mark every rule that must hold at every moment.
3. Draw two or three cuts. Try each one on the expected changes, on two requests at the same moment, and on a job that arrives at a bad time.
4. Write the module map: the purpose, the decisions, the private facts, the public operations and the allowed modules.
5. Write the promise of each operation that another module uses.
6. Decide what commits together, what follows as a saved job or an event, and what people see while a follow-up is late.
7. Go through the failures with the owner: a provider is down, a worker stops, an import is wrong, the database can't commit. For each one, write what people see and who finds out.
8. Compare the result with a plain monolith and with one extracted service, under the same promises and the same load.
9. Name the checks that will keep the boundaries, and the first complete path to build: one real way in, the owning module, the real database and a result that someone can see.

**When a module asks to leave:**

1. Write down the result that is needed, with a measurement: waiting time for a release, age of the oldest waiting job, response time, or an isolation that someone requires.
2. Try the smallest move that can give this result. Automate slow checks. Give background work a worker with its own resources. Take reports to a read-only copy with an agreed delay.
3. Look at what the module commits together with others. After the split, that becomes a pending state. When the owner doesn't accept one, the parts stay together.
4. Change the interface before you move the writer. Small local calls become fewer, coarser requests, and "accepted" then means "stored", not "done".
5. Move one group of records at a time, chosen by something that never changes on a record. Only one side may write or send for a group at any moment.
6. Compare after the first group. When a worker in the same release gives the same result for less, stop there.

`cache/deployment/microservices.md` has the full move, with the way back.

## What to write in the design

In the HLD:
- The decision: the situation, the choice, the options that lost, the consequences, and what would reopen it. Good reasons to reopen are a release or load problem that remains after the smaller moves, isolation that database roles can't give, and a system that stayed too small for the upkeep.
- The module map, with the allowed modules for each one.
- The five boundaries, and which of rules 7 to 9 hold here.
- What commits together, who reacts to which event, and how late that may be.
- What people see when something fails.

In an SDD, or in the HLD when there is none, for a module with hard rules:
- Each public operation: who may call it, the outcomes, the refusals, the repeats, and how fresh its reads are.
- What protects each rule that must hold at once, and against whom. Name the jobs and the imports too.

In a design entry, only what must stay true, without files or classes:
- "Stock alone decides whether a unit can be promised. Two orders never get the same unit, whichever way they come in."
- "An accepted order and its event are saved together, or neither is saved."
- "The supplier import never takes away a unit that an order holds. It reports the conflict."
- "Notices may be late. Taking an order never waits for them."

Its line "Details" says where the public operations are written out, because the developer builds from them.

When a promise changes, such as an order that now waits for a deposit, write this down before there is code:
- Each promise, before and after.
- Every place that the new state reaches: writers, database constraints, events, consumers, screens and the old version.
- What existing records keep. An order that was accepted under the old terms stays under them.
- The order of the rollout. First the database and every reader can handle both forms. Then the change is switched on, for new records only.
- The way back. New ones stop. The workers that finish the open ones go on.
- What will prove it, and who decides.

## What to look for in a plan

- **The owning module.** The plan names one module for each changed fact, and goes through it.
- **Every way in.** Screens, links, imports, scheduled jobs, support tools and repairs all end in the same operation.
- **New edges.** A module that uses another one for the first time is a design change. Check for a cycle, also through listeners.
- **Tables.** No job, script, report, trigger or migration names another module's tables.
- **The commit.** The plan says what is saved together. Two modules that each save half of one promise leave a hole. So does a move that cancels first and reserves afterward.
- **The guard.** The check happens in the write. "Read, decide, write" with nothing that holds in between lets two requests win.
- **A new state.** It reaches every writer, the database constraint, the events, the consumers and the old version that still runs.
- **Outside effects.** The plan says what happens when the reply is lost.
- **Proof.** The tests compete for the last unit on the real database, and run the real job under its real role.

**A code fix, or a design change?** Check the finding first. The mapping may be wrong, or an old job may still run. Then decide:

| Finding | It is |
| --- | --- |
| A link in an email sets the order status directly, though Orders owns it | A code fix. Restore the way through Orders |
| A new text message provider keeps the same promises | Code. The design stays |
| A module gets wider access to customer data | A design change |
| "Accepted" starts to mean "waiting for payment" | A design change, even if no operation changes its shape |

## Watch for

- **Business names, shared insides.** Packages are called Orders and Stock, and they import all of each other's code. The names are only a proposal.
- **A shared package with a live `Order` class or a status table.** Everyone depends on a decision that will change. Share only small, fixed, technical values, such as time parsing.
- **A schema taken for protection.** A database schema is a name. Only access rights stop a writer. When every process logs in as the table owner, nothing does.
- **A green import check taken for proof.** It can't see SQL in a job, a callback registered at startup, or an object that travels through the wiring.
- **A loop of events.** The imports are clean, and still a listener reopens what an event closed, which sends the next event. Name who starts, who follows up, and what makes it happen only once.
- **Everything through events, in case a module becomes a service.** This gives up a simple transaction for a future that may not come.
- **A second pipeline over the same tables.** Two programs now exist that still have to ship together. Go back to one release, or separate the data and the contract too.
- **A backup restored as the way back.** It loses what was accepted since. A new state needs a way back that keeps the work already accepted under it.

## Example

A web shop with one team and one release a week.

| Module | Decides | Alone changes | May use |
| --- | --- | --- | --- |
| Orders | Whether an order is accepted, changed or canceled | Orders and their events | Stock, Customers |
| Stock | Whether a unit can be promised | Units on hand, reservations | - |
| Customers | Who may see an address, and for what | Profiles, addresses | Access log |
| Notices | When a message is due | Due messages, attempts, provider answers | Orders, Customers |
| Service desk | Nothing. It shows, and asks others | Its own screens | Orders, Customers |
| Access log | What a log entry holds | Log entries | - |

- **One transaction:** Orders coordinates. The order, its event and the reservation commit together, and each module writes its own part.
- **Events:** Two modules react to a saved order. Notices writes to the customer, and the service desk updates its list. When the message provider is down, orders go on and messages wait.
- **The close call:** Orders and Stock could be one module. They stay apart, because the purchasing manager changes the stock rules without touching orders, and the supplier import runs without any order. So the design says what the import may do with a unit that an order holds: report it, and leave it.
- **Not a module yet:** the "tell me when it's back" list sits inside Stock. It becomes a module when it gets rules of its own, such as who is told first.

## Done when

- Every rule and every fact belongs to exactly one module on the map.
- Each module has a purpose that the owner recognizes, and its own reason to change.
- The lists of allowed modules form no cycle.
- Every way to change a fact is on the map, including jobs, scripts and imports.
- Each operation that others use has its outcomes, refusals and repeats written down.
- Each follow-up says who reacts, how late it may be, and who notices when it never happens.
- The plain monolith and one extracted service were compared under the same promises, or the config locked the choice. The reason is written down.
- The owner has agreed, and the design says what would reopen the choice.

## Then open

- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when the choice is still open.
- `cache/domain/domain_driven.md` to find boundaries through the words that people use.
- `subjects/rules_that_must_never_break.md` for a rule that has to survive two requests at once.
- `cache/dependencies/hexagonal.md` to keep a module's rules away from its database and its providers.
- `cache/communication/event_driven_architecture.md` when many reactions follow one change.
- `cache/data/schema_evolution.md` when stored data changes while two versions run.
- `cache/describing/decision_records.md` to write the decision down.
- `cache/deployment/microservices.md` when a module has to leave.
