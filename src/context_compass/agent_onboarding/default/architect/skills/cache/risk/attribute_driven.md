# Attribute-driven design: design version

Purpose
- Turn ranked and measured goals into a structure, one round at a time, so that every part and every mechanism can say which goal it is there for.

Use it when
- Several quality goals pull on the same structure, and a good choice for one could break another.
- A choice will be expensive to undo once code depends on it: the data store, the deployment, the links to other systems, the security boundaries.
- Several developers have to agree on interfaces and shared data before they build.
- A law or a contract has to be shown to hold on every path.
- Someone proposes a structure or a product, and nobody can say which need it serves.
- The owner asks for attribute-driven design (ADD), or the `risk` setting locks it.

## Don't use it when

- One quality goal matters, and the usual structure for this kind of system meets it. A one-page sketch, a few measured goals and good tests get you there with less work.
- The choice stays inside one part and is cheap to change. Leave it to the developer.
- One open fact decides the choice. Find that out first, with the smallest check that settles it.
- One structure already meets all of the top goals. Check the evidence, and go on building.
- The question is pure exploration. A quick prototype answers it faster.
- The system is short-lived, such as a one-off tool.
- Nobody will keep the record current. A record that nobody updates misleads people.
- A change alters no goal and breaks no recorded decision. It needs no design work.

For a small system of a familiar kind, use it lightly: a few short rounds, a record of a few pages, and goals that turn into build checks. If ADD is locked and fits badly, say so once, with the reason. The owner decides.

## Ask first

A **driver** is anything that shapes the structure. There are five kinds, and the kind decides how you design for it. So sort every answer.

| Driver | What it is | Ask | Watch out |
| --- | --- | --- | --- |
| **Design purpose** | Why you design now, and the business goals in order | "Is this for an estimate, for a prototype to learn from, or for building?" | It decides how much design you need and what comes out. Agree on it first |
| **Quality attributes** | How well the system has to do something | "What must never happen? What has to keep working when something fails?" | "Fast" and "secure" are labels. The goal is a scenario with a measure |
| **Primary functionality** | The few uses that are critical to the business, hard to build, or run through many parts | "Which uses carry the business goals?" | About one use in ten, and more in a small first release |
| **Constraints** | Decisions that you can't change: a law, a system that exists, a budget, a date, the skills in the team | "Who set this, and who could change it?" | If you could choose otherwise, it's a preference. Filed as a constraint, it closes options that were open |
| **Concerns** | Needs that nobody states: starting and stopping, deployment, logging, errors, backups, moving data, signing in, configuration | Walk this list yourself. The owner rarely brings it up | Left unspoken, each part solves it in its own way |

- One sentence can hold two kinds. "A compartment never holds two parcels" is part of a main use. It is also a quality goal, because it has to hold when two couriers ask at once. If you file it only as a constraint, it never gets a measure.
- A change that may come later isn't a driver yet. Put it in the backlog.

Questions that are easy to forget:

- To "just make it fast": "Would 10 seconds be fine? 5? 1?" People know more than they think.
- "Under which conditions?" The busiest hour, an outage, the first minutes after a restart.
- "What should people see and do while it is down?"
- "Who may see which data?"
- "How important is this to you: high, medium or low?"
- "Is there a product that already does this?"
- When two goals pull against each other: show the options, with what each one costs. The owner of those goals decides, and the design says who accepted it.
- When the owner asks for ADD by name: the current version (ADD 3.0) picks the goals first, then the parts. An older one (ADD 2.0) picks a part first, and splits one part at a time. Ask which one they expect.

## What it costs

- **The owner's time.** Only the owner can say how important a goal is, agree to a measure, and accept what one goal costs another.
- **Design before code.** The first round is short for a familiar kind of system. Rounds on low-ranked goals only delay the first release.
- **Upkeep.** The record helps only while it is true.
- **False precision.** Measures, ranks and failure rates are often guesses written as numbers. Mark a guess as a guess, so that someone can challenge it.
- **You check your own work.** You will hold on to your first idea, and you will notice what confirms it.
- **A pull toward heavy designs.** Lists of patterns and frameworks make a small system heavier than it needs to be.

What you get for it: expensive choices are made once, on purpose. Their reasons outlive the conversation in which they were made. The goals turn into tests.

## How it shapes the parts

