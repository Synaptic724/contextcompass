# Quality attribute scenarios: design version

Purpose
- Turn a goal such as "fast" or "reliable" into a statement that can rule out a design on paper and fail a test later.

Use it when
- Several people have a say in the goals, or the ranking is hard.
- A quality goal decides the design, and nobody can say which result would count as a failure.
- People read the same word differently. To one person "reliable" means that nothing gets lost. To another it means that the system is never down.
- Two goals pull against each other, and the owner has to see the conflict before choosing.
- A law or a contract sets a quality, and somebody will have to show that it holds.
- The system depends on an outside system that can fail.
- Something went wrong, and no written goal covered it.

## Don't use it when

- One owner decides, and there are only a few goals. `subjects/goals_that_can_be_checked.md` is enough. When nothing is disputed either, and nothing outside the team depends on them, a plain list of requirements does the job.
- It is a throwaway prototype, or a tool that somebody builds for themselves.
- The quality belongs to one feature, and no design choice depends on it. Put an acceptance criterion on that feature. Come back when the quality cuts across features, as availability and privacy do.
- It is a constraint, such as "card numbers never enter our system". That decision is already made. The design respects it and doesn't trade it against anything. Write it down with what is fixed. It can still get a check.
- The rule is mechanical, such as "this part never imports that one". A check in the build is enough, if everybody agrees on what it protects.
- The system already runs, and the only question is how well. Set a service level objective (SLO), which is a target for a live service. An SLO can't describe a change to the design, so come back when one is open.

Too little time is no reason to skip it. Use the smallest version: write the five scenarios that you fear most, in six parts with measures. The owner ranks their importance. Each one gets a check.

## Ask first

Ask for a story: "Who does what, when, and what should happen then?" Fill in the six parts yourself, and read them back.

| Ask the owner | What the answer gives you |
| --- | --- |
| What are your goals, the most important one first? | The reason for every scenario |
| What would you see if it failed? | The response and its measure. If nobody can say, the goal isn't ready |
| Never, almost always, or usually? | "Never" or "every" needs a limit on every event. "Almost always" needs a share of good events, such as 99%. "Usually" needs a percentile, such as 95% within 2 seconds |
| Would 10 seconds do? 5? 2? Would you notice the difference at half a second? | A number, boxed in from both sides: above it is too slow, and below it nobody gains. Ask what it protects, and write that down too |
| Does it also have to hold at the busiest hour? With the outside system down? During a release? While the system catches up afterward? | The environments. Each one that matters gets its own scenario |
| Which cases don't count? | The exclusions, agreed before anybody measures |
| Is this change agreed, or only possible? | Agreed: it is ranked with the rest. Only possible: it stays in a separate list, without a rank |
| Who else is hurt when this goes wrong? | More people to ask. If you can't reach them, record the gap. Not hearing from somebody says nothing about what they need |

## What it costs

- Time from the owner and from the people who live with the system. A workshop takes 2 to 3 hours for a simple system and up to 2 days for a complex one.
- A slower start, because the design waits for the scenarios that drive it.
- Upkeep. Measures have to stay current, and checks have to keep working.
- False precision. The form asks for a number, and a number that was made up to fill it looks like a requirement. When it is a guess, write that it is one. Revise it when a measurement shows that it was wrong.
- All of this for nothing, if nobody builds the checks. A plain list would have done as much.

It clashes with two ways of working. "We'll find out in production" leaves nothing to choose a design by. A contract that freezes every number turns each change into a negotiation, and tempts people to bend the conditions afterward.

## How it shapes the parts

- **The artifact is the part that has to respond.** It can be the whole system while the parts aren't known yet. Name the part and not the mechanism: "the loading system", not "the lock". A mechanism there decides the design before anybody has seen the options.
- **The stimulus shows what to design for.** "At the same moment" is what makes somebody think of a race. On a quiet test system two requests rarely arrive together, so a weak design looks fine there.
- **The measure rules candidates out.** Give each candidate a row, and each measure of a driving scenario (one at the top of the ranking) a column. A candidate that fails one is rejected. One that is only at risk can stay as a fallback.
- **Two measures make a tradeoff visible.** "Every look at an address is recorded" and "the route list opens within 2 seconds" meet in the same part, because every recorded look adds a write. "Secure and fast" would have hidden that.
- **One property often carries a whole measure.** When "zero parcels on two vans" rests on one rule in the database, that rule goes into the design entry as something that must stay true. A check in the calling code can't stand in for it, and a second store would escape it.
- **Nobody has promised what no scenario names.** A scenario for normal operation says nothing about the morning after a failed import.

