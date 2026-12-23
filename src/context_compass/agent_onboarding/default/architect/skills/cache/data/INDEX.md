# data: which form keeps the result right, and how it may change

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/data/which_one_fits_designing_around_data.md` (5,678 tokens)
  - Decide what to design first in a part that is about data: what the facts mean, how a stream is read, how a slow read is laid out, or nothing special.
  - Open it when: A part stores, imports or reads data, and it isn't clear whether the facts, the file or the speed should drive the design; or somebody asks for a "data model", or for "data-oriented" or "data-centered" design, and may mean something else by it; or stored facts contradict each other, an import gives wrong results or a read is too slow, and people want to redesign the data for it.
- `agent_onboarding/default/general/skills/cache/data/which_one_fits_one_report_from_several_systems.md` (4,591 tokens)
  - Choose how numbers from separate systems get onto one page, so that they're new enough, nothing is missing, and somebody looks after it.
  - Open it when: "The boss wants one page with orders, stock and hours. They're in three systems."; or every Monday, somebody puts the same numbers together by hand; or somebody proposes a data warehouse, a reporting tool, or "just connect it to all three"; or a copy for reports is there, and orders that were deleted long ago are still in it.

## Then: how it's done

- `copies_that_meet_again.md` (4,996 tokens): Copies that meet again: design version
  - Settle what people may do without a connection, and what counts when two copies have changed apart.
  - Open it when: "The driver has no signal. What do they see, and what may they do?"; or "The line was down, and the shop and the warehouse both changed the same product. Which one counts?"; or the owner wants it to work offline, or a branch has to go on while it's cut off; or two places each have a database of their own, and both accept changes; or somebody proposes a sync service, "the last one wins", or data types that always join (CRDTs).
- `data_centered.md` (9,454 tokens): Data-centered design: design version
  - Give a program the shape of the data that it reads and writes, so that no group gets lost, merged or sent out too early. The detailed method is Jackson Structured Programming (JSP).
  - Open it when: A part's work is to read and write structured streams (records or events, one after another): an import, an export, a report, a batch job, a handler for messages; or the records come in groups, a group has optional parts, or a group can be empty; or the output is grouped or ordered differently from the input; or one stream mixes the events of many orders, parcels or customers; or existing stream code keeps growing flags and special cases, or loses its last group.
- `data_modeling.md` (11,697 tokens): Data modeling: design version
  - Settle which facts a system keeps, what identifies each thing, how things relate and which rules always hold, before the tables of the first screen settle it by accident.
  - Open it when: Several programs, jobs or reports use the same facts, and a wrong or lost fact does real harm; or the complaint is a broken data rule: something is booked twice, two values both claim to be current, or one word means three things; or the data outlives the code, or has to be kept for years; or the data is protected, or somebody will ask who saw or changed it; or changes are coming that alter what identifies a thing, how many there may be, or what a word means.
- `data_oriented.md` (10,021 tokens): Data-oriented design: design version
  - Decide where data should be shaped by how it is used, where rules should shape it instead, and when no special layout is needed at all.
  - Open it when: The same simple work runs over many rows: a report, an import, a batch job, a busy screen, a cache or a simulation; or a target for time or memory is missed, or will be missed as the data grows; or someone proposes a summary table, an in-memory index, packed columns or another "faster" layout. For a cache, open `cache/storage/stored_answers.md`; or an operation reads protected fields that it doesn't need.
- `deleting_personal_data.md` (3,320 tokens): Deleting personal data: design version
  - Decide how everything about a person can go again, and what stays, before the first detail is stored.
  - Open it when: Something about people has to go one day, because somebody asks for it, or because it may only be kept for two years; or the design stores something about people, and nobody has said how it goes away again; or one duty says delete, and another one says keep; or a detail about people would go into a history that is never edited, an export, a log or a supplier's system.
- `functional.md` (12,765 tokens): Functional design: design version
  - Design rules that can be run, tested and replayed on their own, and settle who wins when two changes compete.
  - Open it when: A whole part is mostly rules, and they have to be tested and replayed without a store. One pure rule with a shell around it is `cache/storage/functional_core.md`; or several rules interact, and a request can end in many different ways; or the rules change often, and every change has to be checked fast; or a rule can't be run on its own today, because it fetches its facts as it goes; or the owner asks for functional design by name, or the config locks it.
- `invoices_as_pdf.md` (2,498 tokens): An invoice as a PDF: design version
  - Settle what counts as the invoice, who makes it, and how a mistake is corrected, before the first one goes out.
  - Open it when: "The customer's company refuses our PDF."; or "Can't we just mail them a PDF?", and the customers are companies or public offices; or the design has to say who makes the invoices; or "The address on the invoice is wrong. Can't you just change it?".
- `money_and_currencies.md` (2,419 tokens): Money and currencies: design version
  - Say which amount was agreed and how every other one follows from it, before somebody asks where a cent went.
  - Open it when: "We want to sell in other countries too", or prices should show in the customer's own currency; or something gets shared, taxed, discounted or paid back in part; or a report has to add up sales in several currencies.
- `numbers_that_disagree.md` (2,813 tokens): Numbers that disagree: design version
  - Say what a number means, so that two people who ask the same question get the same answer.
  - Open it when: Two places show different numbers under one name, and each is right in its own way; or a report over several parts is agreed, and somebody has to say what each number in it counts; or somebody will decide something by a number: a bonus, a target, whether a change helped.
- `schema_evolution.md` (11,219 tokens): Schema evolution: design version
  - Plan how stored data moves to a new shape, so that no running program breaks, a bad release can be undone, and old rows keep their meaning.
  - Open it when: A design changes data that already exists: a column, a table, how a thing is identified, a rule on stored values, or a file or message that another system reads; or old and new code can meet the same data: during a rolling deployment (instances get replaced one at a time), after a rollback, or through a report, an import or another application with its own dates; or the owner wants changes without downtime, or asks what a short outage would save; or the contents of a document or a JSON field change. A store without a schema still has one, in the code that reads it; or a plan or a pushback is about a migration, a backfill, or a column that gets renamed, required or dropped.
- `structured_analysis.md` (10,993 tokens): Structured analysis and design: design version
  - Say exactly what a system must do, as data that moves through processes, and find the gaps before there is code. Then judge how its programs are divided, by coupling and cohesion.
  - Open it when: The work is mostly data that moves through steps, to and from many people and systems outside: integrations, imports, schedules, reports, batch jobs; or someone has to approve each rule on paper, or has to see where each piece of data goes, such as an auditor; or the biggest risk is a missing input, output or rule at the edge of the system; or an action depends on several conditions together, and nobody has listed the combinations; or several agents design parts of one system, and the parts have to fit together.
- `times_and_time_zones.md` (2,526 tokens): Times and time zones: design version
  - Say for each time what it is and whose clock it follows, so that an appointment, a deadline and a repeat mean the same to everybody.
  - Open it when: The design has appointments, opening hours, deadlines or something that repeats, and people in more than one place; or somebody says "we store everything in UTC, so we're fine"; or a rule says "by midnight on Friday", "in one month" or "every Monday at nine", and two people read it differently; or a country in which customers live stops changing its clocks.

## What only the developer has

`files_in_and_out`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
