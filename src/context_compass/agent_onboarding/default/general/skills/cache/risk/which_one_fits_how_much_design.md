# Which one fits: How much design should a team do before it builds?

Purpose
- Find the choices that are expensive to get wrong, settle those before building, and leave the rest to working software.

Use it when
- It isn't clear what has to be decided before there is code.
- One side wants to start building, the other wants to design more, and both have good reasons.
- One unknown could rule out the design.
- Several quality goals pull on the same structure.

The options
- **Emergent design through test-driven development (TDD): the plain way.** Agree on the promise and the hard limits. Then let the next behavior that a caller can see guide the code, and improve the structure in small steps.
- **Risk-driven design.** Name the failures that could change the design. Choose a technique that answers the most serious unknown. Stop when the risk that is left is low enough for the decision.
- **Attribute-driven design (ADD).** Rank the goals that shape the system. Work in rounds: choose mechanisms, give the parts their jobs and connections, and check whether the structure meets the goals.

All three stand on the same base. The hard limits are agreed, a test runs through the real entry point, and someone looks at the design between tests. So the plain way isn't "no design". Compare a careful version of each.

Ask first

Look at the settings before you ask anything. `required_before_code` says what has to be designed before there is code. The choice here has to fit inside it: with `whole`, the plain way can only shape what the design leaves open. TDD belongs to `construction`. Risk-driven design and ADD belong to `risk`. Offer only what those two allow. When `construction` leaves TDD out, the plain way stays open: agree on the promise and the limits, build, and check it just as strictly at the real entry point.

Then ask the questions whose answers could change the next step.

| Question | If the answer is | It points to |
| --- | --- | --- |
| Which choice would be expensive to reverse once people or stored data depend on it? | Where the data lives, who may write it, or what happens to confirmed work in a failure | Settle it early. Use a probe if one fact decides it, and an ADD round if several goals do |
| | A calculation behind one interface | TDD. Test the next behavior, and improve the inside as you go |
| Which unknown could rule out our first choice, and until when could we still switch? | A named fact, and a check can answer it in time | Risk-driven design. Agree on the stop rule and the fallback before you start |
| | None. The deciding test has already passed for this scope | Keep that evidence, and go on with the next piece |
| What must hold even when something fails or two people act at once? | A rule that isn't proven on a new write path | Probe it through the real writers before anything relies on it |
| | A rule that this change only uses, through an operation that is already proven | TDD, with a check at that boundary |
| Which quality goals have to hold during the same failure, and what counts as success for each? | Several, and they depend on the same choice of structure | ADD. Hold each mechanism against all of them together |
| | People give different answers, or can't say what success looks like | Sharpen the goals with them first. Rank options after that |
| | They are agreed, and one candidate already meets them all | Check it, and build |
| Can the next test run through the real entry point? | Yes, and what is left is local and easy to change | TDD |
| | No. It uses a stand-in, and the difference could decide the outcome | Build a walking skeleton first (a thin working path through the real system), or probe the real thing |
| Can the team run the mechanism, and check it when something that it depends on fails? | The simple one was tried, and the owner accepts its result | The simple one |
| | The goal needs a heavier one, and the team can show that it works | Compare it with the others that qualify. Count the work of running it |
| What is enough to stop designing? | The serious risks have evidence for this scope, and each top goal has a mechanism and a check | Build, and collect the rest of the evidence there |
| | An assumption with consequences is open, and an answer in time could change the choice | Find out, or take a fallback that keeps the same promise |

Where each one works best

**The plain way (TDD)**
- Best when the goal is clear, the platform is known, work can change in small steps, examples are cheap to run, and one team controls the parts that change.
- Not enough when an expensive choice is open, when the first test crosses an outside system whose failures you can't reproduce, or when an old writer can go around the guard.
- Its blind spot: a test shows only what its inputs and its point of view can tell apart. A suite in one process can pass while another writer skips the rule, or while a failed database loses confirmed work.

**Risk-driven design**
- Best when one open fact could make the design impossible, and you can get the answer before an expensive commitment. Take the cheapest check that separates the candidates: read a contract, try a prototype against the real dependency, or test simultaneous writes.
- It suits small teams, changing requirements, and systems with a few hard spots.
- Not enough when many goals have to fit together. A row of probes can all pass and still leave parts that don't fit each other.
- Its blind spot: the risk that nobody named. Treat "we may be missing risks" as a risk of its own, and choose a technique for it.
- Its trap: a probe that becomes the project. Say what result is enough before you start. Count back from the last day on which the fallback can still begin.

**ADD**
- Best when several agreed goals pull on the same structure, and changing it later would be expensive. It also helps when several developers need the same interfaces, or when a law has to be shown to hold.
- Keep the round narrow. Work on the part that is most affected, list your assumptions, and leave out insides that don't touch those goals.
- Not worth it when one structure already meets every goal, or when a single prototype would settle the question.
- Its blind spot: invented certainty. Where evidence is missing, a round on paper makes a guess look like a decision.

**Two cases that look like they need more design**
- Little time, and a known fallback. Ask whether the next look could change what still fits before the date. A direct decision with a check can beat another round. The hard limits stay in every candidate.
- A regulated or safety-sensitive field, but a local change, and controls that already work. Use the evidence that exists, and check it again where this change touches it. Missing evidence or combined requirements justify more documents. The field alone doesn't.

