# slow_or_stuck: where the time and the memory go

For the developer. Open one of these, not all of them.

## How it's done

- `a_process_that_hangs.md` (4,578 tokens): A process that hangs: coding version
  - Save what a stuck program is doing before anybody restarts it, and find out what it waits for.
  - Open it when: "It's running, and nothing comes out." The process is there, the log has stopped, and there's no error; or somebody is about to restart it, because that helped the last time; or a test run stands still, and doesn't say at which test; or all queries on one table hang.
- `memory_that_grows.md` (3,985 tokens): Memory that grows: coding version
  - Tell memory that keeps growing from memory that is only high, find what holds it, and recognize a program that was killed for it.
  - Open it when: "We restart it every few days, because it gets slower and slower"; or it's gone in the morning, with exit code 137, `OOMKilled` or "Killed", and there's no error in the log; or the chart of its memory only goes up; or the memory stays high after one large job, and somebody calls it a leak.
- `slow_queries.md` (5,937 tokens): Slow queries: coding version
  - Read the plan of a slow query, change the one thing that it shows, and know what an index costs everybody else.
  - Open it when: You have split the wait into its parts (`subjects/make_it_faster.md`), and one query takes most of the time; or you're about to write `CREATE INDEX`; or there is an index on that column, and the database doesn't use it; or a query was quick until last night's import, and nobody has changed the code; or it's quick in the console, and slow from the program; or "The database is at its limit", and nobody knows which statement does it.
- `where_the_time_goes.md` (4,950 tokens): Where the time goes: coding version
  - Find the slow place inside a program, and see when a profiler points at the wrong one.
  - Open it when: The split says that the time is in our own code, and you can't name the function; or "One processor core is at 100%, and nobody knows what it's doing"; or you have a flame graph or a table of calls in front of you, and have to say what it means; or all requests of an `asyncio` service get slow at the same moment; or the program takes long to start.
