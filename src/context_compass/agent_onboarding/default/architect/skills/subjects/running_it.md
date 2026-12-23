# Running it: design version

Purpose
- Settle who answers for the software, what happens when it fails, and what that costs, before anybody depends on it.

Use it when
- Step 7 of the design conversation is next, or its answer is "It's in the cloud, and I look after it"
- People will use it in hours in which nobody works
- A change brings a new supplier, a new promise, or a job that runs by itself

Don't use it when
- Only the people who build it use it, and it can't reach real people or real money. Where it runs, what it costs and who can get in is enough.
- It's a library or a framework. It runs in other people's programs, so most of this page doesn't apply. Two questions stay: who answers, and whose account publishes it? For the rest, open `cache/contracts/a_package_for_others.md`.
- It does harm right now. That's `team/incident_loop.md`.

Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What do people have in the end, and by when? | The promise. "The mail went out" is what one part does. "The parcel is at the door by noon" is what people get |
| Who answers for that, from end to end? | One person, the service owner. They don't have to do the work. They have to be able to reach whoever can fix it, and to accept what can't be fixed. An agent can't be that person, because its session ends |
| When do people need it, and when does somebody answer? | Two different times. What lies between them needs one of the four ways below |
| How long may it be down, and how much may be lost? | The backup, a second way, and the money for both |
| What do people do in the meantime? | What goes on by hand, and what has to wait |
| Whose account does it run on, who pays, and who else can get in? | Whether everything stops when one person is away |
| What comes from other companies, and what do we do on a day without them? | A way around, better terms, or a gap that the owner accepts |
| Where do people turn, and who reads that every day? | Whether anybody hears what no alarm can see |
| When something does harm and you don't answer: how long do we wait, what may we do, and what never? | The lines in `special_instructions/live_system.md` |
| What can people still claim from the old way after the switch? | How long the old way has to stay within reach |

What it costs
- **The smallest that is enough:** one name, one place to turn to that somebody reads every day, one check of the main path from outside, one check of the result that people care about most, a list of the suppliers with a way to reach help, and one safeguard that somebody tries each year. With less than that, nobody really looks after it.
- More is worth it when a failure hurts people, when the result depends on several suppliers, when the rules are strict, or when more places or teams join.
- The hours in which nobody is there can be covered in four ways. They combine. An agent isn't one of them.

| The way | What people get | What it costs | Take it when |
| --- | --- | --- | --- |
| Somebody is paid to be reachable, with a backup (an on-call rota) | Somebody acts within minutes | Pay, broken sleep, and enough people to take turns. One person and a backup around the clock are 336 hours a week | The harm at night is serious, and the person who is called can really do something |
| A notice switches itself on, and an alarm rings first thing in the morning | They know at once what to do instead | They wait for hours. The notice needs a test of its own | They can wait, or have another way |
| The deadline moves, or a second way takes over | The failure does less harm | Design work beforehand, and somebody who owns the rule | The missed deadline hurts, and not the outage |
| A volunteer gets a message | Sometimes a repair on the same evening | No promise. Volunteers get tired, and stop reading | Only on top of another way. The alarm in the morning rings anyway |

- "Nobody is called" is a choice too. Whoever uses it at that hour pays for it. So the owner makes that choice, and people are told.

How it shapes the parts
- **What runs while nobody looks has to hold back.** A job at night publishes only what it could check, keeps the last good state, and tells somebody. Otherwise the person who looks in the morning comes too late.
- **The way out doesn't hang on what is down.** The notice and the alarm run somewhere else than the software.
- **What may be done without asking has to exist.** "Pause the mails" needs a switch that pauses the mails, and nothing else. A switch stops new work. So say what becomes of work that has already begun.
- **Each supplier sits behind one small part,** with a time limit and a record of every failure. Then a change of supplier touches one place.
- **Putting a backup back leaves two gaps.** The last records are missing, so name another place that still knows them, such as the payment provider's list. And a job that starts again sends everything twice, unless it keeps what it has sent where the backup can't overwrite it, or asks the provider first.

