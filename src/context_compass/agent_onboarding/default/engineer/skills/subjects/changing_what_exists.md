# Changing what already exists: coding version

Purpose
- Change code and data that are already in use without breaking what someone relies on.

Use it when
- You're planning a piece, and the code has to be reshaped before the new behavior fits.
- Something changes that others use: a link, message, file, stored field or public call.
- You have to change old code that has few tests or none.
- A test turns red while you're "only tidying up".

Don't use it when
- The code takes the change easily. Just make it.
- No coming change touches the code. Leave it as it is.
- Only the way a function is called changes, and every caller is in this code base. Change the function and its callers in one commit.

What it looks like in code
- Record what the old code does before you touch it, refusals included. Compare after every step.

```python
from collections.abc import Callable


def outcome(function: Callable[[str], object], case: str) -> tuple[str, object]:
    """Return the result, or the kind of error that was raised."""
    try:
        return ("returned", function(case))
    except (ValueError, LookupError) as error:
        return ("raised", type(error).__name__)


def changed(old: Callable[[str], object], new: Callable[[str], object], cases: list[str]) -> list[str]:
    """Name the cases that end differently, errors included."""
    return [case for case in cases if outcome(old, case) != outcome(new, case)]
```

- An empty list means that nothing changed for these cases. It says nothing about a path that no case reaches.
- Every difference between the old and the new gets a kind. The new code is wrong: correct it. The comparison wasn't fair, with other data or another moment: compare again. Or the behavior changes: that's the owner's decision, even when the old one was wrong.
- A form that others use changes over several releases. Here a depot's number replaces its name, because two depots now share a name:

| Release | First, to the data | Writes | Reads | Way back |
| --- | --- | --- | --- | --- |
| 1 | | Name | Name | |
| 2 (expand) | Add the number, empty | Both | Name | 1. It ignores the number |
| 3 | When 1 has stopped, fill in the number on old rows (backfill). Then require it, and let the name be empty | Both | Number | 2 |
| 4 | Move the reports to the number | Number | Number | 3 |
| 5 (contract) | When nothing uses the name, drop it | Number | Number | 4. Releases 1 to 3 can't run any more |

- If the system may stop while you add and fill in the number, three releases do instead of four, because no old release writes in the meantime.
- An old row may carry a name that nobody uses any more. Ask the owner what it meant, and write the answer down.
- If the new form gets its own table, write both in one transaction. Fill in old rows with an update-or-insert by key, because some exist already. No constraint can demand the second row, so compare the values.
- If your data layer remembers the fields from startup, let it ignore the old one a release before you drop it.
- In PostgreSQL, a migration that waits for a lock holds up everyone behind it, even on a table with one row. Set a short `lock_timeout` for its transaction, and retry.
- A lock there lasts until its transaction ends. So add a constraint as `NOT VALID`, and `VALIDATE` it in a transaction of its own. Build an index `CONCURRENTLY`, outside a transaction, because a plain one stops all writes while it's built.

Rules
When there's an architect, that role works by rules 1 to 6 in the same words.

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **Every step leaves a working system.** A step only adds something, or it waits until everyone it would break has gone. | In a rolling release, the old and the new version run side by side. Reports and jobs move on their own schedule | A field is gone while a running release still writes it, and every save fails |
| 2. **One writer for each fact at any moment.** That writer may save the old and the new form in one transaction. Two stores that both accept changes drift apart, and nobody can say which one is right. | A crash between two stores leaves them different | A parcel is "sent" in one store and "canceled" in the other |
| 3. **The old form goes only when you can show that nobody uses it.** A date forces the question. Evidence answers it. | Old links and installed apps don't tell you that they're still in use | "Not found" for a link that went out yesterday |
| 4. **Going back means running the previous release on today's data.** Restoring old data loses what happened since. | A dropped field can't be deployed back | A restored backup forgets today's orders, and brings back a canceled one |
| 5. **Old records keep their meaning.** Giving them another one is the owner's decision. | People decide by old reports | Last year's figures change after a release |
| 6. **A commit reshapes the code or changes what it does, never both.** Reshaping changes no expected value in a test. | A reviewer can't tell a slip from a decision | Tests get edited until they pass |
| 7. **Undo a step that fails. Don't debug forward.** | After a small step, the cause is plain | An hour of fixes, and some get undone again |
| 8. **Keep the errors, the order and the shape of stored records.** | Callers catch that error and rely on that order | `KeyError` comes instead of `ValueError`. All normal tests pass, and a page crashes |

