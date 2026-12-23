# concurrency: work that runs side by side

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/concurrency/which_one_fits_concurrency_and_lifetimes.md` (4,481 tokens)
  - Helps you decide whether work should overlap at all, what has to wait until all of it has ended, and where work goes when there's more of it than you can handle.
  - Open it when: An operation waits for several files, services or providers, and somebody wants to do them at the same time; or a job reports "done" while something that it started is still running; or one slow or broken provider holds up work that has nothing to do with it; or work piles up in memory during an outage; or an answer arrives long after the request that asked for it has ended.

## Then: how it's done

- `python_without_the_gil.md` (776 tokens): Python without the GIL: design version
  - Settle which part owns which value, and what callers in several threads may count on, before threads really run at the same time.
  - Open it when: Somebody proposes Python without the GIL ("3.14t", "free-threaded", "no GIL"), because it should get faster; or several threads call the same part, and its design entry doesn't say whether they may.
- `structured_concurrency.md` (7,047 tokens): Structured concurrency and demand: design version
  - Helps you decide which work may overlap, what an operation promises when it says "finished", and where work goes when there's more of it than we can handle.
  - Open it when: A design or a plan does several things side by side, in the background, or "later"; or a job reports success, and something turns out to be missing or still running; or one provider's outage holds up work that has nothing to do with it, or fills the memory; or the owner says that something has to be ready by a certain time.

## What only the developer has

`bounded_queues`, `cancellation_and_timeouts`, `several_locks`, `shared_state_in_threads`, `task_scopes`, `test_threaded_code`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
