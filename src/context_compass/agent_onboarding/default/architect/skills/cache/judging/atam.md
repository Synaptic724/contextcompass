# Architecture Tradeoff Analysis Method (ATAM): design version

Purpose
- Find the decisions that put the owner's goals at risk, including those that nobody has made yet, while the design is still cheap to change.

Use it when
- A design is about to become expensive to change, and several goals pull against each other in it.
- Somebody outside the team has to rely on the judgment, such as a buyer, a partner or a regulator.
- The owner asks for an ATAM, or for an independent evaluation.
- The owner has to choose between whole designs that compete.
- No single person sees the whole design, or only the designers have judged it so far.
- An existing system faces a major change, and there is an accurate description of it.

## Don't use it when

- There is no design yet, only goals and a list of technologies. Nothing can be traced, and every finding turns into "decide this". Collect scenarios first.
- One known question decides everything. Test that.
- Only one part is in question, and it is half designed. Let the people who will use it try it out (ARID, below).
- The team is small, changes are small and can be undone, and only the team relies on the result. Review the design yourselves (`subjects/test_a_design.md`), and keep checks running.
- Somebody wants an exact response time or uptime. ATAM shows what a quality depends on. It doesn't predict or measure it.
- Somebody wants the fixes designed. ATAM locates risks. The fixes are design work that follows.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Which decision will this inform? | If there is none, nobody can tell which findings matter. Don't start yet |
| Who has to rely on the result? | Only the team: a review may be enough, and a fresh agent can evaluate (rule 9). Somebody outside: the evaluators have to be independent people |
| What would it cost to change this design after it is built? | The more it costs, the more an evaluation is worth |
| Who had no hand in the design and can ask the questions? | Nobody: it is a design review, whatever you call it |
| Who uses the system, runs it, or gets the call when it breaks? | They bring the scenarios for the second round. Without them, it ends after the first |
| How much time can these people give? | The form, from the table below |
| What is out of scope, and who sees the results? | Write both into the plan |

Then ask yourself: **did I shape this design?** If so, you are its architect here. You present it, you answer, and you write down what you can't answer. You can't also be its independent evaluator.

You can draft the tree, the questions, the records and the lists. You can't supply three things: the owner's judgment of what is important, the stakeholders' scenarios, and independence. A tree that you draft from your own design repeats your own view, and that view is what the second round is there to test.

## What it costs

- Mostly time, from the people who have the least of it: the owner, the architect, the evaluators and the stakeholders.
- Weeks on the calendar, for a full one.
- Findings go out of date. They describe one version of the design. If the design changes every week, they last only when somebody keeps them current.
- Nothing is fixed or verified at the end. The fixes still have to be designed, and the system still has to be tested.

Pick the form that fits, and call it what it is:

| Form | It needs | It gives up | Call it |
| --- | --- | --- | --- |
| Full | A draft design with its decisions stated, an evaluation team, the architect, the owner and a wide group of stakeholders. Two meetings of 1 to 3 days, a few weeks apart | Nothing | An ATAM |
| Compressed | The same, but one outside evaluator. One day for steps 1 to 6, and half a day with the stakeholders for steps 7 to 9 | Time, and a second evaluator. Every rule below still holds | A compressed ATAM. State the single evaluator and the short schedule |
| First round only | 1 to 3 evaluators, the architect, and one or two key people. One day | The stakeholders' scenarios, and the test of the tree against them | A Phase 1 |
| Your own review | The team's own ranked scenarios. An afternoon | Outside questions and the stakeholders' scenarios. It finds only what you know to ask | A design review in ATAM's words |
| Quality Attribute Workshop (QAW) | Goals, somebody to lead, and stakeholders. No design yet | Any judgment of a design. It delivers ranked scenarios | A QAW |
| Active Reviews for Intermediate Designs (ARID) | One part, described well enough to use, and the developers who will use it. About two days | The goals, the tree and the view of the whole | An ARID |

For a small team with a lot at stake, such as protected data, a mix often fits best. Run one compressed ATAM before going live. Run an ARID when a later change is half designed. In between, review the findings that a change touches, and keep checks running.

