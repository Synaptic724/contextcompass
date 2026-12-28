# Scripts that people run by hand: coding version

Purpose
- Write a script that says where it is, shows what it will do, does exactly that, and leaves a record.

Use it when
- You write or start something by hand that changes data, settings or files that others use: a cleanup, an import, a repair, a second run of a job.
- Somebody says "I'll just run it on the live one".
- Somebody runs the same script every week.

Don't use it when
- It only reads. Then it only has to say where it is.
- It only touches made-up data on your own computer.
- It changes the form of stored data. That's a migration (`cache/data/schema_evolution.md`).

What it looks like in code

```python
from typing import Callable, Sequence

LIMIT = 200


def close_carts(planned_for: str, connected_to: str, carts: Sequence[str], close: Callable[[str], None]) -> None:
    """Close the carts that the first run listed. `close` is the shop's own operation: it checks, acts and logs."""
    if planned_for != connected_to:
        raise ValueError(f"the list was made for {planned_for}, and this is {connected_to}")
    if len(carts) > LIMIT:
        raise ValueError(f"{len(carts)} carts are more than the limit of {LIMIT}")
    for cart in carts:
        close(cart)
```

- **The first run changes nothing.** It asks the shop where it is, makes the list, saves both in a file and shows them. This is what happens when nobody asks for more.
- **The second run reads that file,** and asks the shop again where it is.
- `close` leaves a cart alone that is closed already, and refuses one that has become an order since.

Rules
- **It says where it is and how much it will touch, before it touches anything.** It asks the system that it's connected to, and not the settings file. Why: a setting says what somebody wanted. Breaks: the cleanup for the test shop runs on the live one.
- **It shows first and does second, from the same list.** Why: a new search finds other carts than the ones that somebody agreed to. Breaks: nobody has seen what it really did.
- **It has a limit, and keeps it by itself.** When it can't count, it stops. Why: a person who watches is too slow. Breaks: one missing condition closes every cart in the shop.
- **A second run does no harm.** Each item has an identity, and what is done stays done. Why: one day it stops halfway. Breaks: the first half gets everything twice.
- **It goes through the operation that the screens use.** When there is none, it's a data migration. Why: then the same checks and the same log hold. Breaks: a row that no screen could have made.
- **No answer means "unknown".** It writes that down, and doesn't try again under a new key. Why: the first try may have worked. Breaks: a customer is charged twice.
- **It writes down who started it, when, which version, where, and what changed from what to what.** It leaves out names and passwords. Breaks: nobody can say afterward which rows it touched.
- **It checks the result itself.** It looks at each item in the system, and fails loudly when one is left. Why: its own counter only shows what it asked for. Breaks: it catches an error, says "completed", and nobody looks.
- **It has only the rights that its work needs.** Why: then a mistake stays small. Breaks: a cleanup of carts can also delete orders.
- **It's in version control, and another agent has read it.** Breaks: the only copy is on one computer, and nobody knows which version ran.

For large amounts, work in batches. Save the place together with each batch, and pause while the system is busy.

On the live system
- The owner's yes names the script's version, the place and the list: "Run close_carts 3 on the live shop, for the 41 carts on today's list."
- A script that runs often can have a line in `special_instructions/live_system.md`. The line says what it covers, how often, what must be shown first, when it stops, and until when the line counts. When one of these doesn't hold, ask.

At the top of the script
- When to run it, and what must be true first
- Who may run it
- What it changes, and what it must leave alone
- How you see that it worked, and how to take it back, or that nobody can
- When to stop and ask
- What it costs, and when somebody looks at it again

When it runs every week
- It's a missing feature. It works only while somebody remembers it, and a holiday is enough to break it. When a clock should start an agent for it, open `cache/running/agents_outside_a_session.md`.
- Tell the project manager. It goes on the list for the next version, or the owner accepts what it costs, with a date to look again.

Tests that prove it
- With a list from another place, it changes nothing.
- With one item more than the limit, it changes nothing.
- Stopped halfway and started again, it ends the same. One more run changes nothing.
- An item that has changed since the first run is refused, and gets reported.
- Everything outside the list is the same as before.

Done when
- The first run on the live system showed the place and the list, and the owner agreed to them.
- The record shows what changed, and somebody has looked at the result in the system.
- The script says when somebody looks at it again.

Then open
- `cache/incidents/repair_wrong_data.md`: it repairs wrong data, or it has just made some
- `cache/failure/idempotency_keys.md`: it sends, pays or books something
- `cache/running/requests.md`: people keep asking for what it does
