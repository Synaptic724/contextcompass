# construction: which small step should shape the design next

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `pattern_language.md` (424 tokens): Pattern language: docs version
  - Keeps it visible which pattern a part carries, why it is there, and when the code or the facts have moved away from it.
  - Open it when: You write a patch for a part whose design entry names a pattern language, or you update its context docs; or you compare such a part with its design.
- `test_driven.md` (452 tokens): Test-driven development (TDD): docs version
  - Keeps each test tied to the promise that it protects, so that nobody deletes or edits it by mistake.
  - Open it when: You write a patch for a part whose design entry names test-driven development, or you update its context docs; or you compare such a part with its design; or an expected result in a test has changed.