If the owner asks for an ATAM, and the team can't provide outside evaluators or the wider group, say so once. Name the form that you can do and what it gives up. The owner decides.

An ARID in short: explain the part. Answer questions of fact, and leave out reasons and other designs. Each question is a possible issue. Collect and rank scenarios. Then the reviewers write code or pseudocode that uses the part, starting with the top scenario. The designer may not help. Every place where they get stuck is an issue.

## How it shapes the parts

ATAM doesn't choose a structure. It shows which properties the design can't afford to lose, and where the design isn't finished.

| Finding | What it changes in the design |
| --- | --- |
| Sensitivity point | The property goes into the design entry as something that must stay true, with the kind of change that would break it. It is often safe today and fragile under change |
| Tradeoff point | The owner chooses, knowing what each direction costs. The HLD keeps the reason |
| Risk: a decision not made | Somebody makes it. Take it to the owner when it touches a goal, money or a legal duty |
| Risk: a decision made, but its consequences aren't understood | Somebody tries it out, with a rehearsal, a load test or a prototype |
| Non-risk | The design stays as it is. The assumptions go where a later change will find them |

## Rules

**What has to hold before you call it an ATAM**

1. **There is a design with its decisions stated, and there are goals that it has to meet.** The result can't be better than what goes in.
2. **The goals come from the owner's side, and each one is a scenario** with an event, conditions, and a response that can be measured or observed. Nobody can analyze "modifiable and robust", because nothing could prove it wrong.
3. **A utility tree ranks the scenarios, and the analysis follows the ranks.** The owner ranks importance. The architect ranks difficulty. Without the tree, the time goes to the evaluator's favorite topic.
4. **The analysis ties each scenario to the decisions that serve it,** through questions about that quality, and writes the reasoning down.
5. **The findings are of the four kinds below.** Each sensitivity point and tradeoff point ends up as a risk or a non-risk.
6. **The wider group tests the tree.** They bring scenarios and vote. Every difference from the tree is reconciled or explained, and their top scenarios are analyzed too.
7. **The stakeholders see the results.**
8. **The evaluators locate risks. They don't decide.** A fix is an optional suggestion, and the owner decides what to do.
9. **The evaluators had no part in the design.** Their value is in the questions that the designers didn't ask themselves. A fresh agent that had no hand in the design can be one when only the team relies on the result, and the report says so. When a buyer or a regulator relies on it, people do it.

Without the wider group it is a Phase 1. Without outside evaluators it is a design review. Without the tree, the analysis has no order. Each can be useful, but none of them is an ATAM.

What may vary: the order of the steps, the schedule, the number of people (from 3 to 5 stakeholders up to 40 or 50), the ranking scale, an open or a secret vote, the depth of the analysis, and the form of the report.

**The four kinds of finding**

| Kind | What it is | The test |
| --- | --- | --- |
| Sensitivity point | A property of a part, or of how parts relate, that one quality response depends on | Would a small change in this property make a big difference to the response? |
| Tradeoff point | A property that is a sensitivity point for two or more qualities | Can you name two responses that it moves in different directions? |
| Risk | A decision that may cause trouble. It was never made, or it was made and nobody understands the consequences | Which decision, made or not, puts which response in danger? |
| Non-risk | A good decision that rests on assumptions | Under which conditions does it hold? |

- A sensitivity point names a property, not a component. "The database" isn't one. "Whether every order passes the stock rule in the database" is.
- Neither kind of point is bad in itself. It is a risk only for a value that fails the response.
- If nobody has chosen the value yet, it can't be a non-risk. Record a risk of a decision not made, and sort the point again once the value is chosen.
- One point can lead to two findings: a non-risk that holds on paper, and a risk that nobody has tried it.
- A non-risk stays one only while its assumptions hold. When one changes, justify it again.
- Look for what nobody did, not only for bad choices. A failure that nobody thought through and a rehearsal that never happened are risks too.
- A risk can also lie in how people work, such as who signs in with which account, or who checks a release.

## Steps

**Before (Phase 0)**

Write a short plan: the decision that it informs, what is in and out of scope, who evaluates, who comes to which round, and who sees the results. Say what it won't do: design the fixes, change a requirement or approve a release.

