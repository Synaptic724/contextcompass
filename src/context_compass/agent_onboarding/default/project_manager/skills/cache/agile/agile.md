# Agile: planning version

Purpose
- Run the work so that what people do with a working piece can still change the plan, while the promises you made keep holding.

Use it when
- `dev_cycle` names agile, or the owner asks for agile without naming a framework such as Scrum.
- What people need will only show once they use something, and someone who can change the plan will look.
- A small piece can already be useful, with all of its safeguards.

## Don't use it when

- **The need is understood, and the only open question is how to do it safely.** Late experiments then cost more than they teach. Agree on a baseline, test the risky parts early, rehearse, and make one decision about readiness: `cache/phased/waterfall.md`.
- **Several parties have to switch together, and going back is expensive.** Plan the switch in advance. If one product question is still open, keep only that one open: `cache/phased/hybrid.md`.
- **Nobody who can change the plan will look at a result.** Then the plan changes only on paper. Find that person first, or take work that can be decided now.
- **Nothing you could learn would change a decision.** Every release, user session and shared decision costs attention.
- **The changes are small and arrive slowly.** The plain way is enough: one item at a time, and a regular look with a user.

An approval before release doesn't rule agile out. Keep the gate, and start early on the checks that it needs.

To see how much to fix in advance, ask what you would do if one fact were different. Example: a shop and its payment provider switch refunds together on one Friday. The provider's checks are fixed, so plan those in advance. Whether staff need a list of stuck refunds is still open, so let them try first. That is a hybrid. If you already knew that staff manage without the list, a fixed plan would be better.

**In the config, `agile` names a whole kind:** `scrum`, `kanban`, `xp` and `shape_up` are allowed too. Weigh them with `cache/agile/which_one_fits_small_team_delivery.md`, or with `cache/agile/which_one_fits_one_person_and_several_agents.md` when only one person can check. Stay with this page when none of them answers a problem that you can name.

**When you offer agile,** because `dev_cycle` is `open` or `choose`, say what you expect to learn, what that costs, and which fact would change the choice. Don't promise that it is faster. Put the plain way beside it.

**When it is `locked` to agile,** say once what fits badly, and why. Then run it.

## Ask first

| Question | What the answer changes |
| --- | --- |
| Which choices about the product may still change? | If none may, this isn't agile, however short the cycles are. It is a fixed plan in small steps |
| What have you seen people do, and which result would change the order of the work? | If you can name one, book an early look and the decision right after it. If you can't, don't pay for early looks |
| What is fixed, by whom, and until when? | Plan around it. The rest may move |
| Who looks at the result, who checks it, and who decides what comes next? When do they have time? | If one is missing, short cycles get expensive. Arrange it, or cut the scope |
| Can a useful piece go live with its safeguards, and be taken back? | Yes: learn from real use. No, as when data moves for good: try it with a stand-in, rehearse, then switch once |
| Who else has to change something, and which version do they need? | Their date can matter more than how small your pieces are |
| Do requests arrive on their own, or does one goal need everyone? | On their own: look at Kanban. One goal: look at Scrum or Shape Up |
| Which meetings, roles, boards or points do you expect? | Agile asks for none of them. Add one for a reason, and call it by its own name |

## The rules that make it what it is

Agile is a set of preferences, not a set of meetings. When the two sides of a pair compete, the first one weighs more. The second one is still needed.

| Prefer | Over | Keep the second one for |
| --- | --- | --- |
| People settling a real case together | Processes and tools | Holding what was agreed: a ticket, an automatic check, a rule that works the same every time |
| Working software, to judge progress | Complete documentation | What others need to understand, check, run or repair it, and the reason behind a rule |
| Learning with the customer during the work | Negotiating the contract | Price, scope and duties. A new wish is not an amended agreement |
| Changing the plan on evidence | Following the plan | Coordinating scarce time and fixed dates. The plan also shows what a change costs |

