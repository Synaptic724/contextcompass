# Which one fits: How much evaluation does this architecture decision need?

Purpose
- Pick the smallest evaluation that answers the next question that matters, before the team commits to a design.

Use it when
- A design choice is about to be agreed, and undoing it later would be expensive.
- People disagree about whether a design is good enough, or about what "good enough" means.
- A quality goal holds today, and a later release could break it.
- Somebody asks for a full evaluation, or wants to go ahead without any.

The options
- **A lightweight review** (the plain way). Walk one or a few real risks through the design with a peer and the person who owns the goal. Write down what the judgment rests on, what is still assumed, and what to find out.
- **Quality scenarios with fitness functions.** Agree on a goal as an event with a result that can be observed. Then build the smallest check for it that can be repeated, called a fitness function. It runs on each change, or all the time in operation.
- **ATAM, the Architecture Tradeoff Analysis Method.** Evaluators, architects and stakeholders collect and rank scenarios, trace them through the design, and record which decisions put which goals at risk.

They do different jobs, so one concern can use all three. A review or an ATAM judges a design. A scenario says which result matters. A fitness function checks that result again and again.

Ask first

Skip a question if the design already answers it, or if no answer would change the choice.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Which commitment will this evaluation inform? | A change that can be undone, around one known rule | A lightweight review and one targeted test |
| | A change of ownership, deployment or data boundaries that is hard to undo | Trace the main consequences at that boundary. Consider ATAM if several groups or goals could reverse the choice |
| Can you trace an important event through the design? | Yes. Responsibilities, interfaces and dependencies are clear | A review or an ATAM, at the size that fits |
| | No. There is a goal and a list of technologies | None of the three yet. Agree on the scenarios and make the design concrete first. With a group, a Quality Attribute Workshop collects the scenarios |
| Who might define success differently? | A small group that already agrees | Write it as a scenario, and test it where you can |
| | People who fear different failures, such as users, operators and whoever answers for privacy | Ask each group for its scenarios separately. ATAM, if the choice depends on goals that compete |
| Is it all about one unproved fact, such as what a provider does? | Yes | An experiment, a failure exercise or a contract check. More discussion can't show what the real environment does |
| Could the failure come back after the first release? | Yes, with any release or under normal load | A repeatable check, on each change or in operation |
| | No. It is a one-time policy or migration decision | A review and a targeted observation. Keep the result, and what it covered |
| What would make a passing result mean something? | One operation, in a known environment, with a result that can be observed | A measure and a direct check. Include a case that must fail |
| | There is only an indirect signal, or the failure is too expensive to cause on purpose | Treat the signal as limited. Use a realistic test or a controlled exercise, and keep the rest open |
| Do two goals pull in opposite directions? | Yes, but an agreed priority decides | Review the consequence, and confirm which goal is protected |
| | Yes, and neither side accepts it without seeing how the goals behave together | Rank the scenarios with both sides, and look at the property that both depend on. Keep the tradeoff open until it is decided |
| Who will check what the evaluation leaves open? | A named person, before the commitment | Write down the evidence, the decision and when to look again |
| | Nobody | The conclusion stays conditional. Make a smaller commitment that can be undone, if there is one |

Where each one works best

**A lightweight review**
- Best when one team and one owner can explain the goal, the risk is small and can be undone, and a short trace or one experiment could settle it.
- Also good for what no automatic signal shows: a privacy conflict, an unclear responsibility or a missing alternative.
- When there is pressure to ship and one promise is expensive to break, keep the review narrow and make the evidence for that promise stronger. Bring in more people only when a missing person's answer could change the design.
- Not enough when the same failure can return with a later release, or when important people are missing. A discussion follows what the people in it already know.
- Write each risk as a failure that can be checked: a condition, what somebody would see, and a way to find out. "Performance" is not a risk yet.
- Know what the evidence can carry. One trace can disprove a rule. Successful runs support only the cases that were run.
- It ends in one of five ways: the risk is low enough, change the design, find out another way, hold, or use the fallback. A deadline doesn't make a known failure safe.

**Quality scenarios with fitness functions**
- Best when the system changes often, ordinary releases can break an important goal, and the scenario can be run in a realistic environment.
- Put fast checks with a fixed result close to the change. When the response depends on deployment or load, test with the real parts or watch the live system.
- Not enough when nobody has agreed on what to protect. The check then measures a stand-in, and passing it gives false confidence. Imports can show a clean boundary while a job writes around it. "The provider accepted the message" is not "the customer got it".
- A check is always narrower than its promise. Write down what it can't see.
- Count every attempt, also refusals and timeouts. A measure that drops failures gets better while the system gets worse.
- With little traffic, rely on checks on each change and on made-up transactions, more than on watching real use.
- It can't find a decision that nobody made, or a scenario that nobody wrote.

**ATAM**
- Best before a commitment that is hard to undo, when several expensive choices affect several goals, and people with different stakes can bring different scenarios.
- Its second round, with the wider group, earns its time when it can bring up needs that the designers missed.
- The wrong tool when there is no design yet, when the deciding risk is already known, or when nobody can explain how the design works.
- It finds decisions and assumptions that are worth checking. It doesn't measure the live system, and it doesn't prove that there are no other risks.
- A short meeting in ATAM's words, without outside evaluators and the wider group, can be a sound review. Call it a review.

