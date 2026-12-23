# Extreme Programming (XP): coding version

Purpose
- Helps you turn a story into small, checked changes that join the shared code quickly.

Use it when
- The project runs on XP, and you have a story to build

What changes for you
- You lead on the practices: failing test, smallest change, tidy up, join the work often.
- See the test fail for the intended reason first. A setup error is red too, and proves nothing about the rule.
- The expected result comes from the owner's example, never from the code, because a test that copies the code agrees with its mistakes.
- Tidy up while the same tests keep passing, so that only the structure changes.
- Join small changes every few hours, at least daily. Two changes can each pass alone and fail together, without touching the same lines.
- Name the exact version you tested. In one shared folder, someone else's unfinished change can be part of your run.
- Repair a broken shared version first, because everyone builds on it.
- Say early when the work grows. The owner can only drop a story while there's time.
- A second developer takes the place of a pair: they get the rule and the examples first, and see the code afterward, so that they don't repeat your misreading (`subjects/read_a_change.md`).
- For a small, familiar edit, a quick review and the same shared checks are enough.
