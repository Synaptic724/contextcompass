# Choose among wishes: planning version

Purpose
- Help the owner pick the next few things from a long list, so that what gets started also gets finished.

Use it when
- There are more wishes than the team can build: "Here are my thirty wishes. What comes first?"
- A plan is finished, and the next version has to be chosen.
- Everything on the list is called urgent.

Don't use it when
- The wishes are pieces of a design that the owner has signed off. Then only the order is open (`subjects/cut_and_order_the_work.md`).
- Somebody can't do what they were promised. That isn't a wish, it's an incident (`team/incident_loop.md`).
- The plan runs by `shape_up` or `evolutionary`. Each has its own way to choose.

Ask first
- The owner: Which result do you want most right now?
- The owner, for each wish near the top: When did this last happen? Who was it, what did they want to do, where did it go wrong, and what did they do instead?
- The owner, before anybody talks about a solution: What is solving this worth to you, at most, in time, money and AI budget?
- The owner, when everything is urgent: What happens, and to whom, if this comes a month later?
- The architect and the developer: Which of these is harder or riskier than it looks?

The rules that make it what it is
1. **Set apart what the team already owes:** a promised date, a known risk, something broken, upkeep that is due, and a worry of people who won't ask twice. It stays on the list, with a mark. For a wish, the question is whether. For these it's when, and only the owner can take one off. The wishes get the room that is left.
2. **Sort the rest by the result that each one is for.** A wish often arrives as a solution, such as "add an app". Ask what would be better afterward, and for whom. Wishes for the same result compete, and one of them may be enough. Do them one after the other. When two go live at once, nobody can tell which one helped. A wish with several problems in it becomes several lines.
3. **Look at the last real case, and not at how many ask, or how loudly.** A wish without a case is a guess. People who gave up don't send wishes, so ask who is missing.
4. **Put "leave it as it is" and a way without new software on the list too.** Give both a fair chance. Perhaps a clearer instruction does the job.
5. **Agree on what it's worth before somebody designs it.** That amount shapes the solution. When even the smallest version that does the job doesn't fit, make the job narrower, or let it go.
6. **Give each cost as a range, in its own unit:** money, the owner's hours, AI budget, and the hours of other people. Points hide a choice that nobody agreed to. When the owner wants a score, they set the weights, and you write them down.
7. **Show three or four at a time.** Work out the ranges for those. The others keep a rough place.
8. **Say what each one pushes out.** Two wishes that need the same person or the same weeks can't both come first. Take one, or a smaller version of one.
9. **Urgent means that harm grows while you wait.** A date that's weeks away, or somebody important who wants it, is pressure. It may still come first when the owner says so. But then it's a choice, and it pushes something out like any other.
10. **Choose from what can be done now.** Leave out what would break a rule that has to hold, however cheap it is. When a wish needs groundwork, look for groundwork that already gives somebody something. That others wait for it doesn't make it valuable by itself.
11. **Say what the money buys:** something that people can use, an answer that changes a decision, or a way that stays open for later. For an answer, write down beforehand where each result would lead. A way that stays open costs money today, and may never be needed.
12. **The owner chooses.** Recommend one, and say why. Write down the choice with its estimates and what would have changed it, so that you can hold them against the result later.
13. **A no gets a reason, and what would reopen it.** Nobody has to work through the whole list. A wish comes back when somebody brings a new case for it.

Example, an online shop. The result is fewer calls that ask "Where is my parcel?"

| Option | Calls a week, now 40 | What it costs | What it pushes out |
| --- | --- | --- | --- |
| Leave it as it is | 40 | 5 hours on the phone every week | Nothing |
| The tracking number in the mail | 15 to 30 | 1 or 2 pieces | Nothing |
| A page that shows where the parcel is | 10 to 25 | 5 to 8 pieces, and 15 dollars a month | Gift cards |

The ranges overlap. So the cheap one goes first, somebody counts the calls for four weeks, and then the owner sees whether the page is still worth it.

How to run it with this team
- **Get ready.** The list stands on the service ticket, under "For the next version". Before the first release, it's on the plan ticket, under "Not in this plan". Before there is a plan, it's on the design session, under "Ideas, not agreed". Mark what is owed, group the rest by result, and get ranges for the few at the top.
- **Show it.** One table like the one above, with what happens without each one, and your recommendation.
- **After the choice.** The architect designs what was chosen. Start only what can be finished. The others stay on the list as "later" or "no", each with its reason.
- **Look again** when a plan ends, or when somebody brings a new case.

What changes for the other roles
- Architect: says which promises a wish touches, and helps with the ranges.
- Developer: says what is hard. Owners don't always see that, and developers don't always see what is worth most.

Watch for
- A table of points that somebody made up.
- Ten wishes started, and none finished.
- A promised repair that got lost between ideas.
- A cost of zero, because the work moved to somebody else.

Done when
- What the team owes stands apart, and each has a day.
- The owner has chosen from a few, and has seen what each one pushes out.
- The choice, its estimates and each no stand on the ticket, with the reasons.

Then open
- `subjects/what_it_costs.md` for the ranges.
- `cache/risk_first/which_one_fits_deciding_what_to_build.md` when nobody knows whether people want it.
- `cache/agile/shape_up.md` or `cache/risk_first/evolutionary.md` when the owner wants a method that chooses again every few weeks.
- `cache/running/did_it_help.md` before it goes live, to count the number of today.