Rules
1. **Promise only what the people who are there can keep.** When the hours don't fit, take more cover, a smaller promise, or a design in which the failure does less harm. More hours for the same people isn't a way.
2. **An answer isn't a repair.** A supplier's "within an hour" is often only the time until somebody answers. Say which of the two you promise.
3. **A supplier can keep its promise while nobody is served.** It counts whether its system is up. You count whether the parcel came. For each gap, take a way around, better terms, or the owner's yes to live with it. You can't give that yes for them.
4. **Count the time down until a real order goes through again** (recovery time objective), and not until the server is back. Count the loss as the age of the newest record that survived (recovery point objective). Until somebody has put a backup back, both are guesses. Mark them so.
5. **While it's down, take requests by hand, and confirm nothing** until the one list can be checked. A second list on paper gives the same place away twice.
6. **What must never happen isn't part of a percentage.** A leak is an incident, however good the month was.
7. **Each promise has a signal that is counted from what was due.** When you count from what was tried, the order that never started is missing. Write down what the signal can't see.
8. **The old way ends when nobody can claim anything from it any more.** An empty list on the day of the switch doesn't show that. An old order can still be canceled a week later.
9. **Every later change asks again:** does it need a new signal, a new kind of request, or a new supplier?

What to write in the design

| Where | What |
| --- | --- |
| Section 6 of the HLD | Where it runs, and what that costs each month. The hours in which people need it, the hours in which somebody answers, and what happens in between. How long it may be down, and how much may be lost. What we do without each supplier. What is hard to change later |
| The design entry of a part | What it holds back when it can't check, and what it may never do twice |
| `special_instructions/live_system.md` | Who agrees to what, how long to wait, what may be done without an answer, and what never. The owner decides, and the project manager drafts it. What it allows at night also has to be allowed in Claude Code's own settings, and only the owner changes those |
| The service ticket | Who answers, the promises and the suppliers. The project manager writes it |
| The private folder | Names, phone numbers and accounts. Never in the design |

What to look for in a plan
- A new job, supplier or promise comes with a signal, and with a person who gets it.
- The signal starts from the orders, and not from the supplier's answers.
- The alarm is tried all the way to the real phone. One that rang only in the test place says nothing about that phone.
- A job at night says what it does when it can't check.

Watch for
- "The team looks after it", or "the agent keeps an eye on it". Ask for the name.
- The same person stands on the list twice, as the first and as the backup.
- The only alarm is the supplier's own status page.
- A contract that is older than the software. It was signed for something else, and may not cover this.
- The hours grow, and nobody asks who covers them.

Example
- A bakery takes orders on its website until midnight, for pickup from seven. Nobody works after six in the evening, and somebody on call would cost more than the lost orders. So they take the second and the third way. When the check from outside fails at night, a notice appears on a page that runs somewhere else: "Orders aren't going through. Call us from five." The baker's phone rings at five, and orders for that morning are taken until eight. When the night job can't check the baking list, it prints nothing and says so. If the bakery starts to deliver at night, all of this is decided again.

Done when
- The owner can say who answers, in which hours, and what happens at two in the morning.
- Each promise has its signal, and each supplier has an answer to "And without them?"
- The time down and the loss have the owner's yes, and it says whether anybody has tried them.

Then open
- `cache/deployment/which_one_fits_what_runs_it.md`: where it runs isn't settled
- `cache/running/which_one_fits_who_looks_after_it.md`: nobody can be named, or somebody else takes it over
- `cache/running/monitoring.md` and `cache/running/recovery.md`: the signals, the backup and the way back in depth
- `cache/promises/service_levels.md` and `cache/promises/suppliers.md`: a number that somebody is held to, and what others owe you
- `team/release_loop.md`: what has to be there before people use it for the first time
- `cache/risk/outside_rules.md`: a law or a contract has a say in where data is kept, or in how long it may be down. What a law asks for isn't covered here, so ask the owner
