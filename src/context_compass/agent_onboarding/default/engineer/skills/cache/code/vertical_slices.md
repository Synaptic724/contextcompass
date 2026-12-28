# Vertical slices: coding version

Purpose
- Build one request from its entry point to its query in one place, and change shared facts only through their guard.

Use it when
- The design entry or the ticket for this part names vertical slices
- You add or change a request in code that is grouped by request
- You are about to call another slice, or to merge two pieces of code that look alike
- You move a request out of shared controllers, services and repositories

## Don't use it when
- The change is about something shared: a guard, a policy, a storage format or an event. That is work on the shared part, and its owner has to agree. Don't hide it inside a slice. Rules 5 to 7 and the tests of each shared rule still count.
- The part is designed in layers. Follow its table of allowed uses.

One thing to leave out, while the rest still counts: when one function with its query does the job, that already is a slice. Don't put a service class, a repository, an interface or a dispatch tool around it.

## What it looks like in code

```text
shop/
    features/
        reserve_item/          routes, screens, handler with its types, tests
        swap_item/             the same
        release_reservation/   the same, with the route for the link in the reminder
        find_free_items/       routes, the query, tests
    shared/
        stock.py               the guard for free units
        status.py              which status each change may start from
        privacy.py             protected reads, with the access log
        outbox.py              records events and passes them on
        request_keys.py        a repeated request takes effect once
        db.py                  connections and transactions
    web.py  jobs.py  messages.py   entry points that serve several slices
    main.py                    starts the program and connects the parts
```

- Tests and screens sit with their slice. A new field on a form changes one folder.
- Shared files are named after what they do, never `common` or `utils`. Each one is in the shared register, the list of what is shared, why and by whom.
- An entry point reads the identity and the input, builds the slice's request, calls the handler, and turns the result into an answer. It decides nothing. It can call the handler directly, without a dispatch tool.
- An entry point that serves several slices stays outside of them. The reader of text replies knows that "X" means release. The slice knows what releasing means.

| Code in | May import | Must not import |
| --- | --- | --- |
| A slice | Itself, shared code, approved outside packages | Another slice, an entry point |
| Shared code | Other shared code, approved outside packages | A slice, an entry point |
| An entry point | Slices and shared code | Nothing else is limited |

The guard, in `stock.py`. A guard is the one piece of shared code that checks a rule and writes, in one protected step:

```python
import sqlite3

class OutOfStock(Exception):
    """No unit of the item is free."""

def take_unit(db: sqlite3.Connection, item: str) -> None:
    """Take one free unit, or refuse. The caller holds the transaction."""
    taken = db.execute("UPDATE stock SET free = free - 1 WHERE item = ? AND free > 0", (item,))
    if taken.rowcount == 0:
        raise OutOfStock(item)

def return_unit(db: sqlite3.Connection, item: str) -> None:
    """Make one unit free again. The caller holds the transaction."""
    db.execute("UPDATE stock SET free = free + 1 WHERE item = ?", (item,))
```

The status rule, in `status.py`. Three slices change a status, so they all ask here:

```python
CHANGES_FROM = {"swap": {"open"}, "release": {"open"}, "hand_over": {"open"}}

def allows(change: str, status: str) -> bool:
    """Say whether a reservation with this status may still make this change."""
    return status in CHANGES_FROM[change]
```

A command, in `swap_item`:

```python
import sqlite3
from dataclasses import dataclass
from typing import Union

from shop.shared.status import allows
from shop.shared.stock import OutOfStock, return_unit, take_unit

@dataclass(frozen=True)
class SwapItem:
    """A customer wants the reservation to hold another item."""
    reservation_id: int
    new_item: str

@dataclass(frozen=True)
class Swapped:
    """The reservation holds the new item, and a unit of the old one is free."""
    new_item: str

@dataclass(frozen=True)
class Refused:
    """Nothing has changed."""
    reason: str

def swap_item(db: sqlite3.Connection, request: SwapItem) -> Union[Swapped, Refused]:
    """Move one reservation to another item, in one commit."""
    try:
        with db:  # commits at the end, and rolls back when an exception gets out
            db.execute("BEGIN IMMEDIATE")  # the write lock comes before the first check
            row = db.execute("SELECT item, status FROM reservation WHERE id = ?",
                             (request.reservation_id,)).fetchone()
            if row is None or not allows("swap", row[1]):
                return Refused("this reservation can't change any more")
            take_unit(db, request.new_item)
            return_unit(db, row[0])
            db.execute("UPDATE reservation SET item = ? WHERE id = ?",
                       (request.new_item, request.reservation_id))
            db.execute("INSERT INTO outbox (event, item) VALUES ('unit freed', ?)", (row[0],))
    except OutOfStock:
        return Refused("no unit of that item is free")
    return Swapped(request.new_item)
```

