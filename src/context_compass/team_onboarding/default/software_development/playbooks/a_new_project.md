# A new project

Nothing is there yet, or only an idea. What gets settled now shapes everything that comes later, and at the same time
nobody knows much. So the roles find out together with the owner, and write it where the next agent reads it.

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **What is it for?** | `project_manager` with the owner | `architect`, who reads on the ticket what the owner said | Who it's for, what they'd miss most, and from which day somebody should use it |
| **What should it be?** | `architect` with the owner | `engineer`, for what is easy and what is hard. `project_manager`, for what each way costs | An architecture and methods with their reasons, what it runs on, and a design of the first part |
| **How do we work?** | `project_manager` with the owner | Everybody, each for its own part | The way of working, the piece size, and how everybody reaches everybody |
| **How will the code look?** | `engineer` with the owner | `design_engineer`, who has to be able to check it. `architect`, for the methods | The code standards, on one page |
| **What stays in writing?** | `design_engineer` with the owner | Whoever will read it | Which documents, how deep, and what to watch for |
| **The first thin piece** | `engineer` | `design_engineer`, with a patch before it and the first docs after it | Something small that really works, from one end to the other, where it will later run |
| **What did we learn?** | `project_manager` | Everybody | What changes in the config, while there is still little code |

The rows overlap, and don't need this order. The `project_manager` keeps the tickets and the boards from the first
day, and the order of who asks the owner next, so that one question at a time reaches them (`running_the_team.md`).

## Where it gets written

| What gets chosen | Where it lands | A question that brings it up |
| --- | --- | --- |
| How to talk with the owner, and what they decide themselves | `config/roles/general.yaml` | "What should never happen without asking you?" |
| The architecture and the methods | `config/roles/architect.yaml`, with the reasons in the design | "Which rules do people argue about, or get wrong?" |
| How much is designed before there is code | `design.required_before_code` in the config, on the owner's word | "Is anything here expensive to get wrong?" |
| The way of working, and how big a piece is | `config/roles/project_manager.yaml` | "How often can you look at a result and say what comes next?" |
| How code looks and gets tested, and how changes get in | `config/roles/engineer.yaml`, and the page with the standards | "Which of these two would you rather find in a year?" |
| Which documents are kept, how deep, and when they're checked | `config/roles/design_engineer.yaml` | "What do you think you'll keep asking about?" |
| Who puts it live, and what agents may do there | `special_instructions/live_system.md` | "What may we never do there without you?" |
| How the agents reach each other | A page in `special_instructions/`, and `agent_communication.backend: custom` | "How should your agents reach each other?" |
| A rule for everybody that takes more than a line | A page right in `special_instructions/` | "Do you want this from all of us?" |
| A rule for one role | A page in its folder, such as `special_instructions/architect/` | "Only from me, or from everybody?" |

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **Design it first** | Others will rely on it, or a mistake would be expensive | The `architect` and the owner go ahead. The `engineer` tries out what nobody knows |
| **Grow it from a thin piece** | Nobody can say yet what all of it should be | The `architect` designs just the first piece, the owner says yes to it, the `engineer` builds it, and using it shows what to design next |
| **A try first** | Nobody knows whether it works at all, or two ways look equally good | An `engineer` builds a throwaway, or two build one each, and the `architect` holds it against what the owner wants |

## How the roles can talk with each other

- **Architect and engineer:** "What would have to be true for this to be easy to build?" and "Which part of this worries you?"
- **Engineer and design engineer:** "If you had to find your way in here in a month, what would you look for first?"
- **Project manager to everybody:** "What do you need to know before you can start, and who has it?"

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| What the owner told one role stands on a ticket | The owner tells the same story four times |
| The first piece is small enough to be thrown away | The first piece has three settings that nobody asked for |
| Reasons get written down while they're fresh | "We'll document it when it's stable" |
| The first thing that goes another way than chosen gets called out (`watching_for_drift.md`) | It gets copied, and by next month it's the way |
| The owner sees something that works early on | The owner sees plans for weeks |