## Rules

1. **Write all six parts, and never leave out the environment.** Without it, a scenario quietly assumes that everything works. That is how failure cases go missing.
2. **Write a measure that can fail.** Somebody must be able to say which observation would break it. Otherwise it is an adjective in a table.
3. **Put one event and one promise in each scenario.** With two events, write two scenarios, or make one event the environment. A deadline and an order of events are two promises: "the answer shows within 2 seconds" and "'Paid' shows only after the payment is saved". Keep such a pair together, because each can be met by breaking the other. A page that answers at once can answer wrongly. A page that never answers never shows a false "Paid". When a reply gets lost, the page has to say that it doesn't know the outcome.
4. **Every measure has an owner, who alone may change it.** That is the owner of the software, or somebody the owner names. It is not whoever causes the event. You may propose a number, but you never set one. Without an owner, a wrong measure can't be changed and a right one can't be defended.
5. **Decide which events count before anybody measures.** Afterward, every bad result looks like an "unusual condition".
6. **A missing record is never a pass.** It is unknown. Counting it as good makes the system look better the less it records.
7. **A result covers its own environment and no other.** A quiet Saturday is no evidence for Monday morning. Never widen an environment after the results are in. If the owner wants the wider promise, record it as a change.
8. **Two people rank.** The owner ranks importance, and you rank risk. If you rank both, you have set the owner's priorities. If the owner ranks both, the technical risk is a guess.
9. **Every scenario that drives the design has a check, or a written reason why it has none yet.** Naming a weak spot doesn't protect it.
10. **The scenario comes first, and the name of the quality second.** "Reliability: high" can't be tested, whatever standard the name comes from. Don't argue about which quality a scenario belongs to. One that fits no standard name, such as a scenario about releases, is still valid.

What may vary: the form (a table or a sentence), the number of scenarios, the names of the qualities, the ranking scale, and whether a workshop, a tree or both gave the ranks.

How to read a result when records are missing:

| Measure | Pass | Fail | Anything else |
| --- | --- | --- | --- |
| A share, such as 99% | It holds even if every unknown was bad | It breaks even if every unknown was good | Can't tell |
| A percentile, such as 95% within 2 seconds | It holds even if every request without a time never finished | It breaks even if each of them was instant | Can't tell |
| "Never" or "every" | No failure and no unknown | One failure | Can't tell |

For example, the goal is 99% on time. Of 1,000 deliveries that count, 985 were on time, 5 were late and 10 have no record. The result lies between 98.5% and 99.5%, so nobody can tell. Leaving out the ten gives 99.5%, a pass that nobody earned. The next step is to find out what happened to the ten.

## Steps

**Collect**

1. Write down the owner's goals in the owner's order. Small teams skip this most often, and it is what ties each scenario to a reason.
2. Collect scenarios for each goal, one sentence each: the event, the conditions and the result. Cover three kinds:
   - **Use case scenarios:** everyday use, also with something down, and routine events such as a release.
   - **Growth scenarios:** changes that people expect.
   - **Exploratory scenarios:** extreme changes that nobody expects, to find out where the design breaks. They are probes and not promises. Record what you find as a risk or a non-risk, so that nobody takes it for a decision later.
3. Look for what is missing:
   - Each outside system going down, and coming back. Recovery is an environment of its own, and its clock starts when the failure ends.
   - Each import or batch that fails. Also each one that ends without an error but loads wrong data. That is the most dangerous kind, because nothing complains.
   - Each failure that has already happened. Was its scenario missing, written but never built, or built but never checked?
   - The standard quality names, as a checklist at the end and never as the starting point: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility and safety. Ask of each: "Did we miss one here?" Don't write a scenario just to fill a name. Write down which names you left out on purpose, and why. Check the names in ISO/IEC 25010:2023 itself before you claim conformance with it.
4. Merge two scenarios only if the people who proposed them agree. "The list opens at once" and "the page answers quickly" sound alike. With a different source, part or environment they are two promises.

**Write**

5. Write the four or five that the owner cares about most in six parts. Leave the others as sentences until the ranking puts them among those that drive the design.