1. **Judge progress by what the joined version can do now.** A closed ticket, a check on one part or a demo with a simulated supplier answers a smaller question. Say what was simulated.
2. **Deliver one whole, small path early, then the next.** Take the shortest interval in which a change gives a complete result, can be checked and can be supported. Weeks beat months only while all three hold.
3. **Evidence may change the plan, even late.** First ask what changed: the need, the fit of the solution, or a defect in how something agreed was built. Weigh the gain, the cost and who has to agree. Effort already spent is no reason to go on. Always say what the change displaces.
4. **A forecast may move. A commitment moves only the way it was made.** A forecast rests on what you know today. A commitment was given by someone with the authority to give it. Say which one a date is.
5. **Whoever builds decides how.** They need the problem, the quality bar, examples, a test system, time for review and someone who can answer. A shared interface, a policy or a budget stays with its owner.
6. **Leave out all the work you can, and keep the whole result.** Narrow the audience, the type or the channel. Never drop the refusal, the safeguard or the way back. Check that the effort hasn't just moved to someone else.
7. **Settle early only what is costly to change, and write down the reason.** Leave the rest open until you have seen more.
8. **Keep the next change cheap.** Improve the code where the next change is likely to be expensive. Don't build for cases that nobody has.
9. **Keep a pace that everyone behind it can hold.** Count review, support, releases and repairs. One hard push to restore a service can be right. A routine of repairs is a fault to fix, not speed.
10. **Look back regularly, change one thing, and see whether it helped.**

## How to run it with this team

Some of these rules lean on people who talk all day. This is what carries them here:

| With people | With this team |
| --- | --- |
| Talk it through face to face | Put one example on the design ticket. The other agent writes what happens next in it. If the answers differ, it isn't settled |
| Remember what was agreed | It counts once it is on the ticket or in the design. The next agent has no other way to know |
| Work with the business every day | Short fixed times with the owner, a way to ask something urgent, and every question prepared with its options |
| Don't overload the team | Plan by checking, not by drafting. The scarce time belongs to the people who read, try, correct and repair |

### Plan

1. **Start from something that happened.** Ask for the last time someone had the problem, and what they did. A requested feature is one suggestion. "Add a returns dashboard" is a suggestion. "Customers call because they can't see whether their return arrived" is a need.
2. **Write two or three options.** Include making the existing way clearer, and leaving it as it is. Write down what you would have to see to choose differently.
3. **Name what each piece buys.**
   - Direct value: someone can do something new.
   - Learning value: an answer that changes a decision. Have the test ready, and agree how to read the result before you run it.
   - Option value: a later choice stays possible. Name that choice, and weigh the cost against the chance that you will use it.
4. **Settle early only what is costly to change,** together with the architect. `required_before_code` says how much design comes first:
   - `part` or `new_only` fits. A part is designed when its turn comes.
   - `whole` finishes the design before anyone has used anything. Ask the owner whether what you see in use may reopen it. If not, this is a fixed plan.
   - `none` still leaves decisions that are costly to change. Get those written down.
5. **Cut whole, narrow slices.** Write the path from the user's side first. Only then divide it by screen, data or supplier. The slice stays open until its parts work together.
6. **Let the owner order them.** The owner knows the value, and the developers know the cost. Refine the first few, and leave the later ones rough.
7. **Forecast with two budgets: building and checking.** Someone who has time to build may not be able or allowed to check. Use the high end of each estimate, and name the optional piece that gets dropped first.

Example: a shop's owner can check for 4 hours this week. Support usually takes 1, so 3 are left. The hours below include corrections.

| Order | Piece | Hours to check |
| --- | --- | --- |
| 1 | A customer sees whether a return arrived | 1 to 1.5 |
| 2 | A customer hears when the refund is paid | 1 |
| 3, optional | Store staff see all open returns | 1 |

At the high end that is 3.5 hours, so the third piece is the one that can go. Then a failed import costs 45 minutes. Now 2.25 hours are left, and the first two pieces need up to 2.5. Drop the third, do the first, and tell the owner that the second may slip. The check that nobody sees another customer's return stays in.

### Get ready

A piece is ready to hand out when its ticket says:

- who it is for, and the path from their side
- what happens when it works, when it is refused, when it is repeated, and when something changed in the meantime
- what the user sees each time
- which general rules still hold, such as who may see which data. A narrow slice doesn't suspend them
- what is left for later
- what it may not touch. A result that goes further comes back for a decision on scope
- who checks it, and when they have time
- which version of the design it builds on. If that changes, the work stops, and the developer says what has to be checked again

Example:

