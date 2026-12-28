# Many customers in one system: coding version

Purpose
- Make sure that nobody ever meets somebody else's data, everywhere it goes.

Use it when
- Several companies share the system, and you add a table, a job, a file or a report.
- You write a query, a job or an export, and can't say where the customer in it comes from.
- The database has row rules (row-level security, RLS), and you have to know what goes around them.
- One customer has to be moved, put back or deleted, and the others mustn't notice.

## Don't use it when
- Somebody has seen another customer's data. Stop that first: `cache/incidents/security_incident.md`.
- They are branches of one business that may see each other's records. That's a reach in `cache/access/roles_and_rights.md`.
- The design doesn't say how customers are kept apart. Ask the architect, because changing the way later is expensive.

Most products call a customer a tenant.

## What it looks like in code
A tool rental for many companies. A type of its own says whose data a piece of work may touch, so a plain text from the request doesn't fit where a `Customer` is asked for:

```python
import sqlite3
from dataclasses import dataclass

class NoCustomerError(Exception):
    """Nobody has settled whose data this is about, so nothing runs."""

@dataclass(frozen=True)
class Customer:
    """Whose data this work may touch. A request gets one only from `enter`."""
    id: str
```

```python
def enter(db: sqlite3.Connection, person_id: str, wanted: str) -> Customer:
    """`wanted` comes with the request, and only chooses. Today's membership decides."""
    row = db.execute("SELECT c.id FROM member m JOIN customer c ON c.id = m.customer_id "
                     "WHERE m.person_id = ? AND c.id = ? AND c.state = 'open'", (person_id, wanted)).fetchone()
    if row is None:
        raise NoCustomerError(wanted)
    return Customer(row[0])

def rentals(db: sqlite3.Connection, customer: Customer) -> list[tuple[int, str]]:
    return db.execute("SELECT id, tool FROM rental WHERE customer_id = ? ORDER BY id", (customer.id,)).fetchall()
```

Behind the code stands the database. In PostgreSQL, when all customers share the tables:

```sql
ALTER TABLE rental ENABLE ROW LEVEL SECURITY;
ALTER TABLE rental FORCE ROW LEVEL SECURITY;  -- binds the owner of the table too
CREATE POLICY own_customer ON rental          -- holds for new rows as well
    USING (customer_id = current_setting('app.customer')::uuid);
-- first in every transaction, with the customer from `enter`. "true" ends it with the transaction
SELECT set_config('app.customer', $1, true);
```

- With `uuid`, a missing customer ends in an error, on a fresh connection and on a used one. With a text column it doesn't. After the first use, the setting is an empty text, the rule finds no rows, and a job reports "0 done".
- This stops a condition that somebody forgot. It doesn't stop somebody who can run SQL as the application, because any role may set any customer.
- With a schema for each customer, `search_path` is a setting of the same kind. With a database for each, look the right one up by the customer from `enter`.

## Rules
The architect works by the same rules in the same words.

| Rule | Why | What breaks without it |
| --- | --- | --- |
| 1. **The customer comes from the checked sign-in and today's membership. What the request says only chooses.** | Anybody can change an address or a header | `?company=elm`, and Elm's orders open |
| 2. **Without a customer, nothing runs.** There is no default, and no "then all of them". | A missing value is an easy mistake | A nightly job without a customer works through everybody |
| 3. **Two layers keep customers apart: the condition in the code, and the rights of the database behind it.** | One forgotten condition is enough. The filter that an ORM adds doesn't cover SQL written by hand, and often not what gets saved | One report shows everybody |
| 4. **Every key holds the customer: of a row, a reference, a stored answer, a file, a job and a repeat.** | The database checks references and unique rules without the row rules | A payment at Elm points at a rental of Ash. "This address is taken" tells Elm who is with Ash |
| 5. **What all customers share is on a list. Everything else belongs to one.** | Otherwise nobody has to decide about a new table | The new table has no customer, and nobody notices |
| 6. **What goes across all customers is a way of its own, with a right and an entry in the log.** | A normal way with the filter off can be reached by mistake | A customer opens the report about everybody |
| 7. **Each customer has a limit of their own, where it gets tight.** | A limit at the door doesn't protect connections, a queue or the processor | One import, and everybody waits |
| 8. **One customer can be put back, taken out and deleted alone, and somebody has tried it.** | It's needed on a bad day | A restore takes everybody back to Monday |

