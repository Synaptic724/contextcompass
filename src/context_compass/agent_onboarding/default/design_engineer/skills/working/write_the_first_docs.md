# Write the first docs

Purpose
- Write the docs for code that nobody has described, in the order in which the next pieces need them.

Use it when
- A project has code and no context docs.
- A plan names a part that has no entry yet.

Open first
- The ticket: which parts the next pieces change, and which ones they only use.
- The code, and what the deployment starts.
- The guide for the document that you begin. It wants the other documents read first. On the first day there are none, so the code is what you read.

Steps
1. Write the whole first, on about one page. In `src_architecture`: what runs, what starts by itself, and who uses whom. In `src_components`, under a heading of its own: a table with one line for each part. It has the part's name, its job, its code and the data that it writes.
2. Have a developer check which code belongs to which part, before you write an entry. A wrong map makes confident, wrong lines.
3. Write the entries in the order of the work, and not of the folders.
   - The part that changes next gets a whole one.
   - A part that it only uses gets what a caller needs (`subjects/describe_how_to_use_a_part.md`).
   - Then come the parts where a mistake hurts: money, stored data, who may see what.
   - All others stand in the table as "no entry yet". The project manager gets that list.
4. Leave no field blank. Write "none", or "not checked" and where to look. Nobody can tell a blank field from a checked one.
5. Ask of each line which wrong change it prevents. Stop when the questions that are left are for the code and its tests.
6. After each entry, rebuild the index, commit, and write the next part into the ticket's line "Next". One session doesn't hold forty parts. So the page and the table are one ticket, and each handful of parts is another.
7. Then describe the tests of the same parts (`subjects/describe_the_tests.md`). Build the graph only when somebody needs one.

When a plan names a part without an entry
- Write down only what the change touches, as the code does it today, and then the docs patch. The developer waits for that, and not for a whole entry.

In a new project
- The docs begin with the first piece that lands. A page about parts that are only planned reads as if they were built.

Write down
- What you couldn't confirm, and where to look.
- What looks broken, the way it is, with a mark. Tell the project manager.

Stop when
- Nobody can say whether a folder is a part. Ask the architect, because the design entries go by the same parts.

Done when
- The next pieces find every part that they change or use, and all the others stand in the table.
