# When two people decide: design version

Purpose
- Get one design out of two people who both have a say, without picking a side for them.

Use it when
- Two people have a say, and they want different things: "My partner wants the app first, and I want the website."
- An answer takes back what was agreed, and it comes from the other one.
- "I'd have to ask my partner", and nobody has said who decides what.
- The design says "or" where two people couldn't agree.

Don't use it when
- One decides, and the other one has wishes. Hear them, and go on with `working/hold_the_design_conversation.md`.
- It's a fact, such as what something costs. Then somebody finds out.
- A developer thinks that the design is wrong. That's `team/pushback_loop.md`.
- They see it the same way. Then the list below is all you need.

Ask first
Both of them, best while there is nothing to argue about:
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

Each one alone, once they disagree:
- "What goes wrong for you if we do it the other way?"
- "Tell me about the last time that happened. What did you need then?"
- "What would you have to see before you could live with the other way?"

What it costs
- One more interview. And a decision that takes both is as fast as the slower one.

How it shapes the parts
- Draw the line so that the agreed part keeps its promises alone, and rests on nothing that is disputed. A shop's website can open without gift cards. It can't open while the counter keeps a stock list of its own, because both would sell the last piece. Then all of it waits.

Rules
1. **Each kind of decision belongs to one person, by name.** The other one is heard before, and told afterward. Where no name stands, ask both whose it is.
2. **A few take both,** such as what people were promised, or money above a sum. So does a collision, such as a promise that costs more than the other one allows: neither overrides the other. Until both have said yes, what was agreed before stays. Keep it to a few, or every small change waits for two people.
3. **An order counts when it comes from the one whose decision it is.** A wish from anybody else goes on a ticket, and isn't an order. Who spoke last doesn't matter, and neither does who knows more about it. When both use the same chat, ask who is writing.
4. **Nobody says yes for the other one.** "My partner is fine with it" is news. Ask the partner, or the stand-in whom they named. And a yes covers what was asked: a yes to the design isn't a yes to the bill.
5. **No vote, and no agent breaks the tie.** An agent recommends, and says why. Two agents who think the same still aren't a yes.
6. **No compromise on something that has to be protected:** a rule that must never break, somebody's safety or private data, a promise that people rely on. Only the one who answers for it changes it, openly and with the reason. A check that has failed stays failed, also when both want to go on. About time, order or taste, meeting in the middle is fine.
7. **What is disputed stays out, and the rest goes on,** as long as it can stand alone. Nobody builds what rests on the answer. A try-out that gets thrown away may go ahead, because it changes nothing that was agreed.
8. **Both positions stand in one place, with their reasons,** in words that each of them accepts, and without guesses about motives. A second summary soon says something else.
9. **Stopping harm doesn't wait until they agree.** `team/incident_loop.md` and the project's `special_instructions/live_system.md` say what the team may do.

Steps
1. Get the list from both. Ask everybody who is named: is that yours to decide, and what do you want to see before you say yes? Some have only offered to help.
2. Hear each one alone, and ask what is behind the wish. What one says about the other one's reasons is a guess.
3. Take the dispute apart. It's often more than one decision, and each has its own name on the list. "The app first" holds what people can do on the way, what it costs, and what comes first.
4. Add a solution that neither of them has brought.
5. Try the same cases on each solution. Take real ones, from both of them. Write down who gets what they need, who has more work, what it costs, and how easily it can be undone. When a fact is missing, ask a developer for a try-out, with a day.
6. Show both the same page: what each one needs, what the cases showed, and whose decision it is. Keep your recommendation apart from that.
7. The one whose decision it is decides, with the objection in front of them. Only then does it go under "Agreed". Until then it's an idea, however sure the other one is.
8. When it takes both, and they still don't agree, ask for whom it's small. That one may give way, and the design says so. Otherwise it goes to the third person, if they named one. If not, leave that part out, and ask both for a yes to the rest.
9. Turn the objection into a check. The case that worried the other one is tried before people get it.

What to write in the design
- At the top of the HLD: the list, and for each version who said yes to what, and when. In a public repository, write "the one who teaches", and keep the name in the private folder.
- In section 4: who decided, and on which day. The solutions with their cases, the objection in that person's words, and what would open it again.
- For what is still disputed: "Not decided", both positions, whose decision it is, by which day, and what waits. Never write "A or B" as if it were agreed. An "or" leaves the decision to whoever writes the code.

What to look for in a plan
- It builds something that is disputed, or settles it by the way, such as with a default that one of them has objected to.
- It rests on a yes from the one whose decision it isn't, or on "they both agreed" without a name and a day.

Watch for
- You talk to one of them every day, and never to the other. The design becomes the first one's.
- Somebody gave way, and nobody wrote it down. It comes back as a new wish.

Example
- Kim wants an app first, and Lou wants a website. Alone, Kim says: "Parents call at seven to cancel a lesson." Lou says: "New families can't find our prices."
- Three cases: a parent cancels from the train, a new family looks for a price, and a grandparent without a smartphone cancels. The app does the first, and a website that fits a phone does the first two. The phone line stays for the third.
- The order is Kim's decision, and Kim puts the website first. The app costs $400 a month, so it takes both, and Lou says no. The design says "Not decided", with both reasons and a day in the fall. The website goes on.

Done when
- Every kind of decision has a name, and everybody named has confirmed it.
- Both have read the same version, and each one has said yes to what is theirs.
- Nothing in the agreed part rests on something disputed.
- Every open dispute has both positions, a name and a day.

Then open
- `working/hold_the_design_conversation.md` to go on with the design.
- `subjects/find_out_what_people_need.md` when you can't get behind a wish.
- `subjects/test_a_design.md` to try the cases on paper.
- `subjects/record_a_decision.md` for how a decision is written down.
