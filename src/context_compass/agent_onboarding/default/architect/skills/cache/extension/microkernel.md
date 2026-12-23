# Microkernel: design version

Purpose
- Decide what the core does on its own, what may plug into it, and what every plug-in has to promise.

Use it when
- People outside the core team will write optional features, or release them on their own schedule.
- Each user, customer or site needs a different set of optional features.
- The optional features change much more often than the core, and the core's rules are settled.
- The project's settings, a design entry or a design ticket names a microkernel or plug-ins.
- Existing code shows two or three of these together: a registry, manifests, a plug-in API, lifecycle hooks such as `activate`. One alone isn't enough to tell.

## Don't use it when

- **One team writes everything and ships it in one release.** Put an interface in the core, write an adapter for each provider, and pick one in the configuration. This plain way can be as good or better. The interface can become an extension point later, when others join.
- **The variation is a value.** Use configuration.
- **The system can't do its main job without the part.** That is a required dependency. Put it behind an interface that the core owns.
- **The part changes a rule that the core enforces.** Change the core first. A plug-in would hide the rule change where no reviewer looks for it.
- **The core's rules are still being discovered.** A contract would freeze them too early.
- **You only need to survive a crash or a slow part.** Run the built-in code in a supervised process of its own. Plug-ins add no isolation.
- **There is one plug-in and no plan for a second.** An interface with one adapter, or plain code, does the job.
- **Nobody can own the contracts,** help the people who write plug-ins, and run the version changes.

If the project's settings lock this in and one of these applies, say so once, with the reason. Then the owner decides.

## Ask first

Ask in the owner's words. The third question weighs the most.

| Ask | What the answer decides |
| --- | --- |
| "If every optional part were missing tomorrow, what must the system still do?" | The core's promise. Everything in the answer stays in the core |
| "Which rules must hold, whatever anybody plugs in?" | The rules that no plug-in may change |
| "Who writes the optional parts, and when do they release them?" | Your own team, in the same release: the plain way, or the light version below. Another team: a list with pinned versions. Outside people: a published contract, and a way to distribute plug-ins |
| "What is the next optional part that you expect? And the one after it?" | Whether one contract can carry both. If nobody can name a second one, leave the extension point out |
| "When a part is missing or broken, what do people see, and what can wait?" | What the core shows, what it keeps for later, and who gets an alert |
| "What does the part have to know? What must it never see?" | The data in the contract |
| "Will someone on the team read the code of every plug-in?" | If not, plug-ins run in a process of their own, with only the permissions that they need |
| "If we can't tell whether something went out, what is worse: sending it twice, or not at all?" | What to do when a provider can't say what happened to an earlier request |
| "When two plug-ins offer the same thing, who picks?" | Who owns that line of the configuration |
| "Does a new plug-in have to work at once, or can it wait for a restart?" | If a restart will do, nothing gets installed while the system runs, and the lifecycle stays small |

## What it costs

- You build and keep a registry, manifests, contract versions, a lifecycle, contract tests, and documentation for the people who write plug-ins.
- The start is slower, because the contract comes first. Each later plug-in is faster, if the extension point fits it.
- **Every extension point freezes a guess about how the system will vary.** If the real change has another shape, the contract, the core and every plug-in change together.
- A change inside a plug-in stays there. A change to a contract reaches all of them. In a plain application, the same change is one release.
- Every pair of core and plug-in versions that can meet needs a test.
- **Fault isolation and security aren't included.** They need a process boundary and permissions. A plain application can have both without plug-ins.

These choices move the cost more than the name does:

| Choice | Small | Large | What the large end brings |
| --- | --- | --- | --- |
| Who writes plug-ins | The core's team, same release | Other people, their own schedule | A published contract, versions, distribution, and protection from code that nobody on the team has read |
| How they are found | A list in the configuration | Installed and removed while the system runs | More work for discovery, admission and clean-up |
| Where they run | In the core's process | In a process or service of their own | Crashes stay outside. Calls copy data, and someone has to start, watch and restart the process |
| What they can reach | One job, through a narrow contract | The core's objects and data | Every inner part of the core becomes something that plug-ins depend on. Avoid it |

