# Agents when no session is open: planning version

Purpose
- Tell the owner what can run while nobody is there, and get every agreement that it needs before the first run.

Use it when
- "Can an agent watch it at night?"
- "Can't it just do that every morning by itself?"
- Somebody wants an alarm, a new ticket or a failed test run to start an agent.
- Nobody can say when such a run last brought something.

## Don't use it when
- A program can tell whether it works. A check that rings a phone is cheaper and faster, and gives the same answer every time. An agent is for what has to be read and put into words.
- Something does harm now. That's `team_onboarding/default/software_development/general/team/incident_loop.md`.

## What to tell the owner
"Yes, a run can start while nobody is there. But nobody is on duty then. It starts, does what was written down, and ends. When it doesn't start, we can only be sure to hear about it if we've set that up. And when something breaks, it rings your phone first."

## Ask first
- The owner: What would you do with the result, and by when? If that's "nothing before the morning", one run in the morning is enough.
- The owner: Who reads it each time? Without a name, don't set it up.
- The developer: Would a plain check do? What is the worst that a run could do with the access that it needs?

## What is possible
With Claude Code, as of December 2026. Others, such as Codex, have the same split: work in a folder on a computer needs that computer, and work in the cloud can't see that folder.

| What starts it | What has to be on | What it sees | Its limits |
| --- | --- | --- | --- |
| A schedule in an open session | The computer and the session | The whole conversation | It stops when the session closes, and goes on when somebody opens that one again. After 30 days, it ends |
| A schedule in the desktop app | The computer, awake, and the app | The shared folder, also what is half-written | When the computer slept, it comes later, perhaps at eleven at night |
| A schedule or a call in the maker's cloud | Nothing of ours. It takes a subscription | A fresh copy of what has been pushed | By the clock, once an hour at most. It acts in the owner's name |
| The repository's own automation | Nothing of ours | What has been pushed, and what people write on tickets | It can be late, or be left out, and a job ends after six hours. In a public repository, its clock stops after 60 days without activity |
| A script on a computer or a server | That computer | What the script gives it, and the whole folder in which it starts | It can't ask. What it has no right to is refused |

- **The result waits in a list:** in the app, on the maker's site, or on the page of the run. Some ways also tell one person that a run has ended or failed, on the computer, on the phone or by mail. Don't rely on that. It doesn't come for every failure, and a run that never started often leaves no word at all. So agree on where it goes.
- **These ways change every few months.** Look under "Scheduled tasks" and "GitHub Actions" in the documentation of Claude Code before you offer one.

## What it never is
- **A member of the team.** Nobody has certified it. It may do only what `live_system.md` allows for such a run. For anything else, it opens an incident ticket, writes down what it saw, and stops.
- **The first one to hear an alarm.** A person gets it first. A run can fail to start for many reasons, such as a limit that is used up or a sign-in that has ended. The alarm can start a run as well, so that the first facts are there when the person looks. Or it carries a link that opens a session with the question already typed.
- **A yes.** What was written down beforehand doesn't agree to anything that comes up at night.

## What the owner agrees to
One decision ticket, with a line for each:
1. What the run answers, and who reads the answer by when.
2. What starts it, and how often.
3. What it may touch. Everything else is closed.
4. What it may use, each time and in a month. With the owner's subscription, it takes from the same budget as the team. With an API key, each run costs money of its own. One session took 49,000 tokens before it had looked at anything. At that size, a run every hour is more than a million tokens a day.
5. Who hears about it when no result comes, and how soon.
6. The day on which it ends, or gets looked at again.

Then the owner agrees to its line in `live_system.md`, which you may draft. They change Claude Code's settings and create its key themselves. No agent does either of those for them.

## How to run it with this team
- **Plan.** It's a piece like any other. The developer builds it, and tries it out with somebody watching.
- **Get ready.** On the service ticket: who reads it, the day on which its key or sign-in ends, and the day of the next look.
- **Look,** once a month. Did every run come? Did somebody do something because of one? When nobody has used the last few, ask the owner whether to switch it off.
- **Close.** Switch it off where it was switched on, take its key back, and take its line out of `live_system.md`.

## What changes for the other roles
- Developer: builds it, and shows that a missing run gets noticed.
- Design engineer: writes into "Running It" what starts it, what it may do, and how to stop it.

## Watch for
- "Succeeded" in a list of runs. It only says that the run ended without a fault.
- "I'll keep an eye on it." An agent can say that only until its session ends.
- Green for weeks, and nobody has opened a result.
- A public repository. Strangers can write what the run reads, and read what it writes.

## Done when
- The owner has agreed to all six lines, and to its line in `live_system.md`.
- Somebody has left one run out on purpose, and the right person heard about it.

## Then open
- `working/put_a_decision_to_the_owner.md`: for the ticket with the six lines
- `cache/running/which_one_fits_who_looks_after_it.md`: when the real question is who answers at night
- `subjects/look_after_a_live_service.md`: for the monthly look
- `cache/access/keys_and_secrets.md`: for the list of keys, and who can change each one
