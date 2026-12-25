# Structural and behavioral views: design version

Purpose
- Helps you describe a system in a few views that each show one kind of thing, so that you can find the one place where each promise is kept

Use it when
- A promise depends on what runs, how many copies run, what waits for an answer, or what can arrive twice
- More than one running part could break the same rule, and you have to decide where it is enforced
- One picture mixes modules, processes and machines, or an arrow means "calls" in one place and "sends data" in another
- Readers need different answers: where code belongs, what fails together, where protected data is stored
- The owner asks for 4+1, Views and Beyond, UML diagrams or "proper architecture views"

## Don't use it when

- It is a prototype to throw away, a script with one purpose, or a system whose folder tree, short README and tests answer every question.
- One process runs with one database, nothing happens in the background, and each rule lives inside one module. A C4 context diagram, a container diagram and the tests are enough. That is the plain way.
- Nobody will keep the views current. A stale view misleads more than a missing one.
- The diagrams have to generate the code. Views in text are too loose for that. It is model-driven design.

## Ask first

Ask the owner:

- "Which promises must never break? Which few situations worry you most?" They become the scenarios that test every view. Ask a developer which situations are risky, too.
- "When the screen says sent or confirmed, what must have happened by then?" A provider that accepted a message hasn't delivered it.
- "What may stop for a while, and what may not?" The answer decides how many copies run, and which parts may fail together.
- "Does anybody outside ask where the data is stored, and who can reach it?" Then mark protected data in the data model and in the deployment view.

Ask yourself:

- How many copies of each running part are there? How many during a release, while old and new run side by side?
- Who reads each view, and how much detail does each reader need?
- Did the owner name an approach? A name is a commitment:

| The owner says | They expect |
| --- | --- |
| **4+1** | Logical and development views (modules), a process view (what runs), a physical view (deployment), and scenarios that test the views against each other. Or a reason for each view that you drop. Don't drop the one that carries the biggest promise. That is mostly the process view |
| **Views and Beyond** | Views chosen for named readers from three kinds: module, component-and-connector, and allocation. Each has the same five parts: primary presentation, element catalog, context, variability and rationale. Around them stand a roadmap, the mappings and the reasons |
| **ISO/IEC/IEEE 42010** | Stakeholders and concerns first, a viewpoint for each view, and named links between the views |
| **UML** | Symbols that mean what the standard says. A filled arrowhead is a call that waits. UML is a notation. It doesn't choose the views |
| **C4** | Levels of zoom with a key on each diagram, and often only context and container |

4+1 owes all of its views. Views and Beyond owes only those that a reader needs. Settle which one holds before you draw.

The same view has other names in other approaches, and in documents that you find:

| Here | 4+1 | C4 | arc42 |
| --- | --- | --- | --- |
| Module | Development, and logical | Component | Building Block View |
| Data model | Logical | none | Building Block View, or Crosscutting Concepts |
| What runs (component-and-connector) | Process | Container, roughly | Building Block View, first level |
| Deployment | Physical | Deployment | Deployment View |
| A trace | Scenarios | Dynamic | Runtime View |
| Who leads each module | none | none | none |
| Mappings between views | Correspondences | none | Spread over the sections |

## What it costs

- Views take longer to write than a few C4 diagrams, and much longer to keep current. A change to a module boundary, a connector, a node or a flow with a promise updates a view too. A change inside a module updates none.
- Most of the effort comes before the first release.
- The words have to be learned.
- A wrong view gives false comfort to the person who relies on it.
- Views measure nothing. Speed and load need tests.

Take as much as the system asks for:

| The system | Take |
| --- | --- |
| One developer and one process | C4's context and container diagrams, and the tests |
| A small team, with several copies or a worker | C4's diagrams, and the three things that C4 lacks: a table of connectors, the list of allowed uses, and who leads each module |
| Several teams and services, or a regulator who asks where data is stored | The full set of views |

## How it shapes the parts

Every system has three kinds of structure at the same time, and behavior on top of them. Give each its own view.

