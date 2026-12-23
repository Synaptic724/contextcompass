# What it costs: planning version

Purpose
- Tell the owner what the work will cost, how sure that is, and what they have got for the money so far.

Use it when
- The owner asks "What will it cost me?" before they say yes. Or the architect asks for a range for each option of a design.
- Somebody has a fixed amount and asks what they get for it, or a customer wants a fixed price.
- Part of the money is spent, and somebody asks whether you're halfway.

Don't use it when
- The owner only decides whether to look into something. Then the size is enough, such as "hundreds, not thousands". Say what you don't know yet.
- It's running already, and a bill came out higher than anybody expected: `cache/running/a_bill_that_grows.md`.

Ask first
- The owner: What will you decide with this number? To look into something, a rough one will do. To sign something, you need the real terms, what it costs when use grows, and what you still pay after you leave.
- The owner: What is solving this worth to you, at most, in money, in your own hours and in AI budget?
- The owner: What may be spent without asking you, and who may agree to more?
- The owner: Who pays every month, once people use it?
- The architect: What does each option cost every month, and what makes that grow?

The four sums

| Sum | What is in it | What gets forgotten |
| --- | --- | --- |
| **Building** | The AI budget, and people who are paid to help, such as a designer | Trying all the parts together, showing people how it works, and watching the first days |
| **The owner's hours** | Answering, trying pieces, agreeing to releases, and the time of their staff | These hours are missing somewhere else, even when nobody sends a bill |
| **Bills from outside** | Setup, accounts, contracts, a specialist's review | What is ordered and not billed yet, and what has to be paid after leaving |
| **Every month** | Where it runs, the price for each use, support and upkeep | It goes on when the plan is closed, and somebody has to agree to pay it |

Show the four side by side, each in its own unit. When the owner wants one number, they say what an hour is worth to them, and you write that down beside it. A cost of zero has often just moved to somebody else.

The rules that make it what it is
1. **Give a range, and what it rests on.** Say what it covers, what it leaves out, where each number comes from, what you assumed, and the day. One confident number hides all of that.
2. **Keep the quote, the budget and the forecast apart.** One is what somebody charges, one is what the owner can afford, and one is what the work will take. They can be three different numbers.
3. **Two estimates that rest on the same guess are one estimate.** When two differ, find out what one of them left out. Don't take the middle.
4. **Measure the AI budget.** Measure the first two or three pieces with the usage that each session shows, and estimate the rest from them. Before that, give a range in pieces, such as "5 to 8", and say that nobody has measured one yet. A loop's page, a form or a skill costs little. What costs is every start of an agent, and each turn on a ticket. How to measure that in tokens is in `subjects/how_much_an_agent_can_carry.md`.
5. **Give a firm number only after a few real pieces.** Before that, the work can take four times the estimate, or a quarter of it. When a customer wants a fixed price by Friday, offer two steps. The first is short, with a fixed time and price. It ends in software that runs and a clear list of what is needed. The price for the second comes after that. You give the cost, and the owner names the price.
6. **Set money aside for what you can name,** such as a second test with a supplier. Set aside what it costs when it happens. A one in four chance of paying 800 dollars isn't covered by 200. For what nobody can foresee, the owner holds a separate amount. Neither one pays for new wishes.
7. **Hold the spending against what has been accepted.** A piece counts when its agreed check has passed. Until then it counts as nothing, even when it's "almost finished". Repairing it doesn't make it count twice. This only works with small pieces, so give a long one steps that can each be checked.
8. **Rebuild the forecast from what is left.** The new total is what has been spent, plus what is left, estimated today. Stretch the old trend only when the trouble behind it will go on.
9. **Count what is ordered, and not only what is paid.** A bill that hasn't come yet looks like a saving.
10. **Agree on the limit before the work starts.** Speak up when the forecast crosses it, and not when the money is gone. The yes comes before the order. Money that is left over doesn't give you the right to spend it.
11. **Keep the first estimate,** and put the new one beside it, with the reason.

"Half of the money is spent. Are we halfway?"
- Ten pieces of about the same size were planned for 3,000 dollars. 1,500 is spent, and three are accepted. So half of the money has paid for less than a third of the work.
- If what made them expensive is over, the total is 1,500 + 7 x 300 = 3,600. If every piece goes on like this, it's 10 x 500 = 5,000. Find out which one it is, and tell the owner the same day.
- When the pieces differ in size, count each one with its own estimate.

"I have 4,000 dollars. What do I get for that?"
1. Turn it round. Ask what fits into the amount, and not what the wish costs.
2. Take off what is set aside, and the monthly costs for as long as this money has to pay them.
3. Look for the smallest version that does a whole job for somebody. Put a bigger one beside it, and a way without new software.
4. For each one, show what people can do afterward, what stays as it is, and the four sums.
5. When even the smallest doesn't fit, make the job narrower, pay for one answer first, or say no. Never make it fit by leaving out a check that is needed.

"Is it worth that?"
- Put "leave it as it is" and a cheaper way beside it, over the same time. What it brings is a guess as well. So say how far that may fall before the cheaper way wins.

How to run it with this team
- **Plan.** Get the monthly costs from the architect. They stand in section 6 of the HLD. Write the four sums on the plan ticket. The owner sees them before they agree to the plan.
- **Look.** When one of the first three pieces is accepted, write down what it used. After that, only when one took much more or less than you expected. After the second or third one, estimate the rest again. Tell the owner the new range, also when it's lower.
- **Replan.** When the forecast crosses the limit, order nothing new. Show the owner the ways out: more money, a smaller version, waiting for an answer, or stopping.
- **Close.** Put the first estimate, what was allowed and what was spent side by side, with the reasons. "300 less than you allowed" and "700 more than the first estimate" can both be true, so say both. The monthly costs go on the service ticket, with whoever pays them.

What changes for the other roles
- Architect: gives each option with its monthly costs, and says what makes them grow.
- Developer: tells you on the day when a piece takes much more than you expected.

Watch for
- Low spending that looks thrifty, while nothing has been accepted.
- Money for building, and none for running.
- An amount that was set aside for a test, spent on a wish.

Done when
- The owner has seen all four sums before the yes, each with a range and what it rests on.
- The plan ticket says where the limit is, and who may go past it.
- What is spent, what is ordered, what is accepted and today's total stand side by side.

Then open
- `subjects/forecasts_and_promises.md` when the forecast crosses the limit.
- `subjects/choose_among_wishes.md` when there are more wishes than money.
- `subjects/when_the_limit_is_reached.md` when the AI budget ends before the week does, or the owner wants a cheaper model for a role.
- `cache/managing/which_one_fits_going_on_or_stopping.md` when the new total makes somebody ask whether to go on.
- `cache/promises/suppliers.md` before anybody signs with a supplier.
- `cache/managing/project_management.md` when several people spend money, and it's released step by step.
