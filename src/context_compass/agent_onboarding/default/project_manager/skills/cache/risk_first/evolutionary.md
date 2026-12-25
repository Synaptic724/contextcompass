# Evolutionary delivery (Evo): planning version

Purpose
- Deliver in small steps that each improve a measured result for real people, and let what each step achieved choose the next one.

Use it when
- Nobody knows which features will move the results that people care about, and those results show in real use within weeks.
- `dev_cycle` lists it, or the owner wants steps that are chosen and judged by measured value.
- Real people can take a small step into their real work every week or two.
- Someone who may decide has a few hours a week for it.
- Every task on the plan gets done, and nobody can say whether anything got better.

## Don't use it when

Judge by the strongest sign, not by the number of signs. One binding condition can outweigh several good ones.

- **The job is a known specification**, such as a link to a fixed interface that someone else owns. There is little to discover. Build to it and test against it.
- **The result takes years to show, or measuring it would intrude on people.**
- **Only one big release is possible.**
- **Nobody can decide every week, or nobody can measure honestly.** The figures pile up unused, or they become theater.
- **The contract fixes the price and the scope.** Changing the plan from results would break it. Time and materials works. So does a contract in two phases. A short first phase at a fixed price delivers a few real steps. What comes out of it is the basis for pricing the second.
- **Every release needs an outside approval.** Run the method inside the approval gates, as a hybrid.
- **The biggest unknown is technical or project risk, not value.** Spiral fits better.
- **There are too few cases to read.** Three orders a week say nothing for months. See "When events are few" before you give up.

Most projects mix. Use Evo for the results that are uncertain. Run fixed rules and conformance work beside it as planned work. Nothing about them evolves.

## Ask first

Ask the owner:

1. **Do you want feedback, or figures too?** Evolutionary delivery lets what users experience change the next release. Evo adds measured values, a choice by value for cost, and a measured result for each step. The first is lighter. The rest of this skill is about the second. (Evolutionary architecture is something else: checks that guide a structure while it changes.)
2. **Who gains from it, who works with it every day, and who carries its costs or risks?** The people who use it every day are often not the ones who pay, so their needs go unwritten.
3. **What should get better for each of them?** Ask until the answer names no solution. "We need online orders" is a function. What would be better if it existed? "Fewer calls" and "people can order in the evening" lead to different measures.
4. **How would you notice, and where does it stand today?** If nobody knows today's level, measuring it is the first piece of work.
5. **At what level would you reject the result, whatever else it did?** This is Tolerable. If the answer is "anything worse than today", it equals today's level.
6. **At what level could you stop spending on this, and by when?** This is the Goal. A level that nobody expects to reach by then is a wish.
7. **What must every step keep?** These are the constraints. They are never traded for a gain.
8. **Who decides about values and steps?** If two people share that, agree now who decides for each value, or how a tie gets broken. If the decider's own work is measured, fix the procedure first, and take the figures from a record that others can check.
9. **May we read the usage data?** For a client's product, the client has to supply the decider, the data and a yes to the measuring procedures. Without them, use Evo only for your own values, such as your cost of delivery.

Don't ask "would this feature help?". It proposes a solution and invites a polite yes. Ask people to show you how they handle the problem today, from the beginning to the end.

Check the settings:

- **You offer it (`dev_cycle` is `open` or `choose`):** put the plain way beside it. That is a planned series of increments, each with something usable. It is better when the needs are well understood and people want dates more than changes of plan.
- **`dev_cycle` is `locked` on Evo, and a part is a known specification:** say once that measuring that part buys little. The owner decides.
- **`required_before_code` is `whole`:** say once that this clashes. A full specification with steps added afterward is one of the most common ways to lose the method. Evo writes the vision, the constraints, the first values and what shapes the architecture, such as load. Then the first step goes out within weeks.
- **`required_before_code` is `none`:** the constraints and the first values still come before the first step.

Tell the owner what they are choosing:

- Wrong assumptions show within weeks. A plan of releases would deliver the wrong thing on schedule.
- It costs a few hours of deciding every week, and the measuring. Getting every feature built can take longer. The figures come later than the releases.
- Nobody can promise a size of gain. The project measures its own steps, and that will show it.

