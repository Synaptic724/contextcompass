# judging: whether a design is good enough, and whether the code still follows it

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_checking_design_conformance.md` (5,248 tokens)
  - Choose, for each rule in the design, what will show that the code has left it, and how soon.
  - Open it when: A design rule has to hold, and you must decide whether a review or an automatic check watches it; or the same rule keeps breaking, although reviews look for it; or every check was green, and an incident still showed a broken boundary; or a new scheduled job, data writer, configurable handler or outside provider arrives; or a check keeps blocking work, and nobody believes what it reports.
- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_evaluating_an_architecture.md` (5,968 tokens)
  - Pick the smallest evaluation that answers the next question that matters, before the team commits to a design.
  - Open it when: A design choice is about to be agreed, and undoing it later would be expensive; or people disagree about whether a design is good enough, or about what "good enough" means; or a quality goal holds today, and a later release could break it; or somebody asks for a full evaluation, or wants to go ahead without any.

## Then: how it's done

- `atam.md` (11,411 tokens): Architecture Tradeoff Analysis Method (ATAM): design version
  - Find the decisions that put the owner's goals at risk, including those that nobody has made yet, while the design is still cheap to change.
  - Open it when: A design is about to become expensive to change, and several goals pull against each other in it; or somebody outside the team has to rely on the judgment, such as a buyer, a partner or a regulator; or the owner asks for an ATAM, or for an independent evaluation; or the owner has to choose between whole designs that compete; or no single person sees the whole design, or only the designers have judged it so far; or an existing system faces a major change, and there is an accurate description of it.
- `conformance.md` (9,699 tokens): Architecture conformance: design version
  - Say what each part may use, must use and must never use, so exactly that everybody reads it the same way, and decide what a difference between the code and the design means.
  - Open it when: Several hands change the code, and the design has rules about what the parts may do to each other; or the diagram has arrows, and nobody can say whether a missing arrow is forbidden; or a finding comes in, and you have to decide: fix the code, change the design, or wait; or somebody asks for an exception to a rule about structure; or the design changes, and its rules and checks have to change with it.
- `evolutionary_architecture.md` (11,438 tokens): Evolutionary architecture: design version
  - Keep the promises that matter true while the system changes: name each one, give it an owner and a check that can fail, and shape the parts so that the next change stays small.
  - Open it when: The system will change often, and some promises have to hold through every change; or everybody repeats a promise, such as "we never charge twice", and nothing would fail if it broke; or you know the next changes already, and have to decide which parts should be able to change alone; or somebody has to show that a rule holds all the time, such as logging every look at private data; or a quality gets worse one reasonable change at a time, and nobody decided it.
- `outside_review.md` (4,360 tokens): Outside review: design version
  - Give people from outside what they need to judge the design, and turn what they find into decisions.
  - Open it when: Somebody from outside wants to check the design: a customer's IT department before they sign, an auditor, or an expert whom the owner has asked; or they've sent findings, and there are sixty of them; or they've found nothing, and the owner asks whether that's good; or a plan changes something that they have looked at.
- `quality_scenarios.md` (12,413 tokens): Quality attribute scenarios: design version
  - Turn a goal such as "fast" or "reliable" into a statement that can rule out a design on paper and fail a test later.
  - Open it when: Several people have a say in the goals, or the ranking is hard; or a quality goal decides the design, and nobody can say which result would count as a failure; or people read the same word differently. To one person "reliable" means that nothing gets lost. To another it means that the system is never down; or two goals pull against each other, and the owner has to see the conflict before choosing; or a law or a contract sets a quality, and somebody will have to show that it holds; or the system depends on an outside system that can fail; or something went wrong, and no written goal covered it.
