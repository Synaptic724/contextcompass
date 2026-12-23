# data: which form keeps the result right, and how it may change

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `copies_that_meet_again.md` (687 tokens): Copies that meet again: docs version
  - Keep in view what a device may decide alone, how two changes join, and for how long the server remembers a deletion.
  - Open it when: A patch touches an app or a page that saves without a connection, or two databases that copy each other.
- `data_centered.md` (975 tokens): Data-centered design: docs version
  - Keep the docs about stream programs true, and see when the code has left the structure of its data.
  - Open it when: You write a patch for an import, an export, a report or an event handler, or you compare one with its design.
- `data_modeling.md` (973 tokens): Data modeling: docs version
  - Write down what the tables promise, so that a lost key, a drifting copy or a changed meaning shows when you compare the code with the design.
  - Open it when: A patch or a context doc covers tables, keys, constraints or migrations of a part that uses data modeling; or you compare a database with its design.
- `data_oriented.md` (943 tokens): Data-oriented design: docs version
  - Record what each step reads, which tables are copies and which load the design was made for, and notice when the code or the load has moved away.
  - Open it when: A patch adds a summary or an index that the application keeps, or lets a batch job read a new column. For a cache, open `cache/storage/stored_answers.md`.
- `deleting_personal_data.md` (737 tokens): Deleting personal data: docs version
  - Keep a true list of every place that holds something about a person.
  - Open it when: The software stores something about people, and a change adds a field, a message, a log line, an export or a supplier; or the way to delete a person changes, or the way to put a backup back.
- `functional.md` (715 tokens): Functional design: docs version
  - Keep it clear in the docs which code decides and which code acts, and catch code that mixes the two.
  - Open it when: The design entry or the design ticket says that the part uses functional design.
- `schema_evolution.md` (942 tokens): Schema evolution: docs version
  - Keep the documents true while stored data moves from one shape to another, and notice a step that was skipped or never finished.
  - Open it when: A patch touches stored data: a migration, a column, a constraint, or a file or message that another system reads.
- `structured_analysis.md` (863 tokens): Structured analysis and design: docs version
  - Keep the model of what the system must do and the docs about the code in step, and see when the code has left the model.
  - Open it when: The design has data-flow diagrams, a data dictionary or process specifications, and you write a patch or compare the code with it.
