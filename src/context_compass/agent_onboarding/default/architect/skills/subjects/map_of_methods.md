# Map of methods, architectures and principles

Purpose
- Know what there is, so that you notice when a piece asks for something that nobody has named.

Use it when
- You design, plan or build. The map stays on your list, also once the project has chosen.

Each line has the sign that asks for it. The name is also the page: `cache/<category>/<name>.md`, in the cache that your skill lists name. (A) is only in the architect's folder, and (D) only in the developer's. Where two names could fit, the category's `INDEX.md` leads to its "Which one fits?".

## The shape of the whole: `design`

| Question | Name | Look at it when |
| --- | --- | --- |
| `deployment`: what ships on its own? | `modular_monolith` | One team ships one program, and its business areas change for their own reasons |
| | `microservices` | One part has a proven need for its own release, load or isolation, or several teams wait for each other |
| | `micro_frontends` | Several lasting teams each own a user task in the same product |
| | `serverless` | Work is short and comes in bursts, and nobody wants to run a host for it |
| `code`: where does a feature live? | `vertical_slices` | Most changes are about one feature, from its screen to its query |
| | `layered` | Many callers need the same rules, and rules, screens and storage change apart |
| `dependencies`: what may the rules know? | `hexagonal` | Several ways in need the same rules, or an outside system will change or fail |
| | `onion` | A rich model has to outlive the technology around it |
| | `clean` | Some rules hold for the whole business, and others for one task only |
| `communication`: how do parts talk? | `event_driven_architecture` | Several programs, or parts that run apart, react to the same decision, and more keep coming |
| `processing`: how is work in steps cut? | `pipes_and_filters` | Data moves one way through steps that change for different reasons |
| `extension`: who supplies the extras? | `microkernel` | Others write optional features, or release them on their own schedule |
| `principles`: which part does what? | `grasp` | The question is "where does this go?": who creates it, who decides, who holds the rule |
| | `information_hiding` | You can name what will change, and more than one part would have to know it |
| | `solid` (D) | One request means edits in many places, or breaks what belongs to others |
| | `refactoring` (D) | A change is coming, and the shape of the code is in its way |
| | `take_structure_out` (A) | Layers only pass values along, or an interface has had one version for years |
| `concurrency`: what runs side by side? | `structured_concurrency` (A), `task_scopes` (D) | Several things wait at once, and something has to happen after all of them have ended |
| | `python_without_the_gil` | Threads are meant to really compute side by side, on the build without the GIL |
| | `shared_state_in_threads`, `several_locks` (D) | Threads change the same value, or one step needs two locks |
| | `bounded_queues`, `cancellation_and_timeouts` (D) | A fast step feeds a slow one, or something may hang |
| `storage`: how are facts kept? | `event_sourcing` | People keep asking how things stood at a past moment, and a missing answer costs money |
| | `cqrs` | Rules and screens need different shapes of the same data |
| | `functional_core` | Several ways in share a rule, or somebody asks later why it answered as it did |
| | `enterprise` (A), `domain_model`, `transaction_script`, `repository`, `unit_of_work` (D) | It's open where the rules, the operations and the storage work of a part belong |
| | `stored_answers`, `two_changes_at_once` | Somebody wants a cache, or two people change the same thing |
| `failure`: what if the other side fails? | `resilience`, `integration` (A) | A part depends on something slow, gone or silent, or two systems exchange work |
| | `retries`, `timeouts`, `circuit_breakers`, `bulkheads`, `idempotency_keys`, `transactional_outbox` (D) | You build one of these answers |

## How you get there: `methodologies`

| Question | Name | Look at it when |
| --- | --- | --- |
| `domain`: which words and rules belong together? | `domain_driven` | People use the same word and do different things, or rules interact and keep changing |
| | `object_oriented` | One thing lives on across many requests, and takes orders from several places |
| | `responsibility_driven` | The same rule is reached from several places, or one manager decides everything |
| | `agent_oriented` | A party can refuse, start work or propose another way, from what only it knows |
| `contracts`: what may the other side count on? | `contract_first` | Whoever relies on it can't change on the same day |
| | `api_design` | Programs that you don't control will call it over a network |
| | `a_package_for_others` | Other people install it, call it, or hook their own code into it |
| | `component_based` | A part will be replaced, or fails on its own schedule |
| | `event_driven` | Others react to a fact, and it has to be settled what the event means and promises |
| | `service_oriented` | Several consumers need one capability, or it belongs to somebody else |
| | `aspect_oriented` | One policy, such as logging or timing, means edits in many parts |
| `data`: which form keeps it right? | `data_modeling` | Several programs use the same facts, and a wrong one does harm |
| | `schema_evolution` | Data that exists already has to change its shape |
| | `functional` | A part is mostly rules, and they have to be tested and replayed alone |
| | `data_oriented` | The same simple work runs over very many rows |
| | `data_centered` | The work is to read and write structured streams, such as an import |
| | `structured_analysis` | The work is mostly data that moves between many people and systems |
| `people`: whose result counts? | `user_centered` | Nobody can show what people really do, or what stops them |
| | `use_case_driven` | One request can end in several ways that matter |
| | `behavior_driven` | Two people who know the job give different answers for the same case |
| `risk`: which doubt comes first? | `risk_driven` | Nobody can say why one part gets a deep design and the next one none |
| | `attribute_driven` | Several quality goals pull on the same structure |
| | `threat_modelling` | Something new crosses a line of trust: a role, a channel, an outside service |
| | `formal_specification` | An important rule depends on the order of events |
| | `constraint_based` | Choices that look fine alone break a rule together |
| | `model_driven` | The same structure has to reach many places and stay the same |
| `construction`: which small step is next? | `test_driven` | Several concrete rules meet in one part, and somebody knows the right answers |
| | `pattern_language` | Many decisions hang on each other |

## What belongs to one part

- **Object patterns,** such as a builder, a facade or a decorator, are in `cache/objects/`. A design names one at the part that needs it, and not for the whole system.
- **Logins and rights** are in `cache/access/`, **screens** in `cache/screens/`, and **a language model inside the product** in `cache/language_models/`. **When something goes through several states,** such as an order, open `cache/describing/state_machines.md`.
- **Checking a design:** `cache/judging/`. **Describing it:** `cache/describing/`.
- **Who creates, owns and cleans up a thing:** `subjects/who_owns_and_cleans_up.md`. That question comes up in every architecture.