**The light version** can pay when one team writes everything, but another plug-in is really coming. List the plug-ins in the configuration, ship them with the core, and install nothing while the system runs. You buy two promises that a test can check: the core works with no plug-ins, and a person chose each plug-in by name. It is a close call, and an interface with adapters is just as defensible. Write down when you would fold it back, such as "a year later it is still the same two".

## How it shapes the parts

- **Core**: works on its own, enforces the rules, and owns every contract.
- **Extension point**: a named place where the core accepts plug-ins of one kind, for one purpose.
- **Plug-in contract**: everything that a plug-in there must do, and everything that it may rely on. The **plug-in API** is what the core offers in return.
- **Plug-in**: an optional part that translates between the contract and one provider, format or feature. The core never sees the provider's details.
- **Manifest**: the plug-in's description of itself. The core reads it without running the plug-in's code. It is a claim, not a proof.
- **Registry**: the core's record of what was found, what was admitted or refused, and why.

**What may plug in.** Ask this about every variation:

1. Is it optional? If the core can't do its main job without it, it stays in the core. An outside system that the core needs is a required dependency.
2. Does it change for reasons of its own, such as a provider's terms? If it changes only when your own rules or data change, it is configuration when it is data, and core code when it is behavior.
3. Does it leave the core's rules alone? If not, the core changes first, whatever else happens.

Three times yes means that it can be a plug-in. Try the smaller ways first:

| Way | Fits when | Limit |
| --- | --- | --- |
| Configuration | The variation is data | It adds no behavior |
| A built-in table from a name to a function | A few known behaviors ship with the core | A new one means editing the core |
| An interface with adapters | The core needs the outside system, and the technology varies | Usually one adapter is active. No registry, no lifecycle |
| A plug-in | It is optional, varies on its own, may come from others, and must fail without stopping the core | Contracts, registry, lifecycle, versions and containment have to be built and kept |

**How big the core is.** It is too small when plug-ins have to call each other, or when a rule lives in one. It is too large when provider names show up in it, and when a provider's new terms force a core release. In a business system the core can be most of the system. In a product such as an editor, most of the value can come from plug-ins. Both are right if the core does its main job alone.

**Optional doesn't mean that nothing is owed.** The core runs without the plug-in, but the work can still be promised. Keep it, show that it waits, and say who steps in and when.

**Decide eight things for each extension point:**

1. **Purpose**, in one sentence. If it needs "and" twice, it probably does two jobs.
2. **Calls and data.** Give each piece of work a key that stays the same on every attempt. Beyond that, give only what the job needs. Never hand over an entity, a repository or a database session, because everything in it becomes part of the contract. The core reads protected data itself and passes on the one piece that is needed.
3. **Outcomes.** Every result that the core has to tell apart, and what it does with each. For an effect outside the system you need four: done, refused, not done, and unknown. "Unknown" is the one that gets left out.
4. **Duties.** What a plug-in always does and never does. Such as: report trouble as an outcome, answer in time, answer a repeated key with the first result where the provider can recognize it, pass required parts on unchanged, never keep or log protected data, change nothing in the core itself.
5. **Plug-in API.** Such as the plug-in's own settings, and a way to report something. The plug-in reports. The core acts, under its own rules.
6. **Declared part.** What the manifest says, so that the core knows the offer before it runs any code.
7. **How many, and who chooses.** Such as: any number of carriers, and exactly one plug-in for each carrier name.
8. **Version and owner.** Who decides about changes.

**How plug-ins are found** follows from who writes and ships them:

| Who | Find them by | Mind this |
| --- | --- | --- |
| The core's team, same release | A list in the configuration | The list is part of what every release tests |
| Another team, own schedule | The same list, with pinned versions | Test every pair of versions that can meet |
| An administrator, on one installation | A folder, or installed packages | Whatever lands there is found. The order must never decide anything |
| Outside people, for many users | An installer or a catalog | Distribution, publisher identity, updates and removal become your job |

**Where plug-ins run.** Three protections get mixed up, and each needs its own controls:

- The **contract** shapes well-behaved code. It stops nothing.
- **Fault isolation** depends on the process, and on how the core calls. When a plug-in runs in the core's process, the core can contain an error and stop waiting for a slow answer. It can't contain a crash, used-up memory or a thread that never returns.
- **Security** depends on what the operating system or the runtime enforces. In the same process, a plug-in has every permission that the process has. That is acceptable only while the team reads every plug-in.
- Give plug-ins a process of their own when nobody reads the code, when they need another runtime, or when a crash would take something along that no existing process boundary protects. A background worker that is already separate can be enough.
- Start that process with only the permissions that the plug-in needs. It still shares the disk, the network and the database account that you let it use.
- Put plug-ins where the core's main job never waits for one.

