# Which one fits: what do you call the structure of this code?

Purpose
- Find out how code is really built, and use a structure's name only when the code keeps what that name promises.

Use it when
- Nobody can say what this is, and all you have is a README or a folder called `adapters`.
- The line "Made with" in a design entry is empty, or a context doc is about to use a pattern's name.
- You take over code that somebody else built, or plan a change in it, and can't tell how it's put together.
- Two people use the same name for it, and expect different things.

## The options

You can answer in four ways:

- **No name.** Say what is there: "One program, five parts, boundaries not enforced." That's a full answer. A simple design that works well needs no name.
- **A name.** The code keeps what the name promises, and you have checked it.
- **A name with its exceptions.** "Hexagonal, but the month-end report queries the database directly." Much real code is like this.
- **Can't tell.** Say what you have read, and where somebody would have to look.

Answer each question about structure by itself. The settings list them: `deployment`, `code`, `dependencies`, `communication`, `processing` and `extension`. "Modular monolith" says what ships together, and "hexagonal" says what the rules depend on, so one system can be both. One part can also have a name that the others don't.

A wrong name does more harm than none. It goes into "Made with" and onto every ticket, and it opens the wrong skills. Then somebody "repairs" the code toward a style that it never had.

## Ask first

Take these in order. What people call it comes last, because a name tells you what somebody wanted, and not what was built.

| Ask | Where you look | What the answer points to |
| --- | --- | --- |
| What gets released by itself, and what runs? | The release commands, the web and worker commands, the scheduled jobs | Several programs that go out one by one: maybe microservices. One program: look inside it |
| Where are the objects put together? | One entry point, followed to the place that creates things | One place that hands adapters to the rules (a composition root): maybe hexagonal. A loader with a list of extensions: maybe a microkernel |
| Where does a rule live that you know, such as "one parcel, one label"? | Every way in, followed to the saved data, and back to what the caller sees. Jobs and scripts count too | In code without a framework, a driver or a client: the rules are on the inside. In database classes and view functions: the framework's own way. In several handlers: each one has a copy |
| Who writes each table? | Every write, also in SQL, reports and repair scripts | One part for each table: the boundaries may be real. Several parts: the folders only suggest them |
| What did the last features touch? | The history of the code | The same role folders every time: layers. One folder each: slices |
| What do the tests of the rules need? | The tests | Only values: maybe a functional core. Stand-ins: maybe hexagonal. A database: the rules are tied to it |
| What do people call it? | The README, the folders, the people | A guess to hold against the other answers |

Imports alone don't settle it. They miss SQL on another part's table, a call by name, and a callback that gets registered at the start.

## The signs, and the check

Two or three signs together make a guess. One alone proves nothing, because each of them also turns up in other designs. The check decides. The third column is also what people often mean when they use the name, so ask them which promise they count on.

**What ships, and what can be added**

| What you see | Probably | Looks the same, and isn't | Check before you write the name | Open |
| --- | --- | --- | --- | --- |
| Several programs that call each other over the network, each with its own release | Microservices | A distributed monolith: the programs share tables, or have to go out together. A worker from the same code and the same release | Can one go out alone, while the others stay as they are and old messages still wait in the queue? Which programs can write its tables? What do the others do while it's down? | `cache/deployment/microservices.md` |
| One program, with packages named after parts of the business | Modular monolith | The same packages, but they import each other's inside, or read each other's tables. The names are only a plan | Does something enforce the boundaries between its parts, such as a check in the build? Do jobs, reports and repair scripts keep to them too? | `cache/deployment/modular_monolith.md` |
| A loader or a registry. A manifest for each extension. A package that the extensions import. Hooks such as `activate`, which only the core calls | Microkernel (plug-ins) | One implementation for each interface, chosen at the start: hexagonal, or plain injection. A dictionary from names to functions in the core: a dispatch table. Parts that are all required: modules | Does the program start and keep its promises with no extension at all? What decides which ones get in, and records it? | `cache/extension/microkernel.md` |

**How the code is cut, and what the rules depend on**

| What you see | Probably | Looks the same, and isn't | Check before you write the name | Open |
| --- | --- | --- | --- | --- |
| Folders named after roles, such as `controllers`, `services` and `repositories`. One service class has many operations on one kind of thing | Layered | The framework's own way: the rules sit in database classes and view functions, and the framework is imported everywhere. It has no skill here, so describe it in plain words | Does no lower layer use a higher one? Which pages, jobs or reports go around a layer? | `cache/code/layered.md` |
| A folder or a file for each request, with its handler, its queries and its tests. Some are short scripts, and others have rich rules | Vertical slices | Layers in disguise: feature folders with role folders inside, which call each other's services | Did each of the last features mostly touch one folder? Do the slices share only a small, named area, and never import each other? | `cache/code/vertical_slices.md` |
| Interfaces for storage, messages and the clock stand next to the rules. What implements them stands with the technology. One place puts the two together | Hexagonal, onion or clean | A folder called `adapters` or `use_cases`, while the rules still import the database library. Interfaces that pass the library's own types | Can the rules be loaded without the framework and the database library? That also finds an import through a helper. Do the interfaces use the application's own types? | See "Hexagonal, onion or clean?" below |
| Rules that import only data types, take the time as an argument, and return an outcome such as `Refused`. Handlers that read, call one function, and write | Functional core, imperative shell | Rules in a place of their own that still read the clock, a setting or a random number | Do the tests of the rules need only values: no stand-in, no database, no changed clock? | `cache/storage/functional_core.md` |
| Packages in the words of the business. Objects with methods such as `cancel`, which refuse what isn't allowed. A glossary that matches the code | Domain-driven design | Folders called `entities`, `repositories` and `services`. The objects only have fields, and every rule is in a service | Does an object refuse a wrong change by itself? Has somebody from the business seen the model? | `cache/domain/domain_driven.md` |

