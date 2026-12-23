# Describe a structure: docs version

Purpose
- Write down how the code really hangs together, so that a reader can tell where a change belongs and what else it will reach.

Use it when
- You write or update a context doc.
- Your draft reads like a tour of the folders.
- A reader can't find out who writes a table, or what started a job at night.
- One part has two names, or one name covers two parts.

What to write down
- **What runs** (C4 calls these containers). List every program, and every store that the system needs. For each one: its name, its job, its technology, what starts it, and what stops working without it.
  - Two programs from the same code and the same release are still two.
  - A package that runs inside a program isn't one.
  - A database that another company hosts is yours when you own its tables. A service that you only call is an outside system.
- **The parts** (the components). A part is related behavior behind an interface of its own. For each one: its job in one line, the code that belongs to it, its public interface, the data it owns, and every program it runs in. This map from code to parts belongs in the context docs, because a design entry names no files.
- **Which folders aren't parts.** `utils` has no interface of its own, so it's shared code. `models` is sorted by technology, so its contents belong to the parts that use them. One part can also span several folders.
- **Six lists.** Each one shows what the others can't.

| List | Each line says | Take it from | What it can't show |
| --- | --- | --- | --- |
| Who uses whom (dependencies) | Which part uses which part or outside system, through what, and why | Imports and calls. For outside systems, the clients and their settings | Code loaded by name at run time. Objects passed in |
| Who writes which data (ownership) | The table, its owner, and every other place that writes it | A search for every write, in SQL and through the class that an object-relational mapper ties to the table. Then the database roles | Table names built from pieces. Scripts kept somewhere else |
| What starts by itself (entry points) | The job, worker, plug-in or script, what starts it, and its part | The settings of the scheduler and the deployment | Scripts that somebody runs by hand. Ask for them |
| Who reacts to which event (subscriptions) | The event, who publishes it, and who subscribes | The code, or the settings of the message broker | Topic names built from settings |
| What goes through which channel, such as a queue, a callback or a file (channels) | Who sends, who receives, what it carries, and where failures go | The code at both ends, and the settings of the message broker | The end that is in somebody else's system |
| What it takes to run it (operations) | The program or job, how to start and stop it, how to see that it's healthy, how many copies may run, and its alarms with their first steps | The settings of the deployment, the scripts, and whoever runs it | Whether the steps still work. Somebody has to try them |

- **Paths through data or events.** Two programs that share a database don't call each other, so the lists show both ends and not the way between them. When the order carries a promise, write the path in numbered steps, and say which writes are saved together.
- **Copies.** Say how many copies of a program run in each environment, when that changes an answer. A lock in one program's memory protects nothing once a second copy runs.
- **What it's based on.** The revision, what you left out and why, and what the lists can't show. Whatever you leave out can hide something, such as a business rule in a shared folder. Say whether each list is complete, or nobody knows what a missing line means.
- **Where it goes.** What runs, the uses, the starts, the events and the channels go in `src_architecture`. What it takes to run it goes there too, in a section "Running It", right after the one on booting. That one says what the program does by itself, and this one what somebody does from outside. Each part's own entry goes in `src_components`, in its guide's twelve fields, and so does the list of who writes which data.
- **No more than that.** For a small system, all of this fits on one page. Draw a picture only when the relationships are hard to follow in a table.

In which words
- **One name for each part,** the same in the design entry, in every context doc and in the code. A rename changes all of them.
- **Name the relationship:** imports, calls, reads, writes, publishes, subscribes to, starts. "Is connected to" can't be checked. Give it one direction and a purpose. Between two programs, add the protocol. Say whether you list direct ones only.
- **"Uses", not "may use".** What is allowed or required stands in the design. A context doc says what the code does now.
- **Facts that break the design go in too.** Mark each one as an open finding. Leaving it out hides it, and without the mark it looks as if somebody meant it.
- **"No other writer found", not "only Orders writes orders".** A search has blind spots. Write "only" when those are covered too, such as by database roles that refuse the other writers.
- **A pattern's name is a claim.** Use it only when the code keeps what the name promises. Otherwise write what holds and what doesn't.
  - *Modular monolith:* one program, and something enforces the boundaries between its parts. If nothing does, write "one program, seven parts, boundaries not enforced".
  - *Layered:* no lower layer uses a higher one.
  - *Outbox:* the event is saved in the same transaction as the change.
  - *Adapter:* one part owns the code that talks to the outside system, and nobody goes around it.