Fill in this table for every extension point, and add what happens to the main job. Each row should end in "not affected". Only the last one may end in "protected by review", and only while the team reads every plug-in.

| What goes wrong | What the core sees | What the core does |
| --- | --- | --- |
| The provider is down | "Not done" | Keeps the work, tries again later with the same key, alerts someone |
| The plug-in raises an error | An error at the boundary | Records "unknown", asks before it tries again, counts a fault |
| It takes too long | The time limit passes | The same. The call may still be running |
| It keeps failing | Several faults in a row | Marks it failed, stops calling and offering it, alerts someone |
| It doesn't start | Activation fails | Releases what it had acquired, marks it failed, alerts someone |
| It crashes its process | The process ends | Starts the process again. Calls that were running are "unknown" |
| It reads or changes what it shouldn't | Nothing | In the same process, only review and checks before the release help |

**How plug-ins start, fail and stop:**

- Start all of them at startup when there are few and all are used. Failures then show up before anyone waits. Start them at first use when there are many and most sit idle. A failure then shows up in front of the first person who needs the plug-in.
- Say what counts as failed, such as three broken calls in a row. Say who starts it again, and what people see until then. Trying again doesn't cure a wrong setting or a bug.
- While a plug-in is failed, its work stays due. Don't let the core send it through another plug-in on its own, because somebody chose this one.
- A plug-in that you replace may still have open work. Keep it admitted as "retiring": it gets no new work, but it can answer for the old. A refused plug-in can't answer at all.

**How a contract changes:**

- Keep three numbers apart: the plug-in's release, the contract version, and the core's release.
- A change is breaking if any old plug-in would fail the new contract. A field that plug-ins may ignore is safe. A field that they must use, a new duty or a new required operation is breaking. The worst kind keeps a field's name and type and changes its meaning. Everything still fits together, and the result is wrong.
- Plug-ins that ship with the core change in the same release as the contract. Keep the version check anyway. It turns a wrong package into a clear refusal.
- Plug-ins that ship on their own take three releases. The core supports both versions, every plug-in moves, and the core drops the old version. The middle lasts as long as the slowest plug-in.
- Keep a feature that needs the new version switched off until every active plug-in has agreed to that version.

**With other structures:**

| Together with | Works when | Clashes when |
| --- | --- | --- |
| Hexagonal, clean or onion | They arrange the core. Plug-ins are adapters that the registry manages | Plug-ins reach past the plug-in API into ports or entities |
| Layers | The application layer calls the plug-ins | A plug-in calls the data layer directly |
| Modular monolith | Business modules stay required. Only optional edges plug in | A required module becomes "pluggable" |
| Microservices | An optional integration is a remote plug-in | The core becomes a thin router in front of required services |
| Events | Plug-ins only react to versioned events | The core needs an answer, or a plug-in counts on an order that nobody promised |
| Pipes and filters | Each step is a plug-in with one input and output format | A step depends on what another step did |
| A component framework | It supplies the registry and the lifecycle. You still decide what belongs in the core | Its lifecycle is taken as proof that clean-up is done |

**When you recover a design from code,** don't mistake these for a microkernel:

| You see | It is probably |
| --- | --- |
| One implementation for each interface, chosen at startup | An interface with adapters. The implementation is usually required |
| A fixed table from names to functions, inside the core | Built-in code |
| Modules with enforced boundaries, all of them required | A modular monolith |
| Parts that are deployed on their own and own their data | Microservices |
| Callbacks on events, with no manifest and no version | Events |

Read the registry's configuration too. That is where the core depends on plug-ins, and no import shows it.

## Rules

The developer has the same rules under the same numbers.

