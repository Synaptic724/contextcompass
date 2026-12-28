# Modular monolith: coding version

Purpose
- Build a change so that each module stays the only place that decides its rules and changes its data, and the other modules can rely on what it promises.

Use it when
- The design entry or the design ticket says that the part is a module in a modular monolith.
- Your change needs data or work from another module.
- You write a job, a script, an import, a report or a migration that touches business data.
- Two requests can want the same thing at the same moment.
- A change in one module has to start work in another.

## Don't use it when

- **You work inside one module.** Write what is simplest there. Only rule 6, the check in the write, still counts. The other rules are about the boundaries between modules.
- **The design says "plain monolith".** Then one function for the key rule and a database constraint behind it are enough.
- **You are about to add an event for one thing that must happen now.** Call it directly. A direct call is easier to read, and it fails together with the change.

## What it looks like in code

**The layout.** One package for each module, one public file, and everything else private.

```text
shop/
    stock/
        __init__.py     empty, so that nothing leaks out through it
        api.py          the public interface
        _storage.py     private
    orders/             the same shape
    notices/            the same shape
    wiring.py           builds the real parts at startup and connects them
```

The web application, the workers and the scheduled jobs all start through `wiring.py`, from the same release.

**The operation of the owning module.** It works inside the caller's open transaction, checks the rule in the write, and returns an immutable value.

```python
"""stock/api.py: the only file of this module that other modules import."""
from dataclasses import dataclass
from sqlite3 import Connection
from typing import Union
from uuid import uuid4


@dataclass(frozen=True)
class Reserved:
    ref: str


@dataclass(frozen=True)
class Refused:
    reason: str


def reserve(work: Connection, key: str, item: str, count: int) -> Union[Reserved, Refused]:
    """Promise units of one item, inside the transaction that the caller opened."""
    if count < 1:
        raise ValueError("count must be at least 1")
    asked, ref = f"{count} of {item}", uuid4().hex
    claim = work.execute("INSERT OR IGNORE INTO stock_receipts VALUES (?, ?, ?)", (key, asked, ref))
    if claim.rowcount == 0:
        first = work.execute("SELECT asked, ref FROM stock_receipts WHERE key = ?", (key,)).fetchone()
        return Reserved(first[1]) if first[0] == asked else Refused("key_conflict")
    taken = work.execute(
        "UPDATE stock_units SET free = free - ? WHERE item = ? AND free >= ?", (count, item, count)
    )
    if taken.rowcount == 0:
        work.execute("DELETE FROM stock_receipts WHERE key = ?", (key,))  # a refusal keeps no receipt
        return Refused("sold_out")
    work.execute("INSERT INTO stock_reservations VALUES (?, ?, ?)", (ref, item, count))
    work.execute("INSERT INTO stock_outbox VALUES (?, ?, ?)", (uuid4().hex, "UnitsReserved", ref))
    return Reserved(ref)
```

- **The write carries the condition.** Zero changed rows mean that it didn't hold. Nobody gets the last unit twice.
- **The key names one intention of one caller.** Its receipt is the saved result. The same key with the same inputs gets the first result. With other inputs it is a conflict. Make the key unique in the receipts table, and claim it before the change. When two copies of one request race, the second one waits at the claim, and then gets the first result. If it only looked for a receipt first, it could hear "sold out" about its own order.
- **The outbox row is the event.** It is saved with the change. A worker, the relay, delivers it after the commit.

**Two modules in one transaction.** One module coordinates, and each one writes only its own tables. The open transaction is the one technical thing that they share, because both have to commit together.

```python
from sqlite3 import Connection
from typing import Union

from shop.stock import api as stock


def place(work: Connection, order: str, item: str, count: int) -> Union[stock.Reserved, stock.Refused]:
    with work:  # both modules' changes commit, or neither does
        held = stock.reserve(work, f"order/{order}", item, count)
        if isinstance(held, stock.Reserved):
            work.execute("INSERT OR IGNORE INTO orders VALUES (?, ?)", (order, held.ref))
        return held
```

**A consumer that survives repeats.** The saved event ID stops the same event. The version stops an older one that arrives late.

```python
from sqlite3 import Connection

SAVE = """INSERT INTO notices VALUES (?, ?, ?) ON CONFLICT(order_ref) DO UPDATE
    SET version = excluded.version, due = excluded.due WHERE excluded.version > notices.version"""


def apply(db: Connection, event_id: str, order_ref: str, version: int, due: bool) -> str:
    with db:  # the event ID and the change commit together
        new = db.execute("INSERT OR IGNORE INTO notices_handled VALUES (?)", (event_id,))
        if new.rowcount == 0:
            return "duplicate"
        changed = db.execute(SAVE, (order_ref, version, due))
        return "applied" if changed.rowcount else "stale"
```

This consumer needs only the latest state. One that has to react to every change, such as every canceled order, can't skip the older events.

**What an event carries.** Its own ID, what happened, the reference of the record and its version. Nothing personal. The consumer asks the owning module for the rest. When the answer is older than the event, it tries again later. When it is newer, it uses the newer state.

