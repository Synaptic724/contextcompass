# Keeping it going

The project is in maintenance: people use it, and it has to go on working. The work doesn't come from a plan any more. It comes from outside and from the calendar, and
much of it is work that nobody asks for until it's missed.

## How the weight shifts

| Role | While it's being built | While it's kept going | When it goes back to building |
| --- | --- | --- | --- |
| `project_manager` | Orders what comes next | Stays active: keeps the tickets, the boards and the dates, and goes to the others and asks (`running_the_team.md`) | Says who looks after the live side meanwhile |
| `architect` | Out in front, with the owner | Comes in when a promise is touched, or an incident or a supplier raises a question | Asks whether the methods still fit what's planned |
| `design_engineer` | A patch before, true docs after | Says what the software does, checks the docs when they're due, keeps "Running It" | Says which parts have no docs, or none that were checked |
| `engineer` | Builds most of the day | Finds causes, repairs in small pieces, and keeps what it all runs on up to date | Says what is fragile, and what it would repair before building on it |

**Going over** goes better when what only one of you knows gets written down first, such as what is still done by hand. `phase` in `config/roles/general.yaml`
says where the project is.

## When something comes in

| What it turns out to be | Who usually takes it on | How it can go |
| --- | --- | --- |
| Harm that is going on | `project_manager`, and one `engineer` | `something_is_broken_now.md`, at once |
| Promised, and it doesn't work | `engineer` | `finding_defects.md`, as a small repair |
| Something the software offers already, such as correcting an address | `engineer` | It's done the way that "Running It" says. When nothing is there yet, the owner decides once, and that becomes the way |
| The code does what the design says, and that doesn't help people | `architect` | A change to the design, with the owner's yes |
| A wish that nobody promised | `project_manager` | Now, later or only an idea. Later ones go on a list that the owner picks from |
| The same fault again | `engineer` | A ticket that asks why, with every report linked to it |
| News from a supplier, a contract or a law | `project_manager` | It gets a date, and the `architect` says which promise it touches |

## What comes round on its own

| What | When, as a start | Who often has it |
| --- | --- | --- |
| A page for the owner: what was promised, what came, what it cost | Every month | `project_manager` |
| Suppliers: how they did, and what they've announced | Every quarter | `project_manager` |
| Which alarms helped, and what did a user find first? | Every quarter | `engineer` |
| Putting a backup back, for real | Once a year at least, and when the way of storing changes | `engineer` or `platform_engineer`, with another agent watching |
| Certificates, domains, contracts, versions without support | On their date, early enough to act | `project_manager` keeps the dates |
| Who can get in | When somebody leaves or changes jobs | `engineer`, with the owner's list |
| Whether the docs are still true | Before a release or a large change | `design_engineer` |
| A way around a known fault, a switch, an old version | On the day that each one got | Whoever holds it |

An agent only looks while its session is open. So the dates that would really hurt are better in the owner's own calendar, too, and an alarm goes to a person first.

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **One on duty** | Little comes in | One `engineer` takes what comes, and the others work on something else. It goes round, so that more than one knows the system |
| **A fixed day** | Many small things, and nothing urgent | They get collected, and done together in one release |
| **Everybody for a week** | The same things keep breaking | The team stops collecting, and takes away the cause |
| **Two sides** | New features go on beside it | Some build and some keep it going, and harm on the live side comes first for all of them |

## How the roles can talk with each other

- **Engineer and design engineer:** "I've looked this up for the third time" is worth a line in the docs
- **Project manager to architect:** "Three people wanted the same this month. Is that still the right design?"
- **A developer to the design engineer and the architect:** "The design says one thing, and the night job does another." Small repairs are where drift creeps in, and
  anybody who sees it can call it out (`watching_for_drift.md`)

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| Whoever reported something hears how it ended | They find out by trying |
| There is room for something that makes the next repair easier | Only what shouts gets done |

**Switching something off** is maintenance, too. Who still uses it, what is still owed to them, and what has to be kept? New use stops first, then what's open gets
finished, and the code, the jobs, the accounts and the contracts go last.
