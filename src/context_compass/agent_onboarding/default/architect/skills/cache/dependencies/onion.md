# Onion architecture: design version

Purpose
- Decide whether a part gets an independent model of the business at its center, and design that model and its contracts so that the rules outlive the screens and the storage.

Use it when
- Several operations or channels share the same business rules, and the technology around those rules changes on its own.
- One rule exists in two places, and the copies disagree.
- An old and a new form of the same data have to work side by side.
- The config, a design entry or a design ticket names onion.
- You check a plan for a part that uses it, or a developer says that it doesn't fit.

## Don't use it when

The plain way is one module: the rule in one function, the store called directly, and one guarded transaction, which checks the rule again while it saves. It is enough when:

- There is one channel, one store and few rules.
- The part mostly lists and edits records. A simple query with its own access rule does that.
- The pieces always change together. Separate layers then add reading and tests, and protect nothing.
- The date is fixed, and the team already knows how to prove that the concrete store works.

The plain way keeps the same promises. Every channel calls the same function. A missing fact stops the decision. The write is guarded. A refused change leaves the old state in place.

Rings don't help with load, uptime, permissions, or two people who act at the same moment. Those need a design of their own, with or without onion.

Look at the choice again when a second channel would copy a rule, or when a storage change is coming and the rules can't be tested without the storage.

If the config locks onion and it fits badly, say so once, with the reason. The owner decides.

## Ask first

| Ask the owner | What the answer points to |
| --- | --- |
| Which tasks need this rule, and who does them? | Several tasks or channels: a shared model. One: one module is enough |
| What will change while the rest stays: a screen, a provider, the storage? | A change that somebody can name: a contract at that spot. "Maybe someday": no contract yet |
| What may never be given out twice, even when two people press the button in the same second? | The rule that the store has to guard. Ask again for every shared thing |
| An old record doesn't say whether it was canceled. What should the system do? | Decide nothing, and have someone find out. If that old format never had the field, the owner says what the gap means, for that format only |
| Someone changed this after you looked at it. Should your change still go through? | No: the thing gets a revision, a number that goes up with every change, and a newer revision stops the request |
| You press the button and the screen freezes. What do you need to find out? | An answer called "not known", and a way to look the request up |
| In which ways do these records change today? Think of imports, scripts and admin screens | Each one gets an operation, or loses the right to write |
| Which overviews may be a little old? | Those can have a simple query. A decision always needs the current facts |

## What it costs

| | What onion can buy | What it costs, or leaves to other work |
| --- | --- | --- |
| Change | A new record format stays in one adapter and its tests | More names and files to read for every change |
| Tests | The rules run without storage, on any facts that you choose, missing ones too | The same contract tests for every implementation, two callers at once on the real store, and a run through the real entry points. A stand-in replaces the store in a test. It proves nothing when it makes the same mistake as the adapter |
| Speed | An overview can have its own query and skip the model | Loading every related thing one by one can take most of the response time |
| Load and uptime | It is clear what can go on while a provider is down | Capacity, waiting at the guard, and a store that is down |
| Private data | Narrow types show what reaches a provider or a report | Real permissions and real logs |
| Time | Later changes meet one shared definition | The mapping, the startup and two kinds of tests come first |

To compare it with the plain way, give both designs the same promises, the same data and the same clashes. Take a real change, and count the files and decisions that it touches in each. Count late answers, timeouts and wrongly withheld requests as failures in both.

## How it shapes the parts

| Part | What it holds | The question it answers | May depend on |
| --- | --- | --- | --- |
| Domain model | Business objects with an identity, a state and behavior. Values such as a period | What is this thing, and what counts as a clash? | Only itself |
| Domain service, if one is needed | A policy across several concepts, such as picking a van for a run | What would the business choose from these facts? | The model |
| Application service, one per operation | Permission, loading, asking the model, saving | What has to happen for this request, and what has to succeed together? | The model and its own contracts |
| Contract, such as a repository interface | What the core needs from outside, in the core's own types | What do we need to know, and what must the store prove before we report success? | The model |
| Adapter | One screen, database, import or provider. A storage adapter has a mapper, which turns stored rows into business objects | How does this technology say what the contract says? | Anything further in, and its own technology |
| Startup, also called the composition root | The configuration, and the choice of concrete parts | What does this process really run with? | Everything |

The model and the application together are the core.