| Part | What it says | Weak, and why |
| --- | --- | --- |
| Source of stimulus | Who or what causes the event, so exactly that a tester could play it | "A user". A loader at the belt and a customer at home behave differently |
| Stimulus | One event: a request, a failure, an attack, a clock tick, or somebody asking for a change | "The network drops while a loader scans". Those are two events |
| Environment | The state of the system at that moment: normal, peak, something down, starting up, during a release | Left empty. Then it assumes that everything works |
| Artifact | The part that has to respond, or the whole system. For a change: the code, configuration or documents that must change | "The queue". That is a mechanism |
| Response | What somebody can see happen | "The system tries to save the scan". Trying can't fail |
| Response measure | How the response is judged | "Fast". Nobody can say what would break it |

6. Complete the measure.

| The measure says | For example |
| --- | --- |
| What quantity | A time, a count, a share, an amount of work, a number of parts that change |
| From where to where | From the beep of the scanner until the van number shows |
| Over which events | Every parcel that arrives before 5:30. Later ones don't count |
| Every event, or most | Zero, 99%, or 95% within 2 seconds. An average is almost never right for a promise to a person, because it hides the people who waited |
| Over what period | Each event, each day or each calendar month |
| What a missing record means | Unknown, never good |

   - Start and stop the clock where the person feels it. If you can't, write down the gap, such as "counts the hand-over to the message provider, not the arrival on the phone". Then it is a known gap and not a surprise.
   - If the clock starts on one machine and stops on another, the result is only as good as the agreement between their clocks. Use one clock, or state a margin.
   - For a change, prefer a measure that can be checked in the code: "by configuration, with no code change", or "no part changes except routing and billing". An amount of work is hard to check honestly, because nobody can do the same change twice. If you use one, write down the estimate before and the real effort after.
   - Keep three things apart. The measure is what its owner requires. An observation is what happened once, in one environment. An SLO is the target for running the live system, and is often tighter to leave room to react.

**Rank**

7. Build a **utility tree**: "utility" at the root, then the qualities, then what each quality means here, and the scenarios as leaves. It runs from the goals down. Compare it with what people told you, which runs the other way. The tree is good at what insiders know, and people's stories at what outsiders need. If only one of them has a scenario that drives the design, that is an important find.
8. Rank every leaf twice, as High, Medium or Low, with a reason.

| Rank | Importance: ask the owner | Risk: ask yourself |
| --- | --- | --- |
| H | If this failed in the first month, would you stop using the system, or face a legal, safety or money problem? | Do we know no design that clearly meets the measure? Or does meeting it touch every writer of some data, or depend on an outside system that nobody here understands yet? |
| M | Would you want it fixed in the next release or two, and keep using the system until then? | Can we name designs that should work, but haven't used them here or at this load, or don't know what they cost another scenario? |
| L | Would you note it and live with it for now? | Have we met a measure like this before, with a known design, inside one or two parts? |

   Use these questions or your own, but write them down. Otherwise "High" means something else for every scenario.

9. Work outward from the top. A rank is written as (importance, risk).
   - (H, H) first, then (H, M) and (M, H). These drive the design.
   - Then (H, L), (M, M) and (L, H). Then (M, L) and (L, M). Then (L, L).
   - Within a group, you decide and write down why. An (L, H) can go before an (H, L) when its risk could overturn decisions that are already made. An (H, L) is often settled in passing, because a design that you know already meets it.
   - A growth scenario gets a rank once the owner agrees that the change will come, or that the system must be ready for it. Before that, a rank would spend design effort on a future that nobody chose.

**Design, agree and check**

10. Compare the candidates against the measures of the driving scenarios.
11. Record what you learn about each scenario: risks, non-risks with their assumptions, sensitivity points (a property that one response depends on) and tradeoff points (a property that two or more qualities depend on).
12. Get the owner's agreement on the measures, the ranks and the tradeoffs before there is code for them. They are business decisions, and no developer should have to make them alone.
13. Settle the check for each driving scenario with the developer.

**With a group: the Quality Attribute Workshop (QAW)**

It comes early, before the design is complete, with 5 to 30 stakeholders, a lead, and a scribe who writes everything down. It has eight steps:

