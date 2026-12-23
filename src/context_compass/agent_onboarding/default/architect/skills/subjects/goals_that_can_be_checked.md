# Goals that can be checked: design version

Purpose
- Turn words like "fast" and "reliable" into goals that can fail, that the owner agreed to, and that rule options out.

Use it when
- You're working out how good is good enough, and you hear "fast", "reliable" or "secure".
- You're about to write a number that nobody has agreed to.
- Two goals pull against each other, such as logging every read and answering fast.
- Something must never go wrong.
- An incident showed a case that no goal covered.

Don't use it when
- Nothing is disputed, and nobody outside the team depends on it. A plain list is enough.
- The goal belongs to one feature only, and no design choice depends on it. Put it in that feature's acceptance criteria.

Ask first
- "What happens, who or what causes it, and what else is going on?" This gives the event and the conditions. Ask again about the busiest hour, about each outside system being down, and about the time right after it comes back.
- "Would 10 seconds do? 5? 2? Would half a second be noticeably better than 2?" Stop where the answer changes. Write down the reason too ("a phone is ringing"), so that later readers know what the number protects.
- "Never, almost always, or usually?" *Never* needs a limit on every case. *Almost always* needs a share of good cases, such as 99%. *Usually* needs a percentile, such as 95% within 2 seconds.
- "What do you expect to change, and what may that touch?" Write "without new code" or "only these two parts". The code itself can show that. A limit on effort is weaker, because the work is done once and nobody can repeat it.
- "Which cases don't count?" Agree on it now. Once the results are in, every bad case looks like an exception.
- "How long do we wait for a missing answer?" After that time, an unknown case counts as bad. Otherwise the result never closes. Report how many there were.
- "What do we count where nothing happens, as on a screen with today's prices?" Count good minutes out of all minutes in the agreed hours, and say what makes one bad. Where there are real cases, count those. A quiet minute weighs as much as a busy one.
- "If this failed in the first month, would you stop using the system, or be in legal, safety or money trouble?" Yes means High importance. "Fix it in the next release or two" means Medium. "I'd live with it" means Low.
- "Who haven't we asked?" Write down whose needs you're guessing.

What it costs
- The small version takes about an hour. Write the five goals that you most fear to miss, let the owner rank them, and give each one a check.
- More pays off when people mean different things by one word, when goals pull against each other, when a law or a contract sets a goal, when outside systems can fail, or when the system will live for years.
- A goal needs somebody who stands by its number, and a check, for as long as it lives. Without a check it has cost the work and brings nothing.

How it shapes the parts
- Name the part that must respond, not the mechanism. "The order page" is a part. "The cache" is a decision that you haven't made yet.
- Compare each option with the measure, under the goal's own conditions. "Look for a free seat, then save it" works in a quiet test. The words "two at the same moment" in the goal are what rule it out.
- Give a "never" goal one place that every write has to pass, such as a rule in the database itself. A check in the code before saving can't replace it, and a second store escapes it. The price is that everything that needs it stops when that one place is down. Let the owner accept that.
- Put a time limit on the whole path that the user waits for. Limits for each part can all pass while the whole is too slow, because nobody measures the time between the parts.

Rules
The developer works by rules 1 to 8 in the same words.
1. **Every goal can fail.** You can name the result that would show it isn't met.
2. **"Never" is not a percentage.** One case breaks it, and no gain in another goal pays for it.
3. **An average is not a promise to a person.** Use a share of good cases or a percentile.
4. **Decide which cases count before you see the results.** Then count every case that was due.
5. **A missing record is unknown, not good.** It never turns into a pass.
6. **Measure where the user feels it.** If you can't, write the gap down.
7. **A result holds only for the conditions it was measured in.**
8. **Only the owner changes a goal's number.** Loosening the check is changing the number.
9. **One event and one promise in each goal.** "Quick and correct" is two goals.

When two goals clash:
- The "never" goal wins. What the law sets isn't the owner's to trade away either.
- Otherwise the owner chooses, with both measures in front of them.
- Write down the decision, what each goal gains or loses, and who accepted the loss. This is a tradeoff point.