## The rules that make it what it is

Five things must hold. If one is missing, the project may do something useful, but it isn't Evo.

1. **The values are written as numbers before the steps that serve them.** Figures that are added afterward describe a result. They didn't choose the step.
2. **Every step reaches real people in their real work.** A test build, a demo and a prototype can teach. They don't count as delivered.
3. **Steps are chosen by their estimated effect against their cost**, and the alternatives are written down.
4. **The effect and the cost of each step are measured**, and compared with the estimate.
5. **What a step teaches can change the values, the estimates and the next step.** If every step goes ahead as first planned, it is incremental delivery, however many figures there are.

What may vary: the length of a step, the notation, who gets a step first, and the method around it. Who plays which part may vary too, as long as someone who may decide does decide, and nobody reviews their own design.

Keep these words apart:

| Word | What it is | For a parcel service |
| --- | --- | --- |
| Value | A result that someone cares about. It gets better or worse by degree, and names no solution | Fewer parcels that come back |
| Function | Something the system does | Tell the customer when the parcel comes |
| Design idea | One way to deliver a function or move a value. Ideas compete | A text message with a link to change the day |
| Constraint | A rule that every step keeps. It passes or fails | No message shows what is in the parcel |
| Resource | What a step uses up | Review time, message fees, the owner's hours |

### The value sheet

Keep one sheet for the project, beside the goals in the HLD. The architect writes it there, with the owner. Start small. Three values that get measured are worth more than fifteen that don't.

| Part | What to write | Example |
| --- | --- | --- |
| Name | The value in a few words | Parcels that come back |
| Measure | What is counted or timed, the unit, and which direction is better | Percent of the loaded parcels that come back. Lower is better |
| Procedure | Who measures, how, over which period, what counts and what is left out | All parcels loaded in four whole weeks, from the drivers' scans. A delivery that was moved before loading doesn't count |
| Past | Today's level, measured, and where it comes from | 12%, from the scans in March |
| Tolerable | The worst level that is acceptable | 10% |
| Goal | The level at which you can stop spending on it, and by when | 6% by the end of September |

- Write down what the percentage is a share of. Another base can make the same step look better than it is.
- A step that leaves a value worse than Tolerable has failed for that value, whatever else it did.
- Write down who set each level, and why. Change a level only in a new version with a reason. Keep the old goal and the old verdict beside it.
- Put the constraints on the same sheet, each with a check that every step has to pass. "Fewer messages that show the content" is a constraint written as a value. It invites a trade.

An owner who knows the method may use other names. In Planguage, the measure is often called Scale and the procedure Meter. An impact estimation table sets the ideas against the values and the costs. Both have more rules than this skill gives. Say so when the owner wants them followed exactly.

## How to run it with this team

Each step runs through the normal build on one design ticket. Two things are added: the step brief before it, and the measurement after it.

### Plan: choose the next step

1. **Let ideas compete.** List several ways to move the value that the owner cares about most now. Include ways without software.
2. **Take out what can't run.** An idea that breaks a constraint isn't a candidate, however good its figures look. Keep it on the list with the reason, so that nobody proposes it again. An idea that waits for something else is put aside, not rejected.
3. **Estimate the effect on every value, as a range.** Give a cautious and a hopeful figure. Turn both into a share of the gap that is left: `(current - predicted) / (current - goal)`. Turn both subtractions around when higher is better. Use the current level, not Past. From 12% now to a goal of 6%, a prediction of 9% to 10.5% closes 25% to 50% of the gap.
4. **Write each cost in its own unit, side by side.** No building doesn't mean no cost. If the drivers have to phone every customer first, the cost has moved to the drivers. Don't turn review time, fees and other people's hours into one score. That hides an exchange rate that nobody agreed to. If the owner wants a score, the owner gives the weights, and you write them down.
5. **Bring the choice to the owner.** Recommend the most value for its cost among the steps that can go out now. Your ranking is an estimate, not the decision.
6. **Settle the most expensive possible mistake early**, even when that step doesn't have the highest value.
7. **Write the choice down:** the values and the predictions, the constraints it comes near, the alternatives and why they lost, the estimated cost, who decided, and how the result will be judged.

