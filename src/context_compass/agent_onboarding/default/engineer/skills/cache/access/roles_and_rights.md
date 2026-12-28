# Roles and rights: coding version

Purpose
- Let one rule decide what somebody may do and what they get to see, and prove it for every role with every right.

Use it when
- "It says 40 results, and I can open 7 of them."
- You are about to write `if user.role == "admin"`, or there are twenty of those already.
- The owner wants to give and take rights without asking you.
- Somebody lost a right this morning, and it still works.
- You build a way for the help desk to see what a customer sees.

Don't use it when
- Each record has one owner, and nobody else needs in. Then one condition on the owner is enough (`subjects/security.md`).
- It's about who somebody is, or how long they stay signed in: `cache/access/logins_and_sessions.md`.
- Customers of one system mustn't meet. That separation comes first, and roles work inside it: `cache/access/many_customers_in_one_system.md`.

What it looks like in code

At a school, two tables say who has which role until when, and which role holds which right. The owner can change both. One condition reads all of it at the moment when somebody asks. The samples belong together:

```python
MAY = """EXISTS (
    SELECT 1 FROM has_role h JOIN role_right r ON r.role = h.role
    WHERE h.person_id = :me AND h.until >= :today AND r.action = :action
      AND (r.reach = 'all' OR (r.reach = 'own pupils' AND EXISTS (
          SELECT 1 FROM teaches t WHERE t.teacher_id = :me AND t.pupil_id = grade.pupil_id))))"""
```

The page, the total and the change all use it. So do the search and the export:

```python
import sqlite3

def grades(db: sqlite3.Connection, me: str, today: str, after: int = 0) -> tuple[int, list[tuple[int, int]]]:
    """The total and one page. Both count only what this person may read."""
    ask = {"me": me, "today": today, "action": "grade.read", "after": after}
    total = db.execute(f"SELECT COUNT(*) FROM grade WHERE {MAY}", ask).fetchone()[0]
    page = db.execute(f"SELECT id, mark FROM grade WHERE {MAY} AND id > :after ORDER BY id LIMIT 20", ask)
    return total, page.fetchall()
```

```python
class NotAllowedError(Exception):
    """This person may not do this to this record, or there is no such record."""

def change_grade(db: sqlite3.Connection, me: str, today: str, grade_id: int, mark: int) -> None:
    ask = {"me": me, "today": today, "action": "grade.change", "id": grade_id, "mark": mark}
    with db:
        done = db.execute(f"UPDATE grade SET mark = :mark WHERE id = :id AND report_open = 1 AND {MAY}", ask)
    if done.rowcount != 1:
        raise NotAllowedError(grade_id)
```

- A right is an action with a reach, such as "change grades, of my own pupils". Without the reach, you end up with a role for each class.
- `MAY` holds only our own text. What people type goes in as a parameter.
- The check stands in the statement that changes the row, so there is no gap between looking and changing.
- `report_open` is a fact about the record. It holds for the head too, because no role lifts it.

Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Ask for a right, never for a role.** | Roles change with the business. The right stays | The new role "deputy" is missing in three of the twenty places |
| **One rule decides about one record and about a whole list.** It filters in the query, before the page is cut and the total is counted. | Two copies of a rule drift apart. After the query it's too late to filter | The page refuses what the export hands out. Or a page shows 7 of 20, and the total gives away the rest |
| **Rights only add up.** What nobody may do is a condition beside the roles. | A second role never takes anything away | Somebody gets a narrow role "so that they can't see the wages", and still sees them |
| **Nobody gives what they don't have, and the last one who can give rights can't lose that.** | Whoever may hand out any role has all of them | The office makes itself head. Or nobody can let anybody in anymore |
| **A right that's taken away is gone at once, also in open sessions, stored answers, running jobs and links.** When the design allows a delay, it says how long. | Each place that keeps a right goes on by itself | They left at noon, and their export ran until three |
| **Whoever acts for somebody else stays visible as themselves.** Every request carries two names: whose rights count, and who is really there. | Later, nobody can tell the two apart | The log says that the customer deleted it |
| **A new right is in no role until the owner puts it in.** No role holds "everything". | "Everything" also covers what you build next year | The page about wages opens for every old "admin" |
| **Name the fields that go out, and the ones that may come in.** | A right to a record isn't a right to every field | The browser sends `report_open` along, and it gets saved |

When something else decides, such as an engine for relations, the rule can't stand in your query. Then it depends on how much this person may see:

| They may see | Do this | Look out for |
| --- | --- | --- |
| Most of it, or the search has few hits | Search first. Check the hits in one batch, and fetch on until the page is full | It takes a cursor, and not page numbers. The total is a query of its own |
| Up to about 1,000 things | Get the list of those, and search within it | The list can be cut short without an error. As of December 2026, OpenFGA stops at 1,000 things or after 3 seconds by default |
| A lot, and still a small part of all | Keep a copy of the rights in your database, and join. Check once more what you are about to show | The copy is late, so it still holds what was taken away a moment ago |

