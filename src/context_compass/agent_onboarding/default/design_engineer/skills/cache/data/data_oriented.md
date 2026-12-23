# Data-oriented design: docs version

Purpose
- Record what each step reads, which tables are copies and which load the design was made for, and notice when the code or the load has moved away.

Use it when
- A design entry names transforms, derived tables, packed tables, or a target for time or memory.
- A patch adds a summary or an index that the application keeps, or lets a batch job read a new column. For a cache, open `cache/storage/stored_answers.md`.

What to write down, and what shows that the code has left it
- **Each transform** (code that turns one table into another). The tables and columns that it reads, the table that it makes, whether it replaces or changes that table, and whether a rerun gives the same result. Left when it reads a column that isn't listed, above all a protected one, or edits in place what it should replace.
- **Each table: authority or derived.** An authority holds facts that exist nowhere else. For a derived table, write its authority, when and by whom it is refreshed, how it is rebuilt, and the check that finds drift (its probe). Left when one code path changes the authority and skips the copy, when a fact exists only in the copy, or when a copy appears that no entry names. An index that the database updates in the same transaction isn't a copy here.
- **What guards a rule that must never break.** Left when a derived table decides, without the same transaction or a second check against the authority.
- **References and order.** By id, and by a stored value. Left when code keeps a row number for later and nothing notices when its row was reused, or when code relies on the order in which rows happen to lie.
- **The load behind each layout decision.** Operations, runs, rows, the date, estimated or measured, and what reopens it. Left when the load is outside that range, or when nobody measures it any more. The code can be unchanged and the design still out of date.
- **No change to the design entry:** a faster loop, another container or another batch size, when the inputs, outputs and answers stay the same.
