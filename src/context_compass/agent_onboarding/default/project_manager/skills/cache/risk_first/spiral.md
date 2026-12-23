# Spiral: planning version

Purpose
- Choose the next work by the risk that could ruin the next big commitment, and commit to one bounded cycle at a time.

Use it when
- The next commitment is costly to undo, the options rest on different unknowns, and an affordable trial can still change the choice.
- `dev_cycle` lists Spiral, or the owner asks for risk-driven cycles.
- A surprising rule, an integration or a supplier's terms could prove the design wrong.
- A data move, a switch to a new system or a long contract is coming, and each finding changes what is worth paying for.
- Several parties control the evidence, the money or the operation, and they can say yes or no at set points.

## Don't use it when

Judge by where the risk sits, not by the size of the project. A small team can face a risky migration. A large one can make a routine change.

- **The change is cheap, easy to undo, and has one known route.** Normal delivery with its usual checks is enough.
- **One short trial settles the question, and the same people decide anyway.** Put the trial in the normal work list, keep one decision note, and go on delivering. When the same checks lead to the same decision, take the simpler way. Extra reviews cost time and can delay the benefit.
- **Every possible result leads to the same action.** The trial can't help the decision. Run it only when something else requires it, such as an outside acceptance.
- **No permitted result can arrive before the decision expires.** Defer, or choose an option that keeps the required protections.
- **The needs, the interfaces and the responses to failure are stable and routinely checked.** A planned sequence fits better.
- **The person or the expertise that the question needs is missing.** Get that first, or make the commitment smaller. A meeting that scores risks can't replace it.
- **User feedback keeps changing a feature that is easy to undo.** Ship a small, safe slice and watch it. A long cycle would miss the feedback.
- **The plan must be followed even against bad results.** Obligations can stay fixed in Spiral. The way to meet them has to be free to change.

## Ask first

Ask the owner:

1. **What do we commit to next, and when does it get expensive to undo?** Paying for a stretch of work, choosing an architecture, signing with a supplier and moving live work to a new system are all commitments. If nothing gets expensive to undo, offer a lighter cycle.
2. **What else could you really choose?** Keeping today's way is always on the list. If nothing can be declined, a cycle has nothing to decide.
3. **Which result would make you choose differently?** If there is none, don't run the trial.
4. **What is fixed, and who could change it?** An option that breaks a fixed limit is out before anybody compares details.
5. **What may this cycle cost at most, and when do you need the answer?** This cap has to cover the setup, the work, the independent check and the decision itself.
6. **Who else has to contribute: a supplier, users, support, a privacy contact?** Someone who can't take part before the review is the first problem to solve.

Check the settings:

- **You offer it (`dev_cycle` is `open` or `choose`):** put the plain way beside it. That is incremental delivery, with one capped trial in the work list when a question comes up.
- **`dev_cycle` is `locked` on Spiral, and the change is cheap and easy to undo:** say once that the cycle costs more than it returns. The owner decides.
- **`required_before_code` is `whole`:** ask two things. May a throwaway prototype be built before the design is agreed? In Spiral, trials feed the design. Without prototypes, you are left with calculations, interviews, walkthroughs and written terms. And how much detail counts as designed? Spiral leaves low-risk details open on purpose.
- **`required_before_code` is `none`:** say once that this clashes. The build could start before an architecture is chosen. In Spiral, that choice is a commitment of its own, made on evidence. The owner decides.

Tell the owner what they are choosing:

- The work can turn around before an expensive commitment, not after it.
- A whole cycle can end with a rejected option or a better specification, and no new feature.
- It costs checking, waiting for suppliers and users, and the owner's own time at every review.
- It chooses the work. It doesn't make the system fast, safe or cheap by itself.

## The rules that make it what it is

Six properties hold in every Spiral project. If one is missing, it is another method.

