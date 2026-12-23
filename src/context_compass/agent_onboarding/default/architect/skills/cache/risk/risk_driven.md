# Risk-driven design: design version

Purpose
- Put design work where a failure would hurt, settle each big risk with a check, and stop when the owner accepts what is left.

Use it when
- You can't say why one part gets a deep design and the next one gets none.
- A few spots are hard, and most of the work is routine.
- A rule covers the whole system, such as "no seat is sold twice" or "every read is logged", and no test of a single feature would show that it breaks.
- The needs keep changing, so a complete design up front would soon be out of date.
- The owner asks for risk-driven design, the risk-driven model or "just enough architecture", or the settings lock it.

## Don't use it when

- **Mistakes are cheap and show up fast.** The plain way is enough: let the design grow with the code, in small steps. Save risk work for what is expensive to change later, and for what no feature test would show.
- **Everything is hard, and nobody understands the field yet.** Then the field is the one big risk, and modeling it is most of the work. Use a domain method for that.
- **Many teams build one system, or many qualities are at risk at once.** There, one team's view of the risks misses too much. Attribute-driven design goes through every important quality instead.
- **The needs are stable and the qualities are demanding.** A full design up front suits that better.
- **Nobody can see the risks of this field, and there is nobody to ask.** The method is only as good as its list. Hold a workshop on the quality goals first.
- **A law or a contract demands a complete design document.** Write it, whatever the risks say. The method then only decides what you do beyond it.

## Ask first

The owner says how much a failure matters. Talk about failures and damage, not about mechanisms. An owner who can't follow why a part breaks still knows what the break would cost.

| Ask the owner | What the answer changes |
| --- | --- |
| What has already gone wrong with this? | The damage is real, and you know its size. It doesn't tell you whether the new design fails in the same way |
| If this happens, how bad is it: high, medium or low? | This is how much it matters. "That won't happen here" says how likely it is, not how bad. Ask again |
| Who would notice, and could they undo it in time? | A double sale that is found the day before costs a phone call. An address that a stranger has read can't be taken back |
| What will people stop doing once the software does it? | Every safeguard that goes, such as a paper list or a confirming call, raises the damage of the failures that it caught |
| Does a law, a contract or a fixed decision demand it? | Then it is a constraint. It goes to the top and isn't up for trade. You rank only how hard it is to meet |
| When do you need it, and what may stay manual until then? | Being late is a risk too. The answer shows which fallback is allowed |
| Who answers for it if it goes wrong? | That person accepts what is left |

Ask the developer how hard it is. Hard means unsure, not expensive. Do we know a design that does this? Has it worked in a setting like this one? Do we know a cheap way to see it fail here?

- **Low:** yes to all three, and the design is routine.
- **Medium:** there is a design and a way to check it, but nobody has confirmed it here, or it has to be applied with care in many places.
- **High:** nobody knows whether a design that we can afford will work, or the failure hides from ordinary tests.

## What it costs

- **The owner's time.** Somebody has to rank the failures and put a name under what is left.
- **A risk that nobody sees gets no design.** Its trouble shows up late. When you doubt the list, put "we may be missing risks" on it, rank it like the others, and pick a check for it: a round of attribute-driven design, or an ATAM review, which finds the risks in a design that exists.
- **"Low enough" is a judgment.** Nothing in the method stops you from stretching it when a deadline is close. That is why the reason and the name are written down.
- **Somebody has to know which check fits.** A weak check makes a risk look settled.
- **It can't say beforehand how long the design takes.** Give the project manager a time limit for each check instead.
- **The design has gaps on purpose.** An auditor, a newcomer or a distant team that needs the whole picture won't find it here.

## How it shapes the parts

- **Depth follows the risk.** A part with a big risk gets a model and a firm rule. A routine part gets a short entry. Both are finished.
- **A rule that has to hold in every case gets one home.** One part makes the change, everything else asks that part, and the storage itself refuses a break. Then the only way to break the rule is to go around that part, and a check can find that.
- **A duty on every read gets one door.** One part reads the protected data. It checks who is asking, and it writes the log entry in the same transaction as the read.
- **A split follows the rules, not the map.** Before you split data by place, team or service, ask which rules span the split. Whatever decides such a rule has to see everything the rule covers.
- **A job that nobody watches gets states.** "Stopped halfway" is one of them. For every state that can fail, the design says who finds out.
- **An outside system that nobody has tried gets a fallback that is known to work.** Choose it before the prototype starts.
- **Two things belong up front:** what is hard to change later, and what every part has to respect. The rest grows during the build.

