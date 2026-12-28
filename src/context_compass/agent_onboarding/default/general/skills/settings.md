# The settings for a team, for designs, and for how the work is run

Purpose
- Say what the `team`, `design` and `dev_cycle` settings allow, and how they work together.

Use it when
- `team.enabled` is `ask`, and you're the first agent. Then the owner has to decide whether they want a team
- You are about to offer the owner a method, a structure or a development cycle
- A ticket or the config names one that you haven't opened yet
- Two settings seem to clash
- You're an architect or a project manager, alone or in a team, and need to know what you may offer
- The owner asks what so many agents and steps are for, or finds them too much
- A part has no design, and you have to know whether it needs one

Only the owner decides what stands in the config. Once they've said it in the chat, an agent writes it in for them, and tells the others who are running. An agent that thinks a setting is wrong says so, and leaves it alone.

## Whether there is a team

`team.enabled`:

| Value | What it means |
| --- | --- |
| `true` | Four roles work together: an architect, a design engineer, developers and a project manager. No code is written until all four are running |
| `false` | One agent or several work as they do without a team. The rest of this page is only for an architect and a project manager |
| `ask` | Nobody has decided yet. The first agent asks the owner once, and writes the answer here. Until then it counts as `false` |

**Ask first: "Do you build software for a living?"** With a no, say it in their words, such as: "I can do this alone, or bring in three helpers. One works it out with you, one builds it, and one keeps our papers true. That costs more, because all of us use your AI budget. We work only while this app is open. Nothing reaches your customers without your yes."

**Then recommend one of the two:**

- **A team is worth it** when people depend on the result, when it holds money or private data, or when several pieces run at once.
- **One agent is enough** for a small tool, a trial, or something that nobody relies on yet.

**This is what a team means for the owner:**

- **They get** a design that says what they want, docs that stay true, and somebody who notices when work stops.
- **They sign off every design** before anybody builds from it. For a small part, that's a page.
- **It costs more.** At least four agents run, and each one uses part of the owner's AI budget while it works. A piece of work goes through up to eight steps, also a small fix.
- **Old code gets a short design first,** and the owner signs it off, before somebody changes it. `design.required_before_code` can switch that off.
- **It needs** GitHub Issues, and Claude Code for every agent.
- **Agents do less by themselves.** Developers don't edit the docs, and the project manager hands out the work.

**When the owner says yes,** write `true`. Then the project manager comes first, because that role brings in the others. Ask the owner whether it may be you, so that they go on talking to the agent that they know. With a yes, read that role's list from its beginning. When they don't want a team, write `false`.

**One thing in Claude Code belongs to it:** ask the owner to type `/autocompact 1m` once. Otherwise it summarizes long conversations early, and an agent loses the detail in the middle of a piece. The value is saved for that model only, and counts in later sessions too. So when a running agent gets another model, they type it again in its window. Or one line in their own `~/.claude/settings.json` settles it for every model: `"autoCompactWindow": 1000000`. It's missing when a window says "This session is on auto", or when an agent gets compacted again and again.

**When a team gets too much for them,** ask which step they mean. Say what that step has found lately, which setting makes it lighter, and what they would lose. When the pieces only waited, say that first, because no setting helps with it. The owner decides, and nobody leaves out a step alone.

## How much design comes first

`design.required_before_code`:

| Value | What has to have a design before code changes |
| --- | --- |
| `part` | The part being changed. The first change to an old part gets it a short design entry, which the owner signs off. Other parts wait until someone touches them |
| `whole` | The whole system. No code changes until the owner has signed off the design for all of it |
| `new_only` | New parts. Code that is already there without a design carries on as it is |
| `none` | Nothing. A design that is signed off is still followed |

`part` is the default. **When a part has no design and doesn't need one,** the architect's check is a single line that says so. The context docs and the tests say what has to stay true. With `none`, the design loop only runs when the owner asks for it, and the developer still writes a plan.

**Only what the owner has signed off counts as a design here.** It doesn't have to be built: until then it's a patch. A draft doesn't count (`agent_onboarding/default/architect/skills/subjects/documents.md`, under "When a design counts").

## Whether the architect reads code

`design.architect_reads_code`. When the line is missing, it counts as `true`.

| Value | What it means |
| --- | --- |
| `true` | The architect may look into the code and the tests itself, above all to write a design or to recover one. The context docs and the source graph are its map: through the index, and only the section for the part in hand. It writes on the ticket what it has read, and on which commit |
| `false` | It puts the question on the ticket, and a developer looks. The context docs stay closed to it |

**It only reads, whatever stands here, and none of this at its start.** Code, tests and docstrings stay with whoever builds, and the context docs with the design engineer. Trying something out, looking at the live system and counting records are for whoever builds, too. When nobody else is there, the architect asks the owner who can look. With a single developer in the team, the project manager may name the architect as the second reader of a change, also with `false`.

## Whether the owner reads the code before a ticket closes

`owner_sign_off.code_changes`. When the line is missing, it counts as `false`. It counts without a team, too.

| Value | What it means |
| --- | --- |
| `true` | A ticket that changes code the project ships closes only after the owner has read that code. Tests or documents alone don't need it |
| `false` | A ticket closes when its own steps are done |

**Offer it only to an owner who reads code.** Each ticket then waits for them, so say that too: when they are away, finished pieces pile up.

## The four modes

Every category of methods and structures has its own mode, and so does the development cycle. A category that is left out counts as open.