**A job that has to respect another module.** A nightly job takes items out of the catalog, and some of them have open orders. The job coordinates, in one transaction:
1. Catalog locks the item, through its public operation.
2. The job asks Orders whether open orders need the item.
3. Catalog decides. It removes the item, or it keeps the item and reports why.

Placing an order takes the same lock before it reads the item. Otherwise the two still miss each other.

**Another module's table, under a narrow role.** Sometimes your role may not write a table, and the entry still has to be in your transaction. Then the owning module offers a database routine for that one task, and your role gets the right to run it, not the right to the table. The routine runs with the rights of the role that owns it (a security-definer function). So fix its search path, name its tables in full, take the right to run it away from everyone, and give it back only to the roles that need it.

## Rules

The architect has the same rules, in the same words. 1 to 6 make it a modular monolith. 7 to 9 are choices, and they bind once they are in the design.

1. **One release carries everything: the web application, the workers, the scheduled jobs and the migrations.**
   - Why: one tested set works together. During the rollout, old and new copies still share the database for a while.
   - What breaks: a job that still starts from an old image keeps writing the old way, long after the release looks done.
2. **A module groups business work, not a kind of code.**
   - Why: a business change then stays in one place, beside its rule and its data.
   - What breaks: one package with all the rules and one with all the queries. Every change crosses both, and nobody can say where a rule lives.
3. **Each fact belongs to one module. Only that module's operations change it.**
   - Why: the operation does more than save a value. It checks the rule, saves the event and writes the log entry.
   - What breaks: a direct update skips all three, even when it happens to write the right value.
4. **Other modules use the public interface only. Nobody else touches a module's tables, not even from a script.**
   - Why: a module can change its tables freely while its interface holds. It can't warn a reader that it doesn't know about.
   - What breaks: a nightly import updates orders through a general SQL helper. It imports nothing from Orders, so the build stays green.
5. **The public interface gives business outcomes and immutable values. Rows, live objects and technology errors stay inside.**
   - Why: a row makes the table part of the promise. A live object lets a caller change a fact without asking.
   - What breaks: a dictionary with column names travels through three modules. A renamed column breaks all three, and no import shows why.
6. **A rule that must hold at once stays in one module, and that module checks it in the write itself.**
   - Why: between a check and a write, another request can do the same.
   - What breaks: two customers both read "1 left", and both get it.
7. **Modules form no cycles. Callbacks and event listeners count.**
   - Why: two modules in a cycle can't start, change or be tested apart.
   - What breaks: Orders runs a callback that imports Notices, and Notices imports Orders. To fix it, pass a value or a reference, move the sequence into an operation above both, or ask whether the two are one module.
8. **What the answer depends on commits in one transaction. What can follow is saved in that transaction: as a row for a worker when it's one known job, and as an event when several parts react to the fact.**
   - Why: two commits can end with one done and one lost.
   - What breaks: an event sent before the commit announces an order that was rolled back. An event sent after the commit, without being saved first, disappears in a crash.
9. **Processes that do different work use different database roles, each with only the rights that it needs.**
   - Why: the database doesn't know your packages. Only rights stop a write that the import check can't see.
   - What breaks: every process logs in as the table owner. Every table is open, and later nobody can say which process wrote a row.

## Steps

Plan
1. Name the module that owns the fact you change. When you can't, ask the architect.
2. List every way into this change: screens, links, imports, scheduled jobs, support scripts, and the old version during the rollout.
3. Write down the public operations that you call, add or change. A new module on your list, a new meaning for an outcome or wider access to data is a design change. Put it on the design ticket before you build.
4. Write down what commits together, and what follows as a saved job or an event.
5. Name the test that fails when the rule breaks.

Build
1. Start with one complete path: a real way in, the owning module, the real database and a result that you can see.
2. Put the condition into the write, or into a database constraint.
3. Save the event and the receipt in the same transaction.
4. Send jobs and scripts through the same public operations, under their own roles.
5. Add the new edge or the new public name to the build check. Never widen the check to make it pass.

Hand over
1. Tell the design engineer what changed: operations and outcomes, who uses whom, who writes what, events, jobs and roles.
2. Say what each test showed, and what nobody has checked.

## Tests that prove it

| Test | What it catches |
| --- | --- |
| Feed the import check a forbidden import in every spelling: the full path, a relative path, the package without its `api`, a private name through `api`, a star import, and a module that isn't on the list. Then feed it a cycle | A check that is green because it doesn't look |
| Start one module with only the modules on its list | A hidden need for something that another module sets up |
| Refuse a change, then read the old state. Repeat with the same key and the same inputs, then with other inputs | A refusal that changes something. A repeat that acts twice |
| Run the same examples against a stand-in and against the real module | A stand-in that is kinder than the real one |
| Two separate connections to the real database. Both see the same free unit before either one writes | A race. One wins, one gets the refusal, and there is one event |
| Make the event insert fail after the change is staged | Half a commit. Nothing may be saved |
| Run the job under its real role. One allowed change works. One direct write to another module's table is denied | Rights that are too wide |
| Deliver an event twice, then an older one late | A consumer that acts twice or goes backward |
| Keep one consumer down while another works | Progress that is shared by mistake |
| Run an old worker beside the new release | A state or a column that the old code can't handle |
| Go through a real way in and through the scheduled job itself | Wiring that no other test touches |

