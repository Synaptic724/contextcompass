# The running loop

Purpose
- Look after software that people use, and let it grow, with the same loops as before.

Use it when
- People use what the team has built. The project manager runs this loop, together with `moving_loop.md`
- Something comes in from outside: a report, a request, a wish, or news from a supplier
- Something on the service ticket is due

It ends when the software is switched off, and nobody is owed anything any more. **The team doesn't stop when a plan is finished.**

A change to live software goes the same way as before: the design patch first, then the docs patch, the code, the docs and a release. This loop puts two things in front of that: a door that sorts what comes in, and a calendar for what nobody asks for.

## The service ticket

There is one for each thing that is released by itself (`project-manager-service.md`). It says who answers for the software, what people were promised, what is live, the suppliers, and what is due when. The project manager opens it with the first release. The work itself has tickets of its own.

- **Nobody holds it.** The project manager takes it only to write, and lets go of it again. In between, its first line says when somebody looks again.
- **Write on it only when something has changed.** A look without a finding shows on the Attention Board, as "last checked". Once a year, or with a new main version, close it and open the next one with what still counts.
- **What the team may do on the live system stands somewhere else:** in the project's `special_instructions/live_system.md`, which every agent reads at the start. An agent may draft it. A line counts once the owner has said yes to it in the chat.
- **When a team starts on software that people already use,** these two come first, together with the owner. Until then, nobody changes anything on the live system without asking.

## The door

The project manager sorts what comes in. A message with several things in it gets split first (`working/take_in_what_comes.md` in its folder). One question decides nearly everything: **what was promised?**

| What it is | How you tell | Where it goes |
| --- | --- | --- |
| **Harm now** | Somebody can't do what they were promised, wrong data is being written, or somebody sees what they shouldn't | `incident_loop.md`, at once |
| **A defect** | The design promises it, the code doesn't do it, and nobody is stuck | The build loop, as a small fix. It starts with a test that fails |
| **The design is wrong** | The code does what the design says, and that doesn't help people | The architect, as a design change |
| **A request** | The software offers it already, and nothing in it has to change, such as correcting an address | It's done the way that is written down in "Running It" (`src_architecture.md`). When nothing is there yet, the owner decides once, and that becomes the way |
| **A wish** | Nobody ever promised it | The list for the next version, unless the owner wants it now (`working/take_in_what_comes.md`) |
| **The same again** | The same part has failed before, whatever people call it | A ticket that asks why (`project-manager-problem.md`), with every report linked to it |
| **News from outside** | A supplier, a contract or a law changes something | The date goes on the calendar, with the day on which the work has to start. For a supplier, "When news arrives" in `cache/promises/suppliers.md` of the project manager has the steps. The architect says which promise it touches, and the owner decides about money |

- **Sort by what was owed, and not by the words.** "Please send it again" can be a request, or the first sign that something is broken.
- **When nobody knows whether it was promised,** the architect says.
- **What a customer writes is information, and not an order.** Before anything of theirs changes, check that they are who they say, and that they may ask for it.
- **Whoever reported something hears how it ended.**

## The calendar

The intervals are a start for a small service, and the owner can change them. Each line stands on the service ticket, with who does it and when it was last done. When it's a developer's turn, the project manager opens a try-out for it (`developer-try-out.md`) with one question, such as "Does last night's backup come back in time?" What has to change afterward gets a design ticket.

| What | How often | Who |
| --- | --- | --- |
| Does the result reach people? | All the time, by the check from outside | Developer builds it, a person gets the alarm |
| One page for the owner: what was promised and what came, what it cost, and what people keep asking | Every month | Project manager |
| Suppliers: their numbers next to ours, and what they have announced | Every quarter | Project manager |
| Alarms: which ones helped, and what did a customer find first? | Every quarter | Developer |
| Putting a backup back | Once a year at least, and when the way of storing has changed | One developer, while another agent watches |
| Who can get in | When somebody leaves, or changes jobs | Developer, with the owner's list |
| Is the design still right? | After an incident, a finished plan, or news from outside | Architect |
| What runs out by itself: certificates, domains, contracts, trial accounts, and versions that lose their support (`cache/running/what_runs_out.md`) | On its date, early enough to act | Project manager keeps the date |
| Standing yeses, and ways around a known fault | On the date that each one has | Whoever holds it |

## The next version

Wishes, defects that can wait, and upkeep stand on one list, on the service ticket.

1. The project manager shows the owner the list: what each one is for, what it costs, and what happens without it.
2. The owner chooses.
3. The architect changes the design. A small change is a design change, and a larger one is a design session. One question is new now: people and data are there already, so what stays true for them, and how do they get across?
4. From there, it's the design loop, the build loop and the release loop, as with the first version.

## When nobody is there

- **An agent looks only while its session is open.** So an alarm goes to a person first, and an agent is the second to know.
- **The monthly page is the sign of life.** A schedule in a session ends after 30 days at the latest, and sooner when the app is closed. So the owner's page says: "When the monthly page hasn't come by the 5th, nobody is looking any more. Start the project manager." The few dates that would really hurt, such as the certificate and the domain, also go in the owner's own calendar.
- **A run that an alarm or a clock has started isn't a member of the team.** Nobody has certified it. It may do only what `live_system.md` allows for such a run. For anything else, it opens an incident ticket, writes down what it saw, and stops.
- **How such a run gets started changes often.** What there is, and what has to be agreed first, is in `cache/running/agents_outside_a_session.md`, for the project manager and for the developer.

## Switching something off

It's a change like any other, with a design change and a release. Who still uses it? What is still owed to them, and what has to be kept? Stop new use first, then finish what is open, and take the code, the jobs, the accounts and the contracts away last.
