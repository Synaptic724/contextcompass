# Service levels: design version

Purpose
- Find a promise about the running service that the design, the suppliers and the hours of help can keep, and a stricter target that warns the team first.

Use it when
- A customer wants a number in writing, such as "up 99.9% of the time".
- The first go-live is planned, and nobody has said what people may expect.
- The promised numbers are kept, and people still complain.
- A new offer, a new supplier, other hours or a new kind of user touches a promise that is in force.

## Don't use it when

- Only the builders use it, or it still changes every week. Measure, and promise nothing yet.
- Nobody outside asks for a promise, and the number only has to guide the design. `subjects/goals_that_can_be_checked.md` is enough.
- Nobody knows yet whether a number is needed at all. Open `cache/promises/which_one_fits_slas_and_slos.md` first.

## Ask first

- "What goes wrong for you when it falls short, and when does it hurt most?" The promise starts there, and not with what the hosting company counts.
- "What can people do instead while it's down?" A phone line that works makes a short outage bearable.
- "In which hours do you need it?" Ask about nights, weekends and holidays, and when planned work may happen. In a service without quiet hours, planned work counts like any outage, unless you leave it out beforehand.
- "Do you need an answer within 30 minutes, or a repair?" Many promises of help cover only the answer.
- "Who can be reached in those hours?" It takes a person, because an agent's session ends. If there is nobody, promise fewer hours, or help from the next morning on.
- "What should follow a miss?" A review with a plan, money back, or nothing. With money in it, the owner has somebody read it who knows contracts. What the law says about it isn't covered here.
- "What may never happen, not even once?" That becomes a rule beside the numbers.
- "What do we know about the last months?" Without figures, every number is a guess.

## What it costs

- Measuring outside your own parts, a report every month and time to talk about it, better support from suppliers, and fallbacks.
- Each step closer to 100% costs more, and slows every change down.
- It saves the days of arguing about what was promised.
- The small version: one sentence about what people may expect, one measure close to them, and one person who answers for it.

## How it shapes the parts

- **Follow the way from what the customer does to what they get.** Each part, each supplier and each person on it carries a share of the promise. Where one of them promises less than you do, there is a gap. `cache/promises/suppliers.md` has the honest answers to it.
- **Let the clocks join.** Each step's clock starts where the last one stopped, and somebody answers for the time in between. Say the check runs at 9 pm, somebody answers within 30 minutes, and the repair takes up to 60 more. That's 10:30 pm, and orders closed at 10. Every step kept its limit.
- **Count from what was due.** Begin with the orders, and not with the log of what was sent. A sender that has crashed doesn't write down what it missed.
- **Add up only what counts the same thing.** First put each number into the promise's own cases and clock. When two steps both have to work, and each is good for 99.8% of the same cases, the whole is good for 99.6% to 99.8%. Multiplying them assumes that their failures have nothing to do with each other.
- **Keep the fallback in use.** People build on what they get, and not on what was promised. After half a year without an outage, nobody knows where the phone list is.

## Rules

The project manager works by rules 1 to 6 in the same words.

1. **Promise what people get, and not what a machine does.** "The server answered" isn't "the order arrived". If you can only see the first, promise only that, and say so.
2. **A supplier's outage counts.** The customer had it too. The report names the cause, and leaves no day out.
3. **An answer isn't a repair.** Say which of the two you promise. The clock starts with the first report or the first alarm, whichever comes first.
4. **"Never" is not a percentage.** One case breaks it, and no gain in another goal pays for it. Each case is an incident, whatever the month's numbers say.
5. **A guess is called a guess,** and has a day on which it gets compared with real figures.
6. **An agreement changes forward only.** Each version has a number and a day. A month that is over is judged by the version that was in force.
7. **Take the number from what people need, and check it against what you can keep.** Today's figures alone are a bad reason, because they can bind the team to heroics. If they're all you have, they're a guess (rule 5).
8. **Your own target is stricter, and counts the same cases.** Otherwise it can miss what the customer sees. When its period is another one, such as 28 days that move forward every day, the two can still disagree. Say so beside both.
9. **Count the error budget in whole cases, and never round up.** 99.5% of 350 orders allows one bad order, and not two.

## Steps

