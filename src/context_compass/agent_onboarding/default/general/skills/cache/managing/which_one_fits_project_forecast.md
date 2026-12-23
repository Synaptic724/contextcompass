# Which one fits: A commitment is slipping. What should change?

Purpose
- Find out what really holds up a promised date, before anyone changes the plan, the date, the team or the budget.

Use it when
- A promised date looks unsafe, and nobody has shown yet what holds it up.
- Someone already proposes the cure: a later date, another worker, a second reviewer, fewer starts or more money.
- Most of the work is finished, but the one result that the others wait for is missing.
- The spending, the dates and the queue tell different stories about the same work.

The options

Each one is a first investigation. A complex project can need more than one.
- **Check the next dependency directly, the plain way.** Confirm one promised result, who owes it now, and when the receiver can next use it.
- **Calculate a schedule that can really be worked** (a resource-feasible schedule). Follow the linked tasks to the next milestone, with all calendars and everything that two tasks share.
- **Measure the flow of similar work.** Use the age of the open items and the rate of finishing to explain a queue, and to decide how much new work to let in.
- **Compare the finished work with the budget** (earned value). See whether the finished scope justifies the spending, and what the rest may cost.

Ask first

You rebuild the forecast and recommend. The change itself belongs to whoever may change that promise.

1. **What was promised, to whom, by when, and which decision depends on the date?** Find out first whether it was a forecast, a target or a commitment.
   - A supplier's window or another fixed opening: a calendar decides. Calculate the schedule.
   - A target inside the team: a new order of the work may be enough.
   - A spending limit: you need a forecast of the cost.
2. **Which exact result would unblock the receiver?**
   - One result, and its state is unclear: check it directly.
   - It is there and verified, but nobody can find it: restore the link. Building it again adds no progress.
3. **Can the tasks that "run in parallel" really run together?**
   - They need the same person or the same test environment: they run one after the other, whatever the diagram says. Calculate the earliest finish again.
4. **Are the late items like the ones that finished before?** The same kind of work, the same finish line, the same conditions.
   - Yes: the flow of past items supports a forecast.
   - No, because there is a new supplier, a new service level or a new review rule: the history is weak evidence. Check a one-off dependency directly.
5. **What earned the reported progress?**
   - A result that was checked against a rule agreed beforehand: count it.
   - A draft: it earns only the share that this rule gives it. If the rule gives everything at the final demonstration, the draft has earned nothing yet.
   - Every piece has a budget, and the costs are known up to the same day: compare the finished work with the budget.
6. **Who may make which change?**
   - Reordering the work, spending more, moving a promised date and living with a leftover risk can belong to different people. Find out before you recommend.
7. **Do duties go on after this commitment?**
   - Yes: ask who takes them over before anyone promises a launch.

Where each one works best

**Check the next dependency directly**
- Best when one handoff is uncertain. "Waiting for the supplier" can mean that the request was incomplete, that a test account is missing, or that the next slot is on Friday. Each has a different cure.
- If the first answer clears it up and the rest is well understood, stop there.
- Keep three facts apart: the test was requested, the supplier confirmed it, the joined result works.
- Not enough when the answer is only local. It can hide another team that waits for the same specialist.

**Calculate the schedule**
- Best when a promise to someone outside depends on several paths that join.
- Start from the milestone, which is an event that can be checked, such as a joint demonstration. Ask what has to be there, and walk backward. Include the supplier, the owner and the environment, even though none of them is in the code.
- The longest chain of linked tasks (the critical path) sets the finish. Speeding up anything else doesn't bring it closer. A task off that chain has float: time that it can slip without moving the finish.
- Not when nobody keeps the dates current. Then the schedule looks more exact than what went into it.
- If conflicts over the same people and uncertain durations threaten the end again and again, consider **critical chain**. It settles the big resource conflicts, uses tight estimates on purpose, and protects the final date with one shared buffer. Prepare the next work before the scarce person is free. Compare the buffer that is used with the progress that is made. Two of three buffer days gone after the first task call for a different talk than the same two gone after the last joint test.
- Don't use critical chain where a worker is blamed for missing a tight estimate, or where someone treats every estimate as a promise. It doesn't move a supplier's fixed opening either.

**Measure the flow**
- Best when work crosses the same boundary again and again, such as a review.
- Say first what counts as started, what counts as finished, which kind of work it is, and how you count the time. If "accepted" is the finish, a task that waits for review is still open.
- Not when the items aren't alike. Ten text corrections and one data migration are not eleven equal items.
- Look at the open items too. Work that never finishes is missing from a history of finished items. An open item that is older than most finished ones needs a look now: what does it wait for?

**Compare the finished work with the budget**
- Best with a credible budget spread over time, a stable scope, objective rules for credit, and all costs up to the same day.
- Not when you only have a count of tickets and calendar days. They can't tell you what the work cost. If one bill covers several projects and nobody knows the split, say that the number is rough.
- Be careful with a few long tasks. There the rule for credit can distort the picture.
- To forecast the total, estimate the work that is left again. Stretching today's cost rate to the end is only fair if the same trouble will go on.