**How big is a step?** Small enough when it fits the rhythm of one or two weeks, its result can be measured apart from other steps, and undoing it costs little. If an idea loses all its value when you split it, take a longer step, and say so in advance.

**Groundwork first?** A step can need something that isn't there yet. Find the version of the groundwork that already gives someone something. The test for every slice: if the project stopped here, would someone be better off? If not, look for a smaller step that makes it yes. Without this test, the team builds foundations for months.

**How far ahead?** Plan only the next few steps in detail. Estimates get reliable after a few steps, not at the start. Say so when the owner asks for a date.

### Get ready: the step brief

"Improve deliveries" isn't an assignment. An agent can't tell a finished step from an experiment that nobody approved. Put this on the design ticket:

| Part | What it says |
| --- | --- |
| Step and value | What gets delivered, and which value it serves |
| May change, must not change | The parts it may touch, and the parts it has to leave alone |
| Constraints | Each one that it comes near, and how it is checked |
| Expected cases | The cases where the rule's answer changes, each with the right answer |
| Release | Who gets it, when it starts, and how to switch it off without a release |
| Measurement | The measure, the window, what it is compared with, and how bad days count |
| Cost | The estimate, in its own units |
| Stop and ask when | A constraint would have to change, new personal data is needed, or the cost runs over |
| Hand back | The change, the test results, and everything that was unclear or assumed |

- **Expected cases come from the rule, not from the code.** The owner writes them, or a separate agent that gets only the rule and the boundary cases. The builder may add tests, but may not edit these. If one agent writes the code and the tests from the same brief, one misreading passes both.
- **Declare the measurement before the release.** Once the figures are in, it is easy to find a reason to leave out an awkward week.
- **Someone who didn't design the step checks its design**, and can reject it. For a step that touches no constraint, this can be a separate agent that gets only the design, the rule and the constraints. A step that touches a constraint waits for a person who can read code. An agent can share the builder's misreading, and it can't answer for a constraint. Ask the owner early who that person is.
- **Tests show that the step does what the plan says.** Only use shows that it helps. You need both.

**Everyone at once, or a group first?** Let the owner choose on purpose:

| | A group first | Everyone at once |
| --- | --- | --- |
| Take it when | It could do harm, a constraint is hard to test in full, or the predicted range includes "worse than now" | The risk is small, one switch turns it off, and people want the benefit now |
| Evidence | Cleaner. The others show the same weeks without the step, though the two groups may differ | Weaker. Earlier weeks differ in more than the step |
| Price | The others wait | Any harm reaches everyone |

If a group would hold only a handful of events, deliver to everyone and compare before with after. Declare the window in advance, and write down that the evidence is weaker.

### Look: every week

1. **What is in measurement?** A released ticket isn't finished. Give it the state "in measurement", with the values that it could move and the date when its window closes. Until then, no other step that could move the same value goes out, unless it has a group of its own. Steps for other values go on. This is the rule that breaks first with several agents. Two of them finish steps for one value in the same week, and nobody can tell the effects apart.
2. **What really went out?** Keep an exposure record: the version, when it really started, who could get it, and the days when it didn't run. A switch can be on while the job behind it fails silently.
3. **What do the people who use it say about the last step?** They catch harm to things that no value measures. Turn each catch into a standing check. Feedback is evidence, not a decision.
4. **Is there a defect?** It doesn't wait for the window to close. Fix it, and write the date in the step's result.
5. **What can still be checked this week?** Take the steps in the owner's order. Hold each one that nobody has time to check, and each one that point 1 rules out.

### When the window closes: read the result

