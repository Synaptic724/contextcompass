# Which one fits: which database?

Purpose
- Decide where each kind of data lives by the questions that people will ask it, and see whether a second database earns its place.

Use it when
- "Let's put that in MongoDB", "just use Redis", or "for this we need a vector database".
- A plan adds a search engine, a graph or a store for measurements beside the database that's there.
- A project starts, and nobody has said where the data goes.
- "SQLite isn't for real use", or "one server won't be enough", and nobody has a number.

**You don't need it** when one more table in the database that you have does the job. To compare products of one kind, take the ten questions in `cache/deployment/which_one_fits_what_runs_it.md`.

## The options
- **The one that you have.** The plain way: one more table, with its index. Relational databases also hold documents, search texts and compare vectors by now.
- **A file on disk** (SQLite). The database is a library inside your program.
- **A relational server** (PostgreSQL, MySQL, MariaDB, SQL Server). Tables with rules between them, for many programs at once.
- **Documents** (MongoDB, Azure Cosmos DB). Each thing is kept whole, with everything that belongs to it.
- **Keys and values** (Redis and Valkey in memory, DynamoDB on disk). You name the key, and get what's under it.
- **A search engine** (Elasticsearch, OpenSearch). Words, and the best hits first.
- **A graph** (Neo4j, or the graph tables in SQL Server). Things, and what connects them.
- **Times and measurements** (TimescaleDB, Prometheus). A stream of values, and sums over a period.
- **Vectors** (pgvector inside PostgreSQL, or Qdrant beside it). Finds what means something similar.

Large files, such as pictures, aren't on this list. They go into an object store, and the database keeps the name, the owner and the size.

## Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. What runs here already, and who can bring it back? | A database that somebody has restored once | Stay there, until another answer rules it out |
| 2. Which facts have to change together, or be right at the same moment? | Some, such as the seat and the payment | One relational database for all of them. Any other store only gets a copy |
| 3. Do you know every question that will be asked? | No | A relational one. It can answer a question that nobody thought of |
| | Yes, and each one asks for one thing by its key | Keys and values can do it |
| 4. How many write at the same moment, and from where? | Few, on one machine | A file on disk. For a website, its makers call 100,000 hits a day a careful number |
| | Many, or from several machines | A server |
| 5. How do people look for something? | By number, name, date or status | An index where the data is |
| | By words | The text search of your database. A search engine, when finding is what the product is for |
| | By meaning | Vectors in your database |
| | Along connections, over many steps, and nobody knows how many | A recursive query first. A graph, when most questions are like that |
| 6. What if the last changes get lost, or an answer is some seconds old? | Nobody minds | A store in memory, a search engine or a copy can do |
| | It costs money, or breaks a promise | The main database |
| 7. Does it grow without end? | Yes, such as measurements | Cut the table by time, and drop the oldest part in one step. A store for times comes after that |

**Reasons that sound good**

| People say | Look closer |
| --- | --- |
| "We don't know the form yet, so documents" | It's the other way around. Tables can grow with new questions. A store for keys, and mostly one for documents too, is built around the questions. What is still open can go into a JSON column |
| "It has to scale" | In January 2026, a service with 800 million users wrote to one PostgreSQL server, and read from nearly 50 copies of it. Most of its work is reading. What writes very much had moved out, and new tables went to another store. Ask for your number |
| "It's faster" | At which question? Measure that one in the database that you have, with an index (`cache/slow_or_stuck/slow_queries.md`) |
| "It has transactions now, too" | Look at the small print. MongoDB needs several servers for them, and by default they have to end within a minute. Redis can't roll one back |

## What the usual ones can do today
As of December 2026. This changes fast, vectors above all. Look it up in the manual of your version.

| | Documents | Words | Vectors |
| --- | --- | --- | --- |
| PostgreSQL 19 | `jsonb`, with an index | Built in. `pg_trgm` helps with typing errors | The extension pgvector |
| MySQL 9.7 | `JSON`. An index covers one value or one list in it, and not the whole document | Built in | It stores them. Neither the free nor the commercial edition can measure the distance |
| MariaDB 11.8 | As text | Built in | Built in, with an index |
| SQL Server 2025 | `json`, with an index | An extra part of the installation | Built in. The index is still a preview |
| SQLite | Functions for JSON | Built in (FTS5) | The extension Vec1, still young |

- Without an index, vectors are compared exactly. For SQL Server, that's the advice for up to about 50,000 that are left after the other conditions. Measure it in yours. An index is faster, and misses some.
- A change to a JSON document locks its whole row. Two people who change different fields still meet there.
- Text search gets slow when a word has very many hits, because all of them have to be sorted.

## When one server isn't enough

| What | Rough size, December 2026 |
| --- | --- |
| A SQLite file | Less than about a terabyte, and one writer at a time |
| One table in PostgreSQL | 32 TB at most. Cutting it into parts pays when it's larger than the server's memory |
| One rented server | At one large provider: 64 TiB of disk for PostgreSQL or MySQL, 384 processor threads, 3 TiB of memory |