Where it gets lost:

| Where | How | What to do |
| --- | --- | --- |
| A connection that is used again | A setting stays on it. A canceled request leaves its answer there, and the next one reads that | Set the customer in each transaction. After a cancel, throw the connection away. Compare the customer in the answer with the one that you asked for |
| Something that outlives a request | A global value, a reused object, a background thread | Hand the customer over as a parameter, or clear it at the end, whatever happens |
| A stored answer | The key lacks the customer, the role or the language | Put in everything that changes the answer. Check the right before you read it |
| A proxy or a network of copies (CDN) | It ignores your headers, or leaves the cookie out of its key | Send `Cache-Control: private` or `no-store`. Then ask as two customers through the real address |
| A job or a message | Its customer is missing, or stands in a field that anybody can fill | Write it in from the checked request. When it runs, call `enter` again, because a lot can have changed since the click. A nightly job takes the customers one by one from their list |
| A search index | Somebody forgets the filter. Totals, suggestions and ranking count everybody | An index for each customer, or one function for every search, without suggestions |
| A file | Its folder is taken for a protection | Check the right. Then make a link for one file, one action and a short time |
| A mail or an export | The address comes from one place, and the content from another | Build both from the same `Customer`, and compare right before it goes out |

What goes around row rules, in PostgreSQL:

| What | What to do |
| --- | --- |
| The owner of a table without `FORCE`. An administrator and a role with `BYPASSRLS`, always | The application signs in as none of them. Migrations have a role of their own |
| A view, and a function with `SECURITY DEFINER`, when their owner isn't bound. They read with the owner's rights | For a view, `security_invoker = true`, since version 15. For a function, an owner who is bound |
| A materialized view, and one partition of a table when it's named directly | No rights on them for the application, or a condition of their own |
| A second rule, such as one for the help desk. Several are joined by "or" | Give it `TO` a role of its own, which the application doesn't have |
| `TRUNCATE`. And `COPY FROM` is refused, so somebody loads with a stronger role | No right to `TRUNCATE`. Load into a table beside it, and move the rows over as the customer |
| A hole in the database | Install the updates. The last one was closed in November 2026, with 18.7, 17.12, 16.16 and 15.20 |

- A row that a rule hides gives no error. "0 rows changed" can mean the wrong customer.
- Under row rules, a search for the first letters of a word can't use its index. An index that begins with the customer helps.
- In SQL Server, the owner is bound too, and history tables need rules of their own. MySQL had none in 2025. Look it up for yours.

## Steps
Plan
1. Take three things from the design: how customers are kept apart, the list of what they share, and what goes across all of them.
2. List every place from the first table that your change touches. Write next to each where its customer comes from.

Build
3. Put the customer first in every key and every index. Give the rows that are there to the first customer before the second one comes (`cache/data/schema_evolution.md`).
4. Write the condition and the row rule. Then take the condition out once, and see the row rule hold.
5. Write the customer's number into every log line and every measurement. Otherwise nobody can say who slows down the rest.

One customer alone. On the live system, it takes the owner's yes, or a line in `special_instructions/live_system.md`:

| What | How |
| --- | --- |
| Delete | First a state that takes no new work. End the sessions and keys. Then go through the tables, files, index, stored answers and waiting jobs. Files go by the exact start of their name: `ash/`, because `ash` also fits `ash-west/`. Backups follow when they expire, and a restore repeats the deletion. An encryption key goes last, when nothing that has to be kept needs it anymore, backups too |
| Put back | Restore the backup into a database beside the live one. Copy only this customer's rows. Then apply today's memberships and deletions, and settle what was open (`cache/running/recovery.md`) |
| Move | Close this customer. Copy, and compare the counts. Change the list that says where they are, and open again |

Hand over
6. Tell the design engineer both layers, the role that the application uses, the shared tables, every way across all customers, and what you haven't tried.

