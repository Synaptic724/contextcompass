# judging: whether a design is good enough, and whether the code still follows it

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_checking_design_conformance.md` (2,886 tokens)
  - Choose, for each rule in the design, what will show that the code has left it, and how soon.
  - Open it when: A design rule has to hold, and you must decide whether a review or an automatic check watches it; or the same rule keeps breaking, although reviews look for it; or every check was green, and an incident still showed a broken boundary; or a new scheduled job, data writer, configurable handler or outside provider arrives; or a check keeps blocking work, and nobody believes what it reports.
- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_evaluating_an_architecture.md` (3,249 tokens)
  - Pick the smallest evaluation that answers the next question that matters, before the team commits to a design.
  - Open it when: A design choice is about to be agreed, and undoing it later would be expensive; or people disagree about whether a design is good enough, or about what "good enough" means; or a quality goal holds today, and a later release could break it; or somebody asks for a full evaluation, or wants to go ahead without any.

## Then: how it's done

- `conformance.md` (5,933 tokens): Architecture conformance: coding version
  - Build checks that really see the rule they guard. When one fails, fix the code or ask for a design change, and never loosen the check.
  - Open it when: A conformance check fails on your change; or you turn a design rule about structure or data ownership into a check; or your change adds a use of another part, a write to another part's data, a scheduled job, or a file in a shared folder; or checks come into code that already breaks the rules; or a check is green, and you are about to take that as proof.
- `evolutionary_architecture.md` (5,638 tokens): Evolutionary architecture: coding version
  - Build checks that catch a broken promise on the change that broke it, and keep each change small enough to check and to undo.
  - Open it when: The design names a promise that has to hold through every change, and you build what keeps it or what checks it; or a fitness function, which is a repeatable check of a named promise, fails on your change; or you add, replace or remove a check, a threshold or an exception; or you are asked to make the pipeline green; or your change touches a path with a time limit, data that a running release reads, or the way two parts depend on each other.