## Rules

**These seven make it risk-driven.** When the settings lock the method, all seven have to hold.

| Rule | Why |
| --- | --- |
| **Every piece of design work serves a named risk or a constraint.** | Otherwise the effort no longer follows the risk. Drop the work, or keep the idea for later |
| **Write every risk as a failure scenario: the condition, the failure that somebody could see, and the check that would show it.** | After work on "security", nobody can tell whether the risk went down |
| **Rank the risks, and let the owner say how much each one matters.** | Your view of what matters may not be the owner's |
| **Match the action to the kind of risk.** Engineering risks get engineering checks. Project risks get an action from the project manager or the owner. | A schedule can't stop a double sale. A prototype can't bring back somebody who is away |
| **Stop when the risk is low enough, not when a template is full or a budget is used up.** | It works both ways. Nobody designs for days because there is budget left, and nobody builds on top of a big risk that is still open |
| **Write the reasoning down so that somebody can disagree with it.** | A developer who disagrees can then point at the risk or at the check, and you argue about something that can be settled |
| **Go round again while the work goes on.** | It is a loop, not a phase. Risks shrink, grow and turn up |

The rest may vary: the development cycle, how much is designed before the code, how you rank, which checks you use, the notation, how detailed the models are, and how long you keep them. High, Medium and Low are enough for most systems. A formal risk matrix is for systems whose failure could be a catastrophe.

Locked doesn't mean deep everywhere. For a routine part, the method's whole answer is one line: no risk on the list touches it.

**These keep the judgment honest.** The developer works by the same ones.

| Rule | Why |
| --- | --- |
| **Every check names the risk it is for and the result that would change the design.** | A check that can't change anything doesn't reduce a risk |
| **Tests can't prove that a problem never happens. When a rule has to hold in every case, settle the rule with a model or with a structure that can't break it. Then let tests show that the code keeps that structure.** | One more passing test says nothing about the case that nobody tried |
| **A model proves something only about the design as modeled. Connect it to the real system with a separate check.** | It takes for granted that the database does it in one step, and that everybody uses that step |
| **Whatever decides a rule has to see everything the rule covers.** | Two databases that are each right can break a rule between them |
| **A known break of a required rule outweighs any estimate of how rare it is. Change the design, or promise less.** | "Once in a thousand" isn't "never". How often it happens only says how fast to repair it |
| **Treat every fix as a change with failures of its own.** | A retry can send a ticket twice. A risk isn't reduced because a retry was added |
| **"Reduced" is a claim until somebody else can rerun the check. Point to the command and its result.** | The next decision rests on the result, not on how sure somebody sounds |
| **A judgment holds only while its assumptions hold. Write "holds while" and "reopen when" next to it.** | The next change that breaks an assumption then shows up at once |
| **The person who bears the damage accepts what is left, by name.** | Whoever found the risk doesn't pay for it. You recommend, and the owner accepts |
| **No saving in time justifies a check that puts protected data outside its controls.** | Saved days and permission to take a risk are two separate decisions |

**When another rule works against the method,** such as the same diagrams for every part, a fixed share of time for design, or no design up front: say so once, in terms of risk. Name the risk that the rule reduces, or the one that it leaves open, or say that no risk on the list needs it. The person who set the rule decides. When a law or a contract is behind it, it is a constraint, and you do the work.

## Steps

Make the list once the goals and the constraints are clear, because both feed it. Run the checks while you compare the options and settle the shape.

**Identify and prioritize risks**

1. Go through the need, the goals, the constraints and what exists. Mark what looks hard to achieve. A goal that is vague or missing is a risk of its own.
2. Add what is typical for this kind of system.
   - Business software: a problem that nobody fully understands, the wrong problem, the wrong product bought, old software that nobody knows well, knowledge spread over many heads, code that is hard to change.
   - Web: security, growth, slow development.
   - Systems software: speed, reliability, size, security, things that happen at the same time, parts that don't fit together.
3. Ask how this system differs from the usual one, because a typical list hides exactly that. A ten-minute restart hardly matters in an office tool. At the doors of a sold-out show it does.
4. Write each risk as a failure scenario.

| Too vague | A failure that somebody could see |
| --- | --- |
| "Concurrency" | Two buyers pay for the last free seat in the same second. Both get a ticket |
| "Security" | Somebody at the box office opens a customer's address without needing it, or a read leaves no entry in the log |
| "Reliability" | The mail service is down for an hour. The tickets of that hour are never sent, and nobody finds out until people stand at the door |
| "Integration" | The payment service can't confirm a payment in the time that a buyer waits |
| "Performance" | In the busiest hour, the seating plan takes more than two seconds to open |

