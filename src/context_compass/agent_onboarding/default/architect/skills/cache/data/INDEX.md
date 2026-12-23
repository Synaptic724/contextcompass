# data: which form keeps the result right, and how it may change

For the architect. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/data/which_one_fits_designing_around_data.md` (3,098 tokens)
  - Decide what to design first in a part that is about data: what the facts mean, how a stream is read, how a slow read is laid out, or nothing special.
  - Open it when: A part stores, imports or reads data, and it isn't clear whether the facts, the file or the speed should drive the design; or somebody asks for a "data model", or for "data-oriented" or "data-centered" design, and may mean something else by it; or stored facts contradict each other, an import gives wrong results or a read is too slow, and people want to redesign the data for it.

## Then: how it's done

- `data_centered.md` (5,199 tokens): Data-centered design: design version
  - Give a program the shape of the data that it reads and writes, so that no group gets lost, merged or sent out too early. The detailed method is Jackson Structured Programming (JSP).
  - Open it when: A part's work is to read and write structured streams (records or events, one after another): an import, an export, a report, a batch job, a handler for messages; or the records come in groups, a group has optional parts, or a group can be empty; or the output is grouped or ordered differently from the input; or one stream mixes the events of many orders, parcels or customers; or existing stream code keeps growing flags and special cases, or loses its last group; or the owner names data-centered design or JSP.
- `data_modeling.md` (6,424 tokens): Data modeling: design version
  - Settle which facts a system keeps, what identifies each thing, how things relate and which rules always hold, before the tables of the first screen settle it by accident.
  - Open it when: Several programs, jobs or reports use the same facts, and a wrong or lost fact does real harm; or the complaint is a broken data rule: something is booked twice, two values both claim to be current, or one word means three things; or the data outlives the code, or has to be kept for years; or the data is protected, or somebody will ask who saw or changed it; or changes are coming that alter what identifies a thing, how many there may be, or what a word means; or the design entry or the design ticket names data modeling, or the `data` setting locks it.
- `data_oriented.md` (5,500 tokens): Data-oriented design: design version
  - Decide where data should be shaped by how it is used, where rules should shape it instead, and when no special layout is needed at all.
  - Open it when: The same simple work runs over many rows: a report, an import, a batch job, a busy screen, a cache or a simulation; or a target for time or memory is missed, or will be missed as the data grows; or someone proposes a cache, a summary table, an in-memory index, packed columns or another "faster" layout; or an operation reads protected fields that it doesn't need; or the owner names data-oriented design, or an entity component system (a framework that keeps each kind of data in arrays and runs each step over whole arrays).
- `deleting_personal_data.md` (1,774 tokens): Deleting personal data: design version
  - Decide how everything about a person can go again, and what stays, before the first detail is stored.
  - Open it when: Something about people has to go one day, because somebody asks for it, or because it may only be kept for two years; or the design stores something about people, and nobody has said how it goes away again; or one duty says delete, and another one says keep; or a detail about people would go into a history that is never edited, an export, a log or a supplier's system.
- `functional.md` (7,020 tokens): Functional design: design version
  - Design rules that can be run, tested and replayed on their own, and settle who wins when two changes compete.
  - Open it when: A whole part is mostly rules, and they have to be tested and replayed without a store. One pure rule with a shell around it is `cache/storage/functional_core.md`; or several rules interact, and a request can end in many different ways; or the rules change often, and every change has to be checked fast; or a rule can't be run on its own today, because it fetches its facts as it goes; or the owner asks for functional design by name, or the config locks it.
- `numbers_that_disagree.md` (1,494 tokens): Numbers that disagree: design version
  - Say what a number means, so that two people who ask the same question get the same answer.
  - Open it when: Two places show different numbers under one name, and each is right in its own way; or the owner wants one report over several parts, such as orders, stock and working hours; or somebody will decide something by a number: a bonus, a target, whether a change helped.
- `schema_evolution.md` (6,143 tokens): Schema evolution: design version
  - Plan how stored data moves to a new shape, so that no running program breaks, a bad release can be undone, and old rows keep their meaning.
  - Open it when: A design changes data that already exists: a column, a table, how a thing is identified, a rule on stored values, or a file or message that another system reads; or old and new code can meet the same data: during a rolling deployment (instances get replaced one at a time), after a rollback, or through a report, an import or another application with its own dates; or the owner wants changes without downtime, or asks what a short outage would save; or the contents of a document or a JSON field change. A store without a schema still has one, in the code that reads it; or a plan or a pushback is about a migration, a backfill, or a column that gets renamed, required or dropped.
- `structured_analysis.md` (6,046 tokens): Structured analysis and design: design version
  - Say exactly what a system must do, as data that moves through processes, and find the gaps before there is code. Then judge how its programs are divided, by coupling and cohesion.
  - Open it when: The work is mostly data that moves through steps, to and from many people and systems outside: integrations, imports, schedules, reports, batch jobs; or someone has to approve each rule on paper, or has to see where each piece of data goes, such as an auditor; or the biggest risk is a missing input, output or rule at the edge of the system; or an action depends on several conditions together, and nobody has listed the combinations; or several agents design parts of one system, and the parts have to fit together; or the owner names data-flow diagrams (DFDs), a data dictionary or structure charts.
