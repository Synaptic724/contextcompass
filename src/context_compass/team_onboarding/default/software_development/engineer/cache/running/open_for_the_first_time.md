# Open it for the first time: coding version

Purpose
- Bring the old records over without losing or doubling one, and know at any moment whether you can still go back.

Use it when
- A new system takes over from an old one, and its customers, orders or files have to come along.
- Orders keep coming in while the records move.
- Somebody says "the totals match", and wants to open.
- A plan says "if it goes wrong, we go back", and doesn't say until when.

## Don't use it when

- Nothing has to come along. Then only the backup and the check from outside are left.
- The records stay in their store, and only their form changes (`cache/data/schema_evolution.md`).
- The old one can't be shut at all. Then the architect designs how the right to write moves over, while new orders wait in a queue.

## What it looks like in code

**Each moved order carries its old number, and the database keeps that number unique.** So the move can run again. It adds what is missing, and corrects what differs:

```python
import sqlite3


def move(db: sqlite3.Connection, orders: list[tuple[str, str, int, str]]) -> None:
    """Add or correct orders by their old number. Run it only before the opening. It sends nothing."""
    with db:
        db.executemany(
            "INSERT INTO orders (old_number, customer, cents, state) VALUES (?, ?, ?, ?) "
            "ON CONFLICT (old_number) DO UPDATE SET customer = excluded.customer, "
            "cents = excluded.cents, state = excluded.state",
            orders,
        )
```

**The comparison looks at every order, from both sides:**

```python
from collections import Counter
from typing import NamedTuple


class Order(NamedTuple):
    """What has to be the same after the move. Both sides get translated into this form."""

    old_number: str
    customer: str
    cents: int
    state: str


def compare(old: list[Order], moved: list[Order]) -> dict[str, str]:
    """Say what is wrong, by old number. Empty means that every order is there once, and equal."""
    lost = {order.old_number for order in Counter(old) - Counter(moved)}
    extra = {order.old_number for order in Counter(moved) - Counter(old)}
    known = {order.old_number for order in old}
    wrong = {number: "different" if number in extra else "missing" for number in lost}
    for number in extra - lost:
        wrong[number] = "doubled" if number in known else "not in the old one"
    return wrong
```

- Write it from the design, not with the code of the move. Otherwise it repeats the same mistake.
- Somebody who knows the records looks at a few on both screens, the odd ones first.
- Every difference gets a kind: the script is wrong, the comparison wasn't fair because the old one has changed since, or a record would get another meaning. The last one is the owner's decision.

**What comes in while it moves** depends on how long the old one may be shut:

| It may be shut for | Do this |
| --- | --- |
| The move, the comparison and the way back | Shut it, move, compare, open. Nothing comes in. That's the easiest way |
| Less than that | Move everything while it still runs. Then shut it, run the whole move again, and compare. The second run has to correct, and not only add, because an order that moved an hour ago may be canceled by now |

**What ends the way back** is in the data, and not on the clock:

| What has happened | Going back to the old one |
| --- | --- |
| The new one is closed, or it is open and has saved nothing of its own | Open the old one again. Nothing is lost |
| It has saved something: an order, a new address, a refusal | Not any more. Pause what does harm, keep what is new, and repair forward (`team_onboarding/default/software_development/general/team/incident_loop.md`). Or carry the new records back first, if you have rehearsed that |
| A mail or a payment has gone out | Nothing calls it back |

- Let a query answer it: is there an order without an old number, or a moved one that the new system has changed? Ask every table that moves, and leave the test order out.
- Ask it before each run of the move, too. After the opening, a run would bring last week's address back.

## Rules