- An outer part may use any ring further in, not only the next one.
- The storage contract can sit with the application or close to the model. Both work, as long as its types belong to the core and the model knows nothing about storage.
- The store hands back complete business objects. In clean architecture, plain facts cross instead, and the use case builds the object. The promises are the same.
- The number of rings follows the work. A simple rule needs a few objects and one service.
- Rings live inside one program. They ask for no extra process, release or network call. An adapter becomes a service of its own only for a reason of its own, such as a different scale or isolation.
- Overviews can use a simple query, with their own access rule and a stated age of the data.

What it combines with:

- **Hexagonal and clean architecture:** one design can be all three. Use the name whose question is still open. Onion asks who owns the business model. Hexagonal asks which conversations cross the edge, and who starts each one. Clean asks which rules belong to the business, and which to one task.
- **Modular monolith:** choose for each module. One module can use onion beside plain ones.
- **Vertical slices:** let the slices share one model and one guarded write. Two slices with their own version of a rule bring the old problem back.
- **Domain-driven design:** it helps to find the model when the rules are rich. Its patterns are optional here.
- **Functional core:** it protects many of the same boundaries with functions. Onion asks for more, which is an object model at the center.

## Rules

The developer has the same rules, with the same numbers and the same words.

1. **Let every dependency point inward.** An outer part may use anything further in. An inner part never names anything further out, and the model names no storage or framework type. Imports, base classes, types in signatures, shared helpers and objects that still hold a connection all count.
   - Why: a new library or table then changes one adapter, and the rules stay as they are.
2. **Define a contract on the side that needs it, in the core's own types.** The outside implements it. This is dependency inversion.
   - Why: otherwise the technology decides what the business can ask for.
3. **Put a rule on the object when it belongs to one concept.** Use a domain service only for a policy that spans several concepts and belongs to none of them.
   - Why: a service that only passes a call on adds a step and no rule.
4. **A fact missing from storage is an error, never a default.** Nothing gets decided from it. The one exception is an old format that never had the field: there the design says what the gap means, and the mapper checks that the record has that format.
   - Why: a default invents a history. The model can't notice, because the invented value is a valid one.
5. **Load the facts and their revision in one consistent read.** Cover everything that the decision depends on.
   - Why: a revision that was read later makes old facts look current.
6. **The model decides, and the store makes the decision stick.** The write itself checks that the decision still holds, for every writer and every shared thing.
   - Why: two callers can both see a free place before either of them saves. A lock inside one program doesn't stop another program.
7. **Send every ordinary write through an application operation.** Imports, jobs, admin screens and scripts too.
   - Why: an adapter can point inward and still write rows by itself. It then skips the permission check and the follow-up work. Rule 1 doesn't forbid that.
8. **Keep "saved", "not saved" and "not known" apart.** Report success only after the save is confirmed.
   - Why: after a lost reply the change may exist. Calling it a failure invites a second one.
9. **When the surrounding facts changed, load again and retry. When the object itself changed since the caller saw it, stop and tell the caller.**
   - Why: the caller agreed to change what they saw, and nothing else.
10. **Choose and connect the concrete parts in one place, at the outer edge.**
    - Why: you can then see what each process really runs with.
11. **Add a ring, a service or a contract only when you can say what it owns and why that changes on its own.**
    - Why: each one costs reading, mapping and tests.

## Steps

To design it:

1. Take one real operation. Write down its decision, and every fact that can change the answer. "Free" and "offered" are two facts: a van can be free in a week when nobody may use it.
2. Find the edges of each rule with counterexamples. Keep one shared thing the same and change the other, then do it the other way around. A guard for only one of them leaves the other open.
3. List the states of each business object. Say for each state whether it counts in the rule, what it still allows, and which state a change leads to. Say what keeps the identity: a moved run is the same run, and a canceled run and a new one are two.
4. Give every rule a home: the object, a domain service or the operation. The adapter finds out who is asking. The operation decides whether they may.
5. Write what a load has to cover and which answers it can give. Do the same for a save.
6. Name every path that writes these records.
7. Draw two views: who depends on whom, and who calls whom. A call may go outward where a dependency may not.
8. Set the plain way beside it, with the same promises. Let the owner choose, unless the config locks the choice.

To find out whether code follows it already:

1. Start at a real entry point, and see who builds the parts that it uses.
2. Read the dependencies: imports, base classes and the types in public signatures.
3. Find every write to these records, and what each one promises when two callers meet.
4. Run one case with an old record that lacks a fact.