| View | It shows | A line means | It answers |
| --- | --- | --- | --- |
| **Module** | Units of code, each with a responsibility | Is part of, may use, must use, or is a kind of | Where does this change go, and what else does it touch? |
| **Data model** | What is stored, who owns it, what is protected | A link, with how many at each end | Who may write this, and what must always hold? |
| **Component-and-connector** | What runs and what stores data, with the number of copies | A named interaction: a request, a transaction, an event, a callback | Where do the running parts meet? What waits, repeats or fails? |
| **Deployment** (allocation) | Running parts on machines and services | Runs on | What fails together? Where is protected data stored? |
| **Install** (allocation) | What is built and released | Is built into, is installed as | What does a release change, and what does a rollback bring back? |
| **Work assignment** (allocation) | Modules and who leads them | Is led by | Who has to see a change to this module? |
| **A trace,** such as a sequence diagram | One path, from a trigger to its outcome | A message | What happens in which order, and what does each reply prove? |
| **A state machine** | Every state of one thing | A transition | What is allowed now? |

A component-and-connector view is still structure. It shows what runs, not what happens first.

Three distinctions decide designs:

- **A module isn't a running process.** One module's code can run in two copies of a web program and in a worker. What it keeps in memory then exists three times, and each copy sees only its own.
- **"Uses" isn't "calls", and it isn't the direction of the data.** Module A uses module B when A is only correct if B is. A module can call another without relying on it, such as for a notice that may get lost. A module that reacts to another's events uses it without calling it, although the data flows toward it. So the publisher doesn't use its subscribers.
- **"Component" means three things.** In Views and Beyond it is something that runs. In C4 it is a group of functions inside one container. In UML it can be either. Write "module" for code and "running part" for what runs.

The connectors carry most of the promises. Treat each one as an element of its own:

| Connector | Does the sender wait? | What it guarantees, and what it doesn't | What the design has to settle |
| --- | --- | --- | --- |
| Request and reply | Yes | A reply means that it was handled. No reply means that the outcome is unknown, not that nothing happened | Look up the outcome before trying again. A lookup that changes nothing can simply be repeated |
| Database transaction | Yes | It is saved whole or not at all. A plain check can't see what another transaction is about to save | Let the store itself refuse the conflict |
| Event from a table that is written in the same transaction (outbox) | No | Every saved event is passed on at least once, so it can arrive twice | A repeated event changes nothing |
| Callback from a provider | The provider waits | Your 200 says that you received it, not what you did with it. The provider may send it again | A repeated callback changes nothing |
| Message to a provider | Yes | Accepted, not delivered | After an unclear outcome, ask for the status of that message before sending it again |
| Batch import | Yes | The batch as it stood at that moment. It may be incomplete or old | Never leave half a batch saved. Somebody hears about a failure before the data is needed |

## Rules

1. **Each view shows one kind of element, and each line in it has one meaning, stated in a key.** A module beside a server answers no question well.
2. **Each view says who reads it, which questions it answers, which release it describes, and whether it is current or proposed.** The questions settle what belongs in it. Without a release, nobody can tell an old view from a plan.
3. **One thing has one name, in every view, in the documents and in the code.** The mappings and the checks join the views by name.
4. **A use that isn't listed is forbidden. A use that has to be there is listed as "must use".** A missing required use is a break too, such as a read of protected data that isn't logged.
5. **Only the module that owns an adapter talks to the outside system behind it.** The rules for retries and repeats are there. A second caller goes around them.
6. **A rule that every running copy has to obey is enforced in the one place that all copies share.** A lock, a cache or a counter in memory holds for one copy only.
7. **Every connector says whether the sender waits, what is guaranteed, and what happens when the other side fails or sends twice.** A line without these answers leaves the promise open.
8. **Every participant in a behavior view is an element of a structural view, and every message travels over an allowed use or a connector.** If a message has no structure under it, either the drawing is wrong, or the structure has to change by agreement.
9. **Order exists only along one lifeline, and from the sending of a message to its receipt.** A lifeline is the column of one participant. Height on the page isn't time. When the order between two participants matters, draw the message or the shared record that enforces it.
10. **A reply proves only what its sender promised.** When a promise needs more, add the message that proves it.
11. **A rule across several entries stands in words beside the data model, with the module that enforces it.** The numbers at the ends of a line limit each link by itself. Two bookings that overlap can satisfy all of them.
12. **The mappings between the views are written down: module to running part, running part to node, and protected data to the place that stores it.** Contradictions hide between views that are each right on their own. Add module to lead when more than one person or team leads modules.
13. **A plan never stands in a current view. It is labeled as proposed, and kept apart.** This holds until the owner has agreed to it. After that, it stands in the HLD, which says where the whole is going. The design docs say what is built.
14. **A view that was recovered from the code is evidence, never a new version of the design.** An intended view never changes only because the code did. Decide first what should be true.
15. **Each view gives its reason, or names the decision behind it.** Without the reason, nobody can tell a decision from an accident.

