# Playbooks for special days

Who does what, and what the next one gets. How each step is done is in the role that does it. Open the one that begins, read it
whole, and only then act.

| It begins when | Playbook |
| --- | --- |
| Finished pieces are ready, and people can't use them yet | Release it |
| The first go-live is two weeks away | Before the first go-live |
| People can't do what they were promised, or wrong data or wrong messages go out | Something is broken now |
| Work is about to touch a part that has no design, or the owner wants one for old code | Old code without a design |
| People use what you have built | Looking after what is live |
| The owner wants to approve things in phases | Gates |

## Release it

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | `project_manager` | Puts together what people need together. What isn't ready stays switched off | What goes out, for whom, and when |
| 2 | `platform_engineer`, or an `engineer` | Names one exact version, installs it where nothing real can happen, and takes it back once | The version, what was checked, what wasn't, and how to go back |
| 3 | `project_manager` | Lets somebody who will use it do a real task there | What they could and couldn't do |
| 4 | The owner | Says yes to this version, for these people, on this day, directly to whoever installs it | The yes, in their words |
| 5 | Whoever did step 2 | Installs it, reads the version from the running system, and opens it, first for a few when a mistake would hurt | What is live, and since when |
| 6 | Somebody who didn't install it | Does what a user does, all the way to the result | It works, or go back |
| 7 | `project_manager` | Tells everybody whose work changes, and writes down what is live. The `design_engineer` hears what has changed in running it | The ticket closes |

- **Installed, open and proven are three different things.** Say which one it is.
- **Finished isn't live.** A piece reaches people only with a release.
- **What the team may do on the live system** is in `special_instructions/live_system.md`. Whatever it doesn't name takes the owner's yes.
- **For something that people install themselves,** such as a library: a version can't be taken back. So somebody installs the exact
  file in a fresh place before the yes, and again from the public place afterward.

## Before the first go-live

Each line is a piece in the plan, with a name on it. Without them, nobody notices when something fails, or nobody may do anything.

| What has to be there | Who sees to it |
| --- | --- |
| A person who answers for it, and when they can be reached | The owner |
| The rules for the live system: who agrees to what, and what may be done without asking (`templates/live_system_template.md`) | The owner. The `project_manager` drafts them |
| A check from outside that rings a person when it fails, without an agent being awake | `platform_engineer`, or an `engineer` |
| A backup that somebody has put back once | The same |
| One place where people turn to, and somebody who reads it | The owner |
| How it's started, stopped, taken back and restored | `design_engineer`, with whoever built it |
| One page for the owner: what to do when it breaks and no agent is running | `project_manager` |

## Something is broken now

**This doesn't wait** for a plan, a design, a patch or a missing role.

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | Whoever sees it | Tells the `project_manager` at once. When nobody answers, takes step 2 | Who can't do what, and since when |
| 2 | `project_manager` | Says how bad it is, names the one who may touch the live system, holds every other change there, and tells the owner | Who does what, and when you look again |
| 3 | That one, usually an `engineer` | Stops the harm with the smallest step. Saves first what that step would wipe out | What was done, and what the system shows now |
| 4 | The same | Gets it working again, on a clean copy of what is live | What works again |
| 5 | Another agent | Does what a user does | It works, or it doesn't |
| 6 | `project_manager`, and the owner | Tell the people who are hit, from step 2 on | Who was told what |
| 7 | An `engineer` lists, the owner decides | Go through everybody and everything that was touched | Each case is settled, or somebody has it |
| 8 | An `engineer`, then the `architect` | Afterward: why did it happen, and why did nobody notice? Was the code wrong, or the design? | A repair, a change to the design, or a known fault that the owner accepts |

- **One agent acts on the live system.** The others look, and tell that one what they see.
- **Look after each step** at what the system does now, and at what a user sees.
- **No answer means unknown.** Don't send, pay or book anything again before you know what became of the first try.
- **When somebody got in, or saw what they shouldn't,** tell only the owner and the `project_manager`. In a public repository, the ticket
  says that there is an incident, and nothing about how it works.
- **The owner can't be reached?** Do what `live_system.md` allows, and nothing else. Write down which ways you tried.
- **What was changed in a hurry** goes through "Build something new" afterward, from step 5 on, and into today's code. Otherwise the next release
  brings the fault back.

## Old code without a design

**The trap** is to describe the code and call it the design. Then nothing could ever disagree with it. So the owner says what was meant.

| | Who | What they do | Passes on |
| --- | --- | --- | --- |
| 1 | `project_manager` | Names the part that the next pieces touch, and only that one | The part, and what waits for it |
| 2 | `design_engineer` | Makes sure that the docs about it are true, and lists everything that changes its data | What is there today |
| 3 | `architect` | Works out what the part seems to promise. An `engineer` counts how many of today's records break it | Each line, marked "recovered" |
| 4 | The owner | Says which lines were meant, and which are accidents: repair them, or leave them? | The answers |
| 5 | `architect`, then the owner | Writes the design from what was meant, and gets the yes | A design that is signed off |
| 6 | `project_manager` | Lets the waiting work go on, and opens tickets for the accidents | The next piece |

**When the people who built it are gone,** find out first what has to keep working, whether this is the code that runs, who can get in, and
whether a backup was ever put back.

## Looking after what is live

The team doesn't stop when a plan is finished. The `project_manager` keeps one service ticket for each thing that people use: who answers
for it, what they were promised, what is live, and what is due when.

| What comes in | How you tell | Where it goes |
| --- | --- | --- |
| **Harm now** | Somebody can't do what they were promised | "Something is broken now", at once |
| **A defect** | It was promised, the code doesn't do it, and nobody is stuck | "Fix a bug" |
| **The design is wrong** | It does what was agreed, and that doesn't help people | The `architect` |
| **A request** | It can be done with what is there | Whoever does it by the way that is written down |
| **A wish** | Nobody ever promised it | The list for the next version. The owner chooses from it |
| **The same again** | This part has failed before | A ticket that asks why |

| What is due | How often | Who |
| --- | --- | --- |
| One page for the owner: what was promised, what came, what it cost | Every month | `project_manager` |
| Putting a backup back | Once a year, and when the way of storing has changed | An `engineer`, while another agent watches |
| Which alarms helped, and what did a user find first? | Every quarter | An `engineer` |
| Who can get in | When somebody leaves | An `engineer`, with the owner's list |
| Are the docs still true? | Before a release, and before a large change | `design_engineer` |
| Is the design still right? | After an incident, and after a plan | `architect` |
| What runs out: certificates, domains, contracts, versions without support | On its date, early enough to act | `project_manager` |

**An agent looks only while its session is open.** So an alarm goes to a person first, and the dates that would really hurt stand in the
owner's own calendar, too.

## Gates

With `waterfall` or `v_model` in the config, or when the owner wants it:

1. The `project_manager` agrees with the owner on what has to be true at each gate, and who decides. Each gate is a decision ticket.
2. The `architect` writes down the numbered requirements, and the owner passes the first gate before the options are discussed.
3. The design, and the design patches, pass one gate together. That one yes signs off all of them, each by its name.
4. Nothing from behind a gate starts before it.