**First round (Phase 1): a small group about the design**

1. **Present the ATAM.** Say what is collected, how it is used and who sees it. Say that a risk is a decision that may cause trouble or that nobody has made. People who hear "mistake" defend the design instead of explaining it.
2. **Present the business drivers.** The owner names the goals, the constraints, the main functions and the people affected. Turn them into drivers that can be checked, and have the owner confirm them. Trace each one to a goal that somebody stated. A driver that nobody can trace is a missing goal or a developer's preference, so find out which. When two drivers conflict, record both. Don't settle it here.
3. **Present the architecture.** Show the parts, what runs where, the data and the outside systems. Trace one to three important uses and one to three likely changes through it. Name your own worries. The evaluators ask for what is missing, such as a view of what each background job does when it fails halfway.
4. **Identify the architectural approaches.** An approach is a decision, with the quality that it serves and the reason. "We use PostgreSQL" is a technology. "The database refuses a second order for the same seat, so every writer is checked" is an approach. Don't judge them yet. A verdict before the ranking shows what the evaluator cares about, not what the owner cares about. A vague entry shows where to look first in step 6.
5. **Generate the utility tree.** "Utility" is the root. Then come the qualities, what each one means here, and the scenarios as leaves. Rank each leaf High, Medium or Low, once for importance and once for difficulty. Other skills call the second rank risk. Write it as (importance, difficulty), with the reason. If the difficulty is unknown because nobody decided what should happen, that is High, and it is probably your first risk. State the rule for what gets analyzed. A common one: (H, H), then (H, M), then (M, H), until the time runs out. Low difficulty gets a quick check that an approach exists. Low importance is left out.
6. **Analyze the architectural approaches.** For each scenario at the top:
   - Name the parts, connections and limits that it passes through.
   - Ask the questions for its quality, from the table below.
   - Do a rough sum where a number matters. Go only as deep as the design is detailed. If the architect can't answer the basics, a bigger model won't help.
   - Write down the findings, the reasoning, and the evidence that is still missing.

| Quality | Questions |
| --- | --- |
| A rule that must always hold | Does every writer of this data go through the rule? Are the check and the write one atomic step? What happens to dependent data when its parent changes? |
| Availability | What fails, how does anybody notice, how long does recovery take, and what does a user see meanwhile? Has recovery ever been tried? |
| Security | Is there one way in? What is recorded, in how much detail, and what happens when recording fails? Who can see the record? |
| Performance | What runs while a person waits? How much work does one request do, and how does that grow? |
| Modifiability | What has to change for the growth scenario, and in how many places? Is the part that varies data or code? |

Four more questions bring out decisions that nobody made:

- What if it stops halfway?
- Who is told, by when, and does anybody read that?
- Did somebody choose this, or does it just follow from how the code is built?
- What else can read or write this: a script, a bulk tool, somebody who debugs?

**In between**

Decide whether the design is described well enough to go on. The missing views get written, and the evaluators go through the records. Name who has to come to the second round, and send them the material. The pause is for this work, and its length may vary.

**Second round (Phase 2): the people who live with the system**

7. **Brainstorm and prioritize scenarios.** Invite users, operators, developers, testers and whoever maintains the system. Recap the drivers, the design and the tree for them. Each person names one scenario in turn, until the ideas run out. Ask for uses, for expected changes (growth scenarios) and for extreme ones (exploratory scenarios). Merge those with the same event and response. Each stakeholder gets votes for 30% of the number of scenarios, rounded up, and may put them all on one. The evaluators don't vote. Set a cutoff, such as the top five. Then compare the result with the tree:
   - It is in both, with the same priority: check the first analysis against it. Don't repeat the analysis.
   - It is in both, with a different priority: make the scenario clearer, change the priority, or write down why the two differ.
   - It is only in the votes: explain why the tree missed it, add a leaf, and have it ranked as in step 5. These gaps are the most useful result of the round.
   - It breaks an assumption of a non-risk: that non-risk is open again.
   - It is below the cutoff and still breaks an assumption: write it beside that non-risk, even though nobody analyzes it now.

   Votes set the order of the analysis. They don't turn a scenario into a requirement.