- **It gives you no shape.** One program can win, and so can separate services. The winner is the one that the goals call for.
- **Features don't decide the structure.** The same features can sit in one big part or in many small ones, and look the same from outside. The structure decides which goals hold, and what the next change costs. So the question is which part gets which job. Keep the most common changes inside one part, or a few.
- **The main uses set the pattern.** Place them first. The other uses will follow them, and so will the way the work is divided.
- **A choice is architectural when it reaches beyond one part and matters to a driver.** A buffer inside a part is a detail, until it touches a time limit or the chance of losing data.
- **Settle what all later code depends on:** the data store, the rules that every writer has to keep, and the ways in to protected data. Leave the minor uses and the insides of the parts to the build, where they are cheap to change.
- **Each part comes out of a round with three things:** its jobs, what must stay true of it, and its interface.

What must stay true often sounds like this:

- "Placement is the only writer of placements." A rule about data needs one owner.
- "Recipients is the only way in to addresses, and every read is recorded."
- "No step of placing a parcel calls the text provider." An outside system that can stop stays off the main path.
- "Compartment sizes are data." What is expected to change isn't written into code.

## Rules

Rules 1 to 13 have the same words in the developer's version. When you disagree, argue about these.

1. **Every choice of structure names the goal it serves.** The goal can be any driver: a measured quality goal, a main use, a constraint, or a concern such as deployment. The rule is for choices that reach beyond one part and matter to a driver. Inside one part, the developer chooses freely. *Why:* without the goal, nobody can tell whether the thing can go, or whether something simpler would do.
2. **Goals first, then the parts that they touch, then the mechanism.** A technology comes first only when it is a real constraint: someone else set it, and the team can't change it. *Why:* a mechanism that is named first wins before anything is compared.
3. **A quality goal has a measure that can fail.** A promise about every case needs a limit for every case, not an average. *Why:* "fast" can't fail, so nobody can say whether a release met it. An average hides the one case that broke the promise.
4. **A rule that must always hold is enforced in the one place that every writer passes.** This matters as soon as two requests or two writers can touch the same data. *Why:* what a caller read a moment ago can already be wrong, and the next writer can forget the check.
5. **Each kind of protected data has one way in, with the check and the record inside it.** This matters when access has to be limited or logged. Refused reads are recorded too. *Why:* a second way in skips both the check and the record.
6. **A pattern counts only when it is filled in: how many, where, with which jobs, and what watches it.** *Why:* the name leaves those choices open, and everyone fills them in differently.
7. **Every failure that a goal depends on has a planned answer: what still works, who is told, and how soon.** *Why:* otherwise the failure stays silent until someone misses the result.
8. **An operation is repeated only when a repeat does no harm.** When another system acts on each request, every try carries the same request key, and someone has checked that the other side honors it. *Why:* a lost reply looks just like a failed request.
9. **"Met" on the board isn't "proven".** Each top goal names a check that runs on the real technology. *Why:* a calculation or a prototype shows the logic. It doesn't show how the real database or the real provider behaves.
10. **A new goal must not quietly weaken an old one.** When a change touches a part, the old scenarios of that part run again, with the new states in them. *Why:* an old test can still pass while the old rule ignores the new case.
11. **A measure changes only in the open, with its owner.** *Why:* a measure that is lowered quietly turns a failure into a pass.
12. **When a check of a design decision fails, the code gets fixed or the design gets changed. Never only the check.** *Why:* otherwise code and design drift apart while the build stays green.
13. **A pushback names the goal that fails, or something simpler that serves the same goals, and shows it.** *Why:* the structure was chosen for its goals, so they decide whether it stands.

Two more for you:

14. **The owner ranks importance, and you rank technical risk.** A measure or a rank that you wrote yourself is a proposal until the owner agrees. *Why:* otherwise you have decided the priorities of someone else's business.
15. **Write down what you rejected, and why.** *Why:* a later change can only be judged against the reasons.

## Steps

The inputs are what you worked out with the owner: the need, what exists, how good is good enough, and what is fixed. Each round then goes through the options and the shape again.

**Before the first round**

1. Agree on the design purpose. Put the business goals in the owner's order.
2. Write each quality goal as a **scenario** with six parts: source of stimulus, stimulus, environment, artifact, response and response measure. The artifact is the part that has to respond, never a mechanism: "the locker service", not "the database lock". Failures and busy hours get scenarios of their own. Every business goal gets at least one. A quality without a scenario doesn't get designed.
3. Give each scenario two ranks, high, medium or low: importance from the owner, technical risk from you. (H, M) means high importance and medium risk.
4. Put every driver on the board as open.

| Technical risk | When |
| --- | --- |
| High | No concept that you know has been shown to meet a measure like this one. Or it changes most parts, or every writer of some data. Or it depends on an outside system that nobody understands yet |
| Medium | A known concept should work, but it hasn't been tried with this technology or this load, or nobody knows what it costs another goal |
| Low | A known concept has met a measure like this before, inside one or two parts |