Steps: plan
1. List every way to this kind of record: page, list, search, total, export, report, interface, job, link in a mail.
2. Take the table of rights from the design. When a role, a right or a reach is missing there, ask the architect.
3. Find every place that keeps a right on the way: a session, a token, an object in memory, a stored answer, a link. Look up how long each one lasts. As of December 2026, Django keeps rights on the user object after the first check, and a token from Microsoft Entra holds for 60 to 90 minutes by default.

Steps: build
4. Put the rule in one place, and send every way through it.
5. When people already use it, let the old rule and the new one run side by side for a while. The old one decides, and each difference goes into the log.
6. Build the page on which the owner gives and takes. For a person, it shows what they may do and through which role. For a record, it shows who may see it. Every change leaves an entry: who gave what to whom, and until when.
7. For staff who act for a customer, begin with a list of what is open: looking. Closed is everything that asks for a fresh sign-in, such as the password, the mail address, the second factor and keys. So are giving rights, and acting for a third person or an administrator. It asks for a reason, shows a bar on every page, and ends by itself.

Steps: hand over
8. Tell the design engineer where the rule is, which ways use it, how long a right can go on, and how to see who may do what.

Tests that prove it

Type the table in from the design. `school` is a small database with one person for each role. Grade 1 belongs to the teacher's own pupil, and grade 2 to another one:

```python
TABLE = """
who      grade.read grade.change grade.export
teacher  own        own          -
office   all        -            -
head     all        all          all
stranger -          -            -
"""

def cases() -> list[tuple[str, str, set[int]]]:
    top, *rows = [line.split() for line in TABLE.strip().splitlines()]
    ids = {"own": {1}, "all": {1, 2}, "-": set()}
    return [(who, action, ids[cell]) for who, *cells in rows for action, cell in zip(top[1:], cells)]
```

```python
import pytest

@pytest.mark.parametrize("who, action, ids", cases())
def test_every_role_with_every_right(school: sqlite3.Connection, who: str, action: str, ids: set[int]) -> None:
    ask = {"me": who, "today": "2030-05-02", "action": action}
    assert {row[0] for row in school.execute(f"SELECT id FROM grade WHERE {MAY}", ask)} == ids

def test_no_role_holds_more_than_the_table_says(school: sqlite3.Connection) -> None:
    held = set(school.execute("SELECT role, action FROM role_right"))
    assert held == {(who, action) for who, action, ids in cases() if ids}
```

- Never build the table from the program's own data. Then it only proves that the code agrees with itself. The second test fails when a new right or role isn't in the table yet.
- Take a right away in the middle. The same session, a stored answer, an old link and a running export all stop.
- Go every way in as the same person. Each shows the same records, and the total is the number that opens.
- Let the office hand out the role of the head, and let the last head give the role away. Both are refused.
- As a helper, try each closed action by the page and by the interface. After the end, nothing that you started goes on.

What a break looks like
- A role name in a page, a template or a query.
- A page with 7 of 20 rows, although there are more.
- A query of its own for the export, "because it's faster".
- A log entry with only the customer's name, from a time when the help desk was in there. It's often the interface that forgets the second name, while the page has it.

When to push back
- "Admins may do everything." Bring the list of rights, and the one that will hurt.
- The design asks who can see a record, and its rules depend on facts. Bring the number of tries: each person with each record.
- The design wants an engine for a few roles and one database. Show that the two tables say every sentence.
- The design says "at once", and the rights stand in somebody else's tokens. Bring the minutes that it really takes.

Watch for
- **Products that join rules in their own way.** As of December 2026, Elasticsearch shows everything to somebody with a limited role and an unlimited one. Cedar skips a ban that ends in an error, and says so only in the diagnostics.
- **A search engine that hides the documents and still counts them.** Its totals, suggestions and ranking can give away words that nobody was meant to see.
- **Something that works for a person,** such as a job, a service or an AI agent. That person's rights count, and not its own.
- **Rights that hang on a name or a mail address.** A new account with the old name gets them. Use a number that never comes back.
- **New content after a right was taken away.** A check that uses an older list still shows it. Read the rights at least as fresh as the content.

Done when
- One rule decides, and every way on your list goes through it.
- Every cell of the table has a test, also each "no". A test fails when you take the rule out.
- You have taken a right away and seen when it stopped, everywhere.
- The owner has given and taken a right without you.

Then open
- `cache/access/logins_and_sessions.md` to end open sessions
- `cache/access/many_customers_in_one_system.md` when more than one customer is in there
- `cache/storage/stored_answers.md` when an answer is kept
- `cache/storage/audit_log.md` for who gave what to whom
- `cache/contracts/api_design.md` for what a refused request gets back
- `cache/slow_or_stuck/slow_queries.md` when the condition makes a list slow
- `cache/language_models/answers_from_your_own_documents.md` when a model answers from records with rights