8. **Analyze the architectural approaches again.** Trace the new top scenarios in the same way. If this shows something new, go back through steps 4 to 6, until nothing new appears.
9. **Present the results** to everybody who took part: the approaches, the scenarios with their ranks and votes, the questions, the tree and the four lists. Show what each point became. Group the risks into **risk themes**. A theme names a shared cause, the risks that come from it, and the goal that it threatens, in the owner's own words. An owner can act on a few themes, but hardly on a long list. Say also what you examined and found sound.

**Afterward (Phase 3)**

The owner decides on each risk: fix it now, settle it with a later change, or accept it. Each one gets somebody who does it, and a condition that opens it again. That condition is the difference between accepting a risk and neglecting it. Each risk that the owner wants closed goes into the HLD, with the moment by which it has to be closed, because the project manager plans from there.

The nine steps aren't a strict sequence. Go back or skip ahead when the people or the facts call for it.

## What to write in the design

- **HLD:** which form it was, who evaluated, who took part, and which decision it informed. Then the tree, the approaches, the four lists, the themes, and the owner's decision on each risk, with the moment by which it has to be closed.
- **SDD, or the HLD when there is none:** the analysis records about that part.
- **Design entry:** the sensitivity points as what must stay true, and the assumptions of the non-risks that the part relies on.

Write each finding once, give it a short plain name, and refer to it by that name:

```text
Risk or non-risk: <name>
Decision: <the decision, or "Not decided: ...">
Response: <the quality response that it affects, and the consequence>
Rationale: <why the decision helps or hurts>
Assumptions: <non-risk only: every condition under which it holds>
For a risk: <what the owner decided> / <who does it, and by when> / <reopen when>

Sensitivity point or tradeoff point: <the property>
Responses: <one, or two or more that move in different directions>
Breaks when: <the kind of change>
Became: <which risk or non-risk, and why>
```

An **analysis record** holds one scenario with its quality, the decisions that affect it with the findings that each led to, the reasoning, and the missing evidence. Its drawing shows only the parts that the scenario passes through, and the boundary that makes the work atomic.

Check the lists before you present them:

- Every risk and non-risk has a decision, a response and a rationale.
- Every non-risk states its assumptions.
- Every tradeoff point names at least two qualities.
- Every point leads to a risk or a non-risk that is really in the lists.

Three kinds of change open a finding again: a change to a decision that it names, a change to an assumption that it states, and a new scenario that the tree didn't have. Analyze only what the change touches, before the change is agreed. That is a small check, not a new ATAM.

## What to look for in a plan

- Which findings does it touch? Look for a decision that a finding names, or an assumption such as "one shop" or "one person for each account". Analyze those again before you accept the plan.
- Does something new write or read past a sensitivity point? Look for a bulk tool, a script, a second store, or direct access for debugging.
- What does each background job do when it fails halfway? "Catch the error, write a log line, stop" means that nobody decided. Expect this gap: an agent plans the path that succeeds, because that is what it was asked for.
- Does a behavior follow only from a transaction boundary or a default setting? Then nobody chose it. Have it decided on purpose.
- Is a setting tuned for one quality, with no word about what it costs another? That is a hidden tradeoff.
- Does a non-risk rest on something that nobody has tried, such as "the standby takes over within minutes"? Then the plan needs the rehearsal or the test.
- Does it bring the fixes that the owner wanted before going live?
- If a developer proves that an assumption is false, the non-risk is open again. Redo that analysis before you defend the design.

## Watch for