- **Use the procedure on the sheet, unchanged.** Put the effect and the cost next to the estimate.
- **Say which figure you mean.** The rate went from 12% to 9.6%, with a goal of 6%. That is 2.4 points better, 20% lower than before, and 40% of the gap closed. All three are true. "Improved by 40%" misleads. When the start is zero, use the share of the gap.
- **Count the bad days as the rule said.** That figure is the headline. Put the figure without them beside it, because it shows what one failure cost. If a failure spoiled the data itself, name those days and give both figures. Never drop a day silently.
- **Check what else changed.** Look at the mix of cases, the season and the way of counting. An average can move because the mix moved. Compare each kind of case with itself (blocking). When the way of counting changes, run the old and the new one side by side for a while. Name what you can't rule out.
- **Look behind the measure.** Fewer parcels come back, because more customers now move the delivery the evening before. But the vans drive out with gaps, and the cost of each delivery hardly moves. The measure is right, and the sheet is missing a value. Report it. Don't hide it behind the good figure.

### Replan: sort, decide, choose again

Sort each lesson first. Each kind has someone else to act on it:

| Kind | How you know it | Who acts |
| --- | --- | --- |
| Defect | The step didn't do what its plan said | The developer fixes it, before any new value work |
| New need | It did what the plan said, and that wasn't what people needed | The owner decides |
| Missing value | People care about something that isn't on the sheet | The owner adds it, with a measure and its own Past, from the same weeks that the step was compared with. If that figure can't be had, say that it starts unmeasured |
| Invalid measurement | The number doesn't mean what the sheet says | Repair the procedure, and keep the old series |
| Wrong estimate | The step cost more or less than expected | You correct the next estimates |

A defect that is called a need waits in the queue. A need that is called a defect lets a developer decide alone what users may do.

Then the owner decides about the step:

- **Keep** it when it moves its values, keeps the constraints and is worth its upkeep. Say what would make you look again.
- **Revise** it when the direction is right and the design falls short.
- **Narrow** it when it works for some people and not for others. Never narrow it to lose inconvenient figures.
- **Retire** it when its value no longer justifies its cost or risk. Find out who depends on it first.
- **Investigate** when one observation could change one of the other four. A probe has a question, a group, a length and a decision that waits for it. "Get more feedback" isn't a probe.

The new version of the value sheet is a list of changes with reasons. It never replaces the old one. Keep an old measure while it still tells you something. When a new kind of case comes in, let the owner decide how it counts, and give it its own line. Otherwise the old series changes its meaning. Then work out the gap from the current level, and choose again.

**Stop working on a value** when its Goal is reached, when its next step costs more than it is worth, or when nobody would miss it. A value with a reached Goal becomes a guard. Keep measuring it, because a later step can undo the gain without anyone noticing.

### Close: one page for each step

The ticket ends with:

- the value and its levels
- why this step won, and what lost
- what was checked before the release
- who really got it, and since when
- the result, its limits, and the cost next to the estimate
- the lessons, and the decision

An agent that arrives later learns from this page, and from the versions of the value sheet, why the system is as it is.

### When events are few

Each single case moves a rate by one divided by the number of cases. With 25 parcels in the window, that is 4 points, and chance can look like an effect. Then:

- Take a longer window. Fewer steps can be read in a year, and the others wait.
- Choose a measure that says something about every case. A time for each delivery, read by its median (the middle value), tells more than a count of those that crossed a line.
- Write the counts beside the rate. "9 of 25" shows how thin it is, and "36%" hides it.
- Declare the window and the measure in advance. Here, a choice after the fact can prove anything.

### Before you carry a result to another place

Ask four things. Does the cause work there too? Who was in the first result, and who wasn't? How long was it watched? How small a gain would still be worth the work? Then measure it there as a new result.

### With agents instead of people

| Where people did it | What replaces it here |
| --- | --- |
| A week with fixed days for reading, listening, building and releasing | The same activities, at the speed at which people can take in a change and a value can show. Faster building changes neither. People who can learn one changed screen a week can't learn ten |
| Estimates in days of building | Review time, the cost of repairing what the review finds, the measuring, and the owner's hours. These run out first. Cheap building allows more ideas to compare and more probes, not more steps on one value |
| A colleague who writes the expected cases | The owner, or a separate agent that never sees the code |
| A colleague who reviews the design | A separate agent, but only for a step that touches no constraint. For the others, still a person |
| A team that remembers | The link from a figure or a remark to a decision, written down when it happens |
| Talking until two people agree | When two agents report different results for one step, don't take a vote. Ask which measure the decision needs, and read its definition on the value sheet. Both can be right about different measures |