- **A state's name says what the system recorded,** not what happened in the world. If "sent" means that the provider accepted the message, write that.
- **Leave planned work out.** It stands in the patch until it's built.
- A filled piece, from a parcel service. The uses look clean, and only the writes show the problem:

```text
Structure at commit 9c41e07. "Uses" means a direct import.
Runs:      web app (2 copies); worker (same code, own process); database
Uses:      Billing -> Parcels, through its public interface, to read the weight
Writes:    parcels table: Parcels (owner). Also Billing's month-end job: OPEN FINDING
Starts:    month-end job, on the 1st, by the scheduler (part: Billing)
           label repair, by hand (part: Parcels)
Reacts:    ParcelDelayed: published by Parcels, Notices subscribes
Channels:  label requests: web app -> worker. Failures go to the table label_failed
Left out:  the shared folder. Infrastructure only, read and checked
Not shown: tariff rules, loaded by name from settings
```

How to compare it with the code
1. Fix the revision. Every line is true for that revision only. When something is live, read from the running system which one it is. It can be another one.
2. Start from what runs, not from the folder tree. Read what the deployment starts. Then look for apps in a browser or on a phone, which no deployment setting starts.
3. Settle the parts and the map from code to parts. A wrong map gives confident, wrong lines, so have a developer check it.
4. Make each list from the code and the settings, not from memory, the old doc or the patch. The patch says what was expected. After a build, read the code that changed, and report where it differs from the patch.
5. On an update, go through all six lists for the parts that changed. A change can add a job, a writer or a subscriber without one new import.
6. Check the lists against each other:
   - every name is a part or a program that you listed, spelled the same way
   - every outside system that the code calls is in the doc, with the right program calling it, in the right direction
   - every step of a path follows a line in one of the lists
   - every job and script belongs to a part
   - everything that runs is on a list, and everything on a list runs. Look from both sides

What a break looks like
- The doc names a part that the code no longer has, or the code has one that the doc never mentions.
- The scheduler starts a job that isn't on the list.
- The code calls an outside system that the doc doesn't show.
- A path has a step between two parts that no list connects.
- Two docs name different owners for one table. Either one doc is wrong, or two parts really write it. Look at the code before you correct a doc.
- The doc has no revision, or one far behind the release.

Watch for
- Boxes called `utils`, `helpers` or `models`. You're drawing the folder tree.
- An arrow from memory. "The web app talks to the courier" can hide two: the worker books the pickup, and the web app receives the status.
- One program with a list of unrelated jobs. Check whether it's really two programs.
- A clean list of imports that passes for the structure. Jobs, shared tables and events never show up in it.
- The same fact in two docs. Keep it in one, and point to it from the other.
- Detail without a use. Before you add it, name the wrong change that it would prevent. Signatures and class diagrams go stale, so generate them when somebody asks.
- A characterization test, which records what the code does now. In the tests docs, call it that. It doesn't prove that anybody wanted it.

Done when
- A reader who doesn't know the code can say where a change belongs, everything that writes a given table, and everything that runs without being called.
- Every line has a place in the code or the settings behind it.
- What the lists can't show is written down.
- The code works the way that each pattern name promises.
- A developer has confirmed the doc.

Then open
- `subjects/compare_code_with_a_design.md` to hold the lists against the design entries.
- `cache/describing/c4.md` when the doc uses C4, or when you can't tell a running program from a part.
- `cache/describing/structural_and_behavioral_views.md` when a path needs its order written out.
- `working/turn_a_plan_into_a_patch.md` to write the patch before the next change.
- `subjects/describe_how_to_use_a_part.md` and `subjects/describe_the_tests.md` for those two.
- `cache/describing/which_one_fits_an_unknown_structure.md` when nobody has named the structure, or only a folder's name suggests one.
- The pattern's own skill, such as `cache/deployment/modular_monolith.md`, before you write its name.
