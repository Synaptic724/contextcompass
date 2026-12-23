# people: whose outcome changes, and how anyone will know

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/people/which_one_fits_discovering_user_needs.md` (3,629 tokens)
  - Pick the right first move when the team has to learn something about users before it changes a screen or a service.
  - Open it when: The team has to learn something about users before it can decide what to build, and it isn't clear how to find out; or people give up on a task, take routes that nobody planned, or keep asking staff for help; or nobody has settled what a person gets after a refusal, a conflict or a lost answer; or two people read the same rule differently; or the `people` setting is `open` or `choose`, and the owner wants to see the options.

## Then: how it's done

- `behavior_driven.md` (5,274 tokens): Behavior-driven development (BDD): coding version
  - Turn agreed cases into checks that notice a missing or a wrong effect (Automation), and say early which facts the system can't know.
  - Open it when: The design ticket brings agreed cases, as Given, When and Then or as a table, or says `behavior_driven`; or the architect asks which facts the live system can supply for a case; or a check is green, and people report the very thing that it should have caught; or a rule changed, and old cases go red.
- `use_case_driven.md` (5,105 tokens): Use-case-driven design: coding version
  - Build one whole path through a case, with the refusals that it owes, so that everybody gets a true answer, even after a lost reply.
  - Open it when: The design ticket names a case and its endings, or says `use_case_driven`; or a piece adds an ending, a channel or another writer to a case; or somebody lost what they had after a refused change, or got two of something after a retry; or you are about to build a table, a handler and a screen as three pieces, and none of them can show an ending.
- `user_centered.md` (532 tokens): User-centered design: coding version
  - Build what people see, hear and are told so that it stays true, on every route that they use.
  - Open it when: The design entry or the design ticket names user-centered design, and your piece changes what people see, hear or are told.