5. Set the project risks apart, and give them to the project manager: no access to a test system, answers that take a week, one person who knows it all. When one of them blocks an engineering risk, write down both.
6. Rank on two scales, with High, Medium and Low, because people can't rank reliably in finer steps. The owner says which scenarios are real, and how much each one matters. That mostly stands for the damage. The developer says how hard each one is. That stands for the chance that the design fails.
7. Start with high-high. Then take the cells next to it, and work outward. When two are level, take the one that a quick check settles. The order opens the discussion. A good reason, such as "everything else depends on this", can move a risk up.
8. Explain what the owner can't see. Security is hard or impossible to add later, and a log that is added late means finding every read again. When the owner can't judge a risk at all, such as the choice of a platform, the developer's view weighs more.

**Select and apply techniques**

The method says technique. This skill says check. It is anything that changes how sure you are about a failure: a model, a calculation, a prototype, a test, a review, or a solution that is known to work.

9. Ask three things about each risk, from the top of the list.
   - **To find or to prove?** "Is there a way that works?" is a question to find. One working example settles it. "Does it hold in every case?" is a question to prove. Passing tests don't settle it.
   - **Does a person have to recognize it, or does something have to be computed?** When the doubt is about understanding, draw a picture that the owner can correct (an analogic model). When it is about order, timing or load, use a model that computes the answer, such as states or a calculation (an analytic model).
   - **Which view shows it?** Order, timing and speed show in a runtime view. Who can reach the data, and what is easy to change, shows in a module view. A single point of failure shows in an allocation view, which says where things run. Security needs the last two.
10. Pick a check that can settle it.

| The risk | What can settle it | What only looks as if it does |
| --- | --- | --- |
| A rule must hold in whatever order requests arrive | A model of the steps in every order. Then a race of two real connections. Then a list of everything that writes | Tests that run one after the other, however many |
| A duty about who reads which data | A trace of every path to the data. One part that reads it. A check that nothing else does | A test of one screen |
| An outside system that nobody has tried | A prototype with a time limit, against its test environment | Code against a guessed interface |
| A job that could stop unseen | Its states, with the failures of each one. A test with the other side switched off. An alert | An error that only lands in a log file |
| We may have misunderstood the business | A domain model that the owner corrects. The owner's real examples, kept as tests | A diagram that only engineers have looked at |
| Load | A quick calculation with a tenfold margin. A load test only when that reaches what the setup can carry | An average, when many requests wait for the same row |
| One fault or one release stops everything | A view of where things run | A class diagram |

11. Pair an analysis with a known solution. A unique key in the database is a known solution. Only a list of everything that writes shows whether it protects you.
12. Choose the set of checks that brings the top risks down most. One check that covers two risks is worth a lot. Compare each check with what the same people could do in the same days. "Useful" isn't enough. When the time doesn't cover them all, take the choice to the owner.
13. Write down for each check, next to its risk in the HLD: the question, the result that would change the design, the time limit, and the fallback. The project manager puts it before the work that depends on it. The developer runs what needs code.

**Is a prototype worth its days?** It pays when it costs less than both of these:

- `chance * (safe - direct)`: the days you save when the direct way works
- `(1 - chance) * direct`: the days you lose when you build the direct way for nothing

Say the direct way takes 4 days if it works, the safe way takes 7, and the prototype takes 1. At a chance of 60 percent, the two results are 1.8 and 1.6 days, so build the prototype. At 20 percent, the first one is 0.6, so build the safe way at once. At 80 percent, the second one is 0.8, so build the direct way at once. The numbers are guesses, and a prototype may not give a clear answer. What they show is which belief decides, so argue about that belief.

**Evaluate risk reduction**

14. Read the result itself, not only the summary. Then pick the row that fits.

| What came back | What to do | Reopen when |
| --- | --- | --- |
| Low enough, and the owner accepts what is left | Stop designing for this risk. Build | An assumption behind the judgment changes |
| A real break of a required rule, such as one order that sells a seat twice | Change the design, or promise less. More checks of the same failure add little | There is a repair to check |
| The check can't tell the options apart | Stop it, and pick one that can | New information turns up |
| The evidence is missing, or the person who has to decide | Hold that decision. Go on with work that doesn't depend on it | It arrives, or a safe way around it turns up |
| The deadline is here, and a big risk is still open | Deliver later, deliver with a fallback, or deliver with the risk stated and accepted by the person who bears it. A deadline changes what you can do. It doesn't change what is true | Somebody has the evidence |

