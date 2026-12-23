# data: which form keeps the result right, and how it may change

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/data/which_one_fits_designing_around_data.md` (5,678 tokens)
  - Decide what to design first in a part that is about data: what the facts mean, how a stream is read, how a slow read is laid out, or nothing special.
  - Open it when: A part stores, imports or reads data, and it isn't clear whether the facts, the file or the speed should drive the design; or somebody asks for a "data model", or for "data-oriented" or "data-centered" design, and may mean something else by it; or stored facts contradict each other, an import gives wrong results or a read is too slow, and people want to redesign the data for it.
- `agent_onboarding/default/general/skills/cache/data/which_one_fits_one_report_from_several_systems.md` (4,591 tokens)
  - Choose how numbers from separate systems get onto one page, so that they're new enough, nothing is missing, and somebody looks after it.
  - Open it when: "The boss wants one page with orders, stock and hours. They're in three systems."; or every Monday, somebody puts the same numbers together by hand; or somebody proposes a data warehouse, a reporting tool, or "just connect it to all three"; or a copy for reports is there, and orders that were deleted long ago are still in it.

## Then: how it's done

- `copies_that_meet_again.md` (6,510 tokens): Copies that meet again: coding version
  - Save on the device, send later, and join what has changed apart, so that nobody's work goes without a word.
  - Open it when: "The tablet was offline for three days, and now it sends 400 changes."; or "It said saved, and now my change is gone."; or "We deleted that record last week, and it's back."; or your piece stores something on a phone or in a browser, and sends it when there's a connection.
- `data_centered.md` (9,370 tokens): Data-centered design: coding version
  - Write stream code whose loops have the shape of the data, so that empty groups, last groups and odd records come out right without special cases. The detailed method is Jackson Structured Programming (JSP).
  - Open it when: Your piece reads or writes a stream (records or events, one after another) that has groups in it, or the ticket names data-centered design or JSP; or you are about to write `previous_key`, `first_time`, or the same closing code a second time after a loop; or the output is grouped or ordered differently from the input; or one stream mixes the events of many orders, parcels or customers; or something at the end of a group decides about all of it.
- `data_modeling.md` (11,835 tokens): Data modeling: coding version
  - Build tables, constraints and migrations that keep the agreed facts true for every program that writes them, and prove it with tests.
  - Open it when: A new writer, such as an import or a job, touches facts that other programs rely on; or a migration changes what identifies a row, or moves a fact to another table; or you find duplicates, lost rows or two values for one fact, and need the cause.
- `data_oriented.md` (9,078 tokens): Data-oriented design: coding version
  - Build steps over many rows that read little, can run again and prove their answers, and change a layout only when a measurement asks for it.
  - Open it when: You build a report, an import, a batch job or a screen that reads many rows; or you are about to add a summary table, an in-memory index or a "done" flag. For a cache, open `cache/storage/stored_answers.md`; or you have measured what takes too long (`subjects/make_it_faster.md`), and the time goes into very many rows.
- `deleting_personal_data.md` (4,297 tokens): Deleting personal data: coding version
  - Build one operation that takes a person out of every copy, leaves what has to stay, and still holds after a backup was put back.
  - Open it when: The design asks for a way to delete a person, or gives data about people an end date; or you add a field, a message, a log line, an export or a supplier that carries something about a person; or you are about to write `ON DELETE CASCADE` or a `deleted` flag for a person; or you write the steps that put a backup back.
- `files_in_and_out.md` (6,037 tokens): Files in and out: coding version
  - Read a file that another program or a customer sends, and send one, so that no row, letter, zero or cent changes without anybody noticing.
  - Open it when: "The customer sends us a CSV every night. In column F it says 1.234,50."; or "It ran, and the last 300 customers are missing." Or the file comes again, with three corrections; or a name has two odd signs where its umlaut was. Or two names look the same, and the program says that they differ; or "In Excel, the article numbers in our export are wrong."; or you are about to write `open(path)` without `encoding=`, or to let a library find out the format.
- `functional.md` (12,686 tokens): Functional design: coding version
  - Write rules that can be tested with plain values, and keep reading, writing and sending in thin code around them.
  - Open it when: A whole part is mostly rules, and they have to be tested and replayed without a store. The design entry or the design ticket then names functional design. One pure rule with a shell around it is `cache/storage/functional_core.md`; or a rule that you have to change can't be tested without a database or a fake clock; or several places need the same rule, or somebody has to find out later why it answered as it did; or you add a state or a result, and have to find every place that handles it.
- `invoices_as_pdf.md` (4,426 tokens): An invoice as a PDF: coding version
  - Make an invoice that looks right on the customer's paper, with every letter and cent, and that never changes once it's out.
  - Open it when: "We need the invoice as a PDF." Or a receipt, or a delivery note; or a customer's name has a box or a dot where a letter should be; or the total stands alone on the last page, or on every page; or "I clicked twice, and now there are two invoices."; or an old invoice, downloaded again, shows the new address.
- `money_and_currencies.md` (4,137 tokens): Money and currencies: coding version
  - Round, split, convert and send amounts so that every cent has a place, and nobody gets charged a hundred times too much.
  - Open it when: An invoice is one cent off; or you are about to divide an amount: a discount over several lines, a bill among three people, half a month; or you send an amount to a payment service, or read one from it; or a second currency comes into the code, such as yen.
- `numbers_that_disagree.md` (3,550 tokens): Numbers that disagree: coding version
  - Find out why two places show different numbers, and repair what is wrong without bending what is right.
  - Open it when: "The dashboard says 214 orders, and the list says 209."; or a report, an export or a supplier's statement doesn't match the screen; or you are about to write a query for a number that already stands somewhere else.
- `schema_evolution.md` (11,738 tokens): Schema evolution: coding version
  - Change stored data in steps that no running program notices, with a way back at every step and proof that no row was lost or changed its meaning.
  - Open it when: You are about to write a migration or a backfill, or code that reads or writes a column that is being replaced; or a piece renames, drops, splits, retypes or requires something that is already stored; or a file or message that another system makes or reads changes its shape; or the contents of a document or a JSON field change. A store without a schema still has one, in the code that reads it; or a migration failed, stalled the application or left rows behind; or one code means two things, such as type 3: a return at first, and a pickup since May.
- `structured_analysis.md` (9,435 tokens): Structured analysis and design: coding version
  - Turn process specifications and a data dictionary into modules that can be changed one at a time, and prove every rule that the specifications state.
  - Open it when: The design gives you data-flow diagrams (DFDs), a data dictionary or process specifications, or the ticket names structured analysis and design; or you divide a program into modules, and have to show that the division is a good one; or an action depends on several conditions together; or a function takes a flag that picks the branch inside, or several functions share data at module level.
- `times_and_time_zones.md` (5,785 tokens): Times and time zones: coding version
  - Store and compute each time as what it is, so that it's still right after the clocks change, after the rules change, and in another place.
  - Open it when: "Since Sunday, everything is an hour off."; or you are about to store a time in the future, such as an appointment, or something that repeats, such as every Monday at nine; or a birthday or a due date shows the day before; or you are about to write `utcnow()`, `+ timedelta(hours=24)`, "in one month", or a job for 02:30; or a government changes its clocks, or two programs show different times for one place.