### Next to another method

- **Scrum:** a Sprint can be a step. The Sprint Goal names a value and a level, and the Sprint Review reads the figures.
- **Kanban:** "in measurement" is a state on the board, with its own limit.
- **Extreme Programming, continuous delivery and trunk-based development** make weekly steps safe. Switches make a group first possible.
- **With several teams**, share the values and tie each team's steps to them. Two teams that move one value at once spoil both results.
- **It clashes** with a large specification first, a fixed price with a fixed scope, and rewards for output, such as the number of features or merged changes.

## What changes for the other roles

They have no version of this skill. Copy their rows onto each design ticket. Copy the architect's row onto the design session too, because that's where the architect starts.

| Role | What changes |
| --- | --- |
| Owner | Decides about values, levels and the next step, a few hours a week. Listens to users without having to do what each one asks |
| Architect | Writes goals as values with levels, and constraints as rules with a check. Offers several ideas for a value, not one design. Designs up front what shapes the architecture and what the next step needs. Checks the developer's plan for each step, and can reject it. Someone else checks the architect's own design. Improves the design as the steps go by, because many small changes can make it drift |
| Developer | Builds small changes that can go out one by one, with a switch for each step. Records the events that the values are measured from. Reports the real cost and every assumption |
| Design engineer | Writes the measured events and the switches into the docs patch and the context docs. Without those events, a value can't be read. In the code, looks for four traces: the events, the switches, tests from independent expected results, and changes that are tied to their step |

## Watch for

| Sign | What to do |
| --- | --- |
| Reports count features, closed tickets or merged changes, and show no value | Report each value's current level next to Past and Goal. More output isn't more value |
| Months of analysis before the first step, or a fixed list of all steps | Write the vision, the constraints and the first values. Deliver the first step within weeks |
| "User-friendly", "fast" or "modern" as a value | Ask what someone could then do, how quickly, and how you would time it |
| The measure is easy and beside the point, such as the server's time when a customer waits a day for an answer | Measure what the person goes through |
| "Done" in a test environment, and no exposure record | Count the step when people use it |
| One score for each idea, with no weights written down | Show the costs side by side |
| A value sheet that was written over, or a goal that moved after the result | Write a new version, and keep the old verdict |
| A requirement changed because one user asked | Sort the feedback, then let the owner decide |
| Figures everywhere, and a plan that never changes | Tie each measure to a decision that it could change. Drop the others |
| Measuring collects personal data that nobody needs | Measure in counts. Give the agents only the data that their step needs |

## Done when

A step is done when:

- people use it, and the exposure record says who, since when and on which days not
- its window has closed, and the effect and the cost stand next to the estimate
- every constraint check has passed, and the limits of the evidence are written down
- each lesson has its kind and someone who acts on it
- the owner has decided: keep, revise, narrow, retire or investigate

The method works when a measured result has changed a later decision. If that hasn't happened for months, the project collects figures and doesn't evolve. Tell the owner.

## Then open

- `cache/risk_first/which_one_fits_deciding_what_to_build.md`: the way to find out what to build isn't chosen yet
- `cache/risk_first/iterative_incremental.md`: the needs are well understood, and people want a plan of releases
- `cache/risk_first/spiral.md`: the biggest unknown is technical or project risk
- `cache/risk_first/lean_discovery.md`: the question is whether the product should exist at all
- `cache/phased/hybrid.md`: releases need approval, or part of the work is fixed
- `cache/phased/waterfall.md`: an approved specification has to come first, and late change is very expensive
- `cache/agile/scrum.md` or `cache/agile/kanban.md`: the team needs a way of working around the steps
- `cache/agile/xp.md`, `cache/practices/ci_cd.md` and `cache/practices/trunk_based.md`: weekly steps have to become safe
- `subjects/cut_and_order_the_work.md`: a step is too big and has to be split
- `subjects/forecasts_and_promises.md`: the owner asks for a date
