# data: which form keeps the result right, and how it may change

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/data/which_one_fits_designing_around_data.md` (3,098 tokens)
  - Decide what to design first in a part that is about data: what the facts mean, how a stream is read, how a slow read is laid out, or nothing special.
  - Open it when: A part stores, imports or reads data, and it isn't clear whether the facts, the file or the speed should drive the design; or somebody asks for a "data model", or for "data-oriented" or "data-centered" design, and may mean something else by it; or stored facts contradict each other, an import gives wrong results or a read is too slow, and people want to redesign the data for it.

## Then: how it's done

- `data_centered.md` (5,153 tokens): Data-centered design: coding version
  - Write stream code whose loops have the shape of the data, so that empty groups, last groups and odd records come out right without special cases. The detailed method is Jackson Structured Programming (JSP).
  - Open it when: Your piece reads or writes a stream (records or events, one after another) that has groups in it, or the ticket names data-centered design or JSP; or you are about to write `previous_key`, `first_time`, or the same closing code a second time after a loop; or the output is grouped or ordered differently from the input; or one stream mixes the events of many orders, parcels or customers; or something at the end of a group decides about all of it.
- `data_modeling.md` (6,509 tokens): Data modeling: coding version
  - Build tables, constraints and migrations that keep the agreed facts true for every program that writes them, and prove it with tests.
  - Open it when: The design entry or the design ticket names data modeling, and your piece adds or changes tables, keys, constraints or stored values; or a new writer, such as an import or a job, touches facts that other programs rely on; or a migration changes what identifies a row, or moves a fact to another table; or you find duplicates, lost rows or two values for one fact, and need the cause.
- `data_oriented.md` (4,942 tokens): Data-oriented design: coding version
  - Build steps over many rows that read little, can run again and prove their answers, and change a layout only when a measurement asks for it.
  - Open it when: You build a report, an import, a batch job or a screen that reads many rows; or a design entry names a transform, a derived table, a packed table, or a target for time or memory; or you are about to add a cache, a summary table, an in-memory index or a "done" flag; or someone asks you to make something faster.
- `deleting_personal_data.md` (2,312 tokens): Deleting personal data: coding version
  - Build one operation that takes a person out of every copy, leaves what has to stay, and still holds after a backup was put back.
  - Open it when: The design asks for a way to delete a person, or gives data about people an end date; or you add a field, a message, a log line, an export or a supplier that carries something about a person; or you are about to write `ON DELETE CASCADE` or a `deleted` flag for a person; or you write the steps that put a backup back.
- `functional.md` (6,977 tokens): Functional design: coding version
  - Write rules that can be tested with plain values, and keep reading, writing and sending in thin code around them.
  - Open it when: A whole part is mostly rules, and they have to be tested and replayed without a store. The design entry or the design ticket then names functional design. One pure rule with a shell around it is `cache/storage/functional_core.md`; or a rule that you have to change can't be tested without a database or a fake clock; or several places need the same rule, or somebody has to find out later why it answered as it did; or you add a state or a result, and have to find every place that handles it.
- `numbers_that_disagree.md` (1,849 tokens): Numbers that disagree: coding version
  - Find out why two places show different numbers, and repair what is wrong without bending what is right.
  - Open it when: "The dashboard says 214 orders, and the list says 209."; or a report, an export or a supplier's statement doesn't match the screen; or you are about to write a query for a number that already stands somewhere else.
- `schema_evolution.md` (6,133 tokens): Schema evolution: coding version
  - Change stored data in steps that no running program notices, with a way back at every step and proof that no row was lost or changed its meaning.
  - Open it when: You are about to write a migration or a backfill, or code that reads or writes a column that is being replaced; or a piece renames, drops, splits, retypes or requires something that is already stored; or a file or message that another system makes or reads changes its shape; or the contents of a document or a JSON field change. A store without a schema still has one, in the code that reads it; or a migration failed, stalled the application or left rows behind.
- `structured_analysis.md` (5,189 tokens): Structured analysis and design: coding version
  - Turn process specifications and a data dictionary into modules that can be changed one at a time, and prove every rule that the specifications state.
  - Open it when: The design gives you data-flow diagrams (DFDs), a data dictionary or process specifications, or the ticket names structured analysis and design; or you divide a program into modules, and have to show that the division is a good one; or an action depends on several conditions together; or a function takes a flag that picks the branch inside, or several functions share data at module level.