1. **Introductions:** explain the method, and have everybody say how they relate to the system.
2. **Business presentation:** the goals, the main functions and the constraints, from the business side.
3. **Architectural plan:** the technical plans as they stand.
4. **Architectural drivers:** the lead and the scribe propose a list of what shapes the design, and the group corrects it.
5. **Brainstorming:** one scenario from each person in turn, at least two rounds, covering all three kinds and every driver.
6. **Consolidation:** merge, but only where the proposers agree.
7. **Prioritization:** each person gets votes for 30% of the merged list, casts them in two rounds, and may put several on one scenario.
8. **Refinement:** the top four or five in six parts, with the goal that they serve and the open questions. Time usually runs out here, so start at the top.

Votes show how much the people in the room care. They don't show risk, they aren't a measure, and they say nothing about people who weren't there.

**When you inherit code or a weak set of goals**

- Follow the numbers. Pass marks in tests, alarm thresholds, timeouts, retry limits and recorded decisions should each lead back to a scenario. A number that nobody can explain is a question for the owner.
- Repair in this order: the measures of the driving scenarios, their checks, their owners, the missing environments for failure and recovery, then the rest by rank. A driving scenario without a check is the most likely place for the next incident.

## What to write in the design

- **HLD:** the goals, the utility tree with ranks and reasons, the driving scenarios in full, and the candidates against their measures. Each decision names the scenario that it serves and the tradeoff that it accepts.
- **SDD:** the scenarios whose artifact is that part.
- **Design entry:** what must stay true so that the measure holds, and the name of the scenario. Its stimulus, environment, measure and the owner of the measure stand beside the check, in `tests_components_design.md`. A scenario for the whole system goes under "What holds everywhere" in `src_architecture_design.md`. Developers plan against those, not against the HLD. The project manager copies the name to the design ticket.

Write each driving scenario like this. A summary may leave parts out. The full record may not, because two readers have to check the same thing.

```text
Scenario: <name>
Goal it serves: <in the owner's words>
Source / Stimulus / Environment / Artifact / Response / Response measure: ...
Doesn't count: ...            Missing records: unknown
Owner of the measure: ...     Why this number: ...
Rank: (importance, risk), because ...
Check: <test, alarm or review>, when it runs, who keeps it
Findings: <risks, non-risks, sensitivity points, tradeoff points>
Questions and known gaps: ...
Versions: <date, what changed, why, who agreed>
```

Keep a **check map** in the tests design docs, with one row for each scenario: the scenario, the check, when it runs, and who keeps it.

- The event can be recreated in a test environment: an automated test on every change.
- It shows only in the live system over time: an alarm, or monitoring against a target.
- It is a growth scenario: a review when the change happens. Effort, scope and "no code change" can be judged only then.
- It is a "never": two checks. A test recreates the event, and a regular scan of the live data finds a break however it got in.
- The row is empty: that is a risk, and somebody has to close it. So the scenario isn't built yet, and stays in the design patch, because the project manager plans from there.

A check with a pass mark, which anybody can repeat with the same answer, is called a fitness function. Give each one the name of its scenario and of the owner of the measure. Without them, a failing test is a nuisance that somebody switches off. With them, it is a broken promise to a person.

What the others do with it:

- The developer turns each measure into a test or an alarm.
- The design engineer looks for a check for every goal in the test design docs.
- The project manager treats a goal without a check as open work.

Change a scenario only through a record: what changed, why, who agreed, and from when. Keep the earlier version, and judge earlier results by it. When the event can no longer happen, or the owner of the measure withdraws it, retire the scenario with the reason. Don't delete it, or somebody will add it again.

Look at the scenarios again when a goal changes, an expected change becomes real, an incident shows a gap, a measurement shows that a guess was wrong, an outside system changes, or somebody else takes over the measures.

## What to look for in a plan

- It names the scenarios that it touches, and it brings a check for each one that drives the design.
- **The test recreates the stimulus.** If the scenario says "at the same moment", a test with one request at a time passes forever. If the promise rests on a database rule, the test runs against the real database engine.
- **The mechanism that carries the measure ships with this piece.** "A check in the code now, the database rule later" leaves the promise open, and nothing shows that it is missing.
- Missing records end as "can't tell". That includes the night when a nightly check didn't run.
- Times are taken where the person feels them. A time taken inside the server leaves out the connection.
- Every test and alarm has a pass mark. A load test that only reports numbers checks nothing.
- Timeouts, retries and limits name the scenario that they serve. Changing one of these numbers touches somebody's promise.
- **A plan that relaxes a number, narrows an environment or drops events from the count changes the goal.** Stop there. The owner of the measure agrees first, and the change is recorded.
- When a developer proves that a measure can't be met, the scenario did its job. Change the design, or take the proof to the owner of the measure. Nobody else relaxes it.

