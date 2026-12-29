# Old code without a design

Somebody built it, it works, and nobody can say any more what was meant. The tempting mistake is to describe the code and to call it the design. Then nothing can
ever be wrong again.

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **Which part?** | `project_manager` | Whoever needs it next | The one part that the next pieces touch, and not the whole system |
| **Was it written down once?** | `architect` | `design_engineer` | An old design, ticket or note. Sometimes the design is only lost |
| **What is there** | `design_engineer` | `engineer` | What it does, who relies on it, and everything that changes its data |
| **What seems to be meant** | `architect` | `engineer`, who can count how often today's data breaks it | A list of lines that look like promises |
| **What was meant** | The owner | `architect`, with one case for each line | Meant, or an accident. For an accident: repair it, or leave it? |
| **Writing it down** | `architect` and `design_engineer` | The owner, for the yes | A design that the code can be held against, and its known differences |
| **What follows** | `project_manager` | `engineer` | Tickets for the accidents to repair, and for promises that no test shows |

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **Part by part** | The system goes on being used | Whatever the next piece touches gets its design first, as far as `design.required_before_code` in the config asks |
| **A map first** | Nobody knows what there is | The `design_engineer` writes one page about the whole, and the `project_manager` plans from it |
| **Leave it** | Nothing touches it, and it works | The docs say that there's no design for it, so that nobody takes them for one |
| **Take it out** | Nobody seems to need it | The `project_manager` asks who relies on it, the `engineer` shows what still calls it, jobs and imports too, and the owner says yes. Then it goes, from the documents as well |

**When the owner also wants it to change,** the `architect` can write down what it is now, what it should become, and the way across in steps that each leave a working
system.

## When the people who know it are leaving

| The question | Who can find out |
| --- | --- |
| What has to keep working, and who relies on it? Nothing gets switched off before that's clear | `project_manager`, with the owner |
| Is this the code that runs? | `engineer`, from the version that the running system reports |
| Who can get in, and has anybody ever put a backup back? | `engineer` |
| What starts by itself, and what writes the data? | `design_engineer`, from the code and from what really runs |
| What does only one person know, such as the last exception? | Whoever takes over handles a case that nobody has explained to them, while that person is still there |

**In old code, the design and the docs have often drifted far.** Whoever reads it and sees a place that no longer fits can call it out to the `design_engineer` and the
`architect`, also for a part that nobody is going to touch (`watching_for_drift.md`).

## How the roles can talk with each other

- **Architect to the owner:** "It does this. Did you want that, or did it just turn out that way?"
- **Design engineer to engineer:** "What are you afraid to touch in here?" is a good map of where to begin
- **Project manager to whoever built it, while they're still there:** "Which case did you handle last that wasn't in any document?"

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| It's enough for the next piece | It has to be complete before anybody may work |
| Surprises go to the owner | Surprises go into the design |
| The old notes are read before they're thrown away | They're tidied |
