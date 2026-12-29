# Ready sets

Purpose
- Show an owner two or three combinations that work well together, so that they choose between whole answers, and not between forty names.

Use it when
- You know what kind of system it is, and you're about to recommend an architecture and methods.

How to use it
1. Find the two rows that come closest. Real systems are a mix.
2. Show both by name, with what they give and cost **in this system**. Beside them stands the plain set.
3. Say which one you'd take, and why. Then let the owner take out a name or add one.
4. Only the names for the whole system go on your list. The others are for the parts that need them, and stand there.

| Set | It fits when | For the whole system | At the part that needs it | What it gives | What it costs, and where it hurts |
| --- | --- | --- | --- | --- | --- |
| **Plain** | One team, few rules, and most of the work is storing and showing records | `[plain]` | `code/layered`, once several operations share a rule | Anybody can read it. The least to keep up | Rules spread out as soon as they get complicated |
| **Clear modules** | One program, several business areas that change for their own reasons | `deployment/modular_monolith`, `code/vertical_slices` | `construction/test_driven`, where several rules meet | A change stays in one place, and a module can move out later | Boundaries need a check in the build. A rule across two modules needs an owner |
| **Modules with hard rules** | The same, and people argue about words and rules | Clear modules, and `domain/domain_driven` | `dependencies/hexagonal`, where several ways in need the same rules. `people/behavior_driven`, where two people give different answers | The rules stand in one place, in the owner's words, and can be tested alone | Time from the people who know the rules. Translations between the models |
| **A core with plug-ins** | Others add features, or parts get swapped while it runs | `extension/microkernel`, `domain/responsibility_driven`, `principles/grasp` | `contracts/component_based`, where a part gets replaced | The core stays small, and extras come and go | A plug-in contract that is hard to change. Who owns and cleans up a plug-in has to be settled first (`subjects/who_owns_and_cleans_up.md`) |
| **A library that others build on** | People install it, call it and extend it | `contracts/a_package_for_others`, `principles/information_hiding` | `construction/test_driven`, where several rules meet | A small public part, and freedom behind it | Every public name is a promise for years |
| **Data in, data out** | Files, imports, reports, or data between systems | `processing/pipes_and_filters` | `data/data_centered`, where the records come in groups. `storage/functional_core`, where a step has real rules | Each step can be tested and run again | A contract for each step, and an answer for every item that fails |
| **A history that counts** | "How did it stand in March, and why?" is a daily question about one area | Clear modules | `storage/event_sourcing` and `storage/cqrs` in that area. `contracts/event_driven`, where others react to it | Every past state of that area can be shown and explained | Old event formats stay forever. Deleting personal data has to be settled before the first event |
| **Several teams, several releases** | Lasting teams each own an area, from building to being on call | `deployment/microservices`, `contracts/contract_first` | `communication/event_driven_architecture`, where several services react to one decision. `failure/resilience`, where one waits for another | Nobody waits for another team's release | No shared transaction. Each service needs its own release, monitoring and somebody who answers |

What goes on top of any set
- Somebody relies on a part and can't change on the same day, such as another team or a plug-in from outside: `contracts/contract_first`.
- Much runs side by side in one process: `concurrency/structured_concurrency`, and for whoever builds it `concurrency/task_scopes`.
- Something outside the team's control comes close to money or private data: `risk/threat_modelling`.
- Stored data will change its shape while people use it: `data/schema_evolution`.

What goes badly together
- `deployment/microservices` with one small team. Nobody is left to run them. The exception is one part with a need that was measured, or with a hard requirement from outside.
- `storage/event_sourcing` everywhere. It earns its place in the one part whose past counts.
- `domain/domain_driven` when nobody who knows the rules has time. Then the model is built on guesses.

Watch for
- Two names for the same question, such as `dependencies/hexagonal` and `dependencies/onion`. The same code can satisfy both, so one name is enough.
- A set that you like because it's complete. Ask what each name would settle here. Take out the ones without an answer.
- The owner says yes to the first set at once. Show what it costs them in a normal week, and ask again.

Done when
- The owner has compared at least two sets, and has picked the names.
- Each name has a reason in this system, and something that would change it.

Then open
- The whole page of each name that was picked, and "What they take from each other" in `agent_onboarding/default/architect/skills/subjects/several_methods.md`.
- `working/find_the_path.md`, step 6, to write it down.