The **driving** scenarios, or top goals, are (H, H), (H, M) and (M, H). If more than five or six are (H, H), rank again with the owner. That many is a risk to the project in itself.

**The board** has three states:

- **Open** (not addressed): nothing is decided.
- **Partly met** (partially addressed): the structure leaves room for an answer, but the decisions aren't made.
- **Met** (addressed): the decisions are made, and your analysis gives reason to believe that they reach the measure.

**The backlog** holds what is left to do: every driver that isn't met, and every issue that a check raised. Each has an owner, and says what would close it.

**One round** (the method calls it an iteration)

1. **Review the inputs.** Is each driver clear enough to design from? List what is unknown, and ask.
2. **Set the goal of the round by picking drivers.**
3. **Choose the parts to refine:** the ones that those drivers touch. In the first round of a new system, that is the whole system.
4. **Compare design concepts, and choose.** These are proven building blocks: layouts for a whole application, patterns, products, frameworks, and tactics (small moves that each control one quality). List candidates first, then select.
5. **Give the parts their jobs.** Turn the concept into concrete parts of this system. Then walk a main use through them, step by step. Wherever one part needs something from another, you have found an operation of an interface.
6. **Sketch it, and write down why.** Do it while you decide, not afterward. A sketch is enough.
7. **Check it** against the goal of the round and the design purpose. Move every driver on the board, with the reason. New problems go into the backlog as issues.

Then run the next round, or stop. You can go back a step at any time: a sketch shows a missing interface, or a check shows a driver that nobody wrote down. Two things stay fixed. The goal of the round comes before the parts, and the drivers come before the concepts.

**Which rounds to run**

| The system is | Rounds |
| --- | --- |
| New, of a familiar kind | First the overall structure, with all drivers in view. Then the main uses, together with the top scenario that belongs to them. Then the other scenarios, a few at a time |
| New, in an unfamiliar field | The overall structure, then the technologies, then particular parts. Ask for prototypes, because estimates are riskier here |
| Already there | Start from views of what exists. Then one round on the drivers that changed |
| Already there, with no design | List the mechanisms in the code: constraints, retries, caches, spare copies, access checks. Ask which scenario each one serves. A mechanism with no likely scenario may be able to go. A high-ranked scenario with no mechanism is a risk. The owner says what was meant |

In the first round of a new system:

- Look at buying the whole thing first. Hold the products against the driving scenarios and the constraints, not only against the price. If you build, write down what a product would have to do to reopen that decision.
- Then choose a reference architecture (a proven layout for this kind of application), a deployment pattern (how it runs on machines), and how the code is divided.
- Choose families of technology now, such as "a relational database". Choose a product only where the choice is clear.
- A reference architecture brings concerns of its own. A web application brings sessions and protection against forged forms, even if nobody asked. Add them to the drivers.
- Most drivers will be partly met afterward. That is the expected result. Ask one thing: does this structure shut out any driving scenario?

**Pick the goal of the next round**

1. Take the highest open scenario: (H, H), then (H, M) and (M, H), then (H, L), (M, M) and (L, H). Judgment breaks a tie. A risky goal of low importance can go early if it could overturn decisions that you have already made.
2. Add the open drivers that share its parts and its likely tactics. Leave out drivers that pull in many other parts.
3. Add issues from earlier checks, ranked by the driver that each one threatens.
4. Keep it small enough to finish in one pass. If it needs most of the parts and several kinds of tactics, make it two rounds.

**Compare design concepts**

1. Start from tactics. Then find the patterns and technologies that carry them out.
   - Availability: how is the fault detected, how does the system recover, and can it be prevented?
   - Performance: compare the estimated peak with the capacity first. If it falls short, reduce the demand first, because that leaves the structure alone. Add resources after that.
   - Security: cut the number of ways in. Put the check and the record inside the ones that are left.
2. Always list the plain candidate. For a change, also list doing nothing.
3. Hold each candidate against the measure. One that misses it is out.
4. Let the other drivers rank the ones that are left.
5. For a product or a framework, also look at the full cost, the license, how mature it is, and how it fits what exists. Learning and support are part of the cost.
6. Name the fallback, and what would make you switch to it.
7. Fill the concept in. "Load-balanced cluster" still leaves open how many servers, where they run, on which networks, what is encrypted, what checks their health, and where user sessions live. Can one server alone carry the peak while the other is down?

**Check the design**

Use the cheapest check that could change the decision:

- Walk each driver past the sketches.
- Ask what happens when someone gets it wrong: "What if somebody adds a new read and forgets the check?"
- Ask one question about each tactic. Is every retried operation safe to repeat? Who is told when a process keeps failing? If this part is lost, does a standby or a restart bring it back in time?
- Calculate roughly, with the assumptions written down. Check the single event as well as the average.
- Look for a choice that helps one goal and hurts another (a tradeoff point). Write down both goals, and ask their owner to accept the price.
- Ask a developer for a prototype when only an experiment can tell. It shows the logic, and it can't stand in for the production technology. So also write down the check that will.

**Stop** when every driving scenario is met, and everything else that is open has an owner and a way to close it. For a driving scenario, having an owner isn't enough. You can also stop when the main technical risks are dealt with. Running out of time is the worst reason to stop. In both cases, write down which driving scenarios are left. The result may be a partial design. Hold it against `required_before_code`, which can ask for more.

**When something changes, or a developer pushes back**

1. A change starts as a changed driver: a new use, a new or changed scenario, a new constraint, or an issue.
2. A pushback starts with the goal that it says fails, or with something simpler that serves the same goals.
   - The proof shows that the mechanism misses the measure: the decision falls. Take the fallback, or run a round on that goal.
   - It shows another mechanism that also meets the measure: compare the two on the other drivers.
   - It shows a wrong assumption: do the check again with the right one.
   - It shows a goal that nobody can check, or a mechanism that serves no goal: sharpen the goal with its owner, or take the mechanism out.
   - None of these: the decision stands. Say which goal holds it up.
3. Run one round on the parts that the driver touches. The measures say what will count as accepted. Say from when a new promise counts, and what happens to what already exists.
4. Have the old scenarios that share those parts run again.
5. If a scenario itself no longer fits, change it in the open, with its owner.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | The purpose, and the business goals in order. The drivers, and for each constraint who set it and who could change it. The scenarios with six parts and both ranks. The decisions. Sketches of the context, the modules, the main use while it runs, and the deployment. The board and the backlog. A few lines for each round: its goal, drivers, parts, candidates, choice and check |
| SDD of a part, or the HLD when there is none | Each operation of its interface, with its answers, its refusals and the rule that it carries. The mechanisms, filled in with numbers and places |
| Design entry of a part | What must stay true, and the goal behind each line, with its measure, its conditions and its ranks. Its line "Details" says where the mechanisms with their numbers are, because the developer builds from them |

How much is enough? Ask what would happen if the reason got lost. If someone could undo the choice without noticing, write the reason down.

```text
Goal: one parcel per compartment
  Ranks         Importance H (owner), technical risk H (architect)
  Source        Two couriers at the same locker bank
  Stimulus      Both ask for the last free compartment at the same moment
  Environment   Morning peak, everything running
  Artifact      The locker service
  Response      One gets the compartment. The other is told that it is taken
  Measure       No compartment is ever given to two parcels
  Check         Simultaneous requests against the real database, in the build

Decision: the database refuses a second parcel for a compartment
  Serves        One parcel per compartment
  Rejected      Check in the code, then save: misses the measure
                One worker and a queue: when it stops, placing stops
  Fallback      Lock the locker bank, then check and save
  Cost          Tests of the rule need the real database
  Reopen when   Placements are kept in a second place
```

## What to look for in a plan

- Each new mechanism names a goal from the design. If it names none, either it goes, or the design is missing a goal. Find out which.
- Each goal that the part carries has a mechanism and a check. The checks are named now, before there is code.
- The plan lists every writer of the data under a rule: screens, background jobs, imports and scripts. All of them pass the one place that enforces it.
- Every read of protected data uses the one way in. A test looks for the record, also after a refused read.
- New states count in the old rules. A "reserved" compartment is a taken one.
- The old scenarios that share the part run again.
- The proof runs on the real technology wherever the decision depends on it.
- Retried operations are safe to repeat, or carry a key that the other side honors.
- Nothing puts an outside system back on a path that the design keeps clear.
- The numbers match the design: counts, time limits and retries.
- A choice that reaches beyond the part comes to you now. Inside the part, let the developer choose.
- Uses that the design doesn't cover follow the pattern of the main uses. Check their interfaces, because that is where a goal gets lost.

## Watch for