1. **Requirements, operation, design, key code and plan are worked out together.** They can be written at different times, but they have to agree. A new limit in one sends the others back for a check.
2. **Every cycle weighs objectives, alternatives, limits and risks, and ends with a review and a commitment.** The test: the people in it can name a real alternative, and a finding that changed the next step or could have changed it.
3. **Risk sets the effort.** The critical unknown gets attention first, and gets more of it. Stop when more detail would add little to the decision.
4. **Risk sets the detail.** An interface that is hard to reverse gets a precise contract early. The wording of a screen stays open while users still find out what works.
5. **Three anchor points carry the larger commitments.** They are in the table below.
6. **The whole system and its whole life count.** That includes users, the data move, support, maintenance and the result in use.

Much may vary: the length of a cycle, the number of cycles between anchor points, the technique, how formal a review is, and whether separate parts run their own cycles side by side. The drawing of the spiral isn't a fixed sequence. A finding can reopen something that looked settled.

**A cycle review isn't an anchor point.** A cycle review pays for the next piece of work. An anchor point commits to something larger. Several cycles can lie between two of them. One review can decide more than one anchor point, if it has the evidence for each.

| Anchor point | What you commit to | What has to be there |
| --- | --- | --- |
| Life Cycle Objectives (LCO) | It is worth pursuing. Design it further | A business case for the whole service, next to today's way. At least one architecture that can work |
| Life Cycle Architecture (LCA) | This architecture. Build it | One chosen approach. Each major risk is resolved, or a plan names what is left and what will be done about it |
| Initial Operational Capability (IOC) | The first users can start | The working system and its support material, converted data, licenses, readiness tests, the site and its equipment, the supplier's support, and users, operators and maintainers who are ready. How deep you go depends on the risk of this introduction |

At LCO and LCA, lay six things side by side, and check that they agree:

- the operational concept: how people use and run the system on a normal and on a bad day
- the prototype results
- the requirements
- the architecture
- the life-cycle plan
- the feasibility rationale: the argument that this combination meets the need within the cost and the schedule

When one of the six changes, recheck the claims in the others that leaned on it.

## How to run it with this team

Cycles start while the design is still open. Until LCA, your tickets mostly carry trials, agreements and parts of the design. After LCA, you cut the chosen architecture into normal pieces, and open a cycle only for the next expensive choice.

### Plan: one decision, and the cheapest trial that could change it

1. **Name the decision.** Keep four questions apart, because each needs its own evidence. Could this work? Shall we build it this way? Are we ready to let people use it? Did it help?
2. **Write a decision brief on the design ticket.** It holds:
   - the result sought, and the normal and difficult conditions that it has to hold in
   - the hard limits
   - today's way, and what keeping it costs
   - each option, the case for it, and what would take it out. Deferring is an option too
   - the decision, who makes it, the cap and the date
   - the later decisions that this cycle doesn't settle
3. **Remove what can't work.** Check the hard limits before you compare details. Sometimes a calculation is enough. A sorter that handles 30 parcels a minute moves at most 300 in ten minutes. If 500 have to go, that option is out without a trial.
4. **Write each risk so that someone can act on it.** "Report cards" is an area. "On the last day of term, making 900 report cards could lock out teachers who are still entering grades" is a risk. Add the decision that it could change, how bad and how likely it is, how sure you are, who looks after it, and the last useful date. Write "unknown" when there is no basis for a number. Keep all of them in one risk register.
5. **Order the risks by what can change the next decision, not by severity alone.**
   - Don't rank a hard limit. It decides who may take part. An option that was seen to break it is out, however small the estimated chance was.
   - Some assumptions are shared by several options. Check those early, and only once.
   - The gravest risk may have no affordable trial before the date. Then narrow, defer or stop.
   - Keep the lower risks where the next decider will see them.
6. **Pick the trial that fits the question.** A trial is any check that can change the decision. It doesn't have to be code.
   - Can people work with it? Let real users try a prototype, or ask them what they would do after a refusal.
   - What will the supplier really do? Read the written terms. Don't simulate them. A stand-in assumes the very thing that is in doubt.
   - Do two jobs get in each other's way? Measure both at the same time, under the same load.
   - Is the main risk coordination, or an interface between parts? Specify the interface and check it. Then build in increments.