The project manager works by rules 1 to 5 in the same words.

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **One writer for each fact at any moment.** The old one and the new one never both take orders. | Neither knows what the other has sold. With the page closed, a job or an open window still writes. So refuse it in the old database, and stop what it sends | Both sell the last lamp. A customer gets every reminder twice |
| 2. **Compare one by one, from both sides.** Equal totals can hide one order that is missing and another that is there twice. | Only the look from the new side finds an order that shouldn't be there | 4,000 on both sides, and one customer has nothing |
| 3. **The day repeats a rehearsal that needed no correction.** When the script, the version or a setting changes, that rehearsal doesn't count any more. | A changed script is a move that nobody has seen | The repair for one kind of order doubles another, at night |
| 4. **Going back to the old one ends with the first thing that the new one saves.** After that, it loses an order, or sells the last lamp twice. | The old one doesn't know what has happened since | On the second day, "we go back" costs eleven orders |
| 5. **Old promises outlive the old system.** What was paid in the old one is paid back the way it was paid, whenever somebody asks. | The new payment company doesn't know the old payment. So the order carries how it was paid | A refund fails weeks later, and nobody can get into the old account |
| 6. **Corrections go into the script, never into the copied records.** | The day starts from today's records. What you corrected by hand is gone | The same errors are back |
| 7. **The move sends nothing.** Don't put old orders through the code for new ones. | A moved order isn't a new order | 4,000 people get "Thank you for your order" |
| 8. **Open work moves too:** request keys, messages that wait to be sent, deadlines, payments without an answer. | Without its key, a repeated request looks like a new one | A second click makes a second order |

## Steps

**Plan**

1. List everything that writes to the old one: pages, jobs, imports, and people with a list of their own. Find out who can shut it, and who can get at its records.
2. Say for each field where it goes. Count the values that match nothing, and ask the owner what they mean. Never guess.
3. Write down the day. Each step says what has to be true before it, what to do when it fails, and whether going back still works. Name who watches for the event that ends it.

**Rehearse**

4. Ask the owner whether you may copy the real records. What the law asks for isn't covered here. Then take a fresh copy, with the odd ones, in a place that can't reach customers or money (`cache/practices/a_place_to_try_it.md`).
5. Move, stop half way, move again, compare. Correct the script and start over with a fresh copy, until a run needs no correction. Take the time of that run.
6. Go back twice: once before the first new order, and once after it.

**On the day**

Shutting the old one, moving, opening the new one and going back each take the owner's yes, or a line in `live_system.md`. Write down each step with its time, so that another agent could go on.

7. Have a test order in the old one that the owner has agreed to. Shut the old one, and show that a late write is refused. Save a copy, and write down the last change in it. From now on, people can only read there.
8. Move, and compare with today's records, not with the list from the rehearsal.
9. Take the way in that customers take. Find the test order, change it and cancel it. Look at what was saved.
10. When the comparison isn't clean by the agreed hour, the new one stays closed, and the old one opens again. Set that hour early enough for it.
11. Open the new one. Look at what both do now, and not at what you have switched.

**Hand over**

12. Write down the versions of the software and the script, the last change in the old one, the result of the comparison, when going back ended, and what is still open in the old one. Numbers only, no names.

## Tests that prove it

- Take one order away, double another and change a third, while the totals stay equal. The comparison names all three.
- Between two runs, change an old order, add one and delete one. The second run brings the first two, and the comparison names the third.
- No mail, no payment and no order to a supplier goes out during a whole run.
- An order that was paid in the old one can be paid back. A request from before the switch that comes again gets its old answer.

## When to push back

- **The move is planned for the day only.** Show what the first rehearsal found.
- **The time doesn't fit.** Show how long the last run took, with the comparison and the way back.
- **Both are to stay open for a while, "to be safe".** Show the last lamp sold twice. Offer to keep the old one readable.

## Done when

- The comparison with the day's records is empty, or the owner has decided about each line that's left.
- The old one refuses every write, and somebody has every case that is still open in it.

## Then open

- `cache/running/recovery.md` for the backup and `cache/running/monitoring.md` for the check from outside, both before the first customer.
- `cache/data/schema_evolution.md` for checking a whole file before you load it, and for large tables.
- `cache/failure/idempotency_keys.md` for the request keys that come along.
- `cache/failure/mail_that_arrives.md` when the new one sends mail under the company's domain.
- `cache/running/switch_off.md` for the old one, later.
