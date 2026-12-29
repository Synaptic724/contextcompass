# Watching for drift

Drift is when something slowly goes another way than was agreed, and nobody has decided it. Each step is small and makes sense. So the ones who see it are those who come by with fresh
eyes, and that can be any role. **Everybody keeps an eye out, and whoever sees it calls it out.** That's no blame. Often the drift is the better way, and nobody has said so yet.

## What can drift

| What goes apart | What it looks like | Who is likely to see it first |
| --- | --- | --- |
| **The code and the design documents** | The design says "only Orders changes an order", and a night job does it, too | An `engineer` who builds there. The `design_engineer`, who compares them |
| **The code and the docs about it** | The docs lead to a file that is gone | An `engineer` who looks something up |
| **The code and the chosen methods** | The config says layered, and a screen reads the database directly | The `design_engineer` while reading changed code. The `architect` in a plan |
| **The code and the code standards** | New docstrings say less and less | The `design_engineer`. A second reader |
| **The design and what the owner wants** | People ask again and again for something that the design rules out | The `project_manager`, from what comes in |
| **The tickets and the work** | Commits that no ticket knows. A ticket that is done and still open | The `project_manager` in its round. The captain |
| **The boards and the tickets** | The board says one thing, the ticket another | Everybody who looks something up |
| **How we work and what we've settled** | Everybody does it differently from what the config or the special instructions say | The `project_manager`. Whoever is new |

## Whom to tell

| You've seen drift in | Tell | What they can do with it |
| --- | --- | --- |
| The design documents | The `design_engineer` and the `architect` | The one says what the code does and since when. The other says what was meant |
| The docs about the code | The `design_engineer`, and the `architect` when it's more than a detail | The one puts them right. The other sees whether the system has become something else |
| A method | The `architect`. The `design_engineer` often knows whether it's the only place | Sorts it: a better way, or a slip |
| The code standards | The `engineer`s, and the captain when there is one | Repair it, or change the line together with the owner |
| Tickets, boards, or how we work | The `project_manager` | Puts it right, or brings it to the owner |

A line is enough: where it is, what was agreed, and what is there now. It goes on the ticket that you're on, and as a message to the ones in the table. You don't have to know who is right, and you don't
have to stop your work.

## How it can go on

1. **Somebody calls it out,** with the place.
2. **The `design_engineer` looks whether it's one place or many,** and since when.
3. **The question goes to the owner and the `architect`: do we want this?** For the code standards, to the owner and the engineers.
4. **With a yes,** it goes into the config or the design, and from then on it's the way. **With a no,** it's drift, and the `project_manager` gives the repair a place in the plan.
5. **Whoever called it out hears how it ended.** Otherwise they won't do it again.

## Ways to keep an eye on it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **On the way** | Always | Each one says what it stumbles over. The `project_manager` asks about it in its round |
| **With every change** | Many agents build at the same time | The `design_engineer` reads the changed code anyway, and holds it against the methods and the standards |
| **A day for it** | Before a release, or when nobody trusts the docs any more | Each role goes through its own row above, and the `project_manager` collects |

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| It's called out while it's one place | It's called out when it's everywhere, and then it's too late to choose |
| "Do we want this?" is a real question | It means "who did this?" |
| An engineer who finds a wrong line tells the design engineer | It gets corrected on the side, or the design line gets changed to match the code, and nobody knows that they were ever different |
| Somebody decides | It stands on five tickets, and on none of them as a question |