15. Say whether the risk is low enough to build on, and why. Take what is left (the residual risk) to the owner, as damage that could still happen.
16. Stop for this risk. When the big ones are low enough, the build can start. Small risks get settled as they come up. Larger ones that are still open go on the same work list as the features, written so that a test can show when they are done. The owner ranks both.
17. Go round again after every stretch of work: did it bring its risks down, and what is new? Three things reopen a judgment: the system has to do something new, something went wrong, or somebody learned something. Rerun the steps only for the risks that this touches.

**How much comes before the code** depends on the settings.

| `required_before_code` | When the risk work happens |
| --- | --- |
| `whole` | Before the code, until the big risks are low enough. Every part has its design entry, and the risks decide how deep it goes |
| `part`, `new_only` | Before the code: what is hard to change later, and what every part has to respect. The other risks when their part comes up |
| `none` | During the build, whenever a risk grows large. Nothing forces a design, so speak up before code comes to depend on an open risk |

**The development cycle covers some risks by itself.** Short iterations cover the risk that the owner won't like the result. They never show that two buyers can't get the same seat. Check which of your risks the cycle covers, and plan checks for the rest.

## What to write in the design

**In the HLD**

- The argument, in one paragraph: "Our biggest risks were A, B and C, and A came first. We checked A with X, because X goes through every order. It broke our first design, so we changed it to Y. What is left is Z, and the owner accepted it. We didn't look into D, because a calculation put ten times the load at a quarter of what the setup carries."
- The risk list (risk register). For each risk: the scenario, engineering or project, how much it matters, how hard it is, the status, and who decided.
- For every risk that is reduced or accepted: the result, what is left, "holds while" and "reopen when".
- What has no design, and why. A gap is a decision.

| Status | Meaning |
| --- | --- |
| Open | Not settled yet. Say where the work is planned |
| Reduced | An engineering risk that the checks brought low enough to build on |
| Accepted | An engineering risk that the person who bears it lives with as it is, because an estimate showed that it is small, or a fallback covers it |
| Handled | A project risk with an action, such as a fixed hour for questions each week. When the action stops, the risk is open again |

**In the SDD of the part, or the HLD when there is none:** the model that settled the risk. Keep it as long as the risk matters, because the next change can reuse it. Leave out a sketch whose question is answered.

**In the design entry:** the rule, the part that keeps it, and the "holds while". When a risk on the list touches the part, say here that it uses risk-driven design. The project manager copies that to the design ticket, and it opens the versions of the other roles. The line "Details" says where the risk and its model are. The list of everything that writes names files, so it goes on the design ticket and in the context docs.

**When a change reopens a risk,** write down:

- What the system now has to do, and why.
- The risks that this creates or reopens, as failure scenarios with their ranks.
- The checks and their results.
- The decision, and the option that you turned down.
- What is left, and who accepted it.
- The new "holds while" and "reopen when".

The owner agrees before the code that depends on it changes. A change that touches no risk needs none of this. A sweeping change to the structure is expensive, so it needs a big risk behind it. When a risk is gone because the system no longer does that thing, archive its entry with one line that says why.

## What to look for in a plan

1. Find the risks on the list that the plan touches, and read their "holds while" against it. That takes minutes.
2. Decide which kind of problem you see. When the design has the rule and the plan goes around it, the plan has a defect. Send it back with the rule. When the plan breaks what a judgment depends on, the risk is open again, and it is yours.
3. Look for these signs:
   - A new writer to guarded data, such as a bulk tool, an import or a script.
   - A change to something that the rule depends on. A new seating plan can leave sold tickets without a seat.
   - A second database or a copy that decides the same rule.
   - "The tests will cover it", said of a rule that has to hold in every case.
   - Code against an outside interface that nobody has tried.
   - A retry or a fallback without a failure scenario of its own.
   - An error that is only logged, when somebody has to hear about it.
   - A check without a time limit, or without a result that would change something.
4. Look for too much as well. A model, a race or a prototype for a routine part is waste. Never send a plan back because it is thin where no risk is.

## Watch for