> **A customer sees whether a return arrived**
> - For: customers who send back a web order. They open the link in their return mail, and see that it arrived and what happens next.
> - Refused: a link to someone else's return shows no return, and says how to reach the shop.
> - Repeated: opening the link again changes nothing.
> - Changed in the meantime: a return in two parcels shows "1 of 2 arrived".
> - Always: no address and no payment data on the page.
> - Later: purchases from the store, and refunds.
> - May not touch: how a refund is worked out.
> - Checked by: the owner, on Thursday.
> - Builds on: the design entry for returns, as of Monday.

Before you hand it out:

- Test the ticket with one hard example, such as a parcel without an order number. Ask the developer what happens next.
- Ask outside parties for test access and examples when you pick the piece, not when the test is due.
- Use made-up data. An inconvenient test is no reason to open real records.
- If two open pieces change the same rule, agree on that rule first. Each can pass alone, and they can still fail together.

### How many pieces at once

- **Size the work by checking, not by drafting.** Add up the time that people really have to read, try, correct and join. Take out support and interruptions. Start only what fits.
- Several agents on one piece still make one result to check.
- A piece counts as started until it is finished or withdrawn. Waiting for review and coming back for corrections both count.
- An agent that checks its own work has checked it, but that is not an independent review. Another agent can question a claim. Where a rule asks for an independent person, get that person or hold the piece.
- When a check fails and eats the time, finish that piece before you start another. Tell the owner what it displaced.
- If requests only wait longer before they start, or a checker has nothing to do, change the limit or look for the delay somewhere else.

### Look

Look each time a piece is finished, and at the fixed times with the owner. Open the joined version, not the tickets. Let a user do the task without help. If the shared code moved on while the piece was built, check the piece again on the current version.

These are six different claims. Don't let one stand in for another:

| Claim | What shows it |
| --- | --- |
| It works | The checks passed on the joined version, with the refusals and the old paths |
| It is accepted | The owner said for which users it is good enough |
| It may go live | The same package passed, its live settings were checked, and whoever decides said yes |
| It is live | You saw which version runs, and for whom |
| It gets used | Users finished the task on their own |
| It helped | The number that you agreed on beforehand moved, against a fair comparison |

- **Decide how to judge use before it goes live:** who counts, what one try is, what a success is, how long you look, and which result changes which decision. Decide too how you will count an outage.
- **Count how it is today first, by the same rule.** Say whether you count people or events. One customer with two returns counts as one or as two.
- **Keep unknown results in the count, as unknown.** Example: you follow the first 10 customers who look up a return. Eight who find it alone would be enough to go on. Seven do, one calls, one gives up, and one result is missing. The answer is "seven or eight". Find out which. Don't round.
- **A change in a number is not yet an effect.** Compare similar days and similar users. A few days show little.
- **Sort what you saw.** Something about the product goes to the owner. Something about how the team works goes to the look back. The two need different evidence.

### Replan

When you learned something, or lost time:

1. If something is broken for users, get it restored first. That doesn't wait for a planning decision.
2. Work out what is left in both budgets.
3. Drop the optional piece. Never make room by cutting the refusals, the checks on a shared rule or the checks on personal data.
4. If value or scope is at stake, go to the owner. Bring what was seen, the options, what each one displaces and what you recommend.
5. Write four things on the ticket: what triggered the change, what was traded, what got displaced, and what you will look at next.
6. Keep the plan when the evidence is weak, or comes from a different group of users. Putting something off on purpose is an answer too. Write down the reason.

Example of step 5: "Trigger: a failed import took 45 minutes. Trade: the staff list leaves the plan, the customer view stays. Displaced: the staff list, and maybe the refund message. Next look: Thursday, with two customers."

**When a promise in the design has to change, that piece stops.** The architect and the owner settle the design first, and then the ticket changes. A change on the inside that keeps the behavior only needs a check against the design. When the code and the design differ, don't take the code as proof of what was meant.

### Close

- Close a piece when the whole path works in the joined version, the failed tries are still on the ticket, and the docs are true. Finished parts are not enough.
- Leave what the next agent needs: the exact version, the checks that ran with their inputs and results, the cases that nobody could run, what was decided, and what is open.
- Treat the release as its own decision. Name who watches, what stops it and how to pause it. A pause doesn't take back sent messages or changed data. Account for those before you call the service restored.
- Stop as soon as the need is met. If a clearer instruction solved it, no code is needed.