Steps
1. Start with what the owner wants to achieve. Every goal has to lead back to that. Small teams skip this step most often.
2. Collect goals from real events: everyday use, changes that you expect, stress, failures, and the recovery after a failure.
3. Split them until each has one event and one promise. Then narrow down each number with the owner.
4. Only now walk the characteristics in ISO/IEC 25010 and ask what's missing. Don't write a goal for every name.
5. Rank twice. The owner ranks importance, and you rank risk. Risk is High when the team knows no design that clearly meets the goal, when it touches everything that writes some data, or when it depends on an outside system that nobody understands yet.
6. Design first for goals that are High on both, important and risky, then for those with one High and one Medium. If more than five or six are High on both, let the owner rank again. In a tie, start with the goal that could overturn what you've already decided.
7. For each of these, name the one decision that it rests on (its sensitivity point).
8. Give each of these a check: a test on every change, an alarm on the live system, or a review when the expected change arrives. Write a missing check down as a risk, and say who closes it.

What to write in the design
- In the HLD, each goal as a quality attribute scenario, with its six parts: source (who or what causes it), stimulus (the event), environment (the conditions), artifact (the part that responds), response, and response measure.
- Beside it: the reason for the number, who agreed to it, which cases don't count, what a missing record means, both ranks, the check, and open questions.
- The decision that it rests on, so that nobody removes that by accident. Also what has to stay true, such as "a release takes less than an hour". When that changes, look at the goal again.
- Each goal also goes into the design entry of the part that has to keep it, or under "What holds everywhere" in the design docs when it covers the whole system. The developer plans against those, not against the HLD. Its six parts also stand beside the check, in `tests_components_design.md`.
- An expected change becomes a goal once the owner commits to it. Until then it's a note. A what-if, such as ten times as many shops, is a probe. Write down the risk that it shows.

What to look for in a plan
- It names each goal that the piece touches, and the check that will prove it.
- The test causes the event in the goal. One request at a time never shows what two at once do.
- The rule that a "never" goal rests on is built now. "We'll add the constraint later" is how it goes missing, and nothing shows it.
- No timeout, retry count or limit changes without naming the goal that it serves.
- A new step or outside call on a path with a time limit comes with a new measurement of the whole path.

Watch for
- A number that nobody will defend. Call it a guess, and say who confirms it and when.
- A goal without conditions. It silently assumes that everything works.
- "It passed during the outage, so it covers outages." That widens the goal after the result.
- A failure that makes no noise, such as a nightly import that runs fine and loads the wrong data. Write a goal for "differs sharply from yesterday" too.
- An outage goal that doesn't say what still works, and who gets told by when. Recovery needs a goal of its own. Its clock starts when the outage ends.
- Today's figures copied as the target, without asking who needs them.
- A goal that can't be met for now. Keep the number, and let the owner grant an exception with a scope, a reason and an end date. That stays visible, and a loosened number doesn't.

Example
A parcel service says: "Moving a delivery must be quick and reliable." That's two goals:

| | Quick answer | No false promise |
| --- | --- | --- |
| Source and stimulus | A customer on a phone moves a delivery to another day | The same |
| Environment | Weekday evening, the busiest hour | Always, also when it's refused or the connection drops |
| Artifact | The delivery page and the planning behind it | The same |
| Response | They see "Moved" and the new day, or "Too late, it's on the van" | "Moved" appears only after the new day is saved |
| Response measure | 95% of all requests that were started, within 2 seconds on the phone, each week | Zero "Moved" messages for a day that wasn't saved |

A page that says "Moved" first and saves afterward passes the left goal and fails the right one. A page that never answers passes the right one. So keep the two together.

Done when
- For every goal, you can name the result that would break it.
- The owner agreed to each number, and its reason stands beside it.
- No "never" is written as a share.
- Each clash has a decision, and the name of whoever accepted the loss.
- Each goal that drives the design has a check, or a reason why it has none yet.

Then open
- `subjects/rules_that_must_never_break.md` for each "never" goal.
- `subjects/what_happens_when_it_fails.md` for goals about outages.
- `subjects/test_a_design.md` to hold the finished shape against its goals.
- `subjects/record_a_decision.md` for a clash that the owner has settled.
- `cache/judging/quality_scenarios.md` when many people have a say, or the ranking is hard.
- `cache/risk/attribute_driven.md` when the goals should drive the structure step by step.
- `cache/promises/which_one_fits_slas_and_slos.md` when a customer wants it as a promise.
- `cache/language_models/test_a_models_answers.md` when a model answers.
