# Which one fits: When should concurrent work share a lifetime?

Purpose
- Helps you decide whether work should overlap at all, what has to wait until all of it has ended, and where work goes when there's more of it than you can handle.

Use it when
- An operation waits for several files, services or providers, and somebody wants to do them at the same time.
- A job reports "done" while something that it started is still running.
- One slow or broken provider holds up work that has nothing to do with it.
- Work piles up in memory during an outage.
- An answer arrives long after the request that asked for it has ended.

The options
- **One at a time** (a sequential operation), the plain way: do one thing, then the next, in order, and read the next item only when you're ready for it.
- **Callbacks and futures, tracked by one named part**: a callback is a function that gets called when something happens later, and a future stands for a result that comes later. One part of the program has to track what's still open, what failed, and how all of it stops.
- **Structured concurrency**: related tasks run inside a scope, such as a nursery or a task group. The code that opened it, the **parent**, waits until every one of them has ended.

Decide separately how much may pile up. A scope can start ten thousand tasks, and a bounded queue can feed workers that nobody waits for. The scope says when work has ended. The limit says how much can wait. You may need both.

Ask first

| Ask | When the answer is | It points to |
| --- | --- | --- |
| Which waits can overlap, and which deadline does one at a time miss? | None. It fits, or each step needs the one before it | One at a time |
| | Independent waits add up past a real deadline | A scope around those waits, with a limit that the provider can take |
| What should one failure do to the others? | Partial results are useless, or publishing them would do harm | A scope that stops the others, waits for them, and publishes only after a check |
| | The other results are still useful | Treat the expected failure as a result of its own branch. Separate what the branches really compete for |
| What happens to the work when the request, the screen or the job that started it has ended? | Nobody else needs it | Tie it to that request's scope. Check that callbacks and connections end with it |
| | It's still owed, also after a restart | Save it with an identity and a status, and hand it to something that lives longer. A scope can still hold each attempt |
| What has to happen by the deadline? | Everything stops and closes what it holds | A deadline on the scope, with extra time for cleanup |
| | The person gets an answer, even when an outside call may still take effect | Answer "pending" or "unknown". Something outside the request settles it later |
| What can slow down whoever brings the work? | It can wait, or fetch when it's asked to | Small batches on request, a bounded queue, or a stream protocol with demand |
| | It can't, or it brings too much for a long time | Save the work first, or refuse it visibly before you accept it |
| What must survive a crash? | Nothing | Drop it on purpose, and release what it held |
| | Work that we accepted, also calls without a reply | Keep each item and each attempt outside the queue. A table of pending rows is often the simplest |
| Where does order matter? | Only for one customer or one order | Handle that one in turn, or check its version. Parallel workers finish in any order |
| | Everywhere | One writer, or one step that publishes in order |

Where each one works best

**One at a time**
- Best for a known set of inputs, enough time, or steps that need each other's results. Often a single wait is all there is.
- Keep a deadline on every slow or remote call. Otherwise one that hangs uses up the time of all the others.
- It stops fitting when independent waits add up past a real deadline, or when a slow channel keeps an unrelated one waiting too long.
- Overlapping helps only with waiting. Work that computes holds up everything else on the same event loop. When the computing itself should run side by side, open `cache/concurrency/python_without_the_gil.md` (developer, architect).

**Callbacks and futures**
- Best at the edge, where a provider or a toolkit calls you. Also for one completion, through an interface that already works that way.
- Best for an answer that arrives through another entry point, long after the request has ended. Save it, and let another job work on it. A future that waits for days is gone after a restart.
- They stop fitting when several steps share an end. No line of code says "this has ended", an error has nobody waiting for it, and stopping and cleaning up are written by hand each time.

**Structured concurrency**
- Best for independent waits that belong to one request or one job.
- Best when several results are worth something only together, so that one failure makes the rest useless.
- Best when tasks share a connection or a file that has to stay open until the last of them has ended.
- It doesn't fit one wait, or steps that have to happen in order. A scope with one member is a detour.
- The wrong scope does harm. It stops useful work beside a failure that you expected, and a slow cleanup keeps the caller waiting past the deadline.