**Make each test fail once.** A plain "check, then insert" has to fail the race test when you force the order. One run with one winner proves nothing. For a denied write, aim at a row that exists, and check that the error is about rights on that table. Otherwise a typo or a missing row looks like protection. Never run this test as the role that owns the tables, because that role may do everything.

## What a break looks like

- SQL that names another module's table. Look first in jobs, imports, reports, repair scripts, triggers and migrations.
- An import of a private file, or a public file that passes on another module's private types.
- A shared package with a live `Order` class, a status table or a global database session.
- A `SELECT` for what is free, an `if`, and then a write without a condition.
- Two commits in one operation, or two modules that each open their own connection.
- A move that is built as "cancel, then reserve again". When the second step fails, the customer has nothing.
- A module that starts only after an unrelated one was loaded.
- A listener that calls back into the module that sent the event.

**When a fact changed and nobody used its operation,** look for a second writer:
1. Follow the chain that really ran: the version and the run of the job, its database session, the statement and the changed row. A shared login can't tell you which process it was, so keep the other explanations open until one route is proven.
2. Stop that route.
3. Repair what it saved, through the operations of the owning module. Setting an old status back by hand can collide with something valid that happened since.
4. Run the repaired job once with a change that is allowed, and once with a change that must be refused.

**When the code already breaks these rules in many places:** first stop the writes that do harm and the protected reads that nobody logs. List the other violations one by one, with someone who answers for each. Let the build refuse new ones, and shorten the list with every fix. Never exclude a whole module to get a green build.

## When to push back

Bring proof, and say what you would change.

- **The design puts one rule into two modules.** Show the order of two requests that breaks it.
- **Almost every change touches the same two modules.** List the last changes, and say why each one crossed. One shared decision means that they should merge. One module that reads the other's private status means that the interface is wrong.
- **The interface has no outcome for something that happens.** Show the case.
- **The design uses an event, and the user needs that answer now.** Show what the user would see.
- **One page needs many calls in a row.** Show the measured time.
- **A module only passes values on.** Show that it has no rule and no fact of its own.
- **The rule needs another module's table.** Don't build the shortcut. Say which fact you need, and why the interface can't give it.

## Watch for

- **Two connections are two transactions,** even to the same database.
- **Nothing has happened before the commit.** Don't send, publish or report from inside the transaction.
- **A commit can be unknown too.** When the connection drops during the commit, look up the receipt before you answer.
- **A lock on rows that don't exist locks nothing.** When a search for conflicts finds no rows, two requests can both go on. Use a constraint, or lock a record that always exists, before you read.
- **Every writer has to use the same guard,** in the same order when there are several. Hold it from before the read until after the write.
- **A range needs a range check.** When a van is booked by the hour, one row for each start time misses a booking that starts later and overlaps.
- **Turn only the expected error into a refusal.** Name the constraint. "Sold out" for every database error hides real faults.
- **A refusal without a receipt can turn into a success on a repeat.** Save the refusal too, if the interface promises the same answer.
- **Keep your own choice out of the key's inputs.** Suppose that Stock picks the warehouse. Save that in the receipt, or a repeat conflicts with itself when Stock would now pick another one.
- **A key isn't a permission.** Check the caller again when they ask what happened to a request.
- **A listener in the same process isn't in your transaction by itself.** When it has to succeed, call it directly.
- **"Sent" isn't "delivered".** Use the same key for every attempt at a provider. After a lost reply, or when a worker takes over from one that crashed, ask the provider before you send again. A key helps only if the provider recognizes it.
- **Old work can be out of date.** Before a worker acts, check that the work is still due.
- **A read that has to be logged:** save "started", read, save "completed", then hand the data out. Commit each entry on its own. When one can't be saved, stop. Inside the later transaction, a rollback would erase the trace of a read that happened.

## Done when

- The change goes through the owning module, from every way in on your list.
- The race test and the broken event insert have each failed once, and pass now. So has the denied write, if the design separates the database roles.
- The build check covers the new names and the new edges.
- The real job ran under its real role.
- An old copy and a new copy can use the same database during the rollout.
- The ticket says what changed for other modules, and what nobody has checked.

## Then open

- `cache/failure/transactional_outbox.md` to save events and deliver them.
- `cache/failure/idempotency_keys.md` for repeats.
- `cache/storage/unit_of_work.md` when several modules commit together.
- `subjects/rules_that_must_never_break.md` for guards under competing writes.
- `cache/dependencies/hexagonal.md` when the rules of a module have to run without its database.
- `cache/judging/conformance.md` for the build check.
- `cache/data/schema_evolution.md` when you change stored data.
- `cache/deployment/microservices.md` when the module becomes a service.