7. **Price the whole trial.** Count the setup, the work, the check, the wait and the decision. It breaks even when the chance of the problem equals `cost of the trial / (rework it saves x share of the cases it catches)`. A 10-hour trial that could save 50 hours breaks even at one in five. If it catches only half of the cases, it breaks even at two in five. That is a threshold, not the real chance. Once the rework can't be avoided anymore, it saves nothing. Never use this sum to drop a mandatory protection.

### Get ready: write the trial down before it runs

Rules that are written after the result tend to fit the result. So put this on the ticket first:

- the question, and the decision that waits for it
- the versions to try, each with the same starting state, the same load and the same resources
- inputs that contain the risky condition, and the awkward cases, such as a conflict or a refusal
- a control, which is the same run without the thing that you are testing. It isn't today's way. A good result against the control doesn't prove that people will be better off than today
- the expected results, written from the rule and the inputs by an agent that isn't building the trial
- the limits for a pass, with every attempt accounted for, including the lost ones
- what counts as a valid miss: a limit that breaks under the right conditions
- what makes the run inconclusive: a missing input, a different setup, an incomplete observation
- the data limits. Use made-up records and a receiving end that reaches no real person. A more realistic test is no reason to use data that isn't permitted. If the trial could still touch real people, close that off before you look at any other risk
- the cap, the point to stop, and what to hand back
- what the prototype may be used for, with the note that it isn't product code

Before you hand it out:

- Make sure that the checker and the decider are free before the date. Reserve their time inside the cap.
- Let the architect check the trial plan. Would this result really confirm or break the claim in the design?
- Refuse an extra experiment in a full cap. It replaces something by an explicit decision, or it waits for a new yes.
- Plan no patch for a throwaway trial. It doesn't change what the product does. What goes into the product later is a normal piece, with its own plan, patch and tests.

### Look: judge each claim, then decide

While a trial runs, find what is stuck:

- **The checker isn't there.** Give the check to another agent that didn't build the trial, or hold the decision that depends on it.
- **An outside answer or a key input won't come before the date.** Defer, and mark the claim as blocked. Nobody knows yet whether the idea works.
- **The time that is left can't buy a valid result.** Stop. Keep every valid miss that the trial has already shown.

When the results are in, ask:

- **Was the risky condition in the run?** A clean demo without it answers another question. More of the same demo doesn't help.
- **Who saw the effect?** The sender's log says "sent". Only the receiving end shows what arrived.
- **Was it counted one by one?** One duplicate and one missing item add up to a correct total.
- **Was it one run?** One run can prove a failure under those conditions. It can't say how often the failure happens. If the decision depends on that, plan several realistic runs from the same starting state, in a varied order.

Then mark each claim:

| Mark | What it means | What follows |
| --- | --- | --- |
| Supported | It held under the tested conditions | Write the conditions next to it |
| Contradicted | A valid miss | The option is out on that limit. Keep the result |
| Inconclusive | The run can't answer the question | Repair it within the cap, or report the gap. The option isn't rejected. Keep any valid miss that is in the run |
| Not tested | The trial never touched it | It stays open in the risk register |
| Blocked | A person, a permission or a resource is missing | Solve that. It says nothing about whether the idea works |

Then bring the owner the evidence, the risk in plain words, the price of the next step, and one of five decisions:

| Decision | When it fits |
| --- | --- |
| Advance | The next commitment is justified under stated conditions, and the people it needs can really deliver |
| Narrow | A smaller scope is still useful, and keeps the protections that apply to it |
| Redirect | Another option or another question now decides more |
| Hold | One named gap or break prevents the commitment. Write down exactly what reopens it. Work that doesn't depend on it can go on, with its own reason and scope |
| Defer or stop | Nothing worthwhile is left to do within the limits, or it waits for a real change. Keep the finding behind it |

Write the decision next to the evidence, with its scope, its resources, its end point and what reopens it.

### Replan: let the evidence change the order