**Data, messages and steps**

| What you see | Probably | Looks the same, and isn't | Check before you write the name | Open |
| --- | --- | --- | --- | --- |
| A table with stream, version, type and data, and nothing ever changes a row. Functions such as `apply` or `replay`, which take a state and an event | Event sourcing | A list of events with another job. See "A table of events" below | If every table with today's state were gone, could it be made again from these events? | `cache/storage/event_sourcing.md` |
| Tables or views made for one screen, and something that fills them. Often folders called `commands` and `queries` | CQRS | One model behind two folders: the queries load the objects that the rules use, and convert them at the end | Do the screens read types of their own? Do the commands never look into the tables made for reading? | `cache/storage/cqrs.md` |
| A message broker. Events with names in the past tense, and handlers registered by type. A table of events that were already handled | Event-driven architecture | A job queue, whose messages are orders such as "send this email". Callbacks inside one program. A database that gets copied | Read a few messages. Do they say what has happened, or what somebody has to do? | `cache/communication/event_driven_architecture.md` |
| A chain of steps, or queues named after stages. One number follows each record through the logs | Pipes and filters | One procedure, cut into functions that all change the same object | Do the steps hand records to each other, or do they share one object? | `cache/processing/pipes_and_filters.md` |
| A status column, and the same conditions on it in many handlers. Dates such as `cancelled_at` that work as a status. A job that looks for rows whose time is up | A state machine that nobody has drawn | A status that any code may set | List every place that writes it. Does each change go through one? | `cache/describing/state_machines.md` (architect, developer) |

- **Hexagonal, onion or clean?** Onion often looks just like hexagonal in code, and the difference is mostly emphasis. Its signs are a domain model in the middle, then domain services, application services and infrastructure. Signs of clean are `entities`, `use_cases`, `interface_adapters` and `frameworks`, with presenters, and a request and a response model for each use case. When nothing decides it, write what they share: "The rules depend on no technology." Open `cache/dependencies/hexagonal.md`, `cache/dependencies/onion.md` or `cache/dependencies/clean.md`.
- **A table of events can be three things.** It's a list to send (an outbox, where a row is done once it's sent), a history for people (an audit log, beside a table that counts), or the stored truth (event sourcing). Events that get deleted after a while aren't the truth. Find out which one it is before anybody changes it.
- **Screens.** A class called `Controller` can be anything. Ask who changes what the screen shows. The view does, after the model has told it: desktop MVC. The controller, once for each request: web MVC. The presenter, for everything or only for the hard part: MVP. Nobody, because bindings do it: MVVM. Open `cache/screens/which_one_fits_structuring_a_user_interface.md`.
- **A class that wraps another one.** Ask what changes without it. It translates: an Adapter. It adds something, and the interface stays the same: a Decorator. It decides whether or when the other one is reached: a Proxy. It makes several calls look like one: a Facade. Nothing changes: it only forwards. Open `cache/objects/which_one_fits_adding_behavior_around_an_object.md`.

## What combines, and what clashes

- Names for different questions combine, and none brings another one along. Events between the parts say nothing about where the state is stored (event sourcing), or about what the screens read (CQRS). Check each name by itself.
- Some names rule each other out. Programs that have to go out together are one release, and not microservices. A part that the program can't do without is a module, and not a plug-in.

## What to do with the answer

- Answer the checks by reading, or on a copy. Never try one out on a live system.
- Write the name with the commit, the signs that you saw, and each exception with its place. A filled answer, from a shop:

```text
The shop at commit 4b2f9d1
Ships:   one program and a worker, from one release. Not microservices
Parts:   modular monolith. The build refuses every import past a part's api.
         Exception: the month-end job writes the orders table with its own SQL
Rules:   no name. They sit in the database classes
Events:  a list to send. Rows go once they're sent, so it isn't event sourcing
Unknown: which carriers get loaded. Their names come from a setting on the server
```

- **Design engineer:** put it in the context docs, as what the code does now, and have a developer confirm it.
- **Architect:** put it to the owner before it goes into "Made with". Keeping it is a new decision, made today. The code is no proof that somebody meant it. For each exception, either the code gets repaired, or the exception is agreed and written down.
- **Developer:** report an exception, and don't repair it on the side. A name that isn't in the design gives you no rule to enforce.

## What would change the answer

- It holds for one commit, and for the parts that you read. Look again when a change brings a new program, store, job or outside system, or when another team joins.

## Then open

- The skill in the last column, once the check holds. Each role has its own version.
- `subjects/describe_a_structure.md` (design engineer) to write it down.
- `working/recover_a_design.md` (architect) for what the code promises. That's a different question from how it's built.
- `subjects/choose_a_structure.md` (architect) when the name is clear, and the structure hurts.
- `cache/principles/take_structure_out.md` (architect) when nobody gets anything from it anymore.
- `cache/principles/refactoring.md` (developer) when its shape makes the next change hard.
