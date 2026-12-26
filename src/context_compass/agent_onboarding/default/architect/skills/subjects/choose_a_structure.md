# Choose a structure: design version

Purpose
- Find out which questions about structure this project has, and give each one the smallest answer that works.

Use it when
- You're at the options or the shape, and a question about structure is `open` or `choose`.
- Somebody puts one name on the whole system, such as "microservices" or "hexagonal".
- An agreed structure hurts: releases wait for each other, one part takes the others down, or a rule breaks between two parts.

Don't use it when
- A structure is locked and fits. Open its skill, and do it properly.
- The needs or the rules are what's unclear. Open `subjects/choose_an_approach.md`.

Ask first
- Which of these questions does the project have? Most rows can stay at the smallest answer.

| Question | Smallest good answer | A bigger answer, and what earns it |
| --- | --- | --- |
| What ships on its own? | One program, one database, one release | Modular monolith (one program whose parts keep their code and data private): people change the same code for different business reasons, nobody can say which code owns a rule, or a later split is plausible |
| | | One extracted service: one part has a measured need or a hard requirement that the others don't share |
| | | Microservices: several teams each own a stable business area, have to ship or scale apart, and can run what they build |
| Does one system serve several customers, branches or countries? | One system for all. Every record says whose it is | A part of its own, or an installation for each: their words differ, or they need their own place or release day |
| What runs in its own process? | The one program does everything | A worker process from the same code and release: slow or heavy work starves the rest, or one has to go on when the other fails |
| Where do heavy reads go? | To the main data | A read-only copy: reads were measured to be the problem, and readers can live with data that's a little behind |
| How do parts reach each other? | A direct call through a public interface. For one known job that can wait, a row saved with the change, and a worker | An event, saved with the change: several parts react to the fact, and nobody needs their answer |
| What stands between the rules and the outside? | An adapter for each outside system (code that translates for it), owned by the part that uses it | Ports and adapters throughout: the rules also have to stay independent of the database and the screens |
| Where does a business rule live? | One guarded operation that everybody calls (its write can't go through on facts that have changed) | A domain model: the same rules come back in many operations and change together |
| How does a variation get in? | A checked setting, for choices that the program already knows | Built-in adapters: new behavior that your own team writes and releases |
| | | Plug-ins: others have to ship their own code on their own schedule, data in an agreed format won't do, and the core's promises are stable |

- Then ask the owner:
  - Which changes have to happen together or not at all? Keep those in one part.
  - Who waits for whose release, and why? If manual steps are slow, automate the release first.
  - Who will deploy each running part, watch it and answer when it breaks? If nobody can, stay with one program.
  - Does something have to be kept apart? Ask what that means: its own login, store, network, service or audit. Its own login and one way in can be enough inside one program, if whoever set the requirement agrees.
  - When this part fails, what has to keep working?
  - Do you know the lines between the business areas from running such a system? If not, they'll move. A module is cheap to move, and a service isn't.

What it costs

| Answer | What you pay |
| --- | --- |
| Modular monolith | A few boundaries, a rule about who writes which tables, and a check in the build. Everything still ships and stops together |
| Worker process | One more thing to start, watch and restart, and a saved list of the work that it owes |
| Read-only copy | Data that's a little behind. Nobody may change data through it |
| One extracted service | The whole cost of running services, for one part: its own release, monitoring, a contract with versions, and somebody on call. While it moves, only one side may write |
| Microservices | All of that for each one. A rule across two of them loses its transaction. A lost reply leaves the caller not knowing what happened |
| Plug-ins | A public contract that's hard to change, checks on what may run, old versions to support, and unfinished work when one is removed |

How it shapes the parts
- Cut along business areas, not along technical layers.
- Each record has one part that writes it. The others ask that part.
- An interface that works inside one program is usually too fine-grained for a network. A part that moves out needs a new one.

Rules
- Name the question before you name a style. Styles answer different questions, and one system can use several.
- Start with the smallest answer, and let a named need push you further. For a separate service, the need is measured, or it's a hard requirement from a law, a contract or a security policy.
- For a measured need, try the cheaper moves first: automate the release, run more copies of the whole program, add a worker process or a read-only copy. A hard requirement may have no cheaper answer.
- Follow the strongest need. Don't count points. One binding need can earn one service. It doesn't earn a split of everything.
- Keep a rule that must hold at once in one part, with one transaction. Split it only when the owner accepts a state where one half is done and the other isn't yet.
- Give both candidates the same guard, failure handling and load before you compare them.
- A boundary that nothing checks won't hold. A check in the build sees only references in the code. It misses the nightly job that writes another part's tables. Give each job its own database rights, and test the real job.
- Don't build now for a split that may never come. Private data, public interfaces and no cycles between parts are enough. Events everywhere would give up today's simple transaction.
- The core has to keep its promises when no extension is ready. If you can't state them without naming one, the boundary is in the wrong place.
- A separate process isn't isolation by itself. It needs its own identity, access rights and limits.
- Count teams, not developers or agents. Agents make code cheaper to write. Somebody still has to run each service.

Steps
1. Go through the table, and write down which questions this project has.
2. Where nothing presses, take the smallest answer. Elsewhere, name the need. For a service, that's the number, or the requirement and who set it.
3. Take one step further, not all of them. Check whether that's enough.
4. Put the answers together, and look for clashes: parts that share a transaction but ship apart, services that share a database, an extension that can write the core's data.
5. Walk the bad days through it: two people take the last one at the same moment, an outside system is down, a job stops halfway, a release breaks one part.
6. Show the owner the smallest shape and the next step up, with the trade-offs, your recommendation, and what would change it. Name each one, also the smallest, such as "a modular monolith with vertical slices", because the design has to say which architecture it has.

What to write in the design
- One line for each question: the answer, the need behind it, and what would change it. Write "nothing asks for more" where that's true.
- Each part: what it owns, which data only it writes, and what it promises.
- The rules that must hold at once, and the part that keeps each one.
- How each boundary is checked.

What to look for in a plan
- A new service, queue, copy or plug-in that the design doesn't name.
- A part, a script or a scheduled job that writes another part's data.
- An event where the caller needs an answer. It needs a request, with a way to ask what happened.
- A worker that doesn't save what it still owes.
- A setting that has grown its own rules, expressions or rights.

Watch for
- Services that ship together, share a database or fail together. That's a distributed monolith: all of the cost, and no independence.
- Most changes touch several parts. The lines are in the wrong place.
- Running the services takes more time than building features. Go back toward one program.
- "It has to scale" without a number, and "isolated" before anybody asked what that requires.

Example
- An online shop has one team of four, and somebody asks for microservices.
- What ships on its own? One program with modules, because the four change it for different business reasons. The last item can't be sold twice, so stock and orders stay in one part.
- Invoices slow down the checkout: a worker process. Search was measured, and it slows down orders: a read-only copy.
- Three carriers: built-in adapters, chosen by a setting.
- Card numbers have to be kept apart. The payment provider holds them, and the shop keeps a reference. No service needed.

Done when
- Each question that the project has got its own answer, and no style name stands for the whole system.
- Every answer above the smallest names the need that earned it.
- Each rule that must hold at once has one part that keeps it.
- The owner has seen the smallest shape.

Then open
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` for what ships on its own.
- `cache/deployment/which_one_fits_one_system_or_one_for_each.md` for several customers, branches or countries.
- `cache/extension/which_one_fits_plugins_or_configuration.md` for variations.
- `cache/communication/which_one_fits_integrating_parts_of_a_system.md` for calls and events.
- `cache/processing/which_one_fits_processing_and_coordination.md` for a job in steps.
- `cache/storage/which_one_fits_separate_reads_and_writes.md` for heavy reads.
- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` for what the rules may depend on.
- `cache/domain/which_one_fits_structuring_business_logic.md` for where a rule lives.
- `cache/code/which_one_fits_vertical_slices_or_layers.md` for the code inside one program.
- `subjects/parts_and_boundaries.md` next, to cut the parts.
- `subjects/what_happens_when_it_fails.md` when the parts depend on an outside system.
- `subjects/record_a_decision.md` to write down each answer.
