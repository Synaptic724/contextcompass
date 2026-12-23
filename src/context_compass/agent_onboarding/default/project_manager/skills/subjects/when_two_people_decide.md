# When two people decide: planning version

Purpose
- Keep the work going when two people have a say: each order comes from the one whose decision it is, and the other one hears about it.

Use it when
- Two people have a say, and one of them didn't know: "My partner told an agent yesterday to change the price page."
- They want a different order: "My partner wants the app first, and I want the website."
- A ticket has two answers that don't fit together, or waits for the second one.
- Somebody new tells an agent what to do.

Don't use it when
- One decides, and others have wishes. That's `subjects/choose_among_wishes.md`.
- Two agents disagree. That's `team/pushback_loop.md`.
- Several teams work on one product. That's `cache/teams/cross_team_coordination.md`.

Ask first
Look at the top of the HLD. When the architect has asked already, the list stands there. Otherwise ask both of them, best while there is nothing to argue about:
- "Who else has a say, and in what?" Somebody who turns up later and says that they decide too gets heard. Their word counts once an owner you know has said so.
- "Which of these does one of you decide alone, and which do you decide together?"
- "Who decides when you can't agree?" It's a third person whom you both name, or nobody. With nobody, it stays as it was.
- "Who stands in when one of you is away, and for what?"

The answers become a list. Here it is for two people who run a music school:

| The decision | Whose it is |
| --- | --- |
| What people are promised, and what is left out | Both |
| What it may cost | Lou up to $300 a month. Above that, both |
| What comes first, and how it looks | Kim |
| What goes live, and when | Lou, and `special_instructions/live_system.md` says the same |
| How the parts keep a promise | The architect |

The rules that make it what it is
1. **Each kind of decision belongs to one person, by name.** The other one is heard before, and told afterward. Where no name stands, ask both whose it is.
2. **A few take both,** such as what people were promised, or money above a sum. So does a collision, such as a promise that costs more than the other one allows: neither overrides the other. Until both have said yes, what was agreed before stays. Keep it to a few, or every small change waits for two people.
3. **An order counts when it comes from the one whose decision it is.** A wish from anybody else goes on a ticket, and isn't an order. Who spoke last doesn't matter, and neither does who knows more about it. When both use the same chat, ask who is writing.
4. **Nobody says yes for the other one.** "My partner is fine with it" is news. Ask the partner, or the stand-in whom they named. And a yes covers what was asked: a yes to the design isn't a yes to the bill.
5. **No vote, and no agent breaks the tie.** An agent recommends, and says why. Two agents who think the same still aren't a yes.
6. **No compromise on something that has to be protected:** a rule that must never break, somebody's safety or private data, a promise that people rely on. Only the one who answers for it changes it, openly and with the reason. A check that has failed stays failed, also when both want to go on. About time, order or taste, meeting in the middle is fine.
7. **What is disputed stays out, and the rest goes on,** as long as it can stand alone. Nobody builds what rests on the answer. A try-out that gets thrown away may go ahead, because it changes nothing that was agreed.
8. **Both positions stand in one place, with their reasons,** in words that each of them accepts, and without guesses about motives. A second summary soon says something else.
9. **Stopping harm doesn't wait until they agree.** `team/incident_loop.md` and the project's `special_instructions/live_system.md` say what the team may do.

How to run it with this team
- **Plan.** The list is the first decision that you put to both of them. The architect writes it at the top of the HLD. The order of the work gets one name, also when the money takes both. When two people set it, each undoes the other's plan.
- **Get ready.** A ticket that changes what people see, pay or were promised says whose yes it rests on, with the day. Otherwise it isn't ready. One page can hold two decisions: a new price is a promise and takes both, and a new photo beside it is Kim's. Building a repair that only keeps an agreed promise needs no new yes.
- **Look.** When somebody asks an agent for something that the other one decides, it goes on a ticket for that one, with what is behind the wish. Whoever asked hears that it's there, and when they get an answer.
- **Replan.** Ask the architect what rests on the disputed part, and whether the rest can stand alone. If it can, take out what rests on the dispute, and go on. If it can't, all of it waits.
- **Close.** The decision stands in one place, with the name, the day, the reason and the objection. Tell both in the same words, and say where it stands.

When they disagree
Use `working/put_a_decision_to_the_owner.md`. With two people, four things are different:
- When it's about the design, the architect first hears each one alone, and tries the same cases on each solution.
- The ticket says whose decision it is, and what each of the two needs and would lose.
- Both get the same text. Ask how you reach the one who isn't in your chat.
- It says what holds until then, which work waits, and from which day on waiting costs something.

When one of them is away
- The other one doesn't get their decisions. Ask the stand-in. Without one, that part waits, and the rest goes on.

When it's done already, such as the price page
1. Write down what was changed, when, and on whose word. Ask what let it happen, and not who did it.
2. It was that person's decision: it stands, and the other one hears it today.
3. It was the other one's, or takes both: ask the other one whether it stays. Don't take it back by yourself. On the live system that's a change too, and takes its own yes.
4. No name stands there: that's a new line for the list, and both agree on it.

What changes for the other roles
- **Architect:** hears both, and writes the list and the decisions in the HLD.
- **Developer and design engineer:** send you whatever is new, whoever asks for it. The yes for the live system goes straight to the developer, from the one whom `live_system.md` names.

Watch for
- A piece that moves up one week and down the next. Two people set the order.
- Everything waits, because one thing is disputed.
- A dispute without a day. Then whoever builds first decides it.
- "Both" on every line of the list.

Done when
- Every running ticket rests on a yes from the one whose decision it is.
- Nothing that is being built rests on something disputed.
- Every open dispute has both positions, a name and a day, and both of them know it.

Then open
- `subjects/choose_among_wishes.md` when they argue about what comes first.
- `working/replan.md` when a piece has to come out.
- `working/when_the_owner_is_away.md` when nobody can be reached.
- `cache/managing/which_one_fits_project_governance.md` when there are more than two, or somebody above them.
