# Schema evolution: docs version

Purpose
- Keep the documents true while stored data moves from one shape to another, and notice a step that was skipped or never finished.

Use it when
- A patch touches stored data: a migration, a column, a constraint, or a file or message that another system reads.
- A design entry names an open transition, a time in which the old and the new form both exist.

What to write down, and what shows that the code has left it
- **Who uses each table.** The part that owns it, and every job, report, import and other system that reads it. Left when another part writes it, or a reader turns up that isn't listed.
- **Each open transition.** Both forms, who writes and who reads each one now, the step that ends it, and its date. Left when an old column, a double write, a trigger or a view is still there after that date, or when the two forms disagree while both are still written.
- **One patch for each step.** Say which forms exist after this step, not after the whole change. Left when one change both stops using a column and drops it, or requires a value in the release that starts to write it.
- **How things are identified.** By id or by name. Left when code still finds by name what the design identifies by id.
- **Contracts with other systems.** The version in force, what an absent value means, and who upgrades first. Left when a field changed and the version didn't, or when an import stores anything before it has checked the whole input.
- **What old values mean.** Decisions such as "Harbour is the old spelling of the Harbor depot", and who made them. Left when the same question about last year gets another answer.
- **The schema.** The migrations are the record. Left when a database built from them differs from production, or when an old migration was edited.
- **Where to look first.** The migrations since the last check. A drop, a rename or a new required value that no patch mentions is the quickest sign.
- **No change to the design entry:** an index, or a restored constraint that the design already asks for.