## Watch for

| What you see | What to do |
| --- | --- |
| "Fast", "user-friendly" or "highly available" as a measure | Box the owner in with concrete values |
| "On average", where somebody was promised "never" or "usually" | Use a limit, a share or a percentile |
| Only normal operation appears | Add the peak, each outside failure and the recovery |
| A deadline and an order of events, joined with "and" | Split them, and keep the two scenarios together |
| Everything is (H, H), or more than five or six are at the top | Ask what the owner would give up first. If all of them really stay at the top, tell the owner that this is a risk to the project |
| Few votes for something that nobody knows how to build | Rank its risk yourself. Votes show only importance |
| One scenario in a branch, and "that quality is handled" | The tree is a plan for where to spend effort. It doesn't prove that everything is covered |
| A local label that means something else in the standard | Write the standard name beside it. "Integrity" in ISO/IEC 25010 is about access and change without permission. "Never on two vans" is functional correctness |
| You filled in a number so that the table was complete | Mark it as a proposal, and get the number from the owner of the measure |
| A scenario for every quality name, and no ranks | Forty that nobody ranked are worse than ten that somebody did. Only ranked scenarios with owners go into the tree |
| A failing check passes again, and only its number or its environment changed | Refuse it. Fix the system, or have the owner of the measure change the scenario first |
| A good result from another environment, offered as proof | Record it as an observation about that environment |

## Example

The owner of a parcel service says: "Loading has to be fast and reliable."

Three people read that in three ways. The depot manager wants no parcel on two vans. A loader wants an answer at the scanner at once. A driver wants no scan lost when the network drops. Each reading leads to a different design, so each becomes a scenario. The first one:

| Part | One parcel, two vans |
| --- | --- |
| Source of stimulus | A loader with a scanner, and a dispatcher at a screen |
| Stimulus | Both assign the same parcel to different vans at the same moment |
| Environment | Normal operation, at the 6:00 loading peak |
| Artifact | The loading system |
| Response | One assignment is saved. The other person sees which van has the parcel |
| Response measure | Zero parcels assigned to two vans |
| Owner of the measure | The depot manager |
| Why this number | Each such parcel sends a driver to a door with nothing to hand over |
| Rank | (H, H). It is the depot's costliest mistake, and every path that assigns a parcel has to obey |

The loader's "at once" becomes a second scenario: 95% of the answers show at the scanner within 1 second, each morning. Three seconds were too long, because the belt keeps moving. Half a second made no difference.

| Candidate | Zero parcels on two vans | 95% within 1 second at 6:00 | Verdict |
| --- | --- | --- | --- |
| Look the parcel up, then save, in two steps | Fails. Two requests can both pass the look-up before either one saves | Passes | Rejected |
| Save in one transaction, with a database rule that refuses a second van | Passes. The database refuses the second one | Passes. It is one round trip | Chosen |
| One queue that handles each assignment in turn | Passes | At risk, because the loader waits for the queue | Fallback |

The design entry says: "The database itself refuses a second van for a parcel, whoever writes."

Then a plan arrives: "A check in the code first, the database rule in a later release." Send it back, because the whole measure rests on that rule. The checks are a test that assigns one parcel twice at the same moment, many times, against the real database engine, and a nightly scan for parcels with two vans. A night without a scan is "can't tell".

## Done when

- Every driving scenario has six parts, a measure that can fail, an owner, a reason for its number, and a rank from two people.
- Every one of them has a check, or a written reason why it has none yet.
- The peak, each outside failure, the recovery and the release have a scenario, or a note that says why not.
- The quality names that you left out are written down, with the reason.
- The chosen design passes the measures of the driving scenarios on paper, and the rejected candidates say which measure they failed.
- The owner has agreed to the measures, the ranks and the tradeoffs.

## Then open

- `cache/risk/attribute_driven.md` to design step by step from the driving scenarios, if the project's `risk` setting allows it.
- `cache/judging/evolutionary_architecture.md` to turn measures into checks that run on every change.
- `cache/judging/atam.md` when several goals pull against each other in a design that will be expensive to change.
- `cache/judging/which_one_fits_evaluating_an_architecture.md` when you don't know how much evaluation the decision needs.
- `subjects/what_happens_when_it_fails.md` for the failure and recovery scenarios.
- `subjects/record_a_decision.md` when a decision serves one scenario at the cost of another.
