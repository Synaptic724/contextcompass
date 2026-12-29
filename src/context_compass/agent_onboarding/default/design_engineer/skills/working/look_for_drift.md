# Look for drift

Purpose
- Notice early when the code goes another way than what was chosen, and get it decided: do we want this, or not?

You read the changed code anyway, so you're the first one who can see it. You raise it, and you don't repair it or decide it.

Use it when
- You read changed code for the documents (`skills/working/update_after_a_change.md`), or do a health check.

What you hold it against
- **The methods and the architecture** in `config/roles/architect.yaml`. The page with the name of each one, in `skills/cache/`, says what shows that the code has left it.
- **The code standards,** in the page that `code_standards` in `config/roles/engineer.yaml` names. The engineer has worked them out with the owner. Without such a page, there's nothing to hold it against: suggest that the engineer writes one.
- **What else you watch for,** in `watch_for` in your own file.

Steps
1. Go through the changed files with these pages beside you, and only the changed ones. Old code is for the health check.
2. For each place that goes another way, look at the history first. Did somebody decide it?
3. Sort it, and write it on the ticket:

| What you see | Where it goes | What you write |
| --- | --- | --- |
| Something new, done well, and done more than once: a way of working that nobody has named | The owner, and the `architect` | "The code has begun to do X, in these places. Do we want that? Then it belongs in the config. If not, it's drift" |
| A single place that goes around what was chosen | The ticket, under `Drift` | The place, what was chosen, and what it does instead |
| Code, a docstring or a test that doesn't meet the standards | The ticket, under `Not by our standards` | The place, and the line of the page |
| The page itself doesn't fit any more: good code breaks it again and again | The `engineer` and the owner | Three examples, and what the line could say |

4. When the owner says "we want that", whoever keeps the entry writes it down: the `architect` for a method, the `engineer` for the standards. Then it isn't drift any more.
5. When they say "we don't", it gets a ticket of its own, with the places.

Watch for
- **Raising every trifle.** Three places of the same kind are one line, with three places.
- **Taste.** What no page says isn't drift. When you think that it should be on a page, suggest it.
- **A silence.** What was raised twice and never decided goes to the owner with the next question.

Done when
- Each thing that you saw is on the ticket in one of the four groups, or you've written "no drift seen in the changed files".
