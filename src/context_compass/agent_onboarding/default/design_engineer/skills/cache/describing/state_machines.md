# State machines: docs version

Purpose
- Write down what each status means, what can happen in it and who changes it, so that readers can trust the name.

Use it when
- The ticket or a design entry names `state_machines`.
- Records have a status, or flags and dates such as `cancelled_at` that say where they stand.
- A change adds a status or an event, or gives an old status a new meaning.

What to write down, and what shows that the code has left it
- **The table, and not the list of names.** One row for each state, one column for each event, timers and suppliers' answers too. Take it from every place that writes the status, and every condition that reads it. Each cell is a transition with its guard (the condition), a repeat ("already done") or a refusal. From a shop:

| State | pay | cancel |
| --- | --- | --- |
| `open` | `paid` | `cancelled` |
| `paid` | repeat | refused |
| `cancelled` | **silent** | repeat |

- **Every state and event pair is decided.** In a silent cell, the code does nothing and tells nobody, as when a cancelled order gets paid. Mark it, don't fill it in, and ask the architect on the ticket.
- **What each state proves, and what it doesn't.** "`paid`: the payment service said so. The money may still be on its way."
- **Only transitions change the state.** Name every writer. Search again each time, scripts and admin pages too. Tests made from the table stay green when somebody adds a writer, because the table hasn't changed.
- **In a patch:** an answer for each cell of a new row or column, and for both orders of two events that can cross. What happens to stored records, and to timers that already run.
- **An old name with a new meaning** is the most dangerous change, because the table looks the same. Give it a line of its own, with every guard, report and test that relied on the old one.
- **The code has left it when**
  - a cell differs from the design's table
  - nothing leads into a state, or something leads out of a terminal one
  - it needs a second field to know what a state means
  - two guards are true at once, and the order of the `if` lines decides
  - a timer goes off after its state has ended, or loading a record sends something again
- **Another form isn't a break.** `if` lines, a table and the State pattern can keep the same machine.
- For a state that waits for an outside answer: `cache/failure/failure_patterns.md`.