- **Rank again after every review.** Keep the old order and the reason for the change. Show severity and order as two things. A trial shows that grading stays fast while report cards are made, but nobody has stopped that job halfway. So speed moves down and recovery moves up, although both are as serious as before.
- **Let the kind of work change.** A load trial can lead to a recovery rehearsal, then to a supplier agreement, then to a plan for who is on duty.
- **Get a new yes for each cycle, with its own cap.** What is spent is gone. It is no reason to go on.
- **All options broke the limit:** hold them all and keep today's way. Buy the next question only if its answer can change the choice, such as where the time was lost.
- **A claim in the design changed:** ask the architect which requirements, design entries, supplier terms and plans leaned on it.
- **The design changed after a pass:** the old result stays true for what was tested. Say what carries over, and rerun what depends on the new behavior.
- **The question is settled:** leave the heavy cycle. Build increments on the known design until the next expensive choice.
- **Separate parts run their own cycles:** plan a review where their decisions meet.

### Close: leave a record that a new agent can use

A cycle closes with a decision, not with a passed test. The ticket holds:

- the exact version, the settings and the inputs that were tested
- the valid results, including the bad ones, and the incomplete observations marked as incomplete
- what was spent, and what is still reserved for the check or the decision
- the decision, its scope and what reopens it
- the next action that is allowed, and who has to say yes to it

An agent that takes over finds these records first. When a confirmation is missing, it doesn't simply repeat the outside action. The first one may have worked.

Retire every prototype that has answered its question. Temporary versions that stay turn into parallel implementations.

### The larger commitments

- **Before LCO**, cycles pay for narrow questions. None of them approves the project. The business case covers the whole first release, not only the part that was tested. It says what people get, what it costs to build and to run, who covers it, and the way back if a condition fails. This is the first point with a cost and a schedule for the whole.
- **Before LCA**, test the risky conditions together, such as a recovery in the busiest hour. Two separate passes don't prove the combination. Check the protections again on the joined system, because shortcuts from prototypes slip in. Get the supplier's terms agreed, not assumed. Each risk that is left gets a trigger, an action, someone who looks after it, and the means to act.
- **Before IOC**, let the real users and operators rehearse, including an interrupted switch. Agree who can stop it, who recovers, and which system holds the truth at each moment. A rollback brings back the code. It doesn't take back messages that were sent.
- **A hold at an anchor point is a normal result.** Keep the reasons, and come back with the missing evidence.

### After launch

- Check whether it helped. Use a defined group of people, a defined period, and the same way of counting as before.
- Repair an incident through the normal incident process. A later cycle can ask how to make it rarer or cheaper.
- Open a new cycle for a changed promise, a changed supplier contract, a real change in load or an expensive maintenance choice. Small changes that are easy to undo follow the normal workflow.

### With agents instead of people

| Where people did it | What replaces it here |
| --- | --- |
| A review meeting | A written review on the ticket. It needs everyone whose yes the next plan depends on |
| A cap in working hours | A cap on what runs out: checking, the owner's time, money, outside answers and the date. Agents may draft cheaply, but that moves the cost to checking |
| A colleague who checks | An agent that didn't build it, and that can open the raw records or repeat the decisive check. Agents that agree aren't proof, because drafts from the same input share its blind spot. Their agreement can't replace a missing record, or a check that a person has to do. If an agent checked its own work, write "self-review" |
| A person who remembers | The closing record on the ticket |
| Several people at work | One runnable trial at a time, until its evidence is checked. Text work, such as questions for a supplier, can go beside it when it helps that check |
| Someone's promise | Still a person. An agent can't fund work, accept a risk, change how personal data is handled, allow a release, or promise something for a supplier or for support |

### Next to another method

