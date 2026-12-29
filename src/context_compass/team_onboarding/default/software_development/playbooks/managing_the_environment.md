# Managing the environment

What the software runs on, how it gets to people, what it needs to stay healthy, and the tools that the developers themselves work with. Much of it is only noticed
when it's missing.

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **Getting a version out** | `platform_engineer`, or an `engineer` | `project_manager` for what and when, `qa_engineer` for what passed and what nobody tried, the owner for the yes | People have it, somebody has seen it work, and there is a way back |
| **What it runs on** | `platform_engineer`, or an `engineer` | `architect`, when it limits what can be promised | The same everywhere, and written down |
| **Libraries and versions** | `engineer` | `security_engineer`, for what is known to be open | Up to date in small steps, and not once in two years |
| **Keys, accounts, access** | `engineer`, with the owner | `security_engineer` | Who can get in is known, and nothing secret is in the repository |
| **Backups** | `platform_engineer`, or an `engineer` | Another agent, who watches it come back | Somebody has put one back, and knows how long that took |
| **Watching it** | `platform_engineer`, or an `engineer` | `project_manager`, for who gets woken up | Somebody hears of it before the users do |
| **The developers' own tools** | `engineer`. The captain hears what annoys everybody | `project_manager`, who makes room for it | Tests that everybody can run, a place to try things, and a new agent can start from a clean copy |
| **Writing it down** | `design_engineer` | Whoever runs it | "Running It": how it's started, stopped, taken back and restored |

Much here runs out or gets old without a word. The `project_manager` can keep each such thing on a ticket, with a name and a day (`running_the_team.md`). A developer who
finds something running that no design or doc knows, such as a job that was set up by hand, calls it out to the `design_engineer` and the `architect`
(`watching_for_drift.md`).

## Ways to get it out

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **Small and often** | Going back is easy | Whoever built it brings it out, and another agent looks |
| **Collected, on a fixed day** | People have to be told, or it takes a quiet hour | The `project_manager` packs it, somebody tries it, and the owner says yes to the whole |
| **First for a few** | A mistake would hurt | The `engineer` opens it for some, the `project_manager` asks them, and then it opens for all |
| **People install it themselves** | A library, a tool or an app | What is out can't be taken back. The exact file gets installed fresh before the yes, and from the public place after it |

## What can happen

| What happens | How the roles can deal with it |
| --- | --- |
| There is no place to try it | The `engineer` tries it on its own computer with made-up data, and says what that can't show. The owner hears it before the yes |
| Two releases touch the same part | One goes after the other, or nobody can tell which one broke it |
| A library has a reported weakness | It goes first, by itself. In a public repository, no ticket describes it while it can still be used |
| An agent has the key, and nobody has said yes | Having the key isn't having the yes. It takes the owner's yes, or a line in `special_instructions/live_system.md` that covers it |
| A tool that everybody works with has a new version, Context Compass too | It comes in between pieces, in a commit of its own, and each agent hears what changed |

## How the roles can talk with each other

- **Whoever installs it, and the owner:** The yes goes directly from one to the other, for this version, these people and this day. Nobody passes it on
- **Engineer to design engineer:** "This I had to do by hand." It's usually what is missing in "Running It"
- **Project manager to whoever runs it:** "Until when can we still go back?"
- **Engineer to captain:** "The tests take so long that nobody runs them all." It's worth a ticket

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| "Installed", "open" and "seen working" are three words for three things | "It's live" can mean any of them |
| Going back was tried once | Going back is a plan |
| What the team may do on the live system stands in `special_instructions/live_system.md` | Everybody remembers it differently |

## Before the first go-live

Things that a team is glad to have on that day. Each one can be a piece in the plan.

| What | Who often has it |
| --- | --- |
| A person who answers for it, and the hours in which they can be reached. An agent can't be that person, because its session ends | The owner |
| The rules for the live system (`templates/live_system_template.md`) | The owner, with a draft from the `project_manager` |
| A check from outside that rings a person, without an agent being awake | `platform_engineer`, or an `engineer` |
| A backup that somebody has put back once | The same |
| Old records that have to come along, moved once as a rehearsal, and compared | The same |
| One place where people turn to, and somebody who reads it | The owner |
| "Running It", followed once by somebody who didn't write it | `design_engineer` |
| One unusual case, such as paying an order back, done by the owner alone | `project_manager`, with the owner |
| One page for the owner: what to do when it breaks and no agent is running | `project_manager` |