The notation, the tool, the number of views and their detail are free. The keys, the mappings and the agreement between behavior and structure are not.

## Steps

1. Pick a few scenarios that carry the main promises or the main risks.
2. List the readers, and mark how much each one needs from each view: detail, some, or only an overview. Leave out a view that nobody needs.
3. Combine views that share readers and elements. The uses and the leads fit into the module table. What is installed fits under the deployment view. Then put the view with the biggest risk first.
4. Write the head of each view before you draw it (see below).
5. Draft each view only as far as the scenarios need it. Look inside a process only when its parts hold state that matters, or compete for something.
6. Draw a sequence for each scenario that carries a promise. Write a state machine for each lifecycle that matters.
7. Write the mappings as tables.
8. Walk each scenario through every view, and ask every view the same question. When the walk gets stuck, a view is missing something. When two views answer differently, one of them is wrong.
9. Trace each important promise through every view, with one row for each: what the view has to say for the promise to hold, and what would break it.
10. Name the rules that the build can check: the allowed uses, the messages in the sequences, and who owns each adapter.
11. Let someone new answer real questions from the views. Fix what they can't find.
12. Stop when the scenarios pass, and what is left are questions for the code and its tests.

The list of uses also gives the order of building. Modules that use nothing come first. Modules that nothing else uses can wait for a later release.

When there is code but no design:

- Find the modules in the tree of packages, the uses in the imports, what runs in the entry points and process definitions, the connectors in the clients and the callback routes, and the behavior in tests and traces.
- Look first for what the views would have prevented: a lock in memory, a write to another module's tables, a provider called from two places, and a status set on an acknowledgment.
- The result shows what the code does, mistakes included. Several agents who read the same code and agree don't change that. Ask the owner what was meant before any of it becomes the design.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | A first page that sends each reader to their view. The running parts and the connectors. The deployment view. The mappings. The sequences that cross running parts. The promise traces |
| SDD, or the HLD when there is none | One part in depth: its layers, its interface, its state machines and the sequences inside it |
| Design entry of a part | Its responsibility, the decision that it hides, the data that it owns, what it may use and must use, the rules that it enforces, and what its connectors guarantee. Its line "Details" says where the interface and the state machines are, because the developer builds from them |

The decision that a module hides tells a developer which changes should stay inside it.

**The head of a view:**

```text
View        What runs (component-and-connector)
Readers     Developers, and whoever runs the system
Answers     What runs, and in how many copies? Where do the parts meet? What waits, repeats
            or fails? Where must a rule be enforced so that every copy obeys it?
Shows       Running parts and connectors. No modules and no machines
Matches     Every running part has a node in the deployment view. Every message between
            running parts in a sequence has a connector here
Check with  The processes that the platform starts, and the connections that they open
```

**A sequence:**

