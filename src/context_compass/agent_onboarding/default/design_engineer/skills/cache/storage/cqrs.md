# CQRS: docs version

Purpose
- Keep every read model's promise in view, and notice when a change is decided from the wrong side.

Use it when
- A design entry or a design ticket names CQRS (one model decides changes, others answer questions).
- A patch adds a read table, a search index, a cache or a replica to such a part. For a cache anywhere else, open `cache/storage/stored_answers.md`.

What to write down, and what shows that the code has left it
- **Each read model:** who may see it, its fields, how old its answer may be, and how to rebuild it. Say where it lives: computed from the same tables, updated in the same transaction, updated after the commit, or in a second store.
- **For one that can lag,** also what people see when it's too old, and who restores it.
- **Each command** (a request to change something): who sends it, what it checks, and what it can report.
- **What is recorded with each change,** and who reads it.
- **Which parts keep one model.** That's allowed, and no gap.
- In a patch, go through every read model that shows the changed data. Write "unchanged" where that's so.
- The code has left the design when:
  - a command looks at a list, a search or a report before it decides
  - an import, an admin screen or a script changes business data without a command
  - a query changes something other than an access log
  - a read model holds a field that its readers may not see
  - there is a table, a cache, a replica or a store that the design doesn't have. An answer can then be older than promised
  - anything but its own projection (the code that fills it) writes a stored read model, or nothing can rebuild it
  - a failed read shows up as an empty list, or a copy doesn't say how far behind it is
  - the write side uses something from the read side, other than a projection that the design runs in the same transaction
- Folders for commands and queries prove nothing. When the same objects stand behind both, write "one model".