- **Scrum** can carry the rhythm, with a trial as bounded work inside a Sprint. A prototype counts as an Increment only if it is usable and meets the Definition of Done.
- **A V-model or a fixed contract** fits the stable obligations that need a trace from requirement to evidence. Agree who can change the plan, and who can change what users get.
- **With several teams**, each team decides its routine changes. A shared interface or a migration gets one case, built from every service and its real consumers. If old and new versions can meet, test them together. A part that passes alone doesn't settle the joint decision.
- **If the owner says WinWin Spiral:** it adds an explicit negotiation. Everyone who has to commit says what they need to call it a success. Then they agree on objectives, limits and options that fit together.
- **If the owner says Rational Unified Process (RUP):** it ties the ends of its phases to the three anchor points.

## What changes for the other roles

They have no version of this skill. Copy their rows onto each design ticket. Copy the architect's row onto the design session too, because that's where the architect starts.

| Role | What changes |
| --- | --- |
| Architect | Brings at least two real options, and says what would take each one out. Says which claims in the design rest on the open risk. Details the interface that is hard to reverse, and leaves open what is easy to change. Keeps requirements, operation, design and plan in agreement. Treats the architecture as chosen only at LCA |
| Developer | Builds trials, often two versions under the same conditions. Records misses and costs as carefully as passes. A rejected option is a finished ticket. Marks every prototype with its permitted use |
| Design engineer | Keeps two things apart: what the design promises, and which version with which settings was seen in use. Looks for prototype code that real users now depend on, and for a stand-in that accepts what the real supplier never promised |
| Owner | Says yes or no at every review, and makes the larger commitments at the anchor points. Names the people who can speak for users, support and suppliers |

## Watch for

To see whether a project really does this, take the last real investment. Walk back to the evidence, the alternative that could have won, the highest risk that is left, and the next decision. Meeting names and round diagrams prove nothing.

| Sign | First repair |
| --- | --- |
| Every cycle runs the same documents in the same order, and an unproven supplier term is treated as fixed. Small waterfalls are fine when the risks call for them, but not on an open assumption | Find the requirement and the design decision that depend on the unknown. Bring those who own them into one decision. Check the deciding condition before more is built |
| The risk register is long, and the same features get built whatever the trials show | Ask which result would reverse the next commitment. Change the plan on that, or go back to incremental delivery if the question is settled |
| Prototype code is about to serve real users, and its assumptions aren't in the design | Mark what it may be used for. Check the real interface and the answers to the risks before the architecture is chosen |
| Every test input takes the easy path | Write independent expected results, replay an awkward case, and keep each bad result with its conditions |
| A readiness list says "trained", with no name in the release window | Let users and operators rehearse a recovery. Bring real cover to the decision |
| Screens are specified in detail while the risky interface is vague | Move the detail to what would go wrong |
| Each review asks for one more familiar experiment, and nobody can say what would end it | Write the smallest useful question, a cap and a stopping result. If nothing in the time left could change the answer, decide or stop |
| The budget for one cycle gets quoted as approval of the architecture | Say what was decided: the next piece of work, and nothing larger |

## Done when

A cycle is done when:

- its question is answered, or it is clear that the cap can't answer it
- every claim has a mark, with the conditions it was tested under
- the owner has made one of the five decisions, and what reopens it is written down
- the risk register has its new order, with the reason
- an agent that knows nothing about it could go on from the ticket

The effort is done when the first users work with the system and the result in use has been checked. It is also done when the idea behind it proved wrong, or when no worthwhile next step is left within the limits.

## Then open

- `cache/risk_first/which_one_fits_large_uncertain_efforts.md`: the cycle isn't chosen yet
- `cache/risk_first/iterative_incremental.md`: one capped trial inside normal delivery is enough, or the question is settled
- `cache/risk_first/evolutionary.md`: the biggest unknown is what helps people, not what could fail
- `cache/risk/risk_driven.md`: the question is how much design each part needs
- `cache/phased/hybrid.md`: some obligations need fixed approvals, and the rest can move
- `cache/phased/v_model.md`: stable obligations need a trace from requirement to evidence
- `cache/phased/waterfall.md`: the needs, the interfaces and the failure responses are stable and known
- `cache/agile/scrum.md`: the team needs a rhythm around the trials
- `subjects/cut_and_order_the_work.md`: LCA is reached, and the build has to be cut
