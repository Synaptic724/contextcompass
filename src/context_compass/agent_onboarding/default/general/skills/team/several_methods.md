# Several methods at once

Purpose
- Say which method counts for what when a part uses more than one, and how little of them you have to open.

Use it when
- The config, a design entry or a ticket names more than one method, structure or pattern
- Two skills want different things

**Nobody reads all of them.** The design entry already says what must stay true. A method only tells you how to get there. So open the ones whose question your piece touches: one or two for most pieces, and never more than three. When a piece seems to need more, it's too big. Ask the project manager to cut it.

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
| `event_driven_architecture` and direct calls | The part that owns the data decides by request. What it has saved tells the others. One piece of work gets started in one way only |

**One action is saved once,** whatever the methods are called. Two operations that each save are two actions, and the design has to allow what people see in between.

## What to open

| You are | Open |
| --- | --- |
| Planning a piece | "Rules" and "Steps" of the one to three that it touches |
| Checking a plan | "Rules" and "What to look for in a plan" of the same ones |
| Making a small fix | Only the one that the broken line comes from |
| Back after a compaction | Only what the ticket in your hand needs |