- The permission check is left out here. It belongs in this handler: customers for their own reservation, staff for any.
- The table has `CHECK (free >= 0)` behind the guard. The constraint has the last word, and it also stops writers that nobody thought of. The guard only refuses earlier, and in better words.
- There is no repository, no service class and no interface to mock. The SQL sits where it is used. `take_unit` exists because several slices share a rule, not because a layer wants a class.
- The handler gets the connection from outside. One that opens its own is hard to test.
- Start every slice like this, as a plain procedure (a Transaction Script). When conditions about the state of one thing pile up, move them into a small object in the same folder. The object decides what is true of this reservation. The guard decides what is true between all of them.
- A query returns exactly what its screen needs. It takes no lock, and it may check less than the guard does. Then the screen says "free right now", and the command may still refuse.
- When two slices need the same long join with the same meaning, share a named query. When the meanings may part later, keep two copies.

## Rules
The bold words are the same in the design version.

1. **One request, one slice. Split when the outcome differs, not when only the channel or the permission does.**
   - Why: a copy for each channel drifts away from the others.
   - What breaks: one of four release handlers forgets the event, and the next customer in line never hears of the free unit.
2. **A slice holds everything that only it needs: entry points, screens, request and result types, checks, queries and tests.**
   - Why: what changes together can then be read, changed and tested together.
   - What breaks: a field for one request turns up as an optional field in the form of another.
3. **Nothing is shared because it looks alike. Share only what passes the sharing test.**
   - Why: a merged rule can only change for all of its callers at once.
   - What breaks: the owner cuts the reservation time from 14 days to 7, and the right to return shrinks with it.
4. **A slice never uses another slice. It doesn't import one, and it doesn't call one's handler.**
   - Why: the other slice commits by itself, and it brings its own effects and its own rules.
   - What breaks: a swap built as "release, then reserve". The release commits and announces a free unit. Somebody else takes the last unit of the new item. The reserve refuses, and the customer has neither. The other order is no better. For a while the customer holds both, and keeps both when the release fails.
5. **Shared code never uses a slice.**
   - Why: every slice that uses the shared code would then depend on that one slice.
   - What breaks: a shared module passes on a function of another slice, and a check that only looks between slices stays green.
6. **Every shared thing has an owner and a reason, written in the shared register.**
   - Why: somebody has to be able to say if a change is right for all of its users.
   - What breaks: a `helpers` module fills up with business decisions that nobody can explain.
7. **A rule that spans slices is enforced in one place, and every writer goes through it. Jobs and scripts are writers too.**
   - Why: copies differ in small ways, and the weakest copy decides.
   - What breaks: every screen keeps the rule, and a nightly job reserves units that aren't on the shelf.
8. **Everything that a command changes commits together. Work that comes after the commit is recorded in the same commit.**
   - Why: anything can happen between two commits, and the second one can fail.
   - What breaks: a unit is free and nobody is told. Or somebody is told, and the change was rolled back.
9. **A query changes nothing, and its answer is only advice. The command checks again when it writes. A query may still record who looked at protected data.**
   - Why: somebody else can write between the look and the order.
   - What breaks: two customers are promised the same last unit.
10. **A feature change stays in one slice, unless a shared rule changes. New stored data also needs a migration, and that is shared work.**
    - Why: then everybody can see how far a change reaches.
    - What breaks: one change edits five slices in the same way. That is a shared rule that nobody has named.

The sharing test. Share a rule only when all four answers are yes:
1. Do both mean the same thing to the business?
2. Does one person decide both?
3. Must both change at the same moment?
4. Would a promise break if one changed and the other didn't?

- When the answers are mixed, share only the neutral part, such as the arithmetic. Keep each value and its meaning in its own slice.
- One owner for both is not enough. That coincidence is the hardest one to spot.
- The code can't tell you the first two answers. **Ask on the design ticket before you merge.** Look at the "not shared" lines in the design first. The question may be settled already.

## Steps

Plan:
1. Read the slice's contract, the writer table (who changes which fact) and the shared register. They are in the design docs, or the design entry says where. Do this before you look for code to reuse.
2. Name the facts that you will change, and the guard or the shared rule for each. Name the protected data that you will read, and the shared read for it.
3. Say whether the change stays in one slice. If it touches several, name the shared rule that changes.
4. Say what the design doesn't have yet. Then wait for the architect's answer:

| Change | Design first? |
| --- | --- |
| The inside of one slice, such as a function that becomes an object | No, as long as its contract stays the same |
| A new slice | Yes. The slice list changes, and often the writer table |
| A rule becomes shared | Yes. The shared register gets a line with an owner |
| A shared rule is split | Yes. Its line goes, and a "not shared" line comes |
| A slice's model becomes a shared one | Yes. It is a new shared thing |
| Two slices become one, or one becomes two | Yes. The slice list changes |
| A slice is retired | Yes. The records of past requests stay readable |

Build:
1. If this is the first slice that needs a guard, build the guard with it.
2. Take one slice all the way: a real entry point, the real database and the guard. Then start the next one.
3. Give the slice its own request and result types.
4. Put everything that the command changes into one transaction, with the guard inside it and the event row beside it.
5. Call outside systems only after the commit. Sometimes the saved work is no use without the answer, such as a unit that is held for a payment that can't start. Then end it at once in a second short transaction when the call fails, and have a job that cleans up when that fails too.
6. Add the slice to the tests of every shared rule that it writes under.

Hand over:
- Tell the design engineer which slice now writes which fact, which shared things it uses, and which event fields are new.
- List the look-alikes that you left apart, with the reason.

When you move a request out of layers:
1. Pin down today's behavior with tests through the real routes: every outcome, the clashes and a lost reply. They pass before and after.
2. Move the request type, the checks, the handler and the queries. Keep calling the guarded write that exists.
3. Point the old route at the new handler. Two pieces of code never decide the same thing.
4. Change a shared type in three stages: add the new form beside the old one, move the callers, remove the old form.
5. While old and new versions run side by side, both write through the same guard and the same constraints.
6. Remove the old code only when no route, job or script calls it. The writer table says where to look.
- A dry run that only computes results proves nothing about the real write.

## Tests that prove it

| Test | What it proves, and what it doesn't |
| --- | --- |
| The handler against a real database, for every outcome in the contract | The slice keeps its contract. Not that any route reaches it |
| Every channel, through its real route | The right handler gets the right request. Not the requests that you didn't send |
| Every shared rule, through every writer of that fact, with its edge cases | Every listed writer obeys. Not the writers that are missing from the list |
| Two connections that want the same thing, on the same kind of database as in production | The check and the write can't be split. One winner can be luck, so try to get both checks in before either write. A good guard doesn't allow it |
| A command through its route, then the event, then the receiver. Then the same event again | The event's fields still fit, and a repeat does no harm |

- Use stand-ins for outside systems only, and test those systems for real somewhere else.
- Keep the tests of a shared rule beside the shared code. They belong to no single slice.
- After a refusal, look at what must not have changed:

```python
import sqlite3

from shop.features.swap_item.handler import Refused, SwapItem, swap_item

def test_refused_swap_changes_nothing(db: sqlite3.Connection) -> None:
    """The customer keeps the old item, and nobody hears that it is free."""
    result = swap_item(db, SwapItem(reservation_id=1, new_item="jacket L"))
    assert result == Refused("no unit of that item is free")
    assert db.execute("SELECT item, status FROM reservation").fetchall() == [("jacket M", "open")]
    assert db.execute("SELECT event FROM outbox").fetchall() == []
```

The fixture `db` opens a real database with one open reservation for a medium jacket, and no large jacket in stock.

The import check in the build reports two things:
- What must not be there: a slice that imports another slice or an entry point, and shared code that imports either. Resolve relative imports first. `from ..release_reservation import handler` uses another slice too.
- What is missing: a slice that the writer table lists, and that never imports the guard. It writes around the guard, or the table is old.

| The import check can't see | This can |
| --- | --- |
| SQL in a string that changes a shared fact | A text search for statements that write the table outside the guard's file, and a constraint in the database |
| A protected column that is read without the log | A search for the column names outside the shared read, and a test that every read leaves an entry |
| An event whose fields have changed. Nothing connects the two slices | A test from the real route to the receiver |
| A job or an admin script that writes directly, maybe from outside the code tree | A list of every program that connects to the database, and a database role of its own for each job |

- Database roles can't tell one slice from another. All slices run in one program, under one role.

## What a break looks like

