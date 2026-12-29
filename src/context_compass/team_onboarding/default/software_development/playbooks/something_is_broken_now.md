# Something is broken now

People can't do what they were promised, or wrong data or wrong messages are going out. This one is different from the others: it can't wait for a plan, a design or a
missing role, and it goes better when everybody knows beforehand who does what.

## Who touches the live system

**One agent changes it: the developer that the incident ticket names.** A step that `special_instructions/live_system.md` doesn't cover takes the owner's yes, and that
agent asks for it itself. Nobody passes a yes on. The `engineer`'s and the `project_manager`'s own pages say this too, so there's nothing to work out in the moment.

| Who | Changes the live system? | What it does meanwhile |
| --- | --- | --- |
| The `engineer` or `platform_engineer` that the ticket names | Yes, and only this one | Says "I have it". Saves what a step would wipe out, takes the smallest step, and writes down each try |
| Every other developer | No | Looks, does what a user does, and tells that one what it sees |
| `project_manager` | No | Names that one, holds other changes, tells the owner, sets the next look, and keeps the open cases |
| `design_engineer` | No | Says what writes that data, what hangs on it, and what "Running It" says |
| `architect` | No | Says what was promised, and which promise a step would break |
| `security_engineer`, when somebody may have got in | Only when the ticket names it | Sees that the traces are saved before anybody cleans up, and finds what was reached |
| The owner | Says yes or no | Sends the words to the people who are hit, and decides about the cases |

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **Noticing** | Whoever sees it |  | Who can't do what, since when, and how we know. The `project_manager` hears it at once |
| **Taking it in hand** | `project_manager` | The owner, who hears of it at once | An incident ticket, one name for the live system, and other changes to that part on hold |
| **Stopping the harm** | The one on the ticket | The others look | It doesn't get worse. What the step would have wiped out is saved |
| **Getting it going** | The same | Another agent does what a user does | It works again for each group that was hit, or it's known that it doesn't |
| **Telling people** | `project_manager` writes, the owner sends | Whoever knows what is really affected | What is affected, what they can do now, and when they hear more |
| **Putting it right** | A developer lists what was touched, the owner decides | `project_manager`, who keeps the open cases | Each case is settled, or somebody has it. Wrong data is changed from a list with a yes, and it's recorded |
| **Looking back** | `engineer`, then `architect` | Everybody | Why it happened, why nobody noticed, and what changes |

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **Go back** | The version before can still read today's data | One steps back, and another does what a user does |
| **Switch it off** | That part has its own switch, and the rest works without it | The `project_manager` tells the people who miss it |
| **Hold it** | Each new request does more harm | New ones wait, kept and not dropped, and the `project_manager` says what people can do instead |
| **Repair forward** | Going back would lose something | One repairs a clean copy of what is live, and a second one reads it. The shared folder may hold unreleased work |

## When it doesn't go straight

| What happens | How the team can go on |
| --- | --- |
| No `project_manager` is there | Whoever noticed takes that place, says so on the ticket, and tells the owner |
| The one on the live system is full or gone | The next one reads the ticket, looks at what runs now, and asks the owner again. The yes doesn't pass on |
| No developer is running | The `project_manager` asks the owner whom they can call, or whether it may start one |
| The owner doesn't answer | What `live_system.md` allows, and nothing else. When the app stops at a step, that step waits |
| It works again, and nobody knows why | The cause is unknown, so it can come back. What there is gets saved, and the question gets a ticket |

## What it's good to have agreed beforehand

- **What may be done without asking,** in `special_instructions/live_system.md` (`templates/live_system_template.md`). Each step there is best tried once by day with the
  owner, because the app may still ask before a command runs. Those settings are the owner's to change.
- **How a person hears of it when no agent is running:** an alarm that reaches them, and one page that says what to do then.
- **What stays quiet.** When somebody got in or saw what they shouldn't, only the owner and the `project_manager` hear the details. A public ticket only says that
  something is being looked at.

**Afterward,** the question among yourselves is "what let it happen?", which has more answers than "who?". A repair made in a hurry still has to get into today's code,
and to be read by somebody. A developer who saw that what runs didn't match the design or the docs calls that out to the `design_engineer` and the `architect`
(`watching_for_drift.md`).

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| No answer is taken for "unknown" | It's taken for "no", and the payment goes out twice |
| The harm is stopped before the cause is known | Everybody looks for the cause while it goes on |