| # | Rule | Why, and where it ends |
| --- | --- | --- |
| 1 | The core does its main job with no plug-ins. Work that it still owes stays recorded and visible. | This is what "optional" means. If it doesn't hold, the core is too small or a plug-in does the core's work |
| 2 | The core owns every contract. Plug-ins use only the plug-in API, never anything else in the core. | If a provider shaped the contract, every new provider would change the core |
| 3 | The core never names a plug-in. It knows plug-ins only through the registry. | With one special case in the core, the contract no longer tells the whole story |
| 4 | Plug-ins never use each other. If one can't do without another, its manifest says so, and the registry refuses a cycle. | A plug-in that another one needs isn't optional anymore. Put shared behavior into the plug-in API |
| 5 | Every plug-in declares itself in a manifest. The registry checks it before any of the plug-in's code runs. | A plug-in that gets refused never had the chance to do anything |
| 6 | Every contract has a version. The registry refuses a plug-in that shares no version with the core, and says why. | A mismatch shows up at the start as a reason, not later as a wrong result |
| 7 | The core's rules stay in the core. No plug-in can relax them. | Otherwise a rule depends on which plug-in is loaded |
| 8 | A plug-in's failure stops at the boundary and gets reported. It never damages the core's data. | In the core's process this covers errors and slow answers only. For crashes, use another process |
| 9 | When two plug-ins claim the same thing, a person chooses by name. The order never decides, and nothing replaces a choice that was refused. | Until someone chooses, refuse both. Otherwise a packaging mistake decides who handles real work |
| 10 | When a call may have had an effect outside, a timeout or an exception means "unknown", not "not done". Ask first, then try again with the same key. | A time limit ends the waiting, not the work. A call without such an effect can simply be tried again |
| 11 | Every clean-up is recorded at the moment of the acquisition. A plug-in that stops takes no new work, finishes what is running, and then releases. | A start can fail halfway, and a stop can hit running work |
| 12 | Every plug-in, and every stand-in, passes the contract tests of its extension point. | A manifest only claims. Tests show the behavior |

These are choices inside the style, not rules: how plug-ins are found, where they run, when they start, how many extension points there are, and who writes the plug-ins. The design still has to say what you chose.

## Steps

1. Write the core's promise with the owner. For each duty, say why it belongs to the core, and what happens to it with no plug-ins.
2. Write down the rules that no plug-in may change.
3. List what varies. Look at features, planned changes, change requests and past incidents.
4. Ask the three questions about each one. Write down the decision, also for what you turn down.
5. Decide the eight things for each extension point.
6. Decide how plug-ins are found, how they start and stop, how a contract changes, and where they run. Fill in the failure table.
7. Put the plain way beside it, with the same care for failures. Let the owner choose, unless the config locks the choice.
8. Write down the decision, and what would reverse it.

Steps 1 to 4 matter the most. Every plug-in depends on the contracts, so a wrong core is expensive to undo.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | The decision, its reason, the options that lost (the plain way among them), and when to reopen it. The core's promise. The rules that no plug-in may change. Every variation with its decision, including the ones that you turned down |
| SDD, or the HLD when there is none | The eight decisions for each extension point. How plug-ins are found and admitted. How they start, fail and stop. How a contract changes. The failure table |
| Design entry | What must stay true, such as "orders work with no carrier plug-in", "a carrier never learns what is in the parcel" and "one plug-in for each carrier name, chosen by the owner". The contract version. Where the eight decisions and the failure table are written out, because the developer builds from them. No files and no classes |

Reopen the decision when outside people will write plug-ins, when a plug-in handles data or runs code that the team can't review, or when the same few plug-ins stay and none is planned.

These changes need a design decision before any code: a changed contract, a new or removed extension point, a duty that moves between the core and a plug-in, another place to run, more access, or another version policy. Write it as before and after, with the version, the plug-ins that have to move, the options that lost, and the tests that will show it. A plug-in that keeps its contract needs no such decision. Which plug-in serves a name is the owner's choice, and it gets recorded with the release.

## What to look for in a plan

- It names the extension point and the contract version. A new operation, a field that plug-ins must use, or a new meaning changes the contract. Settle that first.
- It says what happens when the plug-in is missing, refused, failed or slow.
- Every call that can have an effect outside has a key, a time limit and a way to ask for the result. If the provider can't recognize a repeat or answer for an earlier request, the owner has accepted that risk.
- No file in the core contains a plug-in's name, a provider's name, or an `if` on what a plug-in provides.
- The plug-in imports only the plug-in API. A "quick lookup" in the core means that the contract lacks a field, or that the plug-in must not have the data.
- No rule from the core's promise gets decided in a plug-in.
- It adds no extension point that the design doesn't have.
- Every acquisition has its clean-up, and stopping says what happens to running calls.
- It says which versions can meet, including during a rollout with the old and the new release side by side.
- Its tests cover the core with no plug-ins, the contract suite, the refusals, and each row of the failure table.

