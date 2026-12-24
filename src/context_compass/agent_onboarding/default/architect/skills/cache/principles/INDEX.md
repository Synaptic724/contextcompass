# principles: which part does which job, what a part hides, duplication, and cleaning up

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/principles/which_one_fits_duplication_and_coupling.md` (5,973 tokens)
  - Decide whether similar code becomes one shared operation, shares only a small common part, or stays separate.
  - Open it when: Two or more places hold similar code, and someone wants to merge them; or a shared helper keeps growing flags, options or exceptions for its callers; or a correction was made in one place and forgotten in another; or a plan moves common code into a shared package or a shared service.

## Then: how it's done

- `grasp.md` (12,008 tokens): GRASP: design version
  - Decide which part does which job, and give every choice a reason that a developer can check.
  - Open it when: More than one request needs the same rule, and the design has to say which part holds it; or the same request arrives from several places: a web page, a counter, another system, a timer; or several developers or agents change the same code, and each needs the same answer to "where does this go?"; or changes come often, and some of the next ones are already known; or a duty must never be skipped, such as logging every read of personal data; or existing code has a rule in two places, a part that every change touches, or a provider's codes in the middle of the business rules.
- `information_hiding.md` (11,046 tokens): Information hiding: design version
  - Divide a system so that each likely change stays inside one part, and write down what the other parts may rely on.
  - Open it when: You can name decisions that will change, and more than one part would have to know them; or the parts follow the steps of the work (read, check, save, notify), and every step knows the same data format; or an outside system can fail, change or be replaced; or people argue about a rule, so it will be revised; or several developers or agents will work at the same time; or a rule must hold everywhere, such as "every read of contact details is logged"; or small changes to existing code keep touching the same group of parts.
- `take_structure_out.md` (4,160 tokens): Take structure out: design version
  - Make a design simpler by taking out a piece that no longer earns its place, without losing what it quietly does.
  - Open it when: Somebody says "there are six layers for one form, make it simpler", or a developer pushes back with "this layer only passes values along"; or an interface has one implementation and no stand-in in any test, or a plug-in point has one plug-in, years after it was built; or every change has to go through a piece, and none gets easier because of it. Or two parts change together every time; or the machinery around a few rules is larger than the rules, and changes more often; or the reason for a structure is gone: a provider was dropped, the heavy reads were solved another way, or nobody asks about the history.

## What only the developer has

`refactoring`, `solid`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
