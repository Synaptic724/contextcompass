# Which one fits: who looks after it once people use it?

Purpose
- Settle who answers for the software from the day on which people use it, before a plan is closed or a date is promised.

Use it when
- The last ticket is closed, people use it, and nobody can say who looks now
- The owner says "You do, don't you?", or an agent says "I'll keep an eye on it"
- Another team, a customer or a company is meant to take it over
- Somebody has taken it over, and still calls the builders every day

## The options

1. **The team stays.** The plain way. The agents that built it also look after it. A person answers for it, gets the alarm first, and starts the agents.
2. **One handover.** On one day, somebody else takes all of it. Before that, they have shown that they can, and they have said yes.
3. **A handover in steps.** They watch first. Then they take one duty after the other, with help. At every step, one side answers first (the primary).
4. **A smaller promise.** Fewer hours, fewer customers, or one part that stays switched off. It combines with the other three. It's also what is left when nobody can cover what was promised.

When nobody can be named, hold back the part that needs somebody. The rest can open.

These sound like an answer, and aren't one:
- **"The plan is closed."** Closing the work and answering for the result are two decisions.
- **"We open it step by step."** That says who gets the new version first. One team can do every step of it.
- **"An agent watches it."** It looks only while its session is open. It can't hold a contract, or accept a risk for the owner. What can run without a session is in `cache/running/agents_outside_a_session.md`, for the project manager and for the developer.

## Ask first

| Question | If the answer is | It points to |
| --- | --- | --- |
| Who can be reached in the hours in which it matters, and can they keep that up? | A person, and somebody who stands in for them | The team stays |
| | One person alone | The team stays, and promises only the hours that this person can really give |
| | Nobody | Paid help from outside, or a smaller promise |
| What happens when two things break at once? | Both need the same person | Help for one of the two, or a smaller promise |
| What can the others do without the builders? Let them find a failed order, get in, say what they may do about it, and do it | All of it, also for old orders | One handover is possible |
| | Some of it | A handover in steps. What they can't do stays with the team, by name |
| What gets better when it moves? | The team gets time for new work, or people get one place for all their questions | A handover |
| | Nothing. The plan is just finished | The team stays. Being ready isn't a reason |
| What can people still claim from before the switch? | Refunds, guarantees, open orders | Whoever can settle those keeps them until the last one has run out |
| What would end the help? | "They have settled each of these cases alone" | An end that anybody can see |
| | Only a date | The date passes, and the gap stays. Name the cases too |

**Then go through the duties one by one.** They can go to different people, and each one needs a name:

| Duty | What shows that somebody can take it |
| --- | --- |
| The customers' questions | From an order, they can tell who settles it |
| The alarm and the repair | They have signed in themselves, practiced a real failure, agreed to the hours, and reached each supplier once |
| Faults in the code | There is a way back to somebody who can change it |
| The contracts, and what they cost | They may sign, pay and end them |
| Risky changes, and gaps that stay | They may say yes for the business. Being reachable isn't enough for that |
| Whether the software helped | They have a day on which they look, and the numbers from before |

## Where each one works best

| Option | Works best when | It doesn't when |
| --- | --- | --- |
| The team stays | The software still changes. Whoever can change it hears at once what goes wrong, and nothing gets lost on the way | Interruptions eat up the time for new work. Or it needs what the team doesn't have, such as cover at night, or the right to talk to a supplier |
| One handover | It's stable, its usual failures are known, and the other side has practiced them. Or a contract needs one date | Only the builders can explain the first real exception. A checklist can be complete without showing that |
| In steps | The other side has to learn on real cases, and a missing key has to show up while help is still there | Each side thinks that the other one answers. Or nobody pays for doing it twice for a while |
| A smaller promise | The gap can't be filled, and people can wait or have another way | Somebody gets harmed in the hours that you leave out |

## What each one costs

| | The team stays | One handover | In steps | A smaller promise |
| --- | --- | --- | --- | --- |
| Time | Interruptions, every week | A rehearsal, and closing the gaps that it finds | Two sides at once, for as long as it takes | Little. People have to be told |
| The biggest risk | The one person is away, and nobody else may decide | All of it sits on one day | Nobody knows who answers first | People need it at just that hour |
| What shows that it works | Somebody who stands in takes one case from the first report to a customer who is served | They settle each known failure alone, and say in their own words what they have taken | Each step names who answers first, and what ends it | People know the hours before they need them |

**Count hours, and not names.** For 50 hours a week, one person and a backup are 100 hours. Around the clock, they are 336. Somebody who stands on the list twice is still one person. An agent fills none of these hours.

## What combines, and what clashes

- **When the duties are split, one person still answers for the whole chain.** Otherwise a case gets lost between two of them.
- **Paid help fills hours in every option,** when it can do more than take the call. Give it the keys, practice with it, and write down what it may decide. Otherwise it stops at the first step, and calls the one who is away.
- **Somebody else can lead a repair,** and the team keeps the code. Whoever helps for a while doesn't have to stay.
- **Two who look help each other. Two who act on the same order clash,** because both pay the refund. Name one for each order, even when both can see it.
- **One date for the switch clashes with old claims.** A parcel goes out in May, the switch is in June, and the claim for the damage comes in July. An empty list in June didn't show that. The parcel decides who settles it, and not the day on which the customer calls.
- **"In steps" doesn't cure a case that nobody can settle.** Hold back the handover, or the part that the case belongs to, until somebody can.
- **The handover and the first use can be two different days.** The other side may want to say yes before anybody uses it. Settle which comes first.
- **A duty has moved when the other side says what they now have.** A message without an answer moves nothing.

## What would change the answer

- The person couldn't be reached when it counted, or leaves. Ask the first question again.
- Interruptions push out the planned work, week after week. Get paid help, or hand it over.
- The other side has settled every kind of case, also the old ones, and has said yes. End the help on the agreed day. Help without an end hides that nobody has taken it.
- After a handover, the other side can't cover it any more. Do what was agreed for that case, and open the question again.
- People need it at other hours, or a place or a supplier joins. Settle who covers that before anybody promises it.
- Hardly anybody uses it any more. Less cover is enough then, but what is still owed needs somebody until the end.

## Then open

- The team stays: `team_onboarding/default/software_development/playbooks/keeping_it_going.md`, and for the project manager `subjects/look_after_a_live_service.md`
- A handover, on one day or in steps: `cache/running/hand_it_over.md`
- A smaller promise: `cache/promises/service_levels.md`. The architect's `subjects/running_it.md` has the four ways to cover the hours when nobody is there
- Nobody needs it any more: `cache/running/switch_off.md`
