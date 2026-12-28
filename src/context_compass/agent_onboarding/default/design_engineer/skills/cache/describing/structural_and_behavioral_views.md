# Structural and behavioral views: docs version

Purpose
- Helps you write down modules, running parts, placement and behavior in separate views that can be checked against the code

Use it when
- The design is described in views, and a change touches a module boundary, a connector, a running part, a node or a flow with a promise
- A patch has to say which views change, and which ones stay as they are
- You compare the code with the allowed uses, the connectors, the deployment or a sequence
- A document says "component" or "uses", and two readers take it differently

## What to write down

Keep two kinds apart:

- **Intended**, in the design: the allowed uses, what a connector guarantees, where protected data may be stored, and the sequences that carry a promise. It changes only when the owner and the architect agree to it.
- **Found**, in the context docs: the imports, the processes, the connections and the hosts as they are now. Generate them from the code where a tool can do it, instead of keeping them by hand.

| View | What to record |
| --- | --- |
| **Modules** | Responsibility, the data it owns, and what it uses. Whether it goes through the other module's public interface. The operations that others may call, with their errors and what a repeat does |
| **Data** | Each entity with its owner and its links, and what is protected |
| **What runs** | For each running part: the number of copies, what it holds in memory, whether protected data passes through or stays, and what starts it |
| **Connectors** | From, to and kind. Whether the sender waits, what is guaranteed, and what the code does when the other side fails or sends twice |
| **Deployment** | For each node: what runs on it, what stops with it, and which protected data it stores. Logs and backups are stores too |
| **Release** | What is built, the order of the steps, and what a rollback doesn't bring back |
| **Behavior** | A sequence for each scenario that the design names, with its refusals and failures. A table of states for each lifecycle, with the code that writes the state, what loading does, and what stops each timer. The test that drives it |

Modules and data go into `src_components`. The rest goes into `src_architecture`, and so does the whole list of uses.

What holds for all of them:

- **Each view shows one kind of element, and each line in it has one meaning, stated in a key.** An arrow that means "may use" never also means "sends data to".
- **Each view says who reads it, which questions it answers, which release it describes, and whether it is current or proposed.**
- **Every connector says whether the sender waits, what is guaranteed, and what happens when the other side fails or sends twice.**
- **A rule across several entries stands in words beside the data model, with the module that enforces it.** The numbers at the ends of a line can't say it.
- **The mappings between the views are written down: module to running part, running part to node, and protected data to the place that stores it.** One module can stand in several running parts.
- **A plan never stands in a current view. It is labeled as proposed, and kept apart.** This holds until the code does it.

Which views a change touches:

| The change | Open these | Usually unchanged |
| --- | --- | --- |
| A new module, or a new use | Modules, the mapping to running parts, and who leads it | What runs, deployment |
| A new outside system | Connectors, the module that owns the adapter, the network paths in deployment, and the sequences that use it | |
| A new running part, or another copy of one | What runs, deployment, the mappings, and every rule that relied on one copy | Modules |
| A new state, or a changed rule | Data, the state table, and the sequences | What runs, deployment |
| The same things for a second place or a second company | Data and its rules, what modules are responsible for, and the sequences | What runs, deployment |
| A change inside one module | None | All |

In a patch, go through all the views. Where nothing moves, write "unchanged" and the reason. Otherwise nobody can tell a view that stays from a view that you forgot:

```text
Patch: a second courier company uses the same lockers
Status: proposed. The current views stay as they are until the code does this.

Data        ADD     Company. Every courier and every parcel belongs to one company
            Rule unchanged: at most one active reservation for a compartment, now across companies
Modules     CHANGE  parcels: a parcel names its company
            Uses unchanged
What runs   unchanged: the same API and worker serve both companies, through one database
Deployment  unchanged
Sequence    reserve a compartment: unchanged. The database refuses the second courier, whichever
            company sent them
Check again the allowed uses, and the scenario "couriers from two companies want the last compartment"
```

## In which words

- **One thing has one name, in every view, in the documents and in the code.** The mappings and the checks join the views by name.
- **A use that isn't listed is forbidden. A use that has to be there is listed as "must use".** Module A uses module B when A is only correct if B is. That isn't the same as a call, and it isn't the direction of the data. A module that reacts to another's events uses that module.

| Write | Instead of | Why |
| --- | --- | --- |
| "module" for code, "running part" for what runs | "component" by itself | It is something that runs in Views and Beyond, a group of functions in C4, and either one in UML |
| "accepted by the provider" | "sent", "delivered" | The provider took the message. Nobody knows yet whether it arrived |
| "the outcome is unknown" | "failed", after a timeout | It may have worked |
| "passed on at least once" | "sent" | It can arrive twice |
| "started by after(5 minutes)" | "runs regularly" | The event that starts it has a name |
| "none" | An empty field | A reader can tell empty from forgotten |

A row for a connector reads like this:

```text
Worker to message provider, HTTPS request
Waits       Yes, for 10 seconds
Guarantee   The provider accepted the message. Not that it was delivered
On failure  After a timeout, the worker asks for the status of that message. It sends the message
            again only when the provider doesn't know it
```

Keep UML's symbols for UML's meanings. A filled arrowhead is a call that waits. A filled diamond is a part that is deleted together with its whole, and never "is deployed in".

The key for a sequence in text, with one line for each message:

```text
a ==> b            a call or a request, the sender waits
a ..> b            a reply
a --> b            a message that nobody waits for
alt [..] else [..] at most one of the paths      opt [..]  only if the guard holds
loop [..]          repeated while the guard holds
@ after(5 minutes) the time event that starts the next message
{0..2 s}           a limit between two moments
```

## How to compare it with the code

First compare the views with each other:

1. **Every participant in a behavior view is an element of a structural view, and every message travels over an allowed use or a connector.**
2. **Only the module that owns an adapter talks to the outside system behind it.** Check that every message to a provider comes from that module.
3. Every module has a running part, and every running part has a node.
4. Every place that stores protected data is marked for it.
5. Every rule across entries names the module that enforces it.

A miss here is a contradiction in the description. Find out which view is wrong before you correct one.

Then look in the code:

| View | Where to look | What that misses |
| --- | --- | --- |
| Modules | The tree of packages | |
| Uses | The imports between packages. Keep the whole imported path, or an import that reaches past a public interface looks allowed | SQL on another module's tables, a call through a name in a string, and everything that happens at run time |
| What runs | Entry points and process definitions, and what the platform really starts | |
| Connectors | Clients, database drivers, readers of queues, and routes that receive callbacks | |
| Deployment | The infrastructure configuration, and the platform's own records | A line between two nodes is a planned route, not proof that it works |
| Release | Build files, image definitions, migrations and the release pipeline | |
| Behavior | Tests named after scenarios, traces and logs | Races, when the tests run the steps in the order that was drawn |

Then hold what you found against the design. A **divergence** is in the code only. An **absence** is in the design only. A missing "must use" is a finding, and a "may use" that the code doesn't need is harmless. Report every divergence and every other absence that the design entry doesn't name yet, with the place in the code. When the design is right and the code breaks it, it's a defect: open a ticket. When the design doesn't fit, or nobody can say which side is right, ask whoever decides the design, and quote both sides. A pushback says where the two disagree, not which one is wrong. The developer and the architect settle that.

Three rules for reading code against a view:

- **A rule that every running copy has to obey is enforced in the one place that all copies share.** Find that place in the code. It is mostly a constraint or a transaction in the database.
- **Order exists only along one lifeline, and from the sending of a message to its receipt.** A lifeline is the column of one participant. Don't report another order as a break when no message or shared record forbids it.
- **A reply proves only what its sender promised.** Look at which status the code sets after a reply, and what that status claims.

## What a break looks like

| What you find in the code | What it breaks |
| --- | --- |
| An import that the list of uses doesn't have | The module view. Often a publisher now calls the module that reacts to its events |
| An import that reaches past a public interface | The other module's private code. The use is allowed, but the way isn't |
| SQL on another module's tables | Who owns the data. No import check sees it |
| A "must use" that is missing | For example, a read of protected data that is no longer logged |
| A package that no view knows | Either the code does something that nobody agreed to, or the design is behind |
| A lock, a cache or a counter in memory, in code that runs in more than one copy | The rule that belongs in the shared place |
| A check in one transaction and the write in another | The promise in the sequence |
| A client for a provider outside the module that owns the adapter | The rules for retries and repeats. This caller doesn't follow them |
| "Sent" or "confirmed", set after an acknowledgment | What the reply proves |
| A handler for events or callbacks without a path for a repeat | What the connector guarantees |
| A second copy of a worker, or a queue in memory | Every rule that relied on one copy, and events that are lost when the process stops |
| A second database, or a replica that accepts writes | Every rule that relied on one shared place |
| A migration that the previous version can't read | The release view. There is no way back |
| A field with protected data in a log | Where protected data is stored |

## Watch for

- **A view that was recovered from the code is evidence, never a new version of the design.** It shows what the code does, including its mistakes.
- **A list of uses that was changed so that a check passes.** That turns a design decision into a detail of the code. Report the break instead.
- **A check that tests something easier than the rule.** Write the rule first. Then write down what the check can't see.
- **Several agents who read the same code and agree.** That shows that the code is consistent. It doesn't show that the design is right.
- **Docs that follow every experiment.** Update them when a change has landed, not with each try on a branch.
- **Small changes that seem too small to write down.** Views go stale that way, one change at a time.
- **A view that nobody opens.** Suggest that it goes, once you know that it isn't the only record of something.
- **A new outside system, a new running part, another copy or a new team.** Go through all the views then, not when a calendar says so.

## Done when

- Every view has its key, its readers, its questions, its release and its status.
- The mappings have no gap, and every name in them is the same in the code.
- Every connector has its three answers, and they match what the code does.
- The patch names every view, with its change or with the reason why it stays.
- Every divergence, and every absence that isn't harmless, is named in the design entry, or on a ticket with the place in the code.
- The current views show only what the code does now.
- The developer who made the change has confirmed them.

## Then open

- `subjects/describe_a_structure.md` for wording the rest of the document
- `subjects/compare_code_with_a_design.md` for the comparison itself
- `cache/describing/c4.md` when the views are drawn as C4 diagrams
- `cache/describing/design_models_and_patches.md` for writing a patch
- `cache/describing/architecture_description.md` when each view follows a declared viewpoint
- `cache/data/data_modeling.md` for the data and its rules
- `cache/judging/conformance.md` when the build should do the comparison
