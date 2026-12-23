# Data modeling: planning version

Purpose
- Order the work so that nobody builds on tables whose meaning is still open.

Use it when
- Pieces create or change tables, keys or stored values in a part that uses data modeling.

What it changes in cutting, ordering and starting the work
- The owner's answers come first: what identifies each thing, how many there may be, and the rules. The architect asks for them. Before that, no piece that creates tables is ready.
- Put the piece that sets a key before the pieces that refer to it.
- A changed key reaches every table and program that uses it. Get that list before you cut.
- Cut a migration in this order: add, fill, check, move the programs, remove the old form.
- A new bound, key, meaning or rule goes to the architect first. An index or a view doesn't.
