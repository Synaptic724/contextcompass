# Which one fits: How should code inside one application depend on its parts?

Purpose
- Choose which code inside one application may know about its screens, its storage and its outside providers, and who owns the interfaces between them.

Use it when
- A second channel needs the same rule, a provider is about to change, or a small change to a rule can only be tested with the whole application running.
- A part gets its structure, and the `dependencies` setting is `open` or `choose`. With `choose`, compare only the names on its list, with the plain way beside them.
- One change keeps reaching code that has nothing to do with it.
- A developer shows that a layer or an interface does no work.

The options
- **Plain procedure (Transaction Script).** One named procedure holds the rule and the steps of an operation. Every channel calls the same one, and it names the store's interface directly.
- **Layers.** Presentation, coordination, business rules and data access are separate. An operation may depend on the interface that the data layer offers.
- **Hexagonal (ports and adapters).** The application defines an interface, called a port, for each conversation with the outside. An adapter translates between a port and one technology. Adapters name the ports, and the application names no adapter.
- **Clean.** General business rules sit in the center. Around them are the rules of this application's workflows, then the translators, then the frameworks. Code depends inward only, and the inner side owns the data that crosses.
- **Onion.** An independent domain model sits in the center. Services surround it, and technology is on the outside. Code depends toward the center only, and the store implements an interface that the center owns.

Keep three questions apart:
- Which code names whose definitions? That is the question here.
- Who calls whom while the program runs? A rule can call a database through an interface that the rule owns. The call goes out, and the dependency points in.
- What runs where? That is a separate choice. The same database and the same transaction can sit behind all five options.

Ask first
- Ask for a real change, a real request or a real failure.
- Write down the promises that every option has to keep. Compare costs only after that.
- Start with the first three questions. Skip what the project already answers.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. Which operations have to enforce the same rule, and who starts them? | One form with few rules, or two channels that need the same result | One shared plain procedure |
| | Several channels whose formats or releases change separately | One shared operation, with an adapter for each channel. Layers can do that, too. Take hexagonal when you also have to test or change what is outside on its own |
| 2. Which real change made unrelated code change, or which failure is hard to test? | Display, rules or storage mapping keep changing for different reasons, across several features | Layers. Name the calls and the data that may pass between them |
| | Replacing a provider changes business code, or nobody can test its timeout | One port at that boundary. Then see whether that is enough |
| | The store and the tests already let you change this code safely | The plain procedure, or layers |
| 3. What do several workflows share, and what does each one hand back? | A stable set of rules that means the same in all of them, and a store that can rebuild the facts | Onion |
| | General rules, plus outcomes of their own such as "waiting for a deposit" | Clean. Start with a result that the use case owns |
| | A few pure rules | Plain functions behind one port. That does the work of both with less structure |
| 4. When the policy changes, what happens to what was agreed before? | Only a value changes, such as a limit | Keep the current shape. Check the value and the day it takes effect |
| | A workflow gets a new result, such as "pending" | The decision goes into the application's operation, under any option. Every channel has to handle it |
| | Several workflows change, and old agreements keep their terms | An explicit shared model. Keep the terms with each agreement |
| 5. What has to work while a provider or the store is down? | An effect that can wait | Take it off the request's path, under any option |
| | A commit while the only store is down | No option here does that. Decide on storage and availability first |
| | A binding answer for people who are offline | Decide who may commit (`cache/data/copies_that_meet_again.md`, architect and developer). Where nobody can, offer a pending result |
| 6. Which data may a screen, a job or an export show, and what has to be logged? | Public data in one fixed shape | A narrow direct read is fine |
| | Protected data | Every path goes through an operation that checks and logs. Enforce it where the system runs, too |
| 7. What does each layer or interface do? | It only passes values along | Remove it, or allow one narrow direct read |
| | It protects access, translates or owns the transaction | Keep it |

Where each one works best

| Option | It works best when | It doesn't when |
| --- | --- | --- |
| Plain procedure | There are a few clear operations, one stable store and a team that knows its framework | The same decision spreads, and each operation gets its own version of it. A change then reaches two paths and misses the third. Try one shared procedure before you change the structure |
| Layers | Several screens and jobs share operations and a stable data interface, while display, rules and storage change for different reasons | Many requests pass through layers that decide nothing and translate nothing |
| Hexagonal | Several channels drive the same rules, a provider has to be replaceable, or its failure has to be tested without the real one | The conversations have no useful variation. A port copied from each table makes the rules think in rows. It adds mapping and makes nothing replaceable |
| Clean | Stable rules hold across several workflows, and the workflows differ in what they take, return or show | Request types, result types and output interfaces all repeat one simple operation. A use case that names a framework's response has already lost the boundary |
| Onion | A long-lived model carries rules that many workflows use, and it has to be tested apart from the store | The rules are few, or the store can't rebuild one coherent set of facts. A model can decide correctly on wrong facts |

- Start at the smallest real spot: one shared procedure, one port at the difficult boundary, or one thin use case. Go further when the next real change asks for it.