**Whichever you choose, match the check to the claim**
- A unit test that shows a refusal doesn't prove it for two requests at once. Run competing writes through the real paths.
- A pass on a new database says nothing about data after a migration or a recovery.
- A quick answer on the screen during a failure isn't saved work. Say whether it means received, saved or unresolved.

What each one costs

| | The plain way (TDD) | Risk-driven design | ADD |
| --- | --- | --- | --- |
| Before building | Little: the promise, the limits and the first test | A few chosen probes, and the judgment to choose them | The owner's time for goals and ranks, then rounds of design |
| While building | Steady work on tests and on improving the structure | Little, until a risk opens again | Keeping the record current |
| When you chose wrong | Rework, when an expensive conflict shows up late. A missing shared rule can hit many pieces | A risk that nobody named comes true | Design work that changed no decision |
| Changing the code later | Local code stays clear. Tests that look too closely at the inside make it expensive to rearrange | Expensive boundaries get attention first. A need that crosses all parts is missed if nobody names it | Jobs and interfaces are placed with change in mind. Unused views and speculative seams add upkeep |
| Proof | Quick feedback on the next example. Simultaneous use, failures and installed routes need higher-level tests too | Evidence that tells a safe candidate from an unsafe one. A model may still need a check on the real path | Goals can be checked before there is code. Each mechanism still needs proof once it is built and running |
| Speed and growth | A working path can be measured early. Quick tests say little about delay under load. Splitting shared data later is expensive | One bottleneck gets looked at. A good result there leaves the other growth risks open | The goal is spread over the parts. Estimates lead until a real path can be measured, and they need believable numbers |
| Security | Tests for the known entries leave a bypass open if the team missed a reader or a writer | The bypass that matters gets checked. That needs a complete list of the ways in | Access, logging and limits are placed across the parts. Only real access tests show which paths enforce them |
| Time to the first piece | Short, when contracts and infrastructure are known | A short look can clear an obstacle. After some date, the fallback is gone | Longer. It pays back when developers build in parallel on shared interfaces |

What combines, and what clashes
- **They nest.** Risk-driven design chooses an activity, and that activity can be one ADD round. ADD chooses a design, and its goals become tests of the finished release. TDD builds the insides between those checks.
- **A full second method is optional.** TDD needs an expected result that it can trust. A recovery goal needs an agreed sign of success and a way to see it. A mechanism needs evidence that it works with the real dependencies. A conversation or an existing contract can supply each of these.
- **Sketch or slice.** Sometimes a short sketch and a thin working slice could both settle a local interface. Ask what each would show. A slice shows whether the wiring works. A sketch can show a difference in the business that the first test would miss. Take the cheaper one that can tell the two behaviors apart.
- **TDD and parallel work clash.** Developers who build side by side need one interface and one shared store now, while the first tests may still show a better split. Fix the smallest commitment that they share. Keep experiments inside it, and reopen it only for new evidence. A published contract, or a migration that can't be undone, makes a late change expensive.
- **They overlap in tests.** A sharp quality goal and a risk probe often end in the same test. Keep one, if it runs at the boundary that was promised. Keep its scope with it, and what would reopen it.
- **Risk-driven design clashes with a rule that asks for the same documents in every project.** It writes only what the risks call for.

What would change the answer
- **From the plain way to early design.** The first test crosses an outside system whose failures you can't reproduce, or an old writer turns out to go around the guard. Settle that before more code relies on it.
- **From a probe back to the plain way.** Real evidence settled the unknown, someone owns the risks that are left, and the piece is cheap to change. Keep the check that proved it.
- **Toward ADD.** A new requirement touches the same parts as several promises that already stand, and choosing for one could break another. If one candidate already meets them all, check it and stop.
- **Away from an approved design.** Recovery takes longer than agreed, a standby takes writes while the old database is still active, or the log misses a reader. Reopen that decision and run the same scenario again. A pass on an easier check, after part of the requirement was dropped, proves nothing.

An example of how one fact changes the answer. A shop adds a screen for phone orders.
- The rule "never sell stock twice" is proven, and the new screen uses the proven operation. Take the plain way. The first test goes through the new screen, and reads the stock separately.
- Change one fact: the nightly supplier import may write stock directly, past the rule. Now run the real import against a sale, in both orders, before anything builds on it. That is risk-driven design.
- Change a different fact: the owner wants orders back within 10 minutes after the database fails, with no confirmed order lost. Now the recovery time and the confirmed orders depend on the same choice, so run one ADD round on the store and the order path. A tested restore wins if it meets the limit and loses no confirmed order. A standby helps only if its copy holds every confirmed order, and if the old database can no longer accept writes when the new one takes over.

Then open
- `cache/construction/test_driven.md`: the foundations are known, and what is left is cheap to change.
- `cache/risk/risk_driven.md`: one unknown could rule out the design.
- `cache/risk/attribute_driven.md`: several goals pull on the same structure.
- `subjects/goals_that_can_be_checked.md` (architect, developer) or `cache/judging/quality_scenarios.md` (architect): people can't say yet what success looks like.
- `cache/risk/which_one_fits_critical_correctness.md`: a result has to be impossible, and you need to know what would prove that.