- Choose one level and name it: the modules of one process, or the running parts. A browser, a database or a provider may stand at the edge as one black box. A lock inside the database, or a module of another process, may not.
- Draw the refusal and the failure, not only the happy path. The promise is there.
- Give each guard to a participant that can evaluate it. One copy of a program can't know what another copy is about to save. The database can refuse it.
- Ask which other orders the drawing allows. Your next step may run before the provider has your 200. If that 200 gets lost, the provider may send the callback again, so the design has to say what a repeat does.
- Name the time that starts something: `at(time)` or `after(duration)`. Write a limit between two moments as `{0..2 s}`. A guard that mentions time starts nothing. It is only checked when something else arrives.
- Say who notices when a timer stops. No message shows that.

**A state machine:** a table of from, trigger and to. Say what happens with a trigger that isn't listed, and with one that repeats. The notation handles one event at a time. Your system doesn't when two copies can change the same row, so each transition checks the state and changes it in one transaction.

**A deployment view:** for each node, which scenarios stop when it fails. Say where protected data is stored. Logs and backups are stores too. Say how old and new copies replace each other during a release.

**The interface of a part that others rely on:** operations, data types, meaning, restrictions, errors, what may vary, quality, the reason, and how to use it. Say which changes are saved together, what a repeat does, and what a caller does after a timeout. If a part behind it can be replaced, such as a provider, name the promise that a replacement has to keep. Write "none" where there is nothing, so that a reader can tell empty from forgotten.

**A change to an agreed design:** for each view, what changes, or "unchanged" and the reason. Then the alternative that you rejected, the open questions for the owner, and the scenarios to walk again. A promise trace often shows why an alternative fails. If two companies share the same lockers, for example, but each has a database of its own, no part can refuse a double reservation.

## What to look for in a plan

- **A lock, a cache or a counter in memory,** in code that runs in more than one copy. It holds for one copy only.
- **A check and a write in two steps.** Two requests can both pass the check. The store has to decide in the same transaction as the write.
- **A lock on the rows that a query finds.** When it finds none, nothing is locked. The lock has to be on a row that always exists, and every path has to take it.
- **A unique constraint for a rule about overlap.** It refuses only equal values. Bookings of different lengths can overlap without sharing a start.
- **A write to data that another module owns,** by an import or by SQL. It goes around the rules that the owner keeps.
- **A use in the wrong direction,** such as a publisher that calls the module which reacts to its events. Then a fault in that module breaks the publisher too.
- **A provider that is called from outside the module that owns it.**
- **A status that is set on an acknowledgment.** "Sent" because the provider accepted it, or "confirmed" because a callback got its 200.
- **A handler for events or callbacks that says nothing about the second delivery.**
- **A retry after a timeout, without looking up the outcome first.**
- **A second copy of a worker,** with nothing that keeps both from doing the same job.
- **A release step that assumes that old and new code never run together.** When copies are replaced one at a time, they do run together, so each migration has to work with both. If the old version can't read the changed data, there is no way back.
- **An argument from the height of a message on the page.** Height isn't time.

## Watch for

| What you see | What went wrong | What to do |
| --- | --- | --- |
| "Reservations" next to "PostgreSQL" next to "Host B" | Three kinds of thing in one picture | Split it into modules, what runs, and deployment |
| The module view and the view of what runs have the same boxes | A module was taken for a process | Write the mapping, with the number of copies |
| Two people draw the same dependency in opposite directions | The arrow has no agreed meaning | State one meaning in the key |
| A sequence without a refusal or a failure | Only the happy path | Add the alternatives that carry the promise |
| A database lock or another process's module beside the modules of one process | Mixed levels | Draw one diagram for each level |
| Nodes, but no word about what stops with them | The most useful fact of the view is missing | List the scenarios that stop for each node |
| Two views that contradict each other | The description is wrong somewhere | Settle which view is wrong, and correct it |
| Views that agree with each other, but not with the running system | The code or the description is wrong | Find out which before you change either |
| Every kind of view, each in full detail | Views for nobody | Keep those that a named reader needs |

## Example

