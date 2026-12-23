# construction: which small step should shape the design next

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/construction/which_one_fits_tests_and_object_responsibilities.md` (5,260 tokens)
  - Choose what to settle first in a piece of work: the call, the owner of a decision, the life of a thing, or nothing at all.
  - Open it when: A piece is about to start, and it's open whether a failing test or a sketch comes first; or the architect and the developer disagree about how much to settle before there is code; or a caller can't tell two outcomes apart, nobody owns a decision, or an old message arrives after a change.

## Then: how it's done

- `pattern_language.md` (10,937 tokens): Pattern language: design version
  - Helps you design along linked decisions, so that the problem that one choice creates is settled while it can still shape the design.
  - Open it when: Many decisions hang on each other, and one choice creates the next problem; or the same kind of system gets built or extended again and again; or late surprises lead back to an early decision, or several features work around the same problem; or you have to find out what else a change touches.
- `test_driven.md` (9,446 tokens): Test-driven development (TDD): design version
  - Helps you settle the few decisions that tests can't settle, and give the developer expected results that the tests can trust.
  - Open it when: Several concrete rules meet in one part, and somebody can say what the right answer is in each case; or nobody knows yet what a call should take or give back, and it is still cheap to change; or the part will live long and change often, so that a set of running examples pays off; or you check a plan that starts from tests, or a developer shows with a test that the design doesn't fit.

## What only the developer has

`tests_that_make_up_cases`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
