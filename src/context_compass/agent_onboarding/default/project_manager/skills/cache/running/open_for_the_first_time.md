# Open it for the first time: planning version

Purpose
- Have the people, the rules, the alarm and the old records in place before the first customer comes.

Use it when
- People are about to use the software for the first time, or to move to it from an older system.
- The design is nearly agreed, and nobody has asked who looks after it on the first day. Some of the answers are pieces in the plan.
- "The old shop has 4,000 customers with their orders. They have to come along."
- "How do I pay an order back? Nobody showed me." Or: "Who do the customers call?"

## Don't use it when

- People use it already, and a new version goes out. The release loop is enough.
- Nobody depends on it, and nothing in it can reach real people or real money. Let somebody try it (`working/let_somebody_try_it.md`).

A small service needs the same lines, in a sentence each. For questions, one address that somebody reads every day is enough. It needs no help desk, and no form that people fill in before anybody reads their message.

## Ask first

An order stands here for anything that people rely on, such as a booking, a member or a file.

| Ask the owner | What the answer changes |
| --- | --- |
| "What do people use today?" | Nothing: leave out the old records and the switch. Something: go through a normal week with it. When the new one can't do a task from that week, people keep both, and the two disagree. Build that task first |
| "Can the old and the new one sell the same thing?" | No: a few invited people can start, while the others stay with the old one. Yes: only one of them takes orders. To start with a few people even so, put everybody's orders into the new one: the invited people order themselves, and somebody types in the rest |
| "How long may the old one be shut?" | The rehearsal shows how long the move takes. When that is too long, the developer moves most of it beforehand. When it can't be shut at all, the architect designs the switch |
| "When do people need it, and who can be reached then?" | Go through each day of the week, weekends too. For hours that nobody covers, find somebody, or promise less |
| "What can happen to an order, apart from the normal way?" | It gets paid back, the address was wrong, the payment gave no answer. Each needs somebody who does it, and a way to do it. A missing way is a piece in the plan, and it can change what you buy |
| "What do you still owe from before?" | Open orders and returns. Somebody has to settle them after the switch, too |
| "Which mistake would hurt most in the first weeks?" | Somebody looks for it by hand, at every order |

## The rules that make it what it is

The developer works by rules 1 to 5 in the same words.

1. **One writer for each fact at any moment.** The old one and the new one never both take orders.
2. **Compare one by one, from both sides.** Equal totals can hide one order that is missing and another that is there twice.
3. **The day repeats a rehearsal that needed no correction.** When the script, the version or a setting changes, that rehearsal doesn't count any more.
4. **Going back to the old one ends with the first thing that the new one saves.** After that, it loses an order, or sells the last lamp twice.
5. **Old promises outlive the old system.** What was paid in the old one is paid back the way it was paid, whenever somebody asks.
6. **Shown, and not promised.** A line counts when the person who will do it has done it, without help. A contract, a date in the plan or a training doesn't show that. When the one who built it does it, that only shows that the builder can.
7. **Nobody takes on a duty for somebody else.** They say yes themselves, and they may say no.
8. **A check by hand ends on evidence.** While somebody looks at every order, a mistake costs a phone call. After that, it reaches a customer. A date alone may end it too early.

## How to run it with this team

**Plan.** This is the order, because each line needs the ones above it. The alarm needs a number to ring, the backup needs the old records in it, and the page names all the others. What an agent builds is a piece in the plan. What the owner decides is a line on the plan ticket until the first day, and moves to the service ticket then. What somebody outside has to grant, such as an account at a store, was sent off on the first day of the plan (`cache/running/what_takes_weeks.md`).

