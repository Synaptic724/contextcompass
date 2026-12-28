# Release: planning version

Purpose
- Pack what people need together, open it while somebody looks, and close it on what was seen.

Use it when
- Finished pieces are ready, and somebody asks when people get them.
- A ticket says "done", and nobody knows whether the change is live or whether it works.
- The owner wants a few people to try it first, or wants a kind of change to go out without a question.
- A release went wrong, and there is work to hand out.

## Don't use it when

- **Something live does harm right now.** Open `team_onboarding/default/software_development/general/team/incident_loop.md`. Everything here can wait.
- **Nobody depends on the software yet.** But a test place that can write to real people, or move real money, counts as live.
- **The pieces fail when they come together, or wait to land.** That is `cache/practices/ci_cd.md`.
- **Only for the long form: the release is small, and easy to take back.** Then one line for each point is enough.

## Ask first

1. **What do people need together, and what else is in the package?** A pickup order in a shop needs the checkout, the message and the list at the counter. Whatever else is in the package goes live with it, and goes away with it.
2. **Until when can we go back?** The developer names the event that ends it.
3. **Who looks at the result, until when, and who may stop it?**
4. **Who has to be ready?** Think of the people who answer the phone, the staff whose work changes, and every other system that reads what this one sends.
5. **How long does one case take, from its start to its end?** An order from Wednesday that gets picked up on Friday ends on Friday.
6. **What else changes in those days?** Look for another release, and for maintenance at a supplier. Changes that go through one part or one supplier go one after the other.

## The rules that make it what it is

The developer works by these same rules. This is what each one means for your plan:

1. **Installed, switched on, used and working are four facts.** A ticket names the one that it promises, and closes on that one.
2. **Cut it three ways: what people need together, what can be installed alone, and what can be taken back together.** Pack by the first, and set the days by the second. Tell the owner the third before the yes, because it says what a failure takes away.
3. **Going back is safe until an event. Name the event, and who watches for it.** Both stand on the release ticket. After the event, a failure takes a repair forward.
4. **Only one copy does the work that starts by itself.** When two copies run at once, the ticket lists these jobs, and which copy has each one.
5. **The switch holds exactly what was agreed.** Ask for the yes in a form that a switch can hold: a list, a number or an end. "These eight orders" isn't "5%".
6. **Stopping, going back and putting things right are three jobs.** After a failure, each one needs an owner. The usual names are containment, rollback and reconciliation.
7. **One agent acts on the live system at a time.** The ticket names that one, and another one who looks. Whoever installed it isn't the one who says that it works.
8. **Automatic release is for a named class, under a written rule.** The owner agrees to the rule before the first change goes out by it.

## How to run it with this team

`team_onboarding/default/software_development/general/team/release_loop.md` has the steps, and whose turn each one is. This is how to do yours well.

Where people work, someone on duty watches a release. An agent whose conversation has ended watches nothing. Write on the ticket who or what looks, at what, and until when.

**Plan**

1. **Set two times, not one.** Install when it's quiet, and open when somebody is there to look. A quiet hour hurts fewer people, and it also shows less. Both need a yes, and so does every widening.
2. **When the two can't be parted,** take a quiet hour with people around for the hours after it. The evening before a free day is the worst one.
3. **When several parts are installed on their own, keep one list for the release.** It says which version of each part runs where, and what has to be there before the next part may go. The order of the landings isn't enough, because these parts meet in the running system.
4. **Choose who gets it first** with `cache/practices/which_one_fits_rolling_out_a_new_version.md`, when a mistake would hurt.

**Get ready**

Before a piece goes live, settle these:
- which step the checks are good for. A pass for an installation with the feature off is not a pass for opening it to everyone
- who decides to install it, to switch it on, and to show it to more people. These are three decisions, and they can have three owners. Unless `special_instructions/live_system.md` names somebody else, all three are the owner's
- how long that yes lasts. After that, it takes a new one
- what stops the rollout at once, and who may go back. That right must not end when the release window closes
- what gets looked at, and until when. Twenty minutes of watching say nothing about a job that runs once a day

**Give each step a condition, and say what happens when it fails.** Look at the condition right before the step. Hold the release rather than skip one. Example:

| When | Step | Only when | If it fails |
| --- | --- | --- | --- |
| Tue 19:00 | Install 1.4.2, with pickup off | The checks passed on this package, and it was taken back once in the test place | 1.4.1 stays |
| Tue 19:30 | Place an ordinary order on a phone | Every running process reports 1.4.2 | Go back to 1.4.1 |
| Wed 10:00 | Open pickup in two shops | Both counters have gone through one case, and somebody looks until noon | Switch pickup off |
| Fri 18:00 | Go through the pickup orders one by one | The ones from Wednesday have been picked up | Hold. No other shop gets it |

The first pickup order ends the way back. So "Go back to 1.4.1" can only stand in the lines before Wednesday.

Write three lists before there is a result to look at:

| List | What stands on it |
| --- | --- |
| **Stops it at once** | Harm, however small the number: a wrong amount, a message to the wrong person, somebody outside the group gets it |
| **Holds it** | Too few finished cases, a gap in the records, nobody there who can respond |
| **Lets it go on** | How many finished cases you need, all of them right, and the risky kind among them |

A quiet first day belongs on the second list. It means "not known yet".

**Write down which risk the owner takes on, and why.** Later, that tells a risk that was accepted from one that nobody saw.

**People get ready too.** Those who answer the phone have gone through one case, and know what to tell a customer when it fails. A system that reads what this one sends gets notice, or still gets the old form. While they aren't ready, the release isn't either.

**Look**

- Watch as long as the slowest case takes, from its start to its end.
- Go case by case. One lost message and one doubled message make the right total.
- Ask at every step whether the event has come that ends the way back. When it has, write it on the ticket, with the time.
- Ask what is still unknown, also when everything looks good: a device that nobody used, a supplier who hasn't answered.

**Replan**

- **The owner wants a standing rule.** Write these on the plan ticket: which changes are in the class, which checks must have passed on this package, the hours, what blocks it, what stops it, who can respond, and who gets the exceptions. When one of these is unknown, the change waits. The rule counts once the owner has agreed to its line in `special_instructions/live_system.md`.
- **Something new arrives: an outside approval, a payment change, a move of stored data.** Take that kind of change off the automatic path. The rest goes on as before.
- **A release failed, and people were hit.** It's an incident, and `team_onboarding/default/software_development/general/team/incident_loop.md` says whose turn it is. When it was taken back before that, this ticket is enough. Stopping the harm waits for no plan. See that each of these has somebody:
  1. Stop the harm, and confirm in the running system that it stopped.
  2. Go back to a version that can read what is there now. If there is none, repair forward.
  3. Confirm the recovery with new real use.
  4. List every effect of the failed version as right, wrong, missing, doubled or unknown. Put each one right, or name who will.
  5. Fix the cause, with a check that would have caught it.
  6. Trying again is a new decision, with a new package and a new watch.
- The record of a failed release has four times: when the harm stopped, when the old version was serving, when users could work again, and when the last effect was settled.

**Close**

Four things close by themselves, and none of them closes another:

| What | When it closes |
| --- | --- |
| Installing | The running versions match the release ticket, and the spare copy is off or has a task |
| Opening | Everybody it's meant for can use it, or the owner has ended it and they know |
| An incident that came from it | By its own rule, in `team_onboarding/default/software_development/general/team/incident_loop.md` |
| What is left over | Each switch, old version and spare copy goes when nothing needs it any more. The day on the ticket is for looking whether that's so |

- A ticket that promised something to users closes on their use, not on the installation.
- Write down how it ended: as intended, stopped as planned, failed with harm, or never started. **"Stopped as planned" is a success of the protection.** If it counts as a failure, nobody tries small any more.
- When an agent stops halfway, the ticket names the exact commit, what is running with which settings, every open effect with its original ID, and who decides next. The next agent looks for the effect of an unfinished live request before it repeats the request.
- After a release that went wrong, ask the four questions in `subjects/learn_from_a_finished_plan.md`.

## What changes for the other roles

- **Architect:** has a turn only when real use shows that the design doesn't fit. Then it's a design change.
- **Developer:** names the event that ends the way back, and everything in the package. Installs and opens it, each with a yes.
- **Design engineer:** brings "Running It" in `src_architecture.md` up to date when starting, stopping or going back has changed.
- **Owner:** gives each yes to the developer who acts. Before that, they hear what nobody has checked, and what goes away with a way back.

## Watch for

- **A release without errors and without users.** No attempts means no evidence.
- **"Rollback complete", while an old worker still runs.** Ask for the list of what is really running.
- **A settings change that is treated as harmless.** It can start code that was installed weeks ago. Plan it like a release.
- **"Ready" that only means closed tickets.** Ask what a customer can do now, and who has seen it.
- **A change that rides along.** It's in the package, and nobody agreed to it. It stays switched off, or gets a yes of its own.
- **A new way of working, without any code.** It's a release too. It's done when somebody has seen it used, not when it was sent.

## Done when

- The ticket says for each of the four facts what shows it, and what is still unknown.
- As many cases as you wrote down have ended, the risky kind among them, and each one is right or has somebody who takes care of it.
- Everything that is left over has a condition, and a day on which somebody looks.

## Then open

- `cache/practices/which_one_fits_approving_changes.md`: when it isn't settled who may say yes, or what may be done at night.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when the question is how often, or whether a person has to choose.
- `cache/practices/ci_cd.md`: when finished work waits before the release.
- `cache/practices/a_place_to_try_it.md`: when there is nowhere to try it except the live system.
- `working/let_somebody_try_it.md`: when somebody tries it before the yes.
- `subjects/tell_people.md`: for the note to everybody whose work changes.
- `subjects/look_after_a_live_service.md`: when it's open, and the service ticket needs its new lines.
- `cache/running/open_for_the_first_time.md`: for the first go-live.
- `cache/risk/licenses_of_free_code.md`: when people outside get the software for the first time.
