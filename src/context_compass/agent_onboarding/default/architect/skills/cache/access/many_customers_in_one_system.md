# Many customers in one system: design version

Purpose
- Settle what keeps customers apart inside one system, and what each way costs on the day when one of them leaves, needs old data back, or gets very big.

Use it when
- It's decided that customers share a system, and nobody has said what keeps them apart.
- One customer needs a key, a country or backups of their own, and the system stays one.
- "Can you give us our data back as it was on Monday?" And everybody's data is in the same tables.
- One customer is a hundred times bigger than the rest, and all of them get slower.

## Don't use it when
- It's still open whether they share a system at all: `cache/deployment/which_one_fits_one_system_or_one_for_each.md`. This page starts when the answer is yes.
- They are branches of one business that may see each other's records. That's a role with a reach: `cache/access/roles_and_rights.md`.
- The second customer is only an idea. Write down that customers would share, and build for one.

"Customer" stands here for a company with people of its own. Most products call it a tenant.

## Ask first

| Ask | What the answer decides |
| --- | --- |
| What is one customer: a company, a branch, a family? Can a person belong to two of them? Can two customers merge? | What every record belongs to, and whether people have to choose where they work |
| Does somebody need a key, a country or backups of their own? Which text says so? | Whether that one needs a place of their own from the start |
| How many will there be in two years, and how big is the biggest? | The way. It's expensive to change later |
| Will somebody ask for Monday's data back? How long may that take? | Whether one table for all is enough |
| What does a customer get who leaves, in which form? When is all of it gone, also in the backups? | What has to be built before the first one leaves. **What a law or a contract asks for isn't covered here.** The owner finds out |
| What do all of them share on purpose, such as tax rates? Who may change that? | The list of what belongs to nobody |
| Which questions go across all of them: a report, the bill, the help desk? Who may ask? | The ways that need a right of their own |

## What it costs

| | One table for all (the plain way) | A schema or a database for each | Groups of customers |
| --- | --- | --- | --- |
| What it is | Each row says whose it is | The same tables, once for each customer | Several databases. Each holds many customers, or only one |
| What keeps them apart | A condition in every query, with row rules in the database behind it (row-level security) | The rights of the database, when each customer gets a role of its own there. A forgotten condition shows nothing | Inside a group, the same as in one table. A customer who is alone in a group has a database of their own |
| What one mistake does | It can show everybody's data | It reaches one customer, unless the program picks the wrong database | It reaches one group |
| How many it carries | Up to millions of small ones | A database for each: up to hundreds of thousands at a big provider, when tools do all the work. A schema for each: about 10,000, spread over several servers | As many as there are groups |
| A change of the tables | Once | Once for each, by a tool. Somebody records who has which version, and the program works with the last one too | Once for each group |
| One wants to leave | Pick their rows out of every table | Hand over a copy of theirs | As in one table |
| One wants everything deleted | Go through every table. Backups hold it until they expire | Drop theirs. Files, search and logs are still shared | As in one table |
| One needs Monday's data | Restore everything beside the live system, and copy their rows. Somebody has to rehearse that | A database for each: restore theirs, and nobody else notices. A schema for each: as in one table | A smaller restore, and then the same |
| One is a hundred times bigger | A limit, and then a move to a database of their own | Their data is apart. The server is still shared | Move them to a group of their own |
| One report over all | One query | Ask each one, or keep a copy for reports | Ask each group |
| Running it | One database | One more of everything for each customer. With schemas, a tool can hit a wall: at its default settings, a dump of PostgreSQL failed with 500 customers of 40 tables each | One more of everything for each group |

- **Take one table for all, with the customer in every key,** until an answer above asks for more. When the databases for one customer have the same tables with the same key, a customer can move into one later, and the program stays as it is. That's what makes groups possible.
- **Different parts can go different ways.** Files can be apart while the tables are shared.
- **Don't make tables with the customer in their name, or a column that only one customer needs.** Each one is a version that only one customer has.
- **Work out the money** with your provider's price list: the smallest database that would do, times the customers that you expect. Compare that with one bigger database for all. Add the hours for each change, each update and each restore, times the number of databases.

## How it shapes the parts
- **One list of customers,** with one part that writes it: who they are, their state (open, suspended, leaving, gone), and where their data is. Say for each state what goes on: sign-in, jobs, exports, bills, help by the staff.
- **The customer is settled once, at the door,** and goes along with everything after that: calls, jobs, messages, log lines.
- **What goes across all customers has parts of its own.** They have rights of their own, and nobody reaches them from a customer's page.

What one customer can do to the others:

| What | Settle |
| --- | --- |
| Use up what all share. Many small ones do it too, when all of them start at nine | Where it gets tight first: connections, the queue, the processor. A limit for each customer there, and what they see when they reach it |
| Fill the queue with one import | Whether the others go first. As of December 2026, some queues can do that by themselves, such as Amazon SQS. Look it up for yours |
| Learn who else is a customer | Unique rules hold inside one customer. A name or an address that's already taken says nothing about others |
| Take over a web address that somebody else has left | Proof of ownership before it's added, and an end when they leave |

## Rules
The developer works by the same rules in the same words.

1. **The customer comes from the checked sign-in and today's membership. What the request says only chooses.** Everybody can change an address.
2. **Without a customer, nothing runs.** There is no default, and no "then all of them".
3. **Two layers keep customers apart: the condition in the code, and the rights of the database behind it.** One forgotten condition is enough otherwise. Row rules alone don't do it either. The owner of the tables, administrators and many views go around them. And they don't stop somebody who can run SQL as the application.
4. **Every key holds the customer: of a row, a reference, a stored answer, a file, a job and a repeat.** Then a mix-up is refused, and not found out later.
5. **What all customers share is on a list. Everything else belongs to one.** So somebody has to decide about each new table.
6. **What goes across all customers is a way of its own, with a right and an entry in the log.** A normal way with the filter off can be reached by mistake.
7. **Each customer has a limit of their own, where it gets tight.** A limit for all together makes everybody pay for one.
8. **One customer can be put back, taken out and deleted alone, and somebody has tried it.** Before that, it's a hope.

## Steps
1. Settle what a customer is. Then go through the questions, and mark each customer who needs a place of their own.
2. Pick the way from the table, for each kind of data: tables, files, search, stored answers.
3. Play four days through with the owner: one leaves, one wants everything deleted, one needs Monday's data, one grows a hundredfold. Write down what happens, how long it takes, and who does it.
4. Follow one customer's record everywhere it goes, also into mails, reports, logs and the backup. At each stop, write what keeps it apart.
5. Decide who has to look before the second customer's data goes in. When the harm would be serious, that's a qualified person who didn't design it (`subjects/security.md`).

## What to write in the design
- HLD: what a customer is, the way for each kind of data with its reason, the four days, and what would change the decision.
- SDD of the part with the list of customers, or the HLD: the states, how a customer is settled at the door, what they share, every way across all of them, and the limits.
- Design entry: "Nothing of one customer reaches another, by any way on the list", "Without a customer, it refuses", and "One customer can be put back within <time>, and the others don't notice".

## What to look for in a plan
- It says where the customer comes from, for each new query, job, file and message.
- It names both layers, and the role with which the program signs in to the database.
- A new table is on the list of shared ones, or has the customer in its keys.
- Its tests use two customers, and the program's own role. With one customer, every test passes.
- It says how a search, a stored answer and a report are kept apart, and not only the pages.
- The help desk and the reports have ways of their own. None of them is the normal way with the filter off.

## Watch for
- **"We have row-level security."** Ask who owns the tables, and with which role the program signs in.
- **A number that nobody can guess, taken for a protection.** It gets forwarded in a mail.
- **A backup taken for a way back for one.** It takes everybody back.
- **What the layer below leaves behind.** Suppliers share machines and disks between their own customers. Ask how they keep those apart (`cache/promises/suppliers.md`).
- **A special version for the big one.** Their wishes become settings that everybody could have.
- **A move to another way while people work.** One customer after the other: closed, copied, compared, opened.

## Example
A tool rental sells its software to 40 other rentals. One table for all, with the company in every key, and row rules behind it. The biggest one asks for a database of their own. Asked why, they name the restore: a wrong import once cost them a week. The design makes groups possible, and puts them alone in the second one. The other 39 stay together, and the program is the same for all. Restoring one of the 39 was tried and takes four hours, by a developer. The owner accepts that, and says so in the offer.

## Done when
- The owner knows what happens on each of the four days, how long it takes and what it costs.
- For every place where data goes, the design names what keeps customers apart, and a check with two of them.
- Whatever goes across all customers has a name, a right and somebody who answers for it.

## Then open
- `cache/access/roles_and_rights.md` for who may do what inside one customer
- `subjects/security.md` for the threats, and for who has to look
- `cache/data/schema_evolution.md` when the records that are there get a customer
- `cache/data/deleting_personal_data.md` when a customer's people have to go as well
- `cache/running/recovery.md` for the two limits of a restore
- `cache/storage/stored_answers.md` when answers are kept
- `subjects/record_a_decision.md` when the way is picked