What each one costs

| | Upkeep | What it shows | What it can hide |
| --- | --- | --- | --- |
| **Direct check** | Very low. Save the answer and what follows from it, so that a successor can challenge it | Often the only uncertainty that someone can act on today | Another team that waits for the same specialist |
| **Schedule** | Links, calendars and progress have to stay current | Why speeding up one task would or wouldn't bring the finish closer. Missing work for joining, safety and recovery | Stale dates behind exact numbers |
| **Flow** | One start, one finish and one way to count the time for each kind of item | Items that grow old, and too many starts | Work that never finishes |
| **Budget** | A budget for each piece, a rule for credit, and costs up to the same day | A cost problem behind low spending | Security, performance, value for users and readiness. It measures none of them |

What combines, and what clashes

Goes together
- The schedule to find the threatened handoff, the flow for repeated reviews inside that path, and the cost to price an alternative.
- A fixed date outside, with a scope inside that can still change.
- A Scrum team that changes its own plan, while the project keeps an honest forecast of the promise outside.

Clashes
- **Dollars and days.** You can't subtract a budget shortfall from a date. The days come from the work that is left and what it depends on.
- **Added percentiles.** Say that 85% of similar items finish within four days. That doesn't tell you that two of them in a row have an 85% chance to finish within eight. Shared delays and the shape of the combined spread decide that.
- **Extra time on every task, plus a buffer for the project.** Then nobody can read the buffer anymore.
- **The history of a queue, and a one-off approval from outside.** The first is weak evidence for the second.

What would change the answer

One plan, with one thing changed at a time. A parcel service wants to decide about a new label. Agree on the rules: 2 days. Then side by side: the carrier's test, 5 days, and the depot's rehearsal, 3 days. Then the joined check, 3 days, and the paper for the decision, 1 day. The longest chain is 2 + 5 + 3 + 1, so day 11. Each row stands alone.

| What changes | What it means | First response |
| --- | --- | --- |
| The carrier already sent the test result, but to someone else | Day 11 can still hold, if the result covers the right version and the right case | Get it, and have the receiver confirm that it fits. Don't ask for another test before you know what this one covers |
| One specialist has to be there for both parallel tasks, all the time | 2 + 5 + 3 + 3 + 1, so day 14 | Check whether that is really needed. A second qualified person helps only if the test environment can serve both. Otherwise present day 14 |
| The rehearsal takes one day longer | It ends on day 6, and the carrier's test ends on day 7 anyway. Day 11 holds | Keep day 11. Report that one of the rehearsal's two days of float is gone. A third day of delay would move the finish |
| A review has to be done by day 7. On day 5 it stands fifth in line, and one review gets done each day | It is done on day 10. Then 3 + 1, so day 14. If one a day is only an average, that date is uncertain | It has to move up three places, or three more reviews have to get done by day 7. Holding back new arrivals behind it changes nothing. Ask which other promise a new order would hurt. Otherwise present day 14 |
| A cure keeps the date but costs a fee. The other work is forecast at $9,000, and the limit is $10,000 | A fee of $1,000 just fits. A fee of $2,500 is $1,500 over | Check who may use the money and who may sign. Go to the owner of the budget before you order. Neither fee says anything about the time |

The same plan, seen through the money. By day 7, work worth $8,000 was planned and $6,500 was spent. That looks thrifty. But the carrier's test failed, so only $4,000 of work is verified. The cost is $2,500 more than the finished work is worth, and $4,000 of planned work is missing. If the test needs one more day, the finish moves to day 12. That day comes from the longest chain, and not from dividing dollars by a daily rate.

What turns your recommendation around:
- The missing dependency turns out not to exist: take the escalation back.
- The restored test still fails: give the finding to its technical owner.
- The reviewer isn't what holds it up: then neither a second reviewer nor fewer starts will help.
- The supplier confirms a date: the forecast gets narrower. An unconfirmed date stays conditional.
- Several agents deliver drafts faster than the reviewer can check them: count accepted results, review waits and rework before you add an agent. To test it, keep the reviewer and the kind of work the same, and change only the number of starts.

Whatever you find:
- Keep the old commitment visible until its owner changes it, even when everyone believes that it will move.
- When the forecast no longer fits the commitment, report it at once, with options, to whoever owns the commitment.
- When the numbers disagree, look for the one fact that would tell the explanations apart. Act after that.

Then open
- The direct check: `cache/teams/cross_team_coordination.md` to find and test a dependency between teams (project manager).
- The schedule: `cache/phased/waterfall.md` for the critical path, float, and dates that others rely on.
- The flow: `cache/agile/kanban.md` for age, throughput and a forecast from finished items.
- The budget: `cache/managing/project_management.md` for the baseline, the forecast and replanning (project manager).
- `subjects/forecasts_and_promises.md` when the owner needs a date from you (project manager).
- `cache/managing/which_one_fits_project_coordination.md` when the same handoff keeps failing because nobody follows it.
- `cache/managing/which_one_fits_project_governance.md` when nobody knows who may move the date or add money.