What each one costs

| | One at a time | Callbacks and futures | Structured concurrency |
| --- | --- | --- | --- |
| Upkeep | One path, and one lifetime | Little code for each completion. The whole is spread over registration, completion, errors and shutdown | One visible block for each group. Different lifetimes still need a design |
| Testing | Easy. Still test an interrupted call and a lost reply | One callback alone is easy. Test late, repeated and reordered ones too | Make a member fail, cancel from outside and break the cleanup. Then check that everything has really ended |
| Speed | The waits add up | The waits overlap | The waits overlap. An error reaches the caller only after the others have cleaned up |
| Load | Paces itself | Open work piles up, unless something limits it | A scope sets no limit by itself. Add one |
| Privacy | Little data in flight | A late callback can hold sensitive data, or answer somebody who has left | It's clearer who holds the data, and until when. Access checks still have to run |
| Team | The least to know | Everybody has to remember tracking, stopping and cleanup | The runtime keeps the books. The team writes cleanup that survives a stop |
| First delivery | Fastest, when one loop makes the deadline | Fast for one completion | Slower at first, mostly because of the tests for failures |

What combines, and what clashes
- **Callbacks at the edge, scopes inside.** Turn a callback into something that a task in a scope waits for. Check how its registration ends, how an error reaches the waiting task, and what happens when it arrives after a stop.
- **A scope with a limit.** Put the limit where work piles up. A limit on calls in flight alone can hide any number of waiting tasks. Count what workers hold and what a blocked sender holds, and count bytes when the sizes vary.
- **A scope and outside effects.** A closed scope, an empty queue and a canceled subscription are facts about our own work. Only a saved result or an inquiry says what a provider or another database did.
- **A stray task.** A task that's started inside the block, but not through the scope, isn't in it. The scope doesn't wait for it, and doesn't stop it.
- **`asyncio.gather` with its defaults.** It gives the caller the first error while the other tasks keep running, and nobody waits for them. When each part should finish anyway, use `return_exceptions=True`, and look at every result.
- **Two queues on one pool.** They aren't separate when both use the same exhausted connections. When one provider's outage uses up every worker, separate pools (bulkheads) or a circuit breaker help more than a scope does.

What would change the answer
- **Toward one at a time:** the work is small or mostly ordered, the deadline fits, and a saved status already covers the failures. Before you remove the overlap, check that an interrupted run still gives the same results and closes what it held.
- **Toward a scope:** independent slow waits make the loop miss its deadline. Or tracking by hand keeps causing the same bugs: late errors, work that nobody finished, connections that closed too early.
- **Toward something that lives longer:** a result can arrive after the request has ended or the process has restarted. Move what's owed into saved work with an identity. A short scope still fits each attempt.
- **From a queue to batches on request:** the database already holds the work, so the queue is a second copy of it.
- **Toward refusing or separating:** there's too much work for a long time, a provider has a hard limit, or a shared pool runs dry. Watch the oldest waiting item, how full the queue is, and the attempts with an unknown result.

Then open
- The whole family, for a design: `cache/concurrency/structured_concurrency.md` (architect)
- A scope in code: `cache/concurrency/task_scopes.md` (developer)
- Deadlines, stopping and the unknown result: `cache/concurrency/cancellation_and_timeouts.md` (developer)
- A limit between two stages: `cache/concurrency/bounded_queues.md` (developer)
- When the sender can't wait: `cache/failure/rate_limiting.md` and `cache/failure/load_shedding.md` (developer)
- When one provider uses up everything: `cache/failure/bulkheads.md` and `cache/failure/circuit_breakers.md` (developer), `cache/failure/resilience.md` (architect)
- Work that's still owed after the request: `subjects/work_in_the_background.md`
- An answer that arrives long after the request: `cache/failure/request_and_reply.md` (developer), `cache/failure/integration.md` (architect)
