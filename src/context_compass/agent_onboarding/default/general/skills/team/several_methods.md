# Several methods at once

Purpose
- Say which method counts for what when a part uses more than one, and how little of them you have to open.

Use it when
- The config, a design entry or a ticket names more than one method, structure or pattern
- Two skills want different things

**For one piece of work, nobody reads all of them.** The design entry already says what must stay true. A method only tells you how to get there. So open the ones whose question your piece touches: one or two for most pieces, and seldom more than three. When a piece seems to need more, it's often too big. Ask the project manager whether it can be cut.

## Look wide, choose, go deep

While a design is worked out, it's the other way around. The architect needs to see everything before anybody can choose:

1. **Look.** For every question that the config leaves open, and that this system really has, open the category's `INDEX.md`, and then its "Which one fits?". The architect has the common ones from its start. Now you know what there is, and where each one works best.
2. **Choose.** The architect leads. For each question, it shows the owner two or three that fit, by name, with the plain way beside them, what each one gives, costs and rules out, and its recommendation. It says which of them go well together (the table below), and the owner picks one or several. Everything else closes again.
3. **Go deep.** Open the whole design version of everything that was chosen, also when that's more than three. From here on, you design by their rules. Each one names at its end what it works with, and that opens the next ones.
4. **Hand it on.** What was chosen stands in the design entry, with its category, and the project manager copies it to the ticket. That opens the coding version for the developer, the docs version for the design engineer, and the planning version for the project manager.

A name that is `locked` skips the first two steps. For the development cycle, the project manager goes the same way.

## Who decides what

Each category answers one question. That's why methods from different categories can be on at the same time.

| Category | It decides | Open it when the piece |
| --- | --- | --- |
| `domain` | What the words mean, and which object keeps a rule | Adds or changes a rule |
| `contracts` | What the other side may count on | Changes something that crosses a border |
| `data` | The saved form, and how it changes | Changes stored data |
| `people` | Whose outcome counts, and which examples show it | Changes what somebody sees or gets |
| `risk` | Which claim has to hold, and which doubt is settled first | Touches that claim |
| `construction` | Which small step comes next | Is your first one that is built this way |
| `deployment` | What gets released together, and what may share a database | Goes from one program or module into another |
| `code` | Where a feature's code lives | Adds a feature or a folder |
| `dependencies` | What the rules may import | Adds an import across that line, or an outside system |
| `communication` | Whether a part asks another one, or tells it what has happened | Starts work in another part |
| `processing` | How work in steps is divided | Adds or moves a step |
| `extension` | Who supplies the extras | Adds one |

Patterns, such as a repository or a retry, work inside these. The developer chooses them, unless the design entry names one.

## When two want different things

1. **A promise in the design entry comes before every method.**
2. **Then the method whose question it is.** Where a file goes is for `code`. What that file may import is for `dependencies`.
3. **Two names from one category answer the same question.** The design entry says which one counts for which part, or for which call.
4. **When that doesn't settle it, the architect does.** The answer goes on the entry's line "Made with", with its reason, so that nobody asks twice.

**What comes first?** The example that both sides agree on, then the contract, then the test, then the code. A change to stored data goes live before the code that needs it.

## What they take from each other

| Together | What that means |
| --- | --- |
| `vertical_slices` and `hexagonal` | The feature folder is the outer cut. The direction of the imports holds inside it. A simple query stays one function |
| `vertical_slices` and `modular_monolith` | The module is the outer cut, and the slices live inside. Modules meet only through their public operations |
| `domain_driven` and any `deployment` | A bounded context can be a module now, and a service later. It doesn't have to become one |
| `domain_driven` and `functional` | The object says whether it may change. A pure function says whether the change fits. One operation saves it |
| `contract_first` and `component_based` | The contract is complete first. Then the part behind it can be swapped |
| `domain_driven` and `test_driven` | Identity, ownership and what is saved together are settled with the architect. The tests shape the rest |
| `hexagonal`, `onion` and `clean` | They answer one question, and the same code can satisfy all three. Use the name whose words make the disputed decision visible |
| `event_sourcing` and `cqrs` | Two decisions: what the truth is, and what people read from. Each works alone. Together they bring the duties of both |
| `event_sourcing` and a duty to delete | Settle it before the first event is saved |
| `microservices` and one save | What has to hold at the same moment stays in one service. Two that share a table can't be released apart |
| `microservices` and one team | Modules in one program, until one part has a need that was measured, or a hard requirement from outside |
| `event_driven_architecture` and direct calls | The part that owns the data decides by request. What it has saved tells the others. One piece of work gets started in one way only |

**One action is saved once,** whatever the methods are called. Two operations that each save are two actions, and the design has to allow what people see in between.

## What to open

| You are | Open |
| --- | --- |
| Working out a design | "Which one fits?" for every open question, then the whole design version of everything that was chosen |
| Planning a piece | "Rules" and "Steps" of the one to three that it touches |
| Checking a plan | "Rules" and "What to look for in a plan" of the same ones |
| Reading somebody's change | "Rules" and "What a break looks like" of the one that it touches, in the developer's version |
| Writing a docs patch, or bringing the docs up to date | "What to write down" of the one that the ticket names, in the docs version |
| Making a small fix | Only the one that the broken line comes from |
| Back after a compaction | Everything from your start again, then the documents that your ticket names, and the methods by the row above that you were in |