| What you see | What to do |
| --- | --- |
| "Performance is a risk" | Name the decision, made or not made, and the response that it endangers. Otherwise nobody can act on it or check it |
| "Ordering is fine" | List the conditions under which it is fine. Without them it is only reassurance |
| Every sensitivity point is on the list of risks | Keep only those whose value fails the response |
| "The cache is a tradeoff", with one quality named | Name both responses and which way each one moves |
| All the findings are bad choices | Ask the four questions about decisions that nobody made |
| One person filled in both ranks | Take importance back to the owner |
| Everything is (H, H) | Ask what the owner would give up first |
| "The standby database works" as a leaf | Write what somebody sees: "ordering works again within 5 minutes" |
| The report is mostly advice | Go back to the risks. Mark each fix as a suggestion |
| "The developer forgot the alarm" | Write the decision and its effect, not the person |
| The architect defends, and the evaluators score points | Stop, and repeat what a risk means here |
| A rough sum is quoted as the real response time | Measure it before anybody relies on it |
| Findings sit in a report, and nobody owns them | Give each risk a decision, a person and a condition that opens it again |
| An old record says "we did an ATAM" | Look for its traces: drivers from the business side, scenarios with measures, a ranked tree, approaches, analysis records, four lists, vote counts, results presented to the stakeholders. Rely only on what is there |

## Example

A school puts grades online. Teachers enter them in one application. Every night a job copies them into a separate store, and parents read that copy. The owner's drivers are "correct grades on report day" and "only a child's guardians see them".

The top leaf is (H, H): the copy fails halfway on the night before report day. At 8:00 parents see either all the old grades or all the new ones, and the office knows by 7:00. The owner ranks it High in importance. You rank it High in difficulty, because nobody has decided what a half-finished copy should do.

The evaluator asks: "What if it stops halfway?" You answer: "That depends on where it stops." "Who is told?" "It writes to a log." Nobody reads that log at 7:00.

| Kind | Finding |
| --- | --- |
| Sensitivity point | Whether a night's copy becomes visible in one step or piece by piece. "All old or all new" depends on it. *Became* the risk "half-finished copy" |
| Risk | Half-finished copy. *Not decided:* whether the copy becomes visible in one step. *Response:* after a failure, parents see old and new grades mixed. *Rationale:* without one step, a partial failure shows |
| Risk | Silent failure. *Not decided:* who is told, and by when. *Response:* the office hears of it from parents. *Rationale:* a log that nobody reads doesn't detect anything |
| Tradeoff point | How often the copy runs. More often gives parents fresher grades, and slows teachers down while they type. *Became* the non-risk "last night's grades" |
| Non-risk | Last night's grades. *Decision:* one copy each night. *Response:* parents see grades that are at most a day old, and typing stays fast. *Rationale:* the copy runs while nobody types. *Assumptions:* one school, and teachers finish the evening before report day |
| Non-risk | Only guardians get in. *Decision:* every look is checked against the guardian list and recorded. *Response:* nobody else sees a grade, and the record says who looked. *Rationale:* there is one way in. *Assumption:* each login belongs to one person |

In the second round, a parent says: "We are separated, and we still share one family login." That breaks the last assumption. The non-risk becomes a risk: the record can't say who looked, and somebody who lost the right to look still gets in. "Five schools share the system" gets no votes. It still breaks "one school", so it is written beside "last night's grades".

One theme for the owner: "Nobody has decided what happens when the night's work fails. That threatens correct grades on report day." The owner decides that the copy has to become visible in one step, and that an alarm reaches a developer by 6:00, both before report day. Reopen when the copy gets its data from somewhere else, or runs on another schedule.

## Done when

- The owner knows which goals are at risk and from which decisions, and has decided on each risk.
- Each risk has somebody who does the work, and a condition that opens it again.
- The lists pass the four checks above.
- Every difference between the votes and the tree is reconciled or explained, if there was a second round.
- The design entries hold the sensitivity points, and the HLD holds the findings with their assumptions.
- The report says which form it was, who evaluated and who was missing.

## Then open

- `cache/judging/quality_scenarios.md` to write and rank the scenarios, or to run a QAW.
- `cache/risk/attribute_driven.md` to design what a risk calls for, if the project's `risk` setting allows it.
- `cache/judging/evolutionary_architecture.md` to keep a finding true with checks that run on every change.
- `cache/judging/conformance.md` to check that the code keeps a structure rule, such as one way in.
- `cache/describing/design_models_and_patches.md` to keep the findings current while the design changes.
- `subjects/record_a_decision.md` to write down what the owner decided, and why.
- `cache/judging/which_one_fits_evaluating_an_architecture.md` when you doubt that the decision needs this much.
