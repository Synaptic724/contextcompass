# concurrency: work that runs side by side

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/concurrency/which_one_fits_concurrency_and_lifetimes.md` (4,481 tokens)
  - Helps you decide whether work should overlap at all, what has to wait until all of it has ended, and where work goes when there's more of it than you can handle.
  - Open it when: An operation waits for several files, services or providers, and somebody wants to do them at the same time; or a job reports "done" while something that it started is still running; or one slow or broken provider holds up work that has nothing to do with it; or work piles up in memory during an outage; or an answer arrives long after the request that asked for it has ended.

## Then: how it's done

- `bounded_queues.md` (5,202 tokens): Bounded queues: coding version
  - Helps you connect a fast stage to a slow one, so that the amount of waiting work is a number that somebody chose, and nothing gets lost when it stops.
  - Open it when: Two stages in one process run at different speeds, and the faster one can wait; or you see `asyncio.Queue()` without a `maxsize`, or memory that grows during an outage; or a run loads "everything that's pending" before it starts.
- `cancellation_and_timeouts.md` (5,232 tokens): Cancellation and timeouts: coding version
  - Helps you stop work at a deadline, or because something else failed, so that it cleans up after itself and nobody reads "stopped" as "didn't happen".
  - Open it when: You call anything outside the process, such as a provider, a service or another system. It can hang; or a scope or a caller can stop your code halfway; or you see `except asyncio.CancelledError`, or a handler for a timeout that sends again; or a run hung, or one slow call held up everything behind it.
- `python_without_the_gil.md` (6,325 tokens): Python without the GIL: coding version
  - Get right results and a real gain from threads on the build of Python without the GIL, the lock that lets only one thread at a time run Python code.
  - Open it when: Somebody wants to run it on "3.14t", "free-threaded" or "no GIL", because it should get faster; or it runs on that build, and eight threads are no faster than one; or you see `The global interpreter lock (GIL) has been enabled to load module ...`; or you change a package that has to be right on both kinds of Python; or after the move to that build, a loop raises `dictionary changed size during iteration`, or some items are handled twice.
- `several_locks.md` (4,196 tokens): Several locks: coding version
  - Do a step that needs two locks, and never end up with two threads that wait for each other.
  - Open it when: One step needs two locks, such as moving items from one shelf to another; or you have the stacks of a program that hangs, and two threads each stand at a line that takes a lock; or you're about to turn a `Lock` into an `RLock`, because something hangs; or under a lock, you call something that isn't yours: a callback, a listener, a log line; or a `__del__` method or a signal handler uses something that has a lock.
- `shared_state_in_threads.md` (4,379 tokens): Shared state in threads: coding version
  - Keep a value in memory right while several threads read and change it.
  - Open it when: Two or more threads use the same value in memory, and at least one of them changes it; or a count is sometimes one too low, or the last item gets sold twice, and nobody can make it happen again; or somebody says that the GIL (the lock that Python itself puts around running code) protects a value; or you're about to write `self.count += 1` or `if key not in self.cache:` in an object that threads share.
- `task_scopes.md` (5,395 tokens): Task scopes: coding version
  - Helps you run work side by side so that nothing is still running, and no error is lost, when your code moves on.
  - Open it when: You start two or more tasks that wait for files, networks or providers, and something has to happen after all of them have ended; or you see `asyncio.create_task(...)` on a line of its own, or a list of tasks that gets canceled by hand in an `except` block; or somebody reports a job that "finished" and kept running, or an error that nobody knew about until they read a log.
- `test_threaded_code.md` (5,381 tokens): Test threaded code: coding version
  - Write tests that turn red when a guard is missing, on Python with the GIL and without it.
  - Open it when: A test with several threads is green, and nobody knows whether it could ever be red; or you know that two threads are to blame for a fault, and no test shows it every time; or you're about to write `time.sleep()` into a test, so that the other thread goes first; or the checks should also run on the build without the GIL, such as `3.14t`; or you want to write "safe to use from several threads" into the docs of a class.