| In the code | What it is | Do this |
| --- | --- | --- |
| `features/orders/` holds a controller, a service and a repository for every order request | Layers with new names | Split by request. Keep a feature folder only when the design chose that |
| Two handlers with nearly the same body and a small difference in one check | A slice for each channel or person | One handler. The difference goes into the permission check |
| One handler with a branch for each changed field | A generic update | One slice for each intent |
| A handler calls another slice's handler | Chained slices | One slice, one commit, the shared guard |
| Similar checks of the same fact in several slices | A copied rule | One guard with a constraint behind it, tested through every writer |
| A constant that its callers would describe in different words | Two rules, merged by mistake | Split it, and ask for a "not shared" line in the design |
| `common`, `utils`, or a shared module that imports a slice | Shared code without an owner | Give each piece a name and an owner, or put it back into its slice |
| A request class with fields that are always empty for some callers | A shared type that grows | One type for each slice |
| A wrapper around every handler applies a business rule, and treats a missing value as "allowed" | A hidden policy | Keep wrappers technical. A slice that needs the rule calls it by name |
| A handler that is hundreds of lines long, with deep branches on a status | A script that nobody refactored | Move the rules about that one thing into an object |
| A job or script writes the table with its own SQL | A forgotten writer | Send it through the guard, and get it into the writer table |
| Slices copy data from each other and keep it in step | Slices treated as services | One database for one application |

## When to push back
Bring the proof, not only the opinion.

| The design says | Push back when | The proof |
| --- | --- | --- |
| Do A, then B | They commit separately, and a failure in between breaks a promise | A test in which somebody else gets in between |
| Share this rule | Its callers mean different things by it | One change that should reach only one of them |
| Keep this local | Two slices answer the same case differently, and it is meant to be one rule | The case, with both answers |
| Apply this in a step around every request | It hits requests that it isn't about | A query, or a request without that field, and what happens to it |
| These are all the writers | A job or a script writes too | The statement, and what starts it |
| Ports, presenters or a fixed set of classes for every slice | They protect nothing in this one | What goes in and what comes out of each of them, unchanged |
| Every slice owns its tables | A rule spans them | The two commits that the rule would need |
| Slices | Most changes cross many of them | The last ten feature changes, with the folders that each one touched |

## Watch for
- **The same rule with different inputs.** One slice passes a time with its offset, another one a local time without it. On the night when the clocks change, the same rule gives two answers. Let a shared rule refuse a value that can be read in two ways. Convert in the same way at every entry point, because the rule can't see that an offset is wrong:

```python
from datetime import datetime, timedelta

RETURN_TIME = timedelta(days=14)

def may_return(bought_at: datetime, now: datetime) -> bool:
    """Say whether the item can still go back. Exactly 14 days is still in time."""
    if bought_at.utcoffset() is None or now.utcoffset() is None:
        raise ValueError("may_return needs times with an offset")
    return now - bought_at <= RETURN_TIME
```

- **A check and a write as two steps.** SQLite needs `BEGIN IMMEDIATE` before the first check. In PostgreSQL's default level, Read Committed, two requests can both see a free place and both insert. Put the rule into a constraint. For times that overlap, that is an exclusion constraint on the range, one for each thing that can be taken. Leave canceled rows out with a condition, and try it on a throwaway database.
- **A retry after a lost reply.** The customer's own first success blocks the second try. They read "out of stock" about the unit that they already have. Every command that can be called from outside needs a request key. Save the key, the content and the outcome in the same commit. The same key with the same content gets the first outcome again. The same key with other content is an error.
- **An outside call inside the transaction.** The write lock stays for as long as the other system takes.
- **An event that comes twice.** The receiver first checks whether the work is done already.
- **An event's fields.** They are a contract between slices. A change to them is a change to something shared.
- **An import that fails, or never runs.** Replace the data in one transaction. Then a failure leaves yesterday's data, not half of today's. An import that never ran raises no error at all, so check how old the data is.
- **`NOT IN` in shared SQL.** With one `NULL` in the list, it finds nothing. `NOT EXISTS` still works.
- **"New features only add code."** That is true only while no shared rule changes.
- **Your own hurry.** Copying a rule or writing the SQL is quicker than looking for the guard. This style invites exactly that mistake. Read the shared register first.

## Done when
- Every outcome in the contract has a test, and every channel has one through its real route
- Every fact that you change goes through its guard or its shared rule, and the slice is in the tests of that rule
- No import goes from slice to slice, or from shared code to a slice
- Everything commits once, and later work is recorded in that commit
- The design engineer knows which facts, shared things and event fields are new

## Then open
- `cache/storage/transaction_script.md` for the inside of a simple slice
- `cache/storage/domain_model.md` when its rules outgrow one function
- `cache/failure/transactional_outbox.md` when work follows a commit
- `cache/failure/idempotency_keys.md` when a command can be sent twice
- `cache/principles/which_one_fits_duplication_and_coupling.md` when you can't decide whether two pieces of code are one rule
- `subjects/rules_that_must_never_break.md` when you write or change a guard
