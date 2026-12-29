# Adding a feature

Something new comes into a system that is there. The new part is often the smaller half. The bigger one is what it
touches. It can take an hour or weeks. The stages are the same, and in a small one most of them are a line.

## How it can go

| | Who usually has it | A small one, in an hour | A big one, over weeks |
| --- | --- | --- | --- |
| **What is wanted** | `project_manager` | Two lines on a ticket, with one real case | The owner's cases, and what somebody can do afterward that they can't today |
| **What it touches** | `design_engineer` and `engineer` | The `engineer` sees it while planning | The `design_engineer` says what is there today, the `engineer` what the docs don't say |
| **What will be true** | `architect` | "Every line stays true", or one new sentence that the owner says yes to | A design of the change that the owner signs off, with what stays as it is |
| **The docs before** | `design_engineer` | "None needed", or a few lines | A patch, which often shows a hole in the plan |
| **In what order** | `project_manager` | It goes to whoever is free | Pieces that each give somebody something, in one order |
| **Building it** | `engineer` | One engineer, with its tests | Several, with a captain who keeps the overview |
| **The docs after** | `design_engineer` | Only what isn't true any more | Every part that it touched, and what was noticed on the way |
| **Getting it to people** | `project_manager` | The owner hears how to try it, and it goes out with the next release | Somebody who will use it tries it, and it goes out with the owner's yes |

While it's under way, the `project_manager` doesn't wait for news. It reads what was added to the tickets, goes to
whoever is quiet, and keeps the Plan Board true to the tickets (`running_the_team.md`). Whoever comes across a design
line or a doc that isn't true any more calls it out to the `design_engineer`, and for the design to the `architect`
too (`watching_for_drift.md`).

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **All the stages** | It's big, or others rely on what it touches | As in the table |
| **Straight to it** | It's small, everybody knows what should happen, and the design that's there stays true, or none is asked for | `project_manager` to `engineer`, and then the `design_engineer` for what the docs no longer say |
| **Try it first** | Nobody knows whether people want it, or whether it works | An `engineer` builds a throwaway, and the `architect` looks at what it has shown |
| **Switched off until it's whole** | Several pieces belong together, and others go on working meanwhile | The engineers bring their pieces in early, and the `project_manager` gets the owner's yes for switching it on |

## When something happens on the way

| What happens | What can help |
| --- | --- |
| **The design says nothing about a case** | The `engineer` asks, and goes on with the rest. The `architect` decides it, or takes it to the owner when a promise or what people see would change. What nobody outside the part can notice, the `engineer` just decides |
| **The piece turns out too big** | Whoever builds says where it could be cut, and the `project_manager` cuts it so that each part gives a result |
| **Two pieces want the same rule or the same files** | Best seen before both start: the `project_manager` asks each which files it would touch. Later, the two settle who goes first, and the captain can help |
| **Several pieces need a line in the same file,** such as settings or routes | One piece adds those lines for all of them, before the others start |
| **Another place turns up that writes the same data** | It goes into the plan, with a word to the `architect`. When that changes the answer, the plan gets checked again |
| **Something else should be done** | It goes along only when this piece can't work without it. Anything else gets its own ticket |
| **It touches money, rights or stored data** | Somebody who didn't build it reads it: another `engineer`, or with only one, the `architect` when it may read code |
| **One part waits for an answer** | The rest goes through to the end, docs included. The `project_manager` gives the held part a ticket of its own |

## How the roles can talk with each other

- **Architect and engineer:** "Which line of the design does this serve?" and "This part promises something that your plan breaks."
- **Design engineer and engineer:** "These two places say something that won't be true any more. Did you mean that?"
- **Project manager and architect:** "What can go first, so that somebody has something to use?"

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| The question "who relies on this?" comes before the first line of code | It comes with the first complaint |
| Each piece gives somebody something | The pieces are "the database", "the backend" and "the screen" |
| What turns up on the way gets a ticket of its own | It goes along, because you're there anyway |
