# Test-driven development (TDD): docs version

Purpose
- Write down what test-driven development adds to the docs about any test.

Use it when
- You write a patch for a part whose design entry names test-driven development, or you update its context docs.
- You compare such a part with its design.

What to write down, and what shows that the code has left it
- **Open `subjects/describe_the_tests.md` first.** It says what to write about a test, in the docs and in a patch, and what shows that a promise has lost its proof. Only what the method adds stands here.
- **After tidying,** the promises and their tests stay the same. Only what the docs say about the inside may change.
- **The code has left it when:**
  - A route writes without the guard that the entry names.
  - An interface has no user except a test.
- **Whether tests came first** can't be seen in the files. Look for the failing run on the design ticket, or at the order of the changes.