- **Reading is the easy half.** Copies take it over. Each one lags a little, and costs the main server some work.
- **Writing is the limit.** First stop the writes that nobody needs. Then take a larger machine. Then move out what writes much and stands alone.
- **Splitting the data over several servers comes last.** The service with 800 million users put it off: it would have changed hundreds of places in the program, and taken months or years.
- Before any of this, ask how long it takes to put back a backup of that size.

## Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| The one that you have | Nearly always at the start | A measured question stays too slow, or it can't be asked at all |
| A file on disk | One machine, few writers, nobody to look after a server | Several machines write. Never open it over a network drive |
| A relational server | Things belong together, and rules span them | One stream writes more than one machine can take |
| Documents | A thing is read and changed as a whole, and looks different each time | Things point at each other. Nothing checks those pointers |
| Keys and values | Very many short questions by key, or data that may get lost | Somebody asks "which ones have...?" |
| A search engine | Finding is the product: several languages, typing errors, order of hits | It would be the only place where the data is |
| A graph | Most questions follow connections over many steps | The questions go only a few steps |
| Times and measurements | Values pour in, and people ask for sums over a period | Every single value has to be there, as for a bill. Some of these stores leave gaps |
| Vectors on their own | Your database has shown that it can't do it | The texts change often, and have to be found at once |

## What each one costs

**Every second database costs the same five things,** whatever it's good at:
1. **A backup that doesn't fit the first one.** Two copies from two moments point at things that the other one doesn't have. Only stopping all changes gives a pair that fits.
2. **Two truths.** A program that saves in both can crash in between. So one is the home of the fact, and the other one is filled from it (`cache/failure/transactional_outbox.md`).
3. **Rights, and deleting.** Who may see what has to be settled again there, and a deleted person has to leave it too.
4. **Versions, alarms, and somebody who can bring it back at night.**
5. **Its license.** Some have changed, and some free editions can't make a backup while they run. Look at both before you choose (`cache/risk/licenses_of_free_code.md`). Prices stand on the provider's page. Work them out for your own amounts.

So a second database is a design change, and the owner hears these five before the yes.

| | File on disk | Relational server | Documents | Keys and values | Search, vectors | Graph, times |
| --- | --- | --- | --- | --- | --- | --- |
| Somebody looks after it | No. But it needs a backup, and copying the file while it's in use can give a broken one | Yes | Yes | Yes | Yes, and what fills it | Yes |
| Several changes at once, or none | Yes | Yes | One document: yes. Several: with conditions | One key: yes. Several: up to 100 in DynamoDB, and Redis can't roll them back | No | Depends on the product |
| New questions | Easy | Easy | Some | Hard | Only searching | Only its own kind |
| After a crash | Nothing saved is lost. After a power cut, the last change can be, unless `synchronous` is set to `EXTRA` | Nothing saved is lost | Depends on the setting | In memory: up to an hour by default. With the log of commands switched on, about a second | Fill it again | Depends on the product |

## What combines, and what clashes
- **One server for several parts of the system.** Each part has its own tables, and nobody reads the tables of another.
- **A main database, and a copy for one hard question.** The copy can be thrown away and built again.
- **A main database, and a store in memory** for what may get lost (`cache/storage/stored_answers.md`).
- **Clash: a decision from a copy.** A search engine shows a new entry about a second late. Whether the seat is free, only the main database knows.
- **Clash: orders or sessions in a store that throws things away when its memory is full.** Give stored answers a store of their own.
- **Clash: one transaction over two databases.** It ends in a crash that leaves one half.

## What would change the answer

| You have | What would change it | Then |
| --- | --- | --- |
| A file on disk | A second machine has to write | A relational server. Test your guards again, because its default protects less (`cache/storage/two_changes_at_once.md`) |
| Text search in the database | Sorting the hits takes too long, or finding has become what the product is for | A search engine, as a copy |
| Vectors in the database | The index doesn't fit into memory and gets too slow, or one customer's data changes what another one finds | An index in half precision, or a part for each customer. After that, a store of its own |
| A second database | Its reason is gone | Build the answer in the main one, compare both, and take the second one out |

An example: a shop keeps its orders, its products and the search in one PostgreSQL. Somebody proposes a search engine, because the search is slow. An index and `pg_trgm` bring it under the target, so nothing new comes in. **Now one fact is different:** the catalog has two million products in four languages, and people buy only what they find. So a search engine gets a copy of the catalog. The price at the checkout still comes from the main database.

## Then open
- `cache/data/data_modeling.md` for the tables
- `cache/storage/which_one_fits_separate_reads_and_writes.md` when a copy is only for reading
- `cache/data/which_one_fits_one_report_from_several_systems.md` when the hard question is a report
- `cache/storage/search_box.md` when people type words, and want the right hit first (developer)
- `cache/language_models/answers_from_your_own_documents.md` when vectors are for a language model
- `cache/access/many_customers_in_one_system.md` when customers share the database
- `cache/existing/which_one_fits_choosing_a_technology.md` when the product is new to the team
- `cache/running/recovery.md` for the backup
