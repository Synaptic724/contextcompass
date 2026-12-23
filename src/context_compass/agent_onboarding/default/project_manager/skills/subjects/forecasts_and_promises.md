# Forecasts and promises: planning version

Purpose
- Tell the owner in time that something will move, and never move a promise yourself.

Use it when
- You no longer expect what was promised: the date, the cost or the content.
- A promise is in danger, and the owner has to decide.
- You replan, or somebody asks when it will be finished.
- Somebody asks what could go wrong, or what you feared has happened.

Don't use it when
- One answer is missing, and one question would settle it. Ask. If the rest is clear, stop there.

Ask first
- Which one moved? If only your expectation changed, it's the forecast. The promise moves only when the one who may change it agrees to something else.
- Who acts on this promise? Somebody may have booked people, signed a contract or told customers.
- Which limits were agreed beforehand, and is the new forecast still inside them?
- How long does each way out stay open, and who can decide before then?

The rules that make it what it is

| Word | What it says | Who may change it |
| --- | --- | --- |
| **Promise** (commitment) | What somebody agreed to deliver, to whom and by when | Only those who have the right to. Not you |
| **Target** | What the plan aims at | Whoever approved the plan. You may move a single piece inside it |
| **Limit** | The target plus the agreed room (the tolerance). Beyond it, somebody else decides | Whoever set it |
| **Forecast** | What you expect now, and on which condition | You, whenever you learn something |

1. **Keep the promise and the forecast side by side.** The old date stays visible until the one who may change it has done so, even when everybody believes that it will move. Others still act on it.
2. **Agree on the limits before the work starts.** How late, how much, what may be left out, what never, and who decides beyond that. If the owner says "you decide everything" or "ask me about everything", go through one concrete delay together.
3. **Speak up when the forecast crosses a limit.** Don't wait until the date has passed. That wastes the time in which you could still prevent it.
4. **Rebuild the forecast from what is left. Don't add the delay to the old date.** A delay can disappear in spare time. It can put another chain in front. It can miss a window that opens once a week.
5. **Compare on each level: the piece, the plan, the promise.** You may move the date of a piece while the plan stays inside its limits, and nobody outside was promised that date. One delay can use up room on every level, so never add those up.
6. **Count the slip from the original.** The newest forecast replaces the last one. Two days, and then two more, are four days late.
7. **Say what an unconfirmed date depends on.** "Thursday, if the supplier opens the test account on Tuesday."
8. **Never save a date by dropping a required check.** Leave out only what was agreed as optional, and only when that really shortens the longest chain.
9. **Give early estimates as a range.** They can be several times too low or too high. If the owner needs a firm number, finish a few real pieces first, and promise then. When the result hangs on a language model, promise the day of the decision (`cache/language_models/a_language_model_inside.md`).
10. **A warning isn't a change, and neither is your proposal.** The plan stands until the right person approves another one. Being able to write a proposal doesn't give you the right to decide it.

What could go wrong
- List only the few things that somebody can act on. Start from the risks in the HLD, and keep the list on the plan ticket.
- Write three things for each: what is true now, what could happen because of it, and what that does to the promise. Nobody can do anything with "the supplier is a risk". This helps: "Our test account needs the supplier's approval. If that comes after the 18th, we miss the release."
- Add who watches it, the sign that it's coming, and the answer that is ready. Whatever makes it less likely is work, so put it in a piece. A line without work or an answer behind it changes nothing.
- When nobody knows how likely it is, write "unknown", and plan a piece that finds out. Something unlikely still needs an answer when nobody could accept the damage.
- Look for one cause behind several lines. One supplier who fails can set off three of them on the same day, and all three answers may need the same agent.
- When the sign shows, start the answer, and bring the forecast up to date. What can still happen after that stays on the list.

How to run it with this team
- **Plan.** Write down the promise, the target, the limits and who decides beyond them. An agent that takes over needs all four. Count days for what waits on people and suppliers. Count pieces and tokens for what agents do, because they only work while a session is open.
- **Look.** Compare at every look, and at once when something important happens. Count accepted pieces, not drafts, because drafts can arrive faster than anybody checks them. Spare days that are gone after the first piece are a warning. After the last check they aren't.
- **Replan.**
  1. Ask about the missing result. Perhaps it exists, and the receiver doesn't know.
  2. Walk backward from the promised result. What has to be there? Include outside people, test systems and each check.
  3. Add up the longest chain from today. Count the days that pass, not the work. A supplier's ten-minute answer can take a week to arrive. How long stores, payment companies and others take is in `cache/running/what_takes_weeks.md`. If two chains need the same role at the same time, they run one after the other.
  4. Put the end on the calendar: the next release, or the next day on which the checker or the supplier is there.
  5. Compare with the limits. Inside: adjust, and tell those who wait. Outside: go to the owner now.
  6. Look for what really helps. Overlap steps and accept some rework, add help to the slow step, or deliver a smaller part first. More agents can't speed up an outside answer or a single approval.
- **Put it to the owner** like this:

> **Promise:** all six depots print the new label on March 14.
> **Forecast:** March 19. The supplier can't give us a test printer before March 12, and the last checks take a week.
> **Limit:** March 16. The forecast is past it, so you decide.
> **Options:** A. Two depots have a printer that we've already tested. They start on March 14, and the other four on March 19. B. All six start on March 19. C. We stop, and the old label stays.
> **I recommend** A. Those two depots have already told their customers.
> **Decide by** March 10. After that the depots can't change their shifts.
> **Until then** we build what doesn't need the printer. March 14 still stands.

- **After the decision.** Write down who decided, when and why. The approved plan is the new reference. Keep the old plan and the difference, because you need them when you close.
- **Somebody wants something new.** Treat it the same way. Write down what would be different, what it touches and what it costs. The owner says now, later or no. Keep the noes too, with the reason and what would reopen them.

What changes for the other roles
- Developer: tells you on the day that the expectation changes, not at the handover.
- Architect: says what an option does to the design, before the owner chooses it.

Watch for
- The old date has disappeared from the plan.
- Most tickets are closed, and the one result that everything waits for hasn't moved.
- The same spare day, promised to the developer, the checker and the supplier.
- Safe times added up. A time that 85 of 100 similar pieces met is a fair forecast for one piece. The sum of several such times isn't.
- What a supplier owes, overwritten with what you now expect from them.
- Bad news without a question that the owner can answer.

Done when
- The plan shows the promise, the forecast, the limit and the reason for the difference.
- The owner has the options, your recommendation and the last day to decide.
- Each approved change has a name, a date and a reason, and the original is still there.

Then open
- `cache/managing/which_one_fits_project_forecast.md` to choose between a call, a schedule, flow numbers and cost figures.
- `cache/managing/prince2.md` when the owner wants formal limits and exceptions.
- `cache/phased/waterfall.md` when others rely on a fixed scope, and changes need a formal route.
- `cache/managing/which_one_fits_project_governance.md` when nobody knows who may decide.
- `subjects/keep_work_flowing.md` when the delay is a line in front of one checker.
- `subjects/learn_from_a_finished_plan.md` when the plan closes.