## Watch for

- **"It's a plug-in, so it's isolated."** An operating system's microkernel isolates its parts. This style doesn't. Ask which of the two the owner means, and what enforces it.
- **Small edits that each look reasonable:** a special case in the core, a helper shared by two plug-ins, a version number that stayed the same. When code and design disagree, fix the code or decide to change the design. Never adjust the design quietly.
- **Every new plug-in needs a change in the core.** The contract came too early, or the boundary is in the wrong place. Redraw it before you add another one.
- **A contract that grows.** One more operation, then another, and the purpose no longer fits in one sentence. Decide whether it is still one extension point.
- **A trial that never ends.** The plug-in that lost its place stays in every release, with its settings. Retire it.
- **An old plug-in behind an adapter.** Allow it only if the old plug-in keeps every new promise. Otherwise refuse it.
- **Output that works outside every boundary,** such as a message, or a script in somebody's browser. No process boundary controls it. Limit what the output may contain, test the output itself, and keep a way to switch the plug-in off and replace what it produced.
- **A rollback that is meant to undo an effect.** It takes back code, not a message that went out.

## Example

An online shop. The shop team owns the core. A logistics team writes the carrier plug-ins and releases them on its own schedule. The shop team reviews their code.

With no plug-ins, the shop still takes orders and payment and reserves stock. It still decides which parcels need a pickup. The pickups wait on a list that the staff can see.

No plug-in may change these rules: a parcel leaves only when it is paid, stock never goes below zero, and a carrier never learns what is in the parcel.

| Variation | Optional? | Varies on its own? | Leaves the rules alone? | Decision |
| --- | --- | --- | --- | --- |
| Delivery fees by region | No | No | Yes | Configuration |
| Carriers | Yes | Yes | Yes | Plug-ins at the extension point "carrier" |
| A second express carrier, on trial | Yes | Yes | Yes | One more plug-in. The owner picks which one serves "express" |
| Payment provider | No | Yes | Yes | A required dependency behind an interface |
| Pre-orders | Yes | No | No. They take orders with no stock behind them | The core changes first |

- **Purpose of "carrier":** order the pickup of one parcel, and say what became of it.
- **Contract version 1:** gets a key, the address and the weight. Answers ordered, refused, not ordered or unknown.
- **Found by:** a list in the configuration with pinned versions, because the two teams release apart.
- **Runs in:** the background worker, with a time limit. Taking an order never waits for a carrier.
- **Why not the plain way:** the logistics team would wait for a shop release every time.
- **Reopen when:** the two teams release together, or a carrier wants to deliver its own code.

## Done when

- The owner agreed to the list of what works with no plug-ins, and to the rules that no plug-in may change.
- Every variation has a decision and a reason, including the ones that didn't become plug-ins.
- Every extension point has its eight decisions. "Unknown" is there wherever a call can have an effect outside.
- Every row of the failure table ends in "not affected", or the last one in "protected by review".
- The owner saw the plain way beside this one, or the config locked the choice. The decision says what would reverse it.

## Then open

- `cache/extension/which_one_fits_plugins_or_configuration.md`: nobody has chosen yet.
- `cache/dependencies/hexagonal.md`: the plain way, and how to arrange the core's own code.
- `cache/deployment/modular_monolith.md`: the core has business modules, or a built-in worker is enough.
- `subjects/contracts_between_parts.md`: work out what a contract promises.
- `cache/failure/resilience.md`: decide about time limits, trying again and the outcome "unknown".
- `cache/risk/threat_modelling.md`: code that nobody on the team has read will run here.
- `cache/contracts/a_package_for_others.md`: the core is a library that others install, or strangers write plug-ins that you never see, and somebody has to run the contract tests.
- `cache/describing/decision_records.md`: write down the decision and what would reverse it.
- `cache/describing/design_models_and_patches.md`: change a contract that is already agreed.
