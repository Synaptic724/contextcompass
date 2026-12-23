# Extreme Programming (XP): docs version

Purpose
- Helps you keep the documents true while the code changes in many small steps.

Use it when
- The project runs on XP, and small changes and tidy-ups land often

What to write down, and what shows that the code has left it
- Expect many small updates. Write down which joined version you read, because the next change may already be in.
- Tidying can change the docs, never a promise. In the context docs, parts may move, split or get new names. In the design entry, what must stay true keeps its words.
- In the patch, write down the reason for a design choice. Without it, a later change undoes the choice.
- If a story changes a promise, the decision and the design come first, then the patch.
- A sign: a tidy-up changed an expected result in a test. That's new behavior, so send it back for a decision.
- A sign: a rule that lived in one place now also sits in its callers, or a new way in skips it.
- A sign: the tests and the code use other words than the design.