What each one costs
- Compare with the same promises, the same queries and the same commit rule in every column.
- Try each candidate on two real changes: one to a business rule, and one to a channel or an outside system. List the definitions that change, the tests that have to run again and who has to coordinate.
- Where two options keep the same promises, take the one that is less work to build and to run.

| | Plain procedure | Layers | Hexagonal | Clean | Onion |
| --- | --- | --- | --- | --- | --- |
| You build and maintain | One procedure and a guarded write (the storage checks the rule during the update) | The layers, and the list of allowed calls | Ports, adapters, mapping, wiring, contract tests | Boundaries, request and result types, sometimes output interfaces | The model, the mapping that rebuilds it, tests of rebuilt state |
| A rule changes | Easy while the operation is one piece. Copies drift apart | One known place | Stays inside, unless a port's contract changes | General rules and workflow rules change separately | One model changes for all its workflows |
| A technology changes | Can reach the procedure | A changed data interface can reach its callers | Stays in the adapter if the port's promise still holds | Stays outside if no framework type crosses | Stays outside if the new store rebuilds the same facts and guards the save |
| Testing | The real procedure with the real transaction. Pull out a function for logic that needs its own test | Shared rules and whole routes. Direct calls to the data layer can tie the tests to the store | Use cases with stand-ins. Adapters, real storage and wiring need tests of their own | Outcomes of each use case, and each channel's presentation where it has behavior. Also the real commit | Rules on known facts. Also that the adapter loads those facts and guards the save |
| First release | Fast | Fast if the team already works this way | Slower. Begin where something really changes or fails | Slower. Begin with one thin use case | Slower. It pays when several workflows rely on the model |

- An interface inside one process costs almost no time. Trips to the storage do. Watch for a repository that loads items one by one, and for a whole model loaded to fill a list.
- Don't promise the owner a saving. What an option saves depends on the changes that really come.

Under every option you still need:
- A guard at the write for each rule that has to hold against simultaneous requests. Without it, two requests can both pass the check and both take the last item.
- Permission checks and logs on every real path to protected data, including jobs and exports. A green import check doesn't prove that.
- Effects that can wait, taken off the request's path. That is what keeps the operation running during a provider's outage. A port only makes the outage easy to test.
- A test of each real entry point with the input that real clients send. A test of the use case starts with values that are already right.
- A separate decision when something has to scale, restart or be isolated on its own.

What combines, and what clashes
- **Layers with one port.** The operations own an interface, and the data layer implements it. If the rule says that every reference points down, change that rule for this reference.
- **Hexagonal outside, clean or onion inside.** The ports show how conversations start. The inner structure shows where the rules live. One codebase can satisfy all three, so use the words that make the disputed decision visible.
- **A plain procedure behind a driving port.** This is enough for a small operation.
- **Different options in different parts.** Give the parts with rules a structure, and leave simple reference data on the plain way.
- **Grouping by layer or by feature.** That is the `code` setting. It can go together with any direction of dependencies.
- **Clash: a business object that inherits from an object-relational mapper, under an inward rule.** Keep the mapping in the outer code. Also look for returned objects that still need an open database connection.
- **Clash: a helper for a screen or a report that goes around the application's operation.** It can skip the permission check, the shared rule or the log, even when its import is allowed. Test the real route, and restrict who can write.
- **Clash: a green import check taken as proof.** It says nothing about stale facts, a provider that acts twice or two writes at once.

What would change the answer
- **From a procedure to layers:** several operations need the same changing policy, or one change in the data's form keeps reaching unrelated code. Try one shared function or one shared mapper first.
- **From layers to one port:** a real replacement reaches unrelated rules, or an important outside failure can't be tested. Write the port from what the application needs, and run the old and the new adapter on the same cases. If that solves it, stop there.
- **From hexagonal to clean:** different workflows need the same general rules, and several channels have work of their own to do with the result. A plain returned result is enough while they only show it.
- **Toward onion:** more workflows rely on the same model. **Away from it:** the code keeps translating around a few simple rules. A planned move to another store counts only if the new adapter can rebuild the real facts and keep the protected write.
- **To something smaller:** a typical change keeps crossing layers that add nothing, and a direct route can keep the same access, logging, commit and recovery promises. Check those promises from every channel before you remove anything.
- **To another runtime design:** the need becomes surviving the loss of a process, a trust boundary that someone else operates, or scaling one path alone.

Then open
- `cache/storage/transaction_script.md` (developer) or `cache/storage/enterprise.md` (architect) for the plain procedure.
- `cache/code/layered.md` for layers.
- `cache/dependencies/hexagonal.md` for ports and adapters, also for a single port at one difficult boundary.
- `cache/dependencies/clean.md` when workflows and their outcomes are the hard part.
- `cache/dependencies/onion.md` when the shared model is the hard part.
- `cache/code/which_one_fits_vertical_slices_or_layers.md` when the question is really how to group the code.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when the question is really what runs or ships separately.