| What you see | What went wrong | What to do |
| --- | --- | --- |
| A product or a style in the first paragraph, and the goals after it | You started from a technology. When someone asks for "an architecture", this is where you will drift | Make it one candidate. Set the goal of the round again |
| "Fast", "secure", "highly available" | Labels instead of goals | Ask for the number and the conditions |
| "On average", where the owner said "never" or "always" | The measure can't show the broken case | Set a limit for every case |
| "Must use X", and nobody set it | A preference filed as a constraint | Treat it as a candidate |
| A cache, a lock or a queue inside a goal | The mechanism was chosen before anything was compared | Name the part that has to respond |
| A measure or a rank that the owner has never seen | You filled in the form yourself | Mark it as a proposal, and ask |
| Nothing about logging, deployment, backups or errors | Concerns left unspoken | Walk the list. Give each one that needs a measure its own scenario |
| Details of a minor use before anything is built | You are designing everything up front | Stop, and put it in the backlog |
| A round that ends with a sketch | No check | Move every driver on the board, with the reason |
| "Layers" or "cluster" with no numbers and no jobs | A pattern that was named, not filled in | Fill it in, or take it out |
| "The design passed its evaluation", after your own review | Your check isn't an evaluation | Call it your analysis. A formal evaluation such as ATAM needs a wider group, led by others |

## Example

A parcel service runs pickup lockers. Couriers place parcels in compartments, and recipients collect them. The operations manager is the owner. The budget is small, and that is a constraint.

| Driving scenario | Measure | Ranks |
| --- | --- | --- |
| One parcel per compartment | No compartment is ever given to two parcels, even when two couriers ask at once | (H, H) |
| Placing works in loading hours | Back within 5 minutes of any single failure. Less than an hour lost in a month | (H, M) |
| Recipients are told | When the text provider stops, every recipient gets an email or is on the depot's call list within 15 minutes | (H, M) |

**Round 1.** The goal of the round: an overall structure that shuts out no driving scenario. The choice is one application with one database. The rule about compartments then stays inside one transaction, and it fits the budget. Separate services were rejected, because no goal needs parts that are released on their own.

**Round 2.** The goal of the round: couriers can place and collect parcels, and "one parcel per compartment" holds. The parts are placement and the database.

| Candidate | Against the measure | What it costs the other goals |
| --- | --- | --- |
| Check in the code, then save | Out. Both couriers can see "free" before either one saves | |
| Lock the locker bank, then check and save | Meets it, if every writer takes the lock | Couriers wait for each other. A writer that forgets the lock breaks the rule, and nobody notices |
| The database refuses a second parcel | Meets it for every writer, also for one that is added later | The design depends on the database. Tests of the rule need the real one |
| One worker takes all requests from a queue | Meets it | When the worker stops, placing stops |

The measure throws out the first. The other goals rank the rest. The database refuses, and the lock is the fallback.

**Round 3.** The goal of the round: placing and telling recipients keep working when something fails. The two scenarios share parts and tactics, so they share a round.

- Restoring from a backup takes 100 minutes, about once in five months. That is 20 minutes a month on average, well inside the hour. But that one failure breaks the 5-minute limit. Out.
- A standby database takes over in 2 minutes. It costs more, and the operations manager accepts that.
- A second application process isn't needed. A restart takes 3 minutes, and that meets the limit.
- The notice to the recipient is saved together with the placement, and a background worker sends it. So no step of placing a parcel calls the text provider.
- A new issue: the provider accepts a text, but its reply gets lost. A retry could send a second text. The design can't answer that. It goes into the backlog, and closes when someone has read the provider's documentation or tested it.

## Done when

- Every driving scenario is met on the board, and names the check that will prove it on the real system. If you stopped for another reason, the design lists the ones that are left.
- Everything else that is open has an owner and a way to close it.
- Every decision names its goals and what was rejected.
- Every part has its jobs, what must stay true, and its interface.
- The owner has agreed to every measure, every rank of importance and every cost.
- The design says why you stopped, and what is still unproven.

If ADD is locked, all of this has to be there, and so does everything in the HLD row above: the sorted drivers, the ranked scenarios with six parts, the sketches, and a goal and a check for each round. The notation, the number of rounds, where the record lives and how you collected the goals are up to you.

## Then open

- `cache/judging/quality_scenarios.md`: the goals are still adjectives, or several people have to agree on them.
- `cache/risk/risk_driven.md`: one open fact decides more than a round would.
- `cache/risk/constraint_based.md`: several choices break a rule only in combination.
- `subjects/choose_a_structure.md`: the first round, when you choose how the system runs and how the code is divided.
- `cache/domain/domain_driven.md`: the areas of the business should suggest where the parts divide.
- `cache/contracts/contract_first.md`: the interfaces from a round need to be worked out in detail.
- `cache/failure/resilience.md`: a round about failures.
- `subjects/security.md`: a round about protected data.
- `subjects/record_a_decision.md`: a decision needs more than a row.
- `cache/judging/atam.md`: a wider group should look for what you missed.
- `cache/construction/test_driven.md`: the insides of the parts, once the structure stands.