Three findings look alike from outside, and each needs another answer: dependencies that point outward, a good structure with a mapper that invents facts, and one module that keeps every promise without rings.

To move existing code to it:

1. Follow one real operation from its entry point to the storage.
2. Have a test over the old write, on the real database, before anything moves.
3. Let the rules move into the model. The old storage code becomes the first implementation of the contract.
4. Compare the real entry points before and after.
5. Stop where the gain is reached. A second store is no goal in itself.

To replace the store behind the contract. Two stores with the same contract are still two stores, and never one transaction:

1. Keep the old store as the only writer. Let the new one follow its saved history in order. Never write to both as equals, because a crash between the two writes leaves them apart.
2. Let the new one decide on its copy without acting. Compare both at the same point in the history, and report the lag separately. Include old records that lack a fact.
3. Copy more than the rows. The answers to requests belong to the history, refusals included. So do messages that are due, sent or uncertain, with their keys and deadlines.
4. Stop new writes and new messages, and settle what is still running. Then shut the old side out. Give each writer a number, let every write check it inside its transaction, and stop accepting the old number. Do the same at the place where messages are sent. A setting that a process read at its start doesn't stop it.
5. Check that the new store has everything up to the old one's last change. Then open it as the only writer, with one sender. Try a late write and a late message from the old side.
6. Go back quickly only while the new store has recorded nothing: no change, no refusal, no message. After that, bring its whole history back first. Hand out a new number either way, so that an old process that wakes up stays out.

To change a promise later:

1. Sort it first. A repair restores what the design already says. A new adapter that keeps the whole contract leaves the design alone. When a caller can rely on something else afterward, the design changes, and that is decided before any code relies on it.
2. Give a new kind of thing its own explicit value. Never let an empty field stand for it, because on an old record an empty field can be damage.
3. Carry the change through the model, the load, the guard, every entry point and the tests. Say where the old rule still holds.
4. Let every reader understand the new records before the first one can be saved.
5. Say how it is undone. Once real records of the new kind exist, stop new ones, and keep a version that can read them.

To answer a pushback:

- Ask for one real change, the files that it touched, and what each file decided.
- When a layer only passes things on, join it with its neighbor. Keep the direction and the owner of each rule.
- When the store can't keep a promise, pick one that can, or bring the owner a smaller promise in plain words. Never weaken a contract quietly.
- When most edits only pass through, and no second store or provider is in sight, go back to the plain way with the same promises. If the config locks onion, bring that to the owner first.

## What to write in the design

In the HLD:

- Which parts get an independent model, which stay simple queries, and why.
- The nearest alternative, and the signs that would bring it back.
- What is fixed and what is free.

In the SDD of the part, or in the HLD when it has none:

- The words of the model, with the states and what each state allows.
- Each rule with its counterexamples.
- The answers of load and save, from the tables below.
- Every path that writes, and who may use it.
- The two views from the steps.
- The checks: one for the dependencies, one for the mapping, one for the startup and one for the save. None of them proves another.

In the design entry, write only what must stay true: the rules and the promises. No files and no classes. Say where the answers of load and save stand, because the developer works from the entry. Name onion there. The project manager copies it to the design ticket, and that opens the versions of the other roles.

| A load answers | It means | Then |
| --- | --- | --- |
| The facts, with their revision | Everything that the decision needs, from one moment | Decide, and hand the revision to the save |
| Not found | The store that decides looked for this identity and has nothing | Tell the caller, if they may know |
| Incomplete | A needed fact is missing, broken or contradictory, or nobody checked that the facts cover the question | Decide nothing. Find a source that can be trusted |
| Out of date | The facts describe an older state | Load again from the store that decides |
| Unavailable | The store can't answer now | Say so |

| A save answers | It means | Then |
| --- | --- | --- |
| Saved | The change, its answer and the follow-up work are confirmed together | Report success |
| Refused | The rule forbids it, checked inside the protected write | The old state stays. A stored refusal is the answer to every repeat |
| Surroundings changed | Someone changed a fact that the decision used | Load again and decide again, with the same request |
| The object changed | Someone changed the very thing that the caller wanted to change | Stop. Show the current state, and let the caller decide |
| Answered before | This request key already has an answer | Give that answer again, and do nothing twice |
| Key conflict | The same key came with other content | Refuse. A new request needs a new key |
| Not saved | The store can prove that nothing was written | The caller may send the same request again |
| Not known | It may have been written, and the confirmation got lost | Look it up under the same key. Never call it a failure |