**What each one adds, by goal**

| Goal | A review can | A scenario with a check can | ATAM can |
| --- | --- | --- | --- |
| Performance | Reason about one suspected bottleneck | Measure it for named requests at a named boundary, under a realistic load | Show which properties the response depends on |
| Growth | Settle a bounded change. It is often too narrow with many services, sites or owners | Run growth at similar workloads and watch the backlog | Compare the growth that different people expect, before you split or buy |
| Availability and recovery | Show a missing fallback, or that nobody would respond | Rehearse the failure and time the recovery. A green health light can leave out failed orders | Show dependencies that parts share, and what a fallback does to privacy and correctness |
| Security | Look at one protected route or one failure | Check access and records for distinct cases, with made-up data | Show how access, auditing and other goals pull on each other |
| Maintainability | Show an unclear dependency or a costly change | Enforce a rule while the code changes | Show costly moves across parts and teams |

What each one costs

| | Lightweight review | Scenarios with fitness functions | ATAM |
| --- | --- | --- | --- |
| Setup | Little | Agree on the scenario, then build a check that deserves trust | Preparation, evaluators, stakeholders and somebody to lead |
| First answer | The fastest, for one risk that can be answered | When the first check runs. Start with a few | The slowest. A full one has two meetings, a few weeks apart |
| Next time | The same cost again. Repeated often, it costs more than one check | Cheap, if the check is fast and steady | Only the findings that a change touches |
| Upkeep | Write down the assumptions, or the findings fade | Checks change when the agreed design changes. Slow or flaky ones hold up every delivery | Look again when an assumption changes |
| What it misses | People and cases that weren't in the discussion | Failures outside the cases that it runs | Whatever changes afterward |
| What it can't tell you | A real response time, capacity or recovery time | Which of two goals should win | A real response time, capacity or recovery time |
| When it pays | The question is small and the answer is near | The same question comes back with every release | It prevents an expensive change later |

What combines, and what clashes

- **A review picks the evidence.** Start with the failure that would hurt, and pick the technique that can settle it. Stop when the person who carries the risk accepts what is left. Record who accepted it, and what would open it again.
- **One scenario serves the evaluation and the check.** The scenario that an ATAM analyzes also gives the check its event, its pass mark and its reason.
- **Checks on a change, and checks in operation.** The first kind stops a bad release. The second finds what no test imagined. Use both for the goals that matter most. A promise that must never break gets both, and no threshold to tune.
- **Narrow checks, and one combined exercise.** Tests of single parts can all pass while the database that they share is overloaded. One end-to-end failure says little about its cause. Use narrow checks to find the cause, and one exercise for the conflict that drove the design.
- **ATAM once, then small steps.** After the big commitment, use checks on every change, and a small review of each finding that a change touches.

These clash:

- **A rank used as proof.** A rank says what to look at first. Only analysis and tests show how the design responds.
- **A meeting used to settle a fact.** When one unproved assumption decides, test it.
- **More checks of an old stand-in.** If the numbers improve and people still see the promise fail, go back to the scenario first.
- **A check that nobody has seen fail.** Before you rely on it, show that it rejects a known bad case and accepts a known good one.

What would change the answer

- **From a review to checks:** the same failure returns with later releases, or the response can now be observed reliably. Say which users and paths the check covers.
- **From checks to a wider analysis:** the measured numbers improve and a promise to users still fails, or a new site or group brings a serious scenario that no check covers.
- **From an ATAM to a narrow review:** the question shrinks to one unknown property, the stakeholders agree on the response, and one test or trace can settle it.
- **From a finding back to the design:** a realistic test shows that an assumption was wrong. Take it to whoever owns the decision, together with the scenario that it affects.
- **A finding that was accepted as safe opens again** when an assumption behind it changes, such as "everything that writes goes through the same guard".
- **Retire a check, or change when it runs,** when it adds little where it runs now, repeats a stronger check, or guards a promise that was openly replaced. Failing often is not one of these. Either the check is right and the system needs fixing, or it fails without a real problem and needs repair. Keep every requirement that still counts covered.

Then open
- `subjects/test_a_design.md` (architect only) for the steps of a lightweight review.
- `cache/risk/risk_driven.md` for a lightweight review that follows the risks, if the project's `risk` setting allows it. Without it, the points above are enough for a small one.
- `cache/judging/quality_scenarios.md` (architect only) to write the scenarios, their measures and their ranks, or to run a Quality Attribute Workshop.
- `cache/judging/evolutionary_architecture.md` (architect and developer) to turn a measure into a fitness function and keep it honest.
- `cache/judging/outside_review.md` (architect, project manager) when a customer, an auditor or an expert from outside looks at it.
- `cache/judging/atam.md` (architect only) to run an ATAM, one of its shorter forms, or a review in its words.
- `cache/judging/which_one_fits_checking_design_conformance.md` when the question is whether the code still follows the design.
- `cache/risk/which_one_fits_how_much_design.md` when the question is how much to design at all.
