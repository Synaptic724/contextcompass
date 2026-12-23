# Deleting personal data: docs version

Purpose
- Keep a true list of every place that holds something about a person.

Use it when
- The software stores something about people, and a change adds a field, a message, a log line, an export or a supplier.
- The way to delete a person changes, or the way to put a backup back.

What to write down, and what shows that the code has left it
- **Every place that holds a detail,** in one list in `src_architecture.md`: what it holds, how it goes, and after how long. That means tables, views, waiting messages, logs, exports, suppliers, backups, and devices that save without a connection (`cache/data/copies_that_meet_again.md`). The code has left it when a detail turns up in a place that isn't on the list. When several customers share the system, the list also says what keeps them apart there (`cache/access/many_customers_in_one_system.md`).
- **What stays after a deletion,** with the design entry that says why. The code has left it when a cascading delete reaches such a record.
- **Each end date, with the job that keeps it.** The code has left it when there is no such job.
- **In "Running It":** how to delete one person, where the list of deletions is, and that a restore repeats it. The code has left it when that list stands in the database that gets restored, or when the restore steps skip it.
- **No real person, in any document.** When a name got in, replace it with "[removed]", keep the rest, and add a dated note: what kind of thing went, why, and on whose word. Old versions in the repository still have it. What happens to those is the owner's decision.