A parcel service runs lockers. Couriers reserve a compartment from the van. The promise is that a compartment is never reserved for two parcels at the same time.

**Modules and uses.** Any other use is forbidden.

| Module | Owns | May use | Must use |
| --- | --- | --- | --- |
| reservations | Reservations, and the events about them | stations, parcels | none |
| notices | Sent messages, and the adapter to the message provider | reservations, parcels | none |
| parcels | Parcels, and the recipients' addresses (protected) | none | access_log |
| stations, access_log | Their own data | none | none |

notices reacts to the events of reservations. So notices uses reservations, and never the other way around.

**What runs.** The Locker API runs in two copies, on two hosts. One worker sends the notices and ends old reservations. All of them share one database. So the code of reservations runs in three places.

| Connector | Waits? | Guarantee | When it fails |
| --- | --- | --- | --- |
| Courier app to API, HTTPS | Yes | A reply means that it was handled | The app looks up the reservation before it tries again |
| API and worker to database, SQL | Yes | The database refuses a second active reservation for a compartment | The courier gets other compartments to choose from |
| Database to worker, events | No | At least once | A repeated event sends no second notice |
| Worker to message provider, HTTPS | Yes | Accepted, not delivered | The worker asks for the status before it sends again |

```text
Sequence: reserve a compartment   (modules of one API copy; app and database as black boxes)
Status: release 1, current
Key: ==> a call, the sender waits.  ..> a reply.  alt: one path, chosen by the guard in [ ].

courier app   ==> API entry       reserve(parcel, compartment)
API entry     ==> reservations    reserve(parcel, compartment)
reservations  ==> database        begin; save the reservation
alt [saved: the compartment has no other active reservation]
  reservations  ==> database      save the event; commit
  reservations  ..> API entry     reserved
  API entry     ..> courier app   the code for the door
else [the database refuses it]
  reservations  ==> database      roll back
  reservations  ..> API entry     CompartmentTaken
  API entry     ..> courier app   other free compartments
```

"Reserved" proves that the reservation and its event are saved. It doesn't prove that the recipient got a notice.

**The promise, traced through the views:**

| View | What it has to say | What would break the promise |
| --- | --- | --- |
| Data model | At most one active reservation for a compartment. reservations enforces it | Nobody is named as the one who enforces it |
| Modules | Only reservations writes reservations | Another module writes a reservation with its own SQL |
| What runs | Both API copies and the worker write through one database, and the database refuses the second | A check that only looks at the memory of one copy |
| Deployment | One database | A second one that accepts writes, such as one for each courier company that shares the lockers |
| Sequence | The refusal by the database is the guard | The check in one transaction and the write in another |

Every row is needed. When a double reservation gets through, one of these rows was broken, so look there first. A unique constraint on the compartment, for active reservations, is enough here, because two reservations clash only when they name the same one.

**Time.** A reservation that nobody uses ends `after(4 hours)`. The worker looks every five minutes, so it can last a little longer. When the worker stops, no reservation ends, and no diagram shows it. So the design names who gets the alert.

## Done when

- Every important promise has its trace, with one row for each view.
- Every scenario was walked through every view, and no walk got stuck.
- Every view has a key, its readers, its questions, its release and its status.
- Every connector has its three answers.
- Every module has a running part, every running part has a node, and all protected data has a place that stores it.
- Someone new found the answers to real questions in the views.
- What is left are questions for the code and its tests.

## Then open

- `cache/describing/c4.md` for diagrams that the owner can read too
- `cache/describing/state_machines.md` for a lifecycle
- `cache/describing/architecture_description.md` when someone asks for 42010 viewpoints, or for arc42
- `subjects/rules_that_must_never_break.md` to work out one promise
- `cache/failure/integration.md` and `cache/failure/resilience.md` for connectors that repeat or fail
- `cache/describing/design_models_and_patches.md` when an agreed view has to change
- `cache/judging/conformance.md` when the build should check the uses
- `cache/risk/model_driven.md` when the code has to come out of the model