1. Take the one to three results that hurt the customer most when they fail.
2. Settle the measure for each: which cases were due, what "good" means, when the clock starts and stops, over which period, whose records decide, and after which time an unknown case counts as bad. `subjects/goals_that_can_be_checked.md` shows how.
3. Check what you can keep: the figures so far, each supplier's terms, and the people in the promised hours.
4. Choose the number, and write down what doesn't count, each with its reason. The owner decides.
5. Choose your own target, and the rule for the day on which it's used up (the error budget policy). Settle it with the owner in a calm week. The project manager has it as rule 9 of `keep_work_flowing.md`.
   - What waits: new features, and every risky change to that part. What never waits: repairs, and fixes for harm or security.
   - While nobody can tell, it counts as used up.
   - When it doesn't apply: the fault was a supplier's alone, and nothing on your side could have softened it.
   - What ends it: the count is back inside the target. Or the cause is fixed, somebody has seen the fix work, and the owner agrees. Without that second way, one bad day stops new work for weeks after its repair.
   - Who decides when two people read the number differently.
   - How much one incident may use up before somebody has to ask why, such as a fifth. With a small budget, say it in whole cases.
6. Hand it to the project manager, who agrees on it with the owner and the customer.
7. Look at it again after about three months of real figures, and whenever something changes that it rests on.

## What to write in the design

- In section 6 of the HLD, next to where it runs and how long it may be down: each promise with its measure, its hours, what doesn't count, why it's this number, and your own target with its rule.
- Beside it, what each promise rests on: who carries it, what they promise, the gap, the answer, and who accepted it. The example has such a table.
- In the design entry of each part on the way: its share, on the promise's own clock.
- What follows a miss, who agreed, and when the report comes stand on the service ticket.

## What to look for in a plan

- It names the promise that the piece touches, and its share of the time still fits.
- Each case gets recorded when it's due, and again at its result. A retry isn't a new case.
- The check counts what the agreement counts: the same cases, clock and hours. Test orders stay out.
- A new outside call on the way to a promise comes with that company's terms, and with what happens when it's down.

## Watch for

- 99.9% "because that's normal". The host promises less, and its support ends at five.
- "We're at 99.93%, so there's room." One number may count minutes, and the other one orders.
- One terrible day in a good month. Put each serious outage beside the percentage: when it began, when somebody noticed, and when people could work again.
- One group that fails while the total is good, such as people on phones. Hold each group against the same number.
- A list of exceptions that grows after every incident, or fewer cases in the week of an outage.
- People complain, and the number is good. Then the measure is the first suspect.

## Example

A bakery takes orders from cafes until 10 pm, for the next morning. A chain of cafes asks for "99.9% up, in writing".

| | What came out |
| --- | --- |
| What hurts | An order that was sent in time, and no bread in the morning |
| Promise | 99.5% of the orders sent before 10 pm are on the bakery's list by 10:15 pm, in each calendar month. With 4,000 orders, 20 may fail |
| Whose records | Every order that a cafe sent, compared with the bakery's list. After two days, an unknown order counts as failed |
| Doesn't count | Test orders, and orders after 10 pm |
| Never | An order that goes to the wrong cafe |
| Help | From 6 pm to 11 pm, a person answers within 15 minutes. Within 30 minutes of the first report, cafes can order by phone |
| After a miss | The owner and the chain look at the cause within two weeks, and agree on a step. No money |
| Our own target | 99.8% of the same orders in the same month, so 8 may fail. After that, only repairs touch the ordering |
| A guess until | March 1. Nobody has measured it yet |

| Who carries it | What they promise | Gap | Answer |
| --- | --- | --- | --- |
| The hosting company | The server is up 99.9% of each month | "Up" doesn't mean that orders get through | Our own check sends a test order every ten minutes |
| The company that mails the list to the bakery | It accepts mails 99.9% of the time. Support until 5 pm | No word about arriving, and nobody there at 10 pm | The baker can open the list on a screen too. The owner accepted the missing support until March 1 |

## Done when

- Two people would count the same month and get the same number.
- Everybody on the way can carry their share, or the gap has an answer and a name.
- A person can be reached in all the promised hours.
- Each number has what follows a miss. Each guess has a day.

## Then open

- `cache/promises/suppliers.md` for the terms behind the promise.
- `subjects/what_happens_when_it_fails.md` for the fallback.
- `subjects/running_it.md` for where it runs, and how long it may be down.
- `cache/running/monitoring.md` for the alarm that comes before the promise breaks.
- `subjects/record_a_decision.md` for a gap that the owner accepts.