Steps

Plan
1. Name the change that's coming, and the refactorings that make it easy, by their standard names (Extract Function, Move Function). Make the change easy, then make the easy change.
2. Find everyone who uses what you change. If someone outside this code base does, spread it over several releases.
3. List the steps: reshaping or new behavior, what changes, and what shows that it's safe. A step that changes a promise waits for the architect and the owner. The reshaping before it doesn't.

Build

4. Put tests around the old code first (characterization tests). Enter where its real caller enters. Try normal, refused, missing and outdated input. Plant a bug on purpose to see whether the tests catch it.
5. If the code fetches something that a test has to control, pass that one thing in (a seam). Then test the real wiring once too, because two correct parts can still be wired wrong.
6. Do one refactoring, run the tests that reach this code, commit. When nobody knows which ones do, record it once, in Python with `pytest --cov=<package> --cov-context=test` and `coverage json --show-contexts`. What runs on import, such as a constant, belongs to no test there. If they stay red for more than a few minutes, go back and take a smaller step. The whole suite runs once, on the commit that you hand over.
7. If it's too big for one commit, put the new form beside the old one, move the callers one by one, and delete the old one last. For data, first send every read and write through one place (Encapsulate Variable).
8. Stop when the coming change is easy. Write other ideas down.
9. Then add the new behavior, starting with a test that fails.

Hand over

10. Say which commits reshape and which change behavior. List the old forms that are still there, and what ends each one: the last link has expired, the log shows no old calls for an agreed time, or the oldest supported app uses the new form.

Tests that prove it
- The recorded cases end the same before and after each reshaping step.
- You've seen the test for the new behavior fail first.
- The previous release works on the new data. Rehearse it: deploy, go back, deploy again, and run the main paths after each.
- After filling in, no old row lacks the new form, and no row has two forms that disagree.

What a break looks like
- A commit called "refactor" or "simplify" changes an expected value, or does more than its name says.
- The value is right, and the record is wrong. A delivery that moved to Friday and back to Monday shows the old day, but it's a newer version. Compare the key and the version too.
- The build is broken for a day "because of the refactoring". That's a rewrite. Plan it as one.

When to push back
- The design renames or removes something that's still in use. Show who uses it.
- The design adds, moves and removes in one release. Show which release couldn't read which rows.
- Old code does something surprising. A recorded result isn't a right one yet. Ask before you keep it or fix it, because someone may rely on it.
- The code and the design disagree. Report the case that shows it. Don't bend either one quietly.
- The design wants an interface with one implementation, "for later".

Watch for
- An automatic refactoring without a test run. The tool may have asked you for a choice.
- A defect filed as "needs refactoring". Reshape first if that helps, then fix it under a failing test of its own.
- A red check on one of the design's rules. Fix the code, or ask for a change to the design. Never loosen the check, and never add to its list of old violations.
- A rename that looks internal. A link, a message format or a file layout has users that you can't see.
- A line that nobody can explain. Find the commit that brought it (`git blame`, `git log`), its message and its ticket, and write a test for the case that it was for. Without an answer it stays, as long as it does no harm, with a date to look again.

Done when
- No reshaping commit changed an expected value.
- Everyone who used the old form has moved, or stands on the list with what will move them.
- Each old form that's left has a ticket for its removal, and the evidence that it waits for.

Then open
- `cache/principles/refactoring.md` for the refactorings, and when to stop.
- `cache/data/schema_evolution.md` for migrations in depth.
- `agent_onboarding/default/engineer/skills/testing_discipline.md` for the tests around old code.
- `subjects/contracts_between_parts.md` when callers outside the code base rely on it.
