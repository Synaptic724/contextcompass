# Test-driven development (TDD): docs version

Purpose
- Keeps each test tied to the promise that it protects, so that nobody deletes or edits it by mistake.

Use it when
- You write a patch for a part whose design entry names test-driven development, or you update its context docs.
- You compare such a part with its design.
- An expected result in a test has changed.

What to write down, and what shows that the code has left it
- **For each promise, in `tests_components`:** the test that protects it, the entry that the test calls, the real parts that run, the stand-ins (test doubles), and what stays open. For example: "One parcel in a locker: shown at the scanner entry, with the real database. Open: the website."
- **Promised or private.** Mark a test that checks only a private choice of the code. It goes when that choice goes. A test of a promise stays.
- **Promised and seen are two things.** The design entry says what must be true. The context docs say what a run showed, and on which route.
- **In a patch that changes an expected result:** the old and the new result, who decided it, what happens to the data that already exists, and the cases that stay the same.
- **After tidying,** the promises and their tests stay the same. Only what the docs say about the inside may change.
- **The code has left it when:**
  - An expected result changed, and the design ticket has no decision about it.
  - A promise has no test, or only one with a stand-in for the part that keeps the promise.
  - A route writes without the guard that the entry names.
  - A test gets its expected result from the code that it tests.
  - An interface has no user except a test.
- **Whether tests came first** can't be seen in the files. Look for the failing run on the design ticket, or at the order of the changes.
