# Parts and boundaries: coding version

Purpose
- Put each piece of code where it belongs, and cross into another part only where the design allows it.

Use it when
- Your change adds a file, an import, or a call to another part.
- You need data that another part owns.
- You are writing a business condition in a route, a job, an adapter or a query.

Don't use it when
- The change stays inside one part, adds no table, job or outside service, and puts no business condition in a route, a job, an adapter or a query. Write plain code there.
- The operation is short, with few rules and one stable store. One procedure with its SQL inside is enough. Add structure when a rule is shared, its conditions pile up, or an outside service has to be replaced or made to fail in a test.

What it looks like in code

| Kind of code | Where it goes |
| --- | --- |
| A business rule | In the part that owns it, as plain code that takes values |
| The steps of an operation, and what commits together | In that part's operation. Not in the route, and not in the storage code |
| Reading a request, checking its format, knowing who asks, wording the answer | In the entry point: a route, a job, an import, a message handler. The operation decides whether this person may do it |
| SQL, rows, calls to outside services, and their errors | In an adapter, which translates between one technology and a contract (port) that the part owns |
| What other parts may call (the public interface) | In one public module, in the caller's words. It returns values, never live rows |
| Reading settings, creating objects, connecting them | In one place that runs at the start (the composition root) |
| Connections, time helpers and the like | In shared modules, each named for what it does. Never `common` or `utils` |

Rules
1. **Every rule and its data belong to one part.** Only that part decides the rule and writes the data. Another part may keep a copy to read, if the design says how old it may be and who may see it.
   - Why: a second writer skips the rule, the log entry and the events that others wait for. It's wrong even when it writes the right value.
2. **Use another part only through its public way in,** never through its tables or its inner code. A report may read a view that the part offers for it.
   - Why: the part can change its storage without asking you. Otherwise a renamed column breaks code that nobody knew about.
3. **A part uses only the parts on its list.** The list is in the design. A use that isn't on it is a change to the design.
   - Why: a structure gives way one reasonable import at a time. The list makes each one visible.
4. **No circles between parts.** To break one, pass a value if that is all the other part needs, put the sequence in an operation above both, or merge two parts that make one decision.
   - Why: parts in a circle have to start, change and be tested together.
5. **What must be true at the same moment happens in one commit.** Never build it from two operations that each commit. Two parts with one database may share a commit: one operation leads, and each part makes its own write. In a part that is domain-driven or hexagonal, this is an exception, and the design records it. An effect that may come later, or that goes to an outside service, is recorded in the commit and carried out afterward.
   - Why: somebody can get in between two commits, and the second can fail after the first has counted. Two connections to one database are two commits too.
6. **Keep frameworks, the database and outside services out of the rules.** A short operation with few rules and one stable store may call the database itself.
   - Why: the rule can be tested without them, and every way in gets the same rule. A condition in a route or a query is missed by the next job.
7. **Share a rule only when it is one rule:** the same meaning, decided by one person, changed at the same moment, and a promise breaks if only one copy changes. Otherwise keep two, even when they look alike.
   - Why: a copied rule drifts, and two merged rules move when only one should. Callers must also pass the same kind of input. If one of them drops the time zone, one rule gives two answers.
8. **Connect everything in one place, when the program starts.** Pass each object what it needs. Only this place reads settings and names the real adapters.
   - Why: otherwise nobody can see what really runs. An adapter picked by something in the request is a path through production that nobody reviews.
   - A value that is the same everywhere goes into the code. One that differs between test and live is read at the start. One that is switched while it runs is a flag. One that the owner changes is stored, with the day from which it counts. Of a secret, only the name is in the code.
   - If a needed value is missing, refuse to start. A silent default sends live to the test address, and nobody notices. Show the values in effect, but no secret.
9. **Every boundary has a check that fails when somebody crosses it.**
   - Why: folders and names enforce nothing.