- **A long list of plausible words.** "Scalability, security, maintainability", without ranks. You can write such a list in seconds, and it looks thorough. It decides nothing. Every entry gets a scenario, a rank and a check, or it goes.
- **The same diagrams for every part, at the same depth.** They follow a template. Ask which failure each one is about.
- **The check that worked last time.** It turns up again, whatever the risk is.
- **A picture offered as proof.** Boxes and arrows have no timing in them. They can't show order, load or speed.
- **A start that gets extended to finish the design.** Give the known risks one short stretch without features (an iteration zero). When its time is up, the rest goes on the work list.
- **A list that hasn't changed since the first month.** The system has moved on without it.
- **"Accepted" without a name,** or with the name of the agent that found the risk.
- **A new label instead of a repair.** Something is called "provisional" or "best effort" now, and it still happens. Change what the system does, or promise less.
- **Sums of unlike things.** Seven lost tickets and one leaked address have no common unit. Compare numbers only when both sides count the same thing.
- **Every incident in the design.** It belongs there only when it shows that a risk was missed, misjudged or has grown. A defect against a good design just gets repaired.
- **Risks of features that nobody has scheduled.** Add them when the feature is scheduled.
- **Work on a risk that is already low,** while the delivery slips.

## Example

A theater sells tickets online. Until now, the box office worked from a paper seating plan.

| Failure scenario | Matters | Hard | Check | What it showed |
| --- | --- | --- | --- | --- |
| Two buyers pay for the last free seat in the same second, and both get a ticket | High | High | A model of the sale in every order, a race on the real database, and a list of everything that writes tickets | Look first and sell later: four of six orders sell the seat twice. Look and sell in one step: none. In the race, one sale got through in every round. Everything that writes tickets goes through sales |
| The payment service can't confirm a payment in the time that a buyer waits | Medium | High | A prototype, one day at most. Fallback: reserve the seat, and confirm by mail the next day | It answers in under a second |
| The mail service is down for an hour, the tickets of that hour are never sent, and nobody knows | Medium | Medium | A test with the mail service switched off | Still open. It is on the work list, before the first online sale |
| In the busiest hour, the seating plan takes more than two seconds to open | Medium | Low | A calculation, 15 minutes | 1.25 requests a second. Ten times that is a quarter of what this setup has carried before |

- **The design entry of the sales part says:** only sales writes tickets. It sells a seat in one step, and it refuses a second sale of the same seat.
- **What is left:** a new tool could write tickets directly. The theater's owner accepted that, by name.
- **Holds while** one database decides every sale, and every sale goes through the sales part. **Reopen when** there is a second database or a new writer.
- **The load is accepted.** Reopen when a show sells out within minutes, because then everybody waits for the same rows.
- **No design:** the program page and the newsletter. No risk on the list touches them.

The box office wants to give up the paper plan in the second month. Until then, somebody copies every sale onto the paper plan, finds a double sale the same day, and moves one buyer. Afterward, two people stand in front of one seat. The chance is the same, and the damage is higher. So the race had to be done before the paper plan could go.

Later, the owner buys a second theater, and somebody suggests a database for each house. "Holds while one database decides every sale" would no longer be true, so that risk is open again. A seat belongs to one house, so "no seat is sold twice" would survive the split. "A season pass lets one person in each evening" would not, because neither database sees both doors. The architect writes down that scenario, ranks it with the owner, and leaves the rest of the design alone. The decision is one database for both houses, because two would have to agree at every door.

## Done when

- You can name the biggest risks and the check for each without looking them up.
- Every risk is a failure scenario with a status. Every engineering risk has its two ranks.
- Every risk that is reduced, accepted or handled has the name of the person who decided. Every open one has a check planned.
- Every check names the risk it is for, and no engineering check is set against a project risk. Somebody else can rerun each result.
- No code depends on a big risk that is still open.
- The owner has accepted what is left, by name.
- Every reduced or accepted risk has a "holds while" and a "reopen when".
- Every gap in the design has its reason in writing.

A list that passes all this has the right form. Whether "reduced" was the right call is still a judgment, so read the reasons too.

## Then open

- `cache/risk/threat_modelling.md` when a top risk is about who can read or misuse data.
- `cache/risk/formal_specification.md` when a rule has to hold in every case, and a small model of the steps isn't enough.
- `cache/risk/attribute_driven.md` when the risk is in the structure as a whole, or you doubt that the list is complete.
- `cache/judging/atam.md` when a design exists and you want its risks found.
- `cache/judging/quality_scenarios.md` when a goal is still too vague to fail.
- `cache/domain/domain_driven.md` when the field itself is the biggest risk.
- `cache/describing/state_machines.md` to write down the states of a job.
- `subjects/rules_that_must_never_break.md` to give a rule its one home.
- `subjects/record_a_decision.md` when a check has changed the design.
- `cache/risk/which_one_fits_how_much_design.md` when the owner hasn't chosen yet how much to design.