## Tests that prove it
Ask the database itself for its tables. A list by hand forgets the same table that somebody forgot to protect:

```python
SHARED = {"customer", "tax_rate"}  # from the design

def holes(db: sqlite3.Connection) -> list[str]:
    """Tables that nobody has sorted, and keys that reach from one customer to another."""
    found = []
    for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall():
        if table in SHARED:
            continue
        columns = {row[1]: row[3] for row in db.execute(f'PRAGMA table_info("{table}")')}
        if not columns.get("customer_id"):  # it's missing, or may be empty
            found.append(f"{table}: a row can be without a customer")
        for _, index, unique, *_ in db.execute(f'PRAGMA index_list("{table}")').fetchall():
            if unique and "customer_id" not in {row[2] for row in db.execute(f'PRAGMA index_info("{index}")')}:
                found.append(f"{table}: a unique rule over all customers")
        references: dict[tuple[int, str], set[str]] = {}
        for number, _, target, column, *_ in db.execute(f'PRAGMA foreign_key_list("{table}")'):
            references.setdefault((number, target), set()).add(column)
        for (_, target), used in references.items():
            if target not in SHARED and "customer_id" not in used:
                found.append(f"{table}: can point at another customer's {target}")
    return found
```

PostgreSQL has the same in its catalog: `pg_constraint` for the keys, `pg_class.relrowsecurity` for tables without row rules, `pg_policies` for the rules, and `pg_roles` for what the application's own role may skip. In SQLite, `id INTEGER PRIMARY KEY` has no index of its own, so `holes` passes over a table with that key.

Then give two customers the same record numbers, and each a striking word. Go every way as both of them:

```python
from itertools import product
from typing import Callable, Mapping

def strangers(ways: Mapping[str, Callable[[str], str]], words: Mapping[str, str]) -> list[tuple[str, str]]:
    """The ways that show a customer somebody else's word, or not even their own."""
    wrong = []
    for (way, go), (customer, own) in product(ways.items(), words.items()):
        seen = go(customer)
        if own not in seen or any(word in seen for word in words.values() if word != own):
            wrong.append((way, customer))
    return wrong
```

- A way returns everything that came out: the page, the file, the mail, the log. Every new way goes on the list.
- Run it with the application's own role, through its real pool, and both customers over one connection. An administrator's connection passes or fails for the wrong reason.
- Cancel requests in the middle while both customers work, and compare the answers.
- Let one customer send far too much. The other one still gets answers in time.
- Put back, delete and move one of the two. Count the other one's rows before and after.

## What a break looks like
- `company_id` is read from the address or the form, and goes straight into the query.
- `if customer is None:` is followed by a query without a condition.
- The pages are right, and a report or a search shows too much.
- It happens rarely, under load, and never on your machine. Look at connections and shared objects.
- "This mail address is already in use", for an address that this customer has never seen.

## When to push back
- The design names one layer. Take the condition out of one query, and show what comes back.
- A customer wants a column or a table of their own. Show what each change of the tables costs from then on.
- The design promises one customer's data back within an hour. Show the time that your trial took.

## Watch for
- **A person who belongs to two customers.** With two open windows, the last choice counts for both. Let every request name the one that it's about.
- **A customer's own web address.** Ask for proof that it's theirs. Take it out when they leave, or somebody else can claim it.

## Done when
- `holes` finds nothing, and names a table that you planted.
- `strangers` finds nothing, and names a way whose condition you took out.
- The application's own role can't skip the row rules, and you have tried it.
- One customer was put back, deleted and moved in a test place, and you wrote down the time.

## Then open
- `cache/access/roles_and_rights.md` for who may do what inside one customer
- `cache/storage/stored_answers.md` for kept answers and copies on the way
- `cache/failure/rate_limiting.md` and `cache/failure/bulkheads.md` for a limit for each customer
- `cache/running/recovery.md` before you put anything back
- `cache/data/deleting_personal_data.md` when people's data goes with the customer
- `cache/language_models/answers_from_your_own_documents.md` when a model searches in shared documents
