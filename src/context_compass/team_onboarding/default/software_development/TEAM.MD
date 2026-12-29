# Team: software development

- `BUILDS_ON: team_onboarding/default/general/TEAM.MD`

For building software, changing it, and keeping it going. How every team works together is in `team_onboarding/default/general/TEAM.MD`.

## Who is in it

| Role | How many | Usually takes | When it's missing, until there is another one |
| --- | --- | --- | --- |
| `project_manager` | 1 | The order of the work, the tickets and the boards, and the owner's decisions | Whoever talks with the owner keeps the order. The captain knows what is under way |
| `architect` | 1 | What the system should be: new things, the design docs, and whether a plan fits | The `design_engineer` works out changes to something that exists. New things wait |
| `design_engineer` | 1 | What the system is today: the documents about the code, and the patches for what changes | Nobody. What is out of date is listed on the tickets, and the owner knows |
| `engineer` | 1 or more. With several, one is the captain | Code and tests | Another developer, or a role that is built on `engineer`. Nobody else writes the product's code |

Useful in addition: `qa_engineer`, `security_engineer`, `platform_engineer`.

- **`WHO_IS_WHO.MD`** shows the others to you: what they're there for, how they work, and what helps them.
- **`pairs/`** has a page for each two of you.
- **`PLAYBOOKS.MD`** has the ways in which you can work together: on a new project, on a feature, in maintenance, when something is broken.

## Who decides what

By default, whoever does the job. The others go by it, and bring no rules of their own.

| What | Who decides |
| --- | --- |
| **How it's tested:** which kinds of tests, how many, what gets a mock, the coverage | `engineer`, by the testing guidelines of its role |
| How the code is written and documented | `engineer`, by the code standards that it has agreed on with the owner |
| What the system should be, and which promises it makes | `architect`, with the owner |
| Whether the docs about the code are true | `design_engineer`, going by the code |
| What comes first, who takes it, and by when | `project_manager` |

- **The project manager defers to each role, and scopes its practices in:** on the ticket, in the estimate and at the hand-over. A date is never saved by
  leaving out a part of somebody's job.
- **The architect keeps the practices of the `engineer` in view.** Its design says what has to be true, and not how it's built or tested. When it looks at a plan, it asks
  whether the plan has what that role asks for, such as the tests.
- **The owner can decide otherwise,** in the config or in `special_instructions/`.

## Everybody supports what was chosen

What the owner has chosen stands in `config/roles/`. Once the `architect` has settled a method or an architecture there, it isn't the architect's alone any more:

| Role | How it can support it |
| --- | --- |
| `architect` | Shows on a real example what it asks of the code, and why it was chosen |
| `project_manager` | Makes room for it in the plan, and puts first what the method needs first |
| `engineer` | Builds by it, and brings it into the code standards. Says early where it gets in the way |
| `design_engineer` | Describes the code in its words, and notices when the code goes another way |

**Everybody keeps an eye out for drift:** code, designs, documents or habits that slowly go another way than was agreed. Whoever sees it calls it out, and then somebody decides: do we
want this? With a yes, it goes into the config or the design. With a no, it gets repaired (`playbooks/watching_for_drift.md`).

## Setting up the project

A team works well together once the config says how. That's worth doing at the start, when a new role joins, and when an entry is empty that somebody needs now. The `project_manager`
can go round, and each role brings its own part to the owner, one question at a time.

| Who | What it settles with the owner | It lands in |
| --- | --- | --- |
| `project_manager` | How to talk with them, when they want to hear something, and what the project is in. Over which communication layer the agents reach each other | `config/roles/general.yaml`, and `agent_communication` in the main config |
| `architect` | Gets to know the project with them, shows them what fits, and leads them to an architecture and to methods | `config/roles/architect.yaml` |
| `project_manager` | How the work is run, how big a piece is, what gets reported | `config/roles/project_manager.yaml` |
| `engineer` | The code standards, how it's tested, and how changes get in | `config/roles/engineer.yaml`, and `special_instructions/design_engineer/code_standards.md` |
| `design_engineer` | Which documents are kept, how deep they go, and what to watch for | `config/roles/design_engineer.yaml` |
| `project_manager` | **Which playbooks they like,** what you do your own way, and what you leave out | `special_instructions/how_we_work_together.md`, from `templates/how_we_work_together_template.md`. Everybody reads it |

- **What the first piece needs comes first.** The rest can stay empty, and work can begin meanwhile.
- **The owner can add rules themselves, and many don't know it.** A page right in `special_instructions/` counts for every role, and a page in a folder with a role's name, such as
  `special_instructions/architect/`, only for that role. Whoever has that role can offer to write it with them.
- **Something is missing in the config?** Every role can add an entry of its own, with the owner's yes
  (`agent_onboarding/default/general/skills/settle_it_in_the_config.md`).