A request key, also called an idempotency key, is an identifier that stays the same when the same request is sent again. Keep the answers that can happen in this part, and say for each one what the caller sees.

What stays fixed when a project asks for onion, and what is free:

- **Fixed:** an independent object model, dependencies that point inward, contracts that the core owns and the outside implements, and a core that runs without the real storage. Also which operations may write, and what the store has to supply and guarantee.
- **Free, as long as the promises hold:** the number of rings, the package names, wiring by hand or with a container, how the transaction is built, and whether a result is shown at once or later.

## What to look for in a plan

- It names the raw records for the mapper's tests: complete, canceled, missing field, empty field, unknown code, another identity. A plan that only reads back what the new code wrote misses the case that fails.
- It says what happens for every answer of load and save.
- The contract's types belong to the core. Send back a row, a cursor, or an object that can still load more.
- The facts and the revision come from one read. Ask how, because two queries in one transaction may not be enough.
- The guard covers every shared thing and every writer, imports included.
- It looks for an earlier answer before it compares revisions. Otherwise the repeat of a success hears that the object changed.
- The expected test results come from the design, not from the stand-in.
- Every new ring, service or contract has an owner and a reason.
- It names the entry points that will run with the change, and how that will be seen.
- It changes no promise. If it does, the design comes first.

## Watch for

- **Right arrows and wrong facts.** The import checks are green, and a taken van is offered as free. Ask for three things: the raw record, what the model received, and what the store enforced. Moving code between rings repairs none of them.
- **A database rule that trusts false rows.** It refuses only what its rows show. When an import saved "canceled" for a missing status, the van looks free to every guard.
- **A guard of the wrong size.** One guard for the whole plan is simple, and it makes unrelated changes wait. A narrow guard has to cover every shared thing, the old and the new place of a move, and the facts that allowed the request.
- **A side door.** A script can respect rule 1 and still change rows by itself. Only rule 7 forbids it, so write rule 7 into the design.
- **A ring for the drawing.** The same three fields get copied through every layer, and no layer decides anything.
- **A refusal that got lost in a move.** Someone was told no. The new store doesn't know that, and a repeat of the same request now succeeds.
- **An attempt that looks like a result.** A log with two clicks on "cancel" shows that someone tried. Only a stored result shows what happened.
- **A surprise that becomes the design.** The code has a dependency that nobody planned. Don't change the design to match before someone decided it.

## Example

A parcel service plans delivery runs. A planner uses a screen, drivers swap runs in an app, and a partner's file arrives every night. Each run takes a driver and a van for one shift.

- **The rule:** a driver and a van are each on one run per shift. The same van with another driver still clashes. So does the same driver with another van.
- **Why onion:** three channels share the rule, and the storage gets a new record format this year.
- **The model:** a run, with its driver, van, shift and status. It says whether it clashes with another run. A canceled run frees both.
- **A domain service** picks a van from the size, the range and the runs already planned. No single object owns that choice.
- **What stays plain:** the list of van names is a simple query.
- **The nearest alternative:** one module with the same promises. It comes back when the new format is in place, nothing else varies, and most edits only pass through.

The design entry then says what must stay true:

- A driver and a van are each on one run per shift, whichever channel asks.
- A run without a readable status stops the move. It never counts as canceled.
- A refused move leaves the old run in place.
- Every change to a run goes through a run operation, the nightly file included.
- The model names no storage or framework type.

## Done when

- You can say for every ring what it owns and why that changes on its own.
- Each rule was tried with counterexamples, once for every shared thing.
- Every answer of load and save has a next step.
- Every path that writes is named.
- The plain way stood beside it with the same promises, or the config locked the choice.
- The design says which signs would bring the plain way back.
- Dependencies, mapping, startup and save each have a check of their own.

## Then open

- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` while the choice is still open
- `cache/dependencies/hexagonal.md` when the question is which conversations cross the edge, and who starts them
- `cache/dependencies/clean.md` when rules of the business and rules of one task need separate homes
- `cache/storage/enterprise.md` when the plain way wins
- `cache/domain/domain_driven.md` to work the model out with people who know the business
- `subjects/rules_that_must_never_break.md` for a rule that two people can break at once
- `subjects/changing_what_exists.md` when existing code or a store has to move
- `cache/data/schema_evolution.md` when old and new records live side by side
- `cache/describing/decision_records.md` to record the choice
