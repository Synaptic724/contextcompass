# Service levels: planning version

Purpose
- Agree with the customer on what they may expect, report honestly what came, and turn each miss into a decision.

Use it when
- A customer wants a promise in writing, or asks what follows a miss.
- The monthly page is due, and something was promised.
- A promise was missed, or the report is green and the customers are angry.
- Something changes that an agreement rests on: an offer, a supplier, the hours or a person.

## Don't use it when

- Only the team itself depends on the software.
- The number isn't settled yet. The architect works it out first, with their own version of this skill.
- It's broken right now. `team_onboarding/default/software_development/general/team/incident_loop.md` comes first, and the report later.

## Ask first

- "Who can say yes for the customer, and who for us?" For us, it's the owner. An agent may prepare a promise, and never give one.
- "Who reads the report, and what do they decide with it?" Without a reader, start with one measure that the customer cares about.
- "Who can be reached in the promised hours?" That's a person, because agents are only there while a session is open.
- "What follows a miss?" Settle it before the first one. With money in it, somebody who knows contracts reads it before the owner agrees. What the law says about it isn't covered here.

## The rules that make it what it is

The architect works by rules 1 to 6 in the same words.

1. **Promise what people get, and not what a machine does.** "The server answered" isn't "the order arrived". If you can only see the first, promise only that, and say so.
2. **A supplier's outage counts.** The customer had it too. The report names the cause, and leaves no day out.
3. **An answer isn't a repair.** Say which of the two you promise. The clock starts with the first report or the first alarm, whichever comes first.
4. **"Never" is not a percentage.** One case breaks it, and no gain in another goal pays for it. Each case is an incident, whatever the month's numbers say.
5. **A guess is called a guess,** and has a day on which it gets compared with real figures.
6. **An agreement changes forward only.** Each version has a number and a day. A month that is over is judged by the version that was in force.
7. **A missing record is unknown, not good.** It never turns into a pass. After the agreed time, it counts as bad.

## How to run it with this team

**Plan**
1. Get the numbers from the architect, with the table of what each one rests on.
2. Write the agreement on one page:

   | Part | What it says |
   | --- | --- |
   | Who | Who promises, and to whom. Only these two change it, and only together |
   | What and when | The service, its hours, and when planned work may happen |
   | Numbers | Each one with its cases, its clock, its period, and whose records decide |
   | Help | How to reach somebody, in which hours, how fast they answer, and by when there is a way to go on working |
   | Rules | What may never happen |
   | Doesn't count | Each exception with its reason |
   | Report | Who gets it, by which day, and which records the customer can check |
   | After a miss | Who looks at the cause, by when, and what the customer gets |
   | Next look | Such as after three months, then twice a year, and whenever something in it changes |

3. The owner and the customer agree. The version and its day go on the service ticket, and the names in the private folder.

When the customer can't wait until somebody has measured, agree on less: the hours of help, whom to turn to about a case that went wrong, a weekly report of what can be shown, with the unknown cases, and a day on which you talk about a number.

**Get ready.** Before it takes effect, the count has run on real cases, and somebody has tried to reach the person in the promised hours. Each gap behind a number is closed, or somebody who may accept it has done so in writing.

**Look, every month.** This is the part "what was promised and what came" of the owner's page. It answers four questions:
1. Did we keep what we agreed? Say kept, missed, or can't tell yet, and what the number counts. With "can't tell yet", give the best and the worst result, and name the cases that will decide it.
2. If not, why, and whose part failed? Sort the misses by cause. When a supplier was part of it, show their figure beside ours.
3. What did people go through that the numbers don't show? List the complaints, and each serious outage: when it began, when somebody noticed, and when people could work again.
4. What happens now? Each step has a name and a day. Say also what became of last month's steps.

> **Bread orders, May.** 4,000 were due, and 3,958 were on the list in time: 98.95%. We promised 99.5%. **Missed.** 31 of the 42 got lost on May 12, when the mail company was down for the evening. It kept its own promise, because it went on accepting mails. The other 11 went to an old address. Six cafes complained, five of them about May 12. Since May 20, the baker can open the list on a screen too.

You write it, and the owner sends it to the customer. It's best when both talk about it, always in the same order: the report, what people said, what is about to change, old steps, new steps.

**After a miss**
- Leave the number and the bad day as they are. Whoever lowers one or leaves out the other destroys what the next decision rests on.
- Ask whether the number is still what people need. If it is, the service lacks something, such as a second way.
- When the team's own target is used up, the rule that was agreed for it counts now (`subjects/keep_work_flowing.md`, rule 9).

**Replan**
- A late fact changes an old result: send a correction with its day, what changed and why. Keep the first version beside it.
- The agreement changes: ask what else has to change on the same day. That can be the design, the people and their hours, the suppliers' records, the alarms, and what the people at the desk do. Otherwise the next incident runs by the old one.
- Everything is green, and people complain: ask the architect for another measure.
- Once a year, ask whether anybody still reads the report, and what it has decided. Shrink what nobody uses.

## What changes for the other roles

| Role | What changes |
| --- | --- |
| **Owner** | Says yes to each promise, to every change of it, and to what follows a miss. Names the person who can be reached |
| **Architect** | Says whether the design, the suppliers and the hours can carry a number |
| **Developer** | Builds the count from the customer's side, and an alarm that comes before the promise breaks. Holds risky changes when the team's own target is used up |
| **Design engineer** | Keeps the alarms and their first steps in "Running It" |

## Watch for

- "Answered within 30 minutes: 12 of 12", and one of the answers was wrong. Beside each speed, look at what the answer achieved.
- "Without the outage, it would be 99.7%." That shows where the misses came from. It's no excuse.
- Two numbers side by side that count different things, and nobody says so.
- One happy customer, or two answers out of eighty. That raises a question, and proves nothing.

## Done when

- The owner and the customer can both say what was promised, and what follows a miss.
- The last report says kept, missed or can't tell yet for each number, with the causes.
- No old month has changed without a correction that has a day.
- Every step has a name.

## Then open

- `cache/running/sre.md` when the number should decide between new features and repairs.

- `cache/promises/suppliers.md` when another company was part of a miss.
- `subjects/look_after_a_live_service.md` for the rest of the monthly page.
- `subjects/tell_people.md` for the words to the customers.
- `cache/incidents/problem_management.md` when the same cause comes back.
- `working/put_a_decision_to_the_owner.md` when a miss needs money, or another supplier.
