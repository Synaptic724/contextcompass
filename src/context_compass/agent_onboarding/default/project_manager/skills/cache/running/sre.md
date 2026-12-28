# Site reliability engineering (SRE): planning version

Purpose
- Settle in a calm week, and in numbers, when repairs go before new features, and get rid of the work by hand that grows with the service.

Use it when
- The owner says "SRE", "SLO" or "error budget".
- "It broke again, and the next feature is already on the list."
- Every release starts the same argument between whoever wants something new and whoever is tired of repairs.
- Looking after the software takes more time every month, and less is left to make it better.

## Don't use it when

- The owner won't hold a feature when the numbers say so. Then the error budget, which is what a target allows to fail, is a chart that nobody obeys.
- The software hardly changes. Then a budget has nothing to decide. Alarms and `team_onboarding/default/software_development/general/team/incident_loop.md` are enough.
- There are few cases, and each one matters, such as one price list a night. Check each one (`cache/promises/which_one_fits_slas_and_slos.md`).
- Nobody can see whether people got what they came for, not even roughly. Counting some inner step gives false confidence.
- The team can't change the software. Then all of this ends in reports.
- The trouble lies with suppliers, contracts and requests. SRE says little about them (`cache/running/which_one_fits_how_much_process.md`).

A small service needs only the small form: one to three targets, the rule for a used-up budget, a check from outside, a person who gets the alarm, the question why after a serious failure, and a list of chores. That takes no team of its own and no big tools. When SRE doesn't fit and the owner wants it all the same, say so once, with the reason. Then they decide.

## Ask first

1. "When the budget is used up, the next feature waits, even one that you've already announced. Do you agree to that now?" Everything rests on this answer. With a no, stop here, and keep the alarms and the incidents.
2. "Who gets the alarm, in which hours, and who comes second?" These have to be people. An agent is only there while its session is open, and whoever takes an alarm answers for it and may act.
3. "What may the team do without asking you while something does harm?" The answer belongs in `special_instructions/live_system.md`.
4. "Does somebody outside the team have to approve each release?" Then a budget can't decide about releases. Keep the targets and the question why, and open `cache/practices/which_one_fits_approving_changes.md`.
5. To a developer: "How many cases come in 28 days, and how many of them may fail?" When only a handful may, one bad hour uses them up. Check each case instead.

## The rules that make it what it is

Most of SRE is here already, under other names. Show the owner this table, and don't start a second process beside it.

| Rule, with its name in SRE | Where it stands in this team | What SRE adds |
| --- | --- | --- |
| 1. **Count what people get, and write down what the count can't see** (indicator, SLI) | The architect's version of `cache/promises/service_levels.md` | A version for each way of counting |
| 2. **Few targets, each below 100%, and taken from what people need** (objective, SLO) | The same | What must never happen stays outside. Each case of it is an incident |
| 3. **The error budget is what the target allows to fail, in whole cases** | New | With 8,000 orders in 28 days and a target of 99.5%, 40 may fail. With fewer orders, it's fewer |
| 4. **Agree beforehand what happens when it's used up, and then do it** (error budget policy) | Rule 9 in `subjects/keep_work_flowing.md` | The lines under "Plan" |
| 5. **Ring only when a person can do something, it has to be now, and no script could do it** (page) | The developer's `team_onboarding/default/software_development/engineer/cache/running/monitoring.md` | Nothing |
| 6. **Every alarm has one person, and a second one after them** (on call) | The same, and the service ticket | A handover whenever the person changes |
| 7. **Stop the harm before you look for the cause** (incident command) | `team_onboarding/default/software_development/general/team/incident_loop.md`. You are the incident commander. The one developer who may touch the live system is the operations lead. You write to people (communications lead), and the owner sends it | Nothing |
| 8. **Ask what made it possible, and not who did it** (blameless postmortem) | `cache/incidents/problem_management.md` | A number of failed cases from which on it has to happen |
| 9. **A new version reaches a few people first when a mistake would hurt** (canary) | `team_onboarding/default/software_development/general/team/release_loop.md`, steps 6 to 8 | How many failed cases stop it, settled before the start |
| 10. **Count the chores, and remove the ones that grow** (toil) | New | A list, kept for four weeks |

