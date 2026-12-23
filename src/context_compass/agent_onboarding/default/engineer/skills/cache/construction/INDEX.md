# construction: which small step should shape the design next

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/construction/which_one_fits_tests_and_object_responsibilities.md` (2,892 tokens)
  - Choose what to settle first in a piece of work: the call, the owner of a decision, the life of a thing, or nothing at all.
  - Open it when: A piece is about to start, and it's open whether a failing test or a sketch comes first; or the architect and the developer disagree about how much to settle before there is code; or a caller can't tell two outcomes apart, nobody owns a decision, or an old message arrives after a change.

## Then: how it's done

- `pattern_language.md` (4,403 tokens): Pattern language: coding version
  - Helps you build a pattern for the problem it solves, settle the problem it creates, and prove it when it doesn't fit.
  - Open it when: You plan or build a piece whose design entry names a pattern language, or a pattern from one; or your piece settles a problem that an earlier choice created, such as matching an answer to its question; or you find code that guesses, or that makes up for an earlier decision; or you are about to add a class because a pattern has that name; or you solved a problem that will come back elsewhere.
- `test_driven.md` (5,841 tokens): Test-driven development (TDD): coding version
  - Helps you build one behavior at a time, with tests that would really fail if the code were wrong.
  - Open it when: You plan or build a piece whose design ticket names test-driven development; or several rules meet in one operation, and the expected results are agreed; or you don't know yet what a call should take or give back; or you change code that has no tests, or you fix a defect that must not come back; or all tests pass, and the defect is still there.
