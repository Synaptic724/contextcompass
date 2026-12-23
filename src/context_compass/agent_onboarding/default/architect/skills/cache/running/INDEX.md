# running: who looks after it once people use it, and what keeps it that way

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/running/which_one_fits_how_much_process.md` (5,049 tokens)
  - Find the smallest way of running it in which no case gets lost, before anybody sets up a board, a form or a method.
  - Open it when: Somebody asks "Do we need ITIL for this? Or any process at all?"; or something went wrong, and now somebody wants a board, a form or a tool; or somebody new has to act or agree: a second team, an outside operator, or a supplier with hours of its own; or the records are kept, and nobody decides anything with them.
- `agent_onboarding/default/general/skills/cache/running/which_one_fits_who_looks_after_it.md` (3,753 tokens)
  - Settle who answers for the software from the day on which people use it, before a plan is closed or a date is promised.
  - Open it when: The last ticket is closed, people use it, and nobody can say who looks now; or the owner says "You do, don't you?", or an agent says "I'll keep an eye on it"; or another team, a customer or a company is meant to take it over; or somebody has taken it over, and still calls the builders every day.

## Then: how it's done

- `monitoring.md` (3,990 tokens): Monitoring: design version
  - Decide what gets watched, who hears about it and how soon, so that the team knows about a failure before people have to report it.
  - Open it when: People are going to use the software, and nobody has said how a failure would be noticed; or "Everything was green the whole time, and a customer told us"; or a result depends on a supplier, and nobody can look inside; or something runs while nobody watches, such as a nightly job; or "There's an alarm for everything, and nobody reads them any more".
- `recovery.md` (2,997 tokens): Backup and recovery: design version
  - Settle how long the service may be gone, how much may be lost, and what people do meanwhile, before it happens.
  - Open it when: The design keeps something that people would miss, and nobody has said what happens when it's gone; or "The database is gone, and people are standing at the counter"; or "Has anybody ever tried the backup?"; or the way of storing changes.
- `sre.md` (683 tokens): Site reliability engineering (SRE): design version
  - Find the few targets that are worth holding a feature for.
  - Open it when: The owner says "SRE", "SLO" or "error budget"; or the project manager needs a target, or the count stayed clean while people had a failure.
- `switch_off.md` (2,668 tokens): Switching something off: design version
  - End something that people have used, so that nobody loses what they're owed, and nothing goes on running behind it.
  - Open it when: An offer, a part, a public call, a supplier or the whole software ends, and nothing takes its place; or a trial is over, and the way that lost has to go.

## What only the developer has

`a_bill_that_grows`, `agents_outside_a_session`, `hand_it_over`, `open_for_the_first_time`, `requests`, `what_runs_out`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
