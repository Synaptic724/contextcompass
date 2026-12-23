# judging: whether a design is good enough, and whether the code still follows it

For the design engineer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_checking_design_conformance.md` (2,886 tokens)
  - Choose, for each rule in the design, what will show that the code has left it, and how soon.
  - Open it when: A design rule has to hold, and you must decide whether a review or an automatic check watches it; or the same rule keeps breaking, although reviews look for it; or every check was green, and an incident still showed a broken boundary; or a new scheduled job, data writer, configurable handler or outside provider arrives; or a check keeps blocking work, and nobody believes what it reports.
- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_evaluating_an_architecture.md` (3,249 tokens)
  - Pick the smallest evaluation that answers the next question that matters, before the team commits to a design.
  - Open it when: A design choice is about to be agreed, and undoing it later would be expensive; or people disagree about whether a design is good enough, or about what "good enough" means; or a quality goal holds today, and a later release could break it; or somebody asks for a full evaluation, or wants to go ahead without any.

## Then: how it's done

- `conformance.md` (3,165 tokens): Architecture conformance: docs version
  - Show where the code has left the design, with proof, and say what the check couldn't see.
  - Open it when: The structure changed, or a release is near, and the code has to be held against the whole design; or a rule of the design gets a check in the build, and you record what it sees and what it misses; or a check reports a difference, and somebody has to find out what it means; or you update the context docs, and the code doesn't do what the design says; or the results changed, and nobody knows whether the code did it or the check; or a milestone is reached, and nobody has read the code for blurred structure.