Leave one out, and it isn't SRE any more. The numbers are free to choose. 28 days is a good window to start with. Other known numbers are examples from huge services with teams that do nothing else: a postmortem from 20% of the budget on, at most half of the working time for chores, an alarm at a burn rate of 14.4, which means that the budget goes 14.4 times as fast as it may. Give each number in your rule its own reason.

There is no extra "SLO document". The targets and their reasons stand in the design, the way of counting in the context docs, and the rule on the service ticket.

## How to run it with this team

**Plan**

1. Tell the owner what it costs: a count and a check to build, four weeks until the rule starts, a person who can be reached, and features that wait.
2. The architect works out with the owner what gets counted, and the target. A target is a goal of the design, so each change to it is a design change.
3. A developer builds the count. Write "SRE" on its design ticket, so that the developer opens their version. Then let it count for four weeks. That shows whether the target can be kept. What people need still decides how high it is.
4. Write the rule with the owner in a calm week. Rule 9 in `subjects/keep_work_flowing.md` has the core: the number, what waits, what never waits, what ends it, and who decides. SRE adds these lines, here for the 40 orders:

   | When | The rule says | Because |
   | --- | --- | --- |
   | 30 of the 40 are used (75%) | Each release of this part takes the owner's own yes, also where a standing yes would do. The first few people have it for a whole day before anybody else | Ten failed orders are one bad morning |
   | One incident took 8 or more (20%) | A ticket asks why. At least one of its steps goes before everything else. Until that one is done, a hold doesn't end early | In four weeks the window has forgotten that day, repaired or not |
   | One kind of failure took 8 or more in three months | It gets a place in the next version | Each time, it was too small to hold anything |
   | Our own defect or step did it. Or we could have softened a supplier's failure. Or failures weren't counted | Repairs must go first | Work on it changes something |
   | It was a supplier's failure that nobody here could soften. Or test orders got counted, or cases that hurt nobody | Features may go on. The supplier's failure stays in the number, because the customers had it too | Waiting would change nothing |
   | The way of counting gets changed | The version that can see the failure decides. The owner says so, with the day. Both get reported until they've run side by side for 28 days | The old one still shows a clean month |

5. Write each limit as a number of cases. With a budget of 26, 20% is 5.2, and then the rounding decides. Leave out what a supplier owes, and who made a mistake. A rule that punishes makes people hide what happened.
6. The owner agrees in the chat. The rule goes on the service ticket with its day, the reason for each number, and its next look: after three months, after each month in which the budget was used up, and before something new goes live that people will depend on. What it changes about who says yes also becomes a line in `live_system.md`, because every agent reads that at the start.

**Get ready.** The rule starts when three things are true:

- The count has shown a bad day that everybody remembers, or one that a developer staged in the test place. If that day looks clean, the count is blind, and it goes back to the architect.
- The alarm has rung on the real phone, and both people have said yes to their hours. Their names and numbers go in the private folder, and not on a ticket. With only one person, nobody comes second. Tell the owner that this is the biggest risk. The honest ways out are fewer alarms, more people or shorter hours.
- It's settled what happens outside these hours. A script takes the first step, as far as `live_system.md` allows, and the phone rings in the morning. Or the failure waits until the morning. Or the service gets shorter hours. Each of these costs time until somebody notices.

**Hand out and release.** Between sessions, no agent watches the budget. When it goes fast, an alarm rings a person. You read the budget at the two moments at which it decides: before you hand out a feature, and before you pack a release.

| Used so far | What goes ahead |
| --- | --- |
| Fewer than 30 | Whatever is next |
| 30 or more | Whatever is next, with the owner's own yes and a whole day for the first few people |
| 40 or more | Repairs, fixes for harm, and security fixes. Finished features stay switched off. A free developer gets the cause, and not the next feature |
| Can't tell yet | The upper end counts. Settle the unknown cases first, because that can end a hold on the same day |

- Say it as a range when cases are unknown: "Between 34 and 43 of the 40 are used. The mail company's list for Tuesday will settle it." "Six are left" would be wrong, and so would "used up".
- The owner can overrule a hold. Then the reason and the day go on the service ticket. When it happens again and again, the number is wrong, or nobody means the rule. Ask which of the two.
- While features wait, look again every week, and at the start of each conversation.
- Agents build fast, so this brake matters more here than in other teams. A bad change of theirs uses the budget like any other.

**Look, every month.** The budget is part of the owner's page (`cache/promises/service_levels.md`). Add two things:

- The budget of each group, such as phones and computers, or each shop. "8,000 orders, 30 failed: kept. But 24 of the 30 were among the 1,000 orders from phones, and there, the same target allows 5."
- What the alarms asked of a person. Agree with them on how many a day are too many. When it was more for two weeks in a row, the alarms or their cause go before new features.

**When the person who gets the alarm changes,** the old one writes down what is open, how the budget stands, what went out lately, what has been ruled out, which alarms were false, and the next decision with its day. The new one answers what they now have. Until that answer is there, the old one still has it.

**After a serious failure,** each step that comes out of the question why has one name, a place in the order, and an end that can be shown, such as "the alarm rings within 25 minutes when the delivery reports stop". "Improve the monitoring" has none of these. When an agent's step did the harm, ask what it was allowed to do, what it could see, and why the step made sense. The repair is usually there.

**Replan** when the number and the people disagree:

| The target was | People | What to do |
| --- | --- | --- |
| Kept | Complain | It counts the wrong thing, or asks for too little. Ask the architect |
| Missed | Are happy | It may ask for more than anybody needs. Ask the architect before anybody repairs |
| Missed | Complain, and there are many chores | Take chores away, and repair what fails |
| Missed | Complain, and there are few chores | Failures get noticed too late. A developer makes the alarms more sensitive |

**Take chores away.** A chore is a step by hand that comes back, leaves everything as it was, and grows with the service.

1. Name one place for the list, and tell everybody who does such work. For four weeks, each chore gets a line: what, who, how long, and what it grows with. It may all land on one person.
2. Show the owner two or three of them, with what each costs to build, what it saves, and what gets better besides. 8 hours of building that save 5 hours every four weeks are paid back in less than seven weeks.
3. The owner chooses, because it takes the place of a feature. Bring first what will double soon, such as before a second shop opens. A chore that hides a defect goes into the build loop as a defect.

**A chore that an agent does is still a chore.** On a morning without a session, nobody does it.

**Before something new goes live,** ask the architect: What do people do with it that has to be counted? Which new supplier does it rest on? What must never happen?

**Close.** When the software hardly changes any more, a budget has nothing left to decide. Keep the alarms, the person and the incidents, and ask the owner whether the rest can go.

## What changes for the other roles

Each one has a `cache/running/sre.md` of its own.

| Role | What changes |
| --- | --- |
| **Owner** | Has agreed beforehand that features wait. Names the two people. Decides when two read the number differently, after hearing the developer and whoever talks with the customers |
| **Architect** | Settles few targets, and what each count can't see |
| **Developer** | Builds the count, says it as a range, stops a release at the agreed number, and writes down the chores |
| **Design engineer** | Keeps each version of a count readable |

## Watch for

- "Ten are left, so the risky one can go out today." The budget says what happened in the last 28 days. It isn't money that you have saved up.
- "28 days, and a burn rate of 12, so it lasts two more days." It wasn't full, and orders don't come evenly. Say what you assume: "Ten are left. At 4 failed orders an hour, they're gone in less than three hours."
- The budget gets better, and somebody calls that a repair. A bad day has dropped out of the window. Compare similar weeks, before and after.
- A window that starts anew on the 1st. The budget is full, and the harm from the 30th is still fresh. Let the window move every day.
- The budget was used up, features went out, and no decision stands anywhere.
- The target was kept, so nobody sees to the 30 whose orders failed. A budget excuses no single case.
- Limits taken from a huge service. With 20 orders in five minutes, one or two failures ring.
- Nothing has failed for half a year, and nobody remembers how to take an order by phone. Use the other way now and then.

## Done when

- The owner can say what waits when the budget is used up, and agreed to it before it happened.
- For each release, you can say how the budget stood, as a range.
- Each hold that was overruled has a reason and a day.
- Each alarm has a person and a second one, and both have said yes.
- The owner has decided about the biggest chores.

## Then open

- `subjects/keep_work_flowing.md` for rule 9, the core of the rule.
- `cache/promises/service_levels.md` for the monthly page, and when a customer wants the number in writing.
- `cache/incidents/problem_management.md` for the question why.
- `cache/practices/release.md` for a release in steps.
- `cache/running/which_one_fits_who_looks_after_it.md` when there is nobody to take the alarm.
- `working/put_a_decision_to_the_owner.md` when a hold breaks a promise to somebody.