| Mode | What it means | `names` |
| --- | --- | --- |
| `open` | The agent offers whatever fits, with the plain way beside it. The owner chooses | Empty |
| `choose` | The same, but only from the list. Different parts of the system can get different ones | The few that are allowed |
| `locked` | What is on the list is used, everywhere. Nobody offers anything else | The one that is fixed, or a few that belong together |
| `none` | Nothing from this category. The plain way is enough | Empty |

- **The config says what is allowed. The ticket says what is used.** What the owner chose goes in the HLD with the reason, and the cycle goes on the plan ticket. Every design ticket then names the cycle and what its part uses, and that opens the skills for them.
- **The architect brings it up, and doesn't wait to be asked.** For each question that this work has, it names two or three that fit, what each one gives, costs and rules out, and which of them go well together. The plain way stands beside them, so that the owner sees the difference. It recommends, and the owner picks one or several. For the cycle, the project manager does the same, and starts with the plain list.
- **What is allowed stands here. What was chosen stands in `config/roles/`.** Each file there belongs to one role, and only that role reads it. In `architect.yaml` are the architecture and the methods of the whole system, in `project_manager.yaml` the way of working. The role writes them down with the owner's yes. While they are empty, that role reads broadly at its start, and helps the owner find what fits. Once they are filled, it goes deep on them. `reads` is each role's own list of what it wants at every start, up to about 60,000 characters together, and needs no yes.
- **When something outside the list would fit better,** say what, why, and what the smallest exception would be. Go on with what the list allows until the owner answers.
- **When the owner names a way of working that has no skill,** say so once. Ask which version of it they follow, and what they expect to see. What they answer is what was agreed, and the team's own loops go on underneath.
- **When a locked one fits badly,** say so once, with the reason. The owner can keep it, make an exception for one part, or change it. An exception goes in the HLD.

## The names

The name in the config is also the name of the skill. The category is its folder in `cache/`. A cycle is in the folder of its kind: `agile`, `phased` or `risk_first`.

| Category | Names |
| --- | --- |
| `domain` | `domain_driven`, `object_oriented`, `responsibility_driven`, `agent_oriented` |
| `contracts` | `contract_first`, `api_design`, `event_driven`, `service_oriented`, `component_based`, `aspect_oriented` |
| `data` | `functional`, `data_modeling`, `schema_evolution`, `data_oriented`, `data_centered`, `structured_analysis` |
| `people` | `use_case_driven`, `behavior_driven`, `user_centered` |
| `risk` | `risk_driven`, `attribute_driven`, `threat_modelling`, `formal_specification`, `constraint_based`, `model_driven` |
| `construction` | `test_driven`, `pattern_language` |
| `deployment` | `modular_monolith`, `microservices`, `micro_frontends`, `serverless` |
| `code` | `vertical_slices`, `layered` |
| `dependencies` | `hexagonal`, `onion`, `clean` |
| `communication` | `event_driven_architecture` |
| `processing` | `pipes_and_filters` |
| `extension` | `microkernel` |
| `dev_cycle` | `scrum`, `kanban`, `xp`, `shape_up`, `waterfall`, `v_model`, `hybrid`, `spiral`, `evolutionary`. Or a whole kind: `agile` for the first four, `phased` for the next three, `risk_first` for the last two |

**What the lists don't say:**

- **The plain way is always allowed with `open` and `choose`.** `communication`, `processing` and `extension` have one name each, and it only says whether that style may be used. A direct call, one ordinary program and a setting need no permission. Layers count as a plain way for `dependencies`.
- **`api_design`, `schema_evolution` and `threat_modelling` aren't rivals of the others.** They go with whatever is on, also with `locked`, when a part has an interface for others, changes stored data or needs protection.
- **`agile`, `phased` and `risk_first`** in the list allow every name of their kind.

## How they work together

Each setting is a layer. The outer ones decide when, the inner ones decide how: first the cycle, then how much design comes first, then the methods and the structure, and inside all of it the build loop, which is the same in every cycle.

| Cycle | Fits best | How design and building go together | Clashes with |
| --- | --- | --- | --- |
| The plain list (`none`) | `part` | Design one part, build it, look at it, then the next | Nothing |
| `kanban` | `part` | The same. Design is a stage with a limit of its own, like checking | Nothing |
| `scrum` | `part` | The architect works one period ahead, on what the next goal needs. The owner looks at the end of each period | `whole`, because the design would be fixed before anybody has seen a result |
| `xp` | `part` or `none` | A short entry for this week's stories. The tests shape the inside of the code | `whole` |
| `shape_up` | `part` | Shaping is the design loop. The owner's bet signs off what the pitch promises | `whole` and `none` |
| `waterfall` | `whole` | The design loop runs once, for everything, and ends with the owner's sign-off. After that, a change to what was promised is a decision for the owner | `part`, `new_only` and `none` |
| `v_model` | `whole` | The same, and every promise gets its check when it's written | `part`, `new_only` and `none` |
| `hybrid` | `part` | First the few things that are fixed, such as a promise to somebody outside. Then the rest, one part at a time | `none` |
| `spiral` | `part` | Design goes first where the doubt is biggest. The next round starts when that is settled | `none` |
| `evolutionary` | `part` | Each step goes into real use, and what was measured there decides the next one | `whole` |

**When two settings clash,** the project manager says which two, and what would go wrong, before a design begins. It asks the owner, and doesn't choose by itself.

**Two locked names can also pull against each other,** such as services that each release alone and a cycle with one go-live for everything. The architect and the project manager hold the locked names against each other before the first plan, and say once what one takes from the other.