**Look back** regularly. Take one problem, together with those it affected:

1. Pick one change that is in your own hands. If the cause is outside, turn it into one question for the person who can solve it.
2. Write down next to it what you will look at, and when.
3. Judge it on similar work, from the same start to the same finish, with every check run. Count the extra preparation, and the pieces that are still open. If the faster piece was smaller or skipped a check, you don't know yet.

## What changes for the other roles

- **Owner:** Looks at working pieces early, and decides what is worth doing next. Keeps short fixed times for questions.
- **Architect:** Settles early only what is costly to change, and writes down the reason and the other options that would still work. Settles a changed promise with the owner before there is code for it.
- **Developer:** Chooses how to build. Joins small changes often. Keeps a cleanup apart from a change in behavior, so that a failure points to one of the two. Hands over what was checked and what wasn't.
- **Design engineer:** Writes as much as the readers, the risk and a later repair need. That includes what other parts may ask of this one, why a rule is there, and how to recover. A demo replaces none of these.

## Watch for

| What you see | What to do |
| --- | --- |
| Users see a demo every week, their feedback contradicts the order, and the order never moves | Ask which observation last challenged a choice, and who could act on it. Keeping the plan is fine, with a written reason |
| The screen, the data and the supplier part are each finished, and nobody can do the task | Follow one example through the joined version. Keep the piece open |
| Every new suggestion changes the direction, and unfinished work piles up | Take the last change of plan. Ask for the trigger, the trade, what it displaced and the next look |
| Work goes on although its main assumption failed, because the plan was approved | Bring the evidence and the options to the owner now |
| An enthusiastic request turns into wider scope, spending or copied personal data | Find out who may decide that, and ask them |
| Joining, realistic testing and user contact all come at the end | Short cycles in the middle don't help. Bring one whole path forward |
| A release is called small because it leaves out the refusal or the way back | It is incomplete. Narrow the audience instead |
| The checks are green, and users still fail | Look at what the checks really ran, and which version the users had |
| A date is used as a reason to weaken a safeguard | Find the real gate and who owns it. With them, move optional scope or the date |
| Bad cases disappear from the numbers into a column for exceptions | Count every started piece, with its delay |
| More drafts appear, and the same review complaint comes back | Checking is probably the limit. Start fewer, or let someone look earlier |
| Another team's part is merged, but you can't use it yet | Track the version and the ability that you need, not the merge |
| The same discussion happens every time, and nobody checks the last action | Write the next look beside the decision |

Small steps also hide things. Plan a check for each:

| What small steps hide | What to plan |
| --- | --- |
| A shared design that wears down, one local fix at a time | Name the rule that all routes share, and check it with every change |
| The busiest hour, because the first group is small | Rehearse with a realistic load. Measure how fast the software runs, not only how fast you deliver |
| What a second site or many more users would change | Take the trial as proof for its own group only. Look at the design again before you widen it |
| The work around every release: who may see it, which data it touches, how to go back | Put that time into the budget each time |
| An outside review or a fixed window that decides the date | Find that date first. Joining the code more often doesn't move it |

## Done when

- You can take one recent change and name what was seen, who decided, and what then changed in the work. If the plan stayed, you can name the reason.
- At least one whole path works in the joined version, with its refusals.
- Every open piece has someone who decides, someone who checks and a next look.
- Every commitment still holds, or was changed by those who made it.
- One change in how you work was judged with every check run.
- An agent with no memory of the work can continue from the ticket.

## Then open

- `cache/agile/which_one_fits_small_team_delivery.md`: the owner wants a named method, or this way keeps breaking in the same place.
- `cache/agile/scrum.md`: several pieces need one goal, and the owner and users can look every period.
- `cache/agile/kanban.md`: requests arrive on their own and wait for checking.
- `cache/agile/shape_up.md`: one large idea needs a limit on what it is worth.
- `cache/agile/xp.md`: ordinary changes keep breaking the code.
- `cache/agile/which_one_fits_one_person_and_several_agents.md`: one person checks what several agents make.
- `cache/phased/hybrid.md`: a date with others is fixed, and a product question is still open.
- `cache/risk_first/lean_discovery.md`: it isn't clear that anything should be built.
- `subjects/cut_and_order_the_work.md` and `subjects/forecasts_and_promises.md`: the slices or the dates need more care.