Steps
1. Plan: name the part that owns each rule and table you touch. If there is none, or two, ask the architect.
2. Plan: list each new file, import, call, table and job, and check them against the design. List every path that already reaches the rule, including jobs, imports and scripts.
3. Plan: say what commits together, what may follow, and which check guards the boundary.
4. Build one thin path first, from the real entry point to the real storage. Then fill in the rest.
5. Build the check with the code. Cross the boundary once on purpose, and see it fail. A check that has never failed proves nothing.
6. Hand over: the new uses, writers and entry points, the exceptions, and what your checks can't see.

Tests that prove it

| To show that | Use |
| --- | --- |
| Nobody imports a part's inside, an unlisted part, or in a circle | An import check in the build, such as Import Linter for Python or ArchUnit for Java |
| Only one part writes a table | The search below, and a database role |
| A required use happens, such as a log entry | A test that does the thing and looks for the entry. An import can be there and never be called |
| The rule holds on every path | The same cases through each route, job and import that writes |
| All of it happens, or nothing | Make the last write fail, and find nothing left of the first |
| Two at the same moment can't both win | Two connections to the real database, held so that both check before either writes. Two calls in a row can't show it |
| A stand-in behaves like the real adapter | One set of tests that runs against both |
| The program is connected right | One call through the real entry point. Tests that build their own objects can't see this |

- Decide for each import rule whether an indirect import counts. It counts for "the rules never reach a database driver". It doesn't for "A may use B, but not C", because A may reach C through B. Import Linter counts them by default.
- A check that puts the parts in order (a layers check) allows every import downward. Forbid the ones that aren't on the list.
- In a parcel service, only the Loading part may write `van_load`:

```python
import re
from pathlib import Path

WRITES = re.compile(r"\b(INSERT\s+INTO|UPDATE|DELETE\s+FROM)\s+van_load\b", re.IGNORECASE)


def test_only_loading_writes_van_load() -> None:
    root = Path("src/depot")
    writers = {
        path.relative_to(root).parts[0]
        for path in root.rglob("*.py")
        if WRITES.search(path.read_text(encoding="utf-8"))
    }
    assert writers == {"loading"}
```

- The search misses table names that are built from pieces, writes through a mapper's classes, and scripts outside the folder. A database role can refuse those. Parts on one connection share one role, so give the part that owns the table its own. For a shared commit, give the leading part one narrow routine that the other part owns, not its table.

What a break looks like
- This passes every import check. It sits in Billing and imports nothing from Loading:

```python
import sqlite3


def drop_unpaid(db: sqlite3.Connection, parcel_id: str) -> None:
    with db:
        db.execute("DELETE FROM van_load WHERE parcel_id = ?", (parcel_id,))
```

- The van may have left already. Nobody logs the change, and the customer never hears of it.
- Another part's status codes, column names or row-shaped dictionaries in your code.
- A rule catches a driver's exception, or reads a setting.

When to push back
- You need a use that isn't on the list. Don't add the import. Show the case, and the operation you would call.
- One promise is spread over two commits. Write a test that lets another request in between, and show what is left.
- A layer or a port only passes values along. Show that it holds no rule, translation, access check or commit.
- One kind of change keeps reaching several parts. Show the last few, with the files that each one touched.

Watch for
- A whole module left out of the check to get a green build. List today's broken imports one by one, with a reason and who will fix each. A new line on that list is a change to the design.
- The same rule in code and in a database constraint. That is right when two writers can collide, because the storage has the last word. Write down that it's on purpose, and test that both agree.
- An adapter that fills a gap with a default, or reports "unknown" as "failed". A default is a decision that nobody made, and a false "failed" invites a second try.

Done when
- Every new use is on the design's list, and goes through a public way in.
- Every path that writes goes through the part that owns the data, jobs and scripts included.
- Each check has failed once on purpose, and runs in the build.

Then open
- `subjects/contracts_between_parts.md`, when you change what a part offers.
- `subjects/rules_that_must_never_break.md`, when two requests can collide.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`, to pick the right kind of test.
- `cache/dependencies/hexagonal.md`, when outside services or several ways in make the rules hard to test.
- `cache/code/vertical_slices.md` or `cache/code/layered.md`, for the inside of a part, as the design orders it.
- `cache/judging/conformance.md`, to add import checks to code that already breaks them.
- `cache/failure/transactional_outbox.md`, for work that follows a commit.