| When | What | Who sees to it | It's there when |
| --- | --- | --- | --- |
| While the design is open | 1. Somebody who answers for it, and their hours | Owner | They have said yes, and were reached once on the number in the private folder |
| | 2. What happens when they don't answer, such as at night | Owner | One is chosen: a second person gets the call, people see a notice, or what was due waits until the morning |
| | 3. The rules for the live system | Owner. You draft them | The owner has said yes to each line, before anything gets installed there. What the team may do at night is also allowed in Claude Code's settings, which only the owner changes |
| | 4. A way to do each unusual case | You, with the architect | Each has a piece, or somebody who does it by hand |
| In the test place | 5. The old records, moved as a rehearsal | Developer | One run needed no correction, its comparison was empty, and you know how long it took |
| | 6. A backup, put back | Developer | It works again, and the time is written down |
| | 7. An unusual case, done by the owner alone | You | The case was made up, and nobody had explained it. The owner saw what it was, did only what they may, and checked that it worked |
| Installed, and still closed | 8. The check from outside: one for the main task, one for the result that people care about most | Developer | It failed once on purpose, and that person's phone rang |
| | 9. One place for questions | Owner | A message sent there was read by the one who reads it every day |
| | 10. The page for the owner: what to do when it breaks and no agent is running | You | The owner followed it once, without you |

**Get ready.**

- Plan two rehearsals or more. The first finds old values that nobody can explain, and only the owner can say what they mean.
- Ask the owner before the first one whether customers' records may be copied for it, and what customers have to hear. What the law asks for isn't covered here.
- Choose a day on which everybody on the list can be reached, with working days after it, and soon after the week's AI budget has begun anew (`subjects/when_the_limit_is_reached.md`).
- Write down beforehand what stops it: an old order without its new one, an alarm that reaches nobody, another version than the one that was tried, or somebody who sees what they shouldn't.
- Everybody whose work changes does their first morning once, with made-up orders and a refusal among them.
- Have the pause tried: no new orders, while the ones that are there can still be found, finished and paid back.

**Look.**

- The day goes by the release loop. See to it that the owner is there the whole time. Shutting the old one, moving, opening the new one and going back each take their yes, or a line in `live_system.md`.
- In the first weeks, somebody looks at every order by hand, for the mistake that would hurt most. Say beforehand what has to be seen for this to end.
- A list on paper beside the software is a finding. Something is missing, or people don't trust it.

**Replan.**

- A line that isn't there holds the opening. Or open for less: fewer hours, or invited people only, as long as rule 1 holds.
- When the comparison isn't clean by the agreed hour, the new one stays closed, and the old one opens again. Nothing is lost. The next try starts with a rehearsal.
- When something goes wrong after the first new order, it's an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`). Opening the old one again is no way out then.

**Close.**

- When the check by hand ends, list what people stop doing because the software does it now. Each of those also caught mistakes. Look at the risks again on that day.
- Give every case that is still open in the old one to somebody who agrees to it. The access to the old one stays until nothing can come back any more.
- Bring the service ticket up to date, and say who looks whether it helped, and when.

## What changes for the other roles

- **Developer:** rehearses the move, and writes down the day step by step. An agent can lose its memory in the middle of it.
- **Architect:** says with the owner what old records mean in the new design, and what is still owed.
- **Design engineer:** fills in "Running It" in `src_architecture.md` before the opening. An agent that didn't write it follows it once.

## Watch for

- "All 4,000 are there." Ask for two lists: old orders without a new one, and new ones without an old one.
- "We can always go back." Ask until when, and who watches for the event that ends it.
- A number or an address that nobody has tried. Try the one for weekends on a weekend.
- An agent on the list as the one who gets called. Its session ends.

## Done when

- Every line was shown, and the release ticket says who saw it, and when.
- Every old order is accounted for, and every old promise has somebody.
- The first real orders went through to the end, and the check by hand has ended on its evidence.

## Then open

- `team_onboarding/default/software_development/general/team/release_loop.md` for whose turn it is.
- `cache/practices/a_place_to_try_it.md` for the test place that lines 5 to 7 need.
- `working/let_somebody_try_it.md` for the try before the yes.
- `cache/practices/which_one_fits_rolling_out_a_new_version.md` for who gets it first.
- `subjects/tell_people.md` for what customers hear, and when.
- `subjects/look_after_a_live_service.md` once people use it, or `cache/running/hand_it_over.md` when somebody else looks after it.
- `cache/running/bring_people_along.md` when the owner's own people have to work with it.
- `cache/running/switch_off.md` for the old one.
- `cache/running/did_it_help.md` for the look afterward.
