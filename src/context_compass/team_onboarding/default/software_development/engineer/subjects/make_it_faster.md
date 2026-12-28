# Make it faster: coding version

Purpose
- Find the part that causes a wait that somebody feels, shorten that one, and stop when it's good enough

Use it when
- Somebody says that something takes too long: a page, a report, a nightly job, a message that comes late
- You're about to add a cache, an index, a worker or a bigger machine because it "should help"
- It's twice as fast on your machine, and nothing has changed for the people who wait
- The design names a target for time, and nobody has measured it

Don't use it when
- It doesn't answer at all, and people are stuck. Stop the harm first (`team_onboarding/default/software_development/general/team/incident_loop.md`). Before anybody restarts it, save what it's doing (`cache/slow_or_stuck/a_process_that_hangs.md`).
- The target is met, or nobody waits for it. Nobody would notice the gain, and the code would be harder to read.
- You have measured already, and the time goes into very many rows. Go on with `cache/data/data_oriented.md`.

What it looks like in code

Time the whole wait, and each part inside it:

```python
from contextlib import contextmanager
from time import perf_counter
from typing import Iterator

@contextmanager
def part(name: str, times: dict[str, list[float]]) -> Iterator[None]:
    """Write down how long one part of a request took, even when it fails."""
    start = perf_counter()
    try:
        yield
    finally:
        times.setdefault(name, []).append(perf_counter() - start)
```

For the customer with 10,000 orders, it could show this:

| Part | Calls | Seconds |
| --- | --- | --- |
| The whole page | 1 | 8.0 |
| Signing in | 1 | 0.1 |
| The list of orders | 1 | 0.4 |
| The address of each order | 10,000 | 6.5 |
| Prices from the supplier | 1 | 0.7 |

- A cache for the supplier's prices saves 0.7 of 8 seconds at most. The addresses are the place to work.
- The number of calls matters too. One call of 6.5 seconds and 10,000 short ones need different repairs.
- 0.3 seconds are missing. What's left over hides somewhere: in a queue, a connection or a start.

Rules
- **A target first.** It says who waits, for what, how long that may take, and with how much data, now and later. It comes from whoever needs it, and it names no solution. Without it, nobody knows when to stop.
- **Split the whole wait into its parts.** Start the clock at the click, or when the job is due. Stop it when the result is there. Otherwise you shorten the part that you can see, and people wait for another one.
- **Don't trust the average.** When 980 of 1,000 page loads take 0.2 seconds and 20 take 8, the average is 0.36. Look at the slow ones by themselves, and count them. Even the 99th percentile (what 99 of 100 stay under) hides 5 of 1,000. What do they share: much data, a version, a place, a busy hour, the first call after a quiet time?
- **Write down what you expect before you try.** Afterward, a chance result looks like proof.
- **Same answers first, then the time.** A faster report with other numbers is a different report. And a result isn't faster because work was refused, skipped or put off.
- **"Change nothing" is one of the candidates.** Take the simplest one that meets the target, and stop.
- **Less work comes before more machines.** It leaves the structure alone. One more worker helps only when what stands behind it can take more. If not, the work waits at the database instead.
- **Measure again in the whole system.** A gain that shows only in isolation doesn't count. A step that got 20 times faster can leave the page as slow as before, because the other parts still take their time.

Steps

**Plan**

1. Write the wait down as a fact: who, what, how long, how much data, since when. Get the target.
2. Measure it several times, in a test place that holds as much data as the person who waits has. Ten rows hide what 10,000 show. Make the data up, with the same mix of small and large.
3. Split it until the largest part has a name. Inside our own code, a profiler finds it (`cache/slow_or_stuck/where_the_time_goes.md`). Then look in the table below.
4. List candidates from small to large, starting with "change nothing". Next to each one, write what you expect and what it costs. Some drop out on paper:
   - How many run at once is arrivals per second times seconds for each. 30 orders a second that take half a second each are 15 at once. Can the database take 15?
   - A pile grows by what comes in minus what gets done. A longer queue only fills up later.

**Build**

5. Keep the old version, for its answers. Try one change at a time. Compare the answers first, and time it second.
6. Take the simplest one that meets the target. Measure again in the whole system, with the slow ones by themselves.

**Hand over**

7. Write down the operation, the amount of data, the machine, the number of runs and their spread, what you expected, and the case where the new version loses. Name the figure that should move once people use it.
8. Say what would change the answer, such as 50,000 orders. Keep the program that measures, and run it before a release, so that a step back shows before people feel it.

Tests that prove it
- **Same answers.** Old and new agree for a customer without orders, an ordinary one and the largest one. `cache/construction/tests_that_make_up_cases.md` compares them on hundreds more.
- **The slow ones.** The target holds for them too, and not only on average.
- **The load where it loses.** Many people at once, or many changes instead of many reads.

Before you believe a figure, also your own, ask: Which operation? Seconds for each, or how many per second? How much data, and real or made up? One step, or the whole system? Right after a start, or warmed up? What else changed? Are the answers the same? Was any work left out? When does it lose? How much did the runs vary?

What a break looks like

| What the split shows | What it usually is | Try first | Then open |
| --- | --- | --- | --- |
| Many short calls, and more with every row | Each row fetches something by itself | Fetch it once for all of them | `cache/storage/lazy_load.md` |
| One call that brings back very many rows, or whole records | Data travels that nobody uses | Read fewer columns, or count where the data lives. When few rows come back, look at the plan (`cache/slow_or_stuck/slow_queries.md`) | `cache/data/data_oriented.md` |
| Waits one after the other, and none needs the other's answer | They stand in line for nothing | Start them together. Then the longest one counts, and not the sum | `cache/concurrency/task_scopes.md` |
| Another service takes most of it | Your code is waiting. It isn't slow | Limit the wait, and decide what people get without that answer | `cache/failure/timeouts.md` |
| Time passes before your code starts | More comes in than gets done, or too few may run at once | Count what waits, and how old the oldest is. Spread the work | `cache/concurrency/bounded_queues.md` |
| All of it gets slow in the busy hour | Something is full: the workers, the connections or the database | Less work first, such as a limit for each caller. Then more workers, if the database can take them | `cache/failure/rate_limiting.md` |
| Only the first call after a quiet time or a release is slow | Packages load, and connections open | Load less at the start, and keep connections open | `cache/deployment/serverless.md` |
| Every run is quick, and the result is still late | It starts late, or tries again and again | Count from when it was due | `subjects/work_in_the_background.md` |
| The same result is worked out again for each reader | It's read far more often than it changes | Keep the answer for a while (`cache/storage/stored_answers.md`). If that isn't enough, a copy that is made for reading. Both are design changes | `cache/storage/cqrs.md` |

When to push back
- There is no target. Bring what you measured, and ask whether that's good enough.
- Only a copy, a queue or a later answer meets the target. Each of them changes the design. Bring the split and your figures.
- The time goes into a supplier. Bring their share of the wait. Nothing in your code makes them faster.
- The design gives each step a share of the time, and the shares add up to more than the whole. Show the sum.

Watch for
- Your own machine. It has little data, warm caches and nobody else on it.
- Several changes in one measurement. Then nobody knows which one helped.
- What gets counted. Twenty tries a minute aren't twenty messages that went out. A queue also gets empty when its work is thrown away.
- A copy that decides. What people look at may be a few seconds old, as long as the last check happens where the data is saved.
- Measuring on the live system. Switching something on there is a change to it. It takes the owner's yes, or a line in `live_system.md` that covers it.
- The clocks of two machines. They don't agree exactly, so don't subtract one's time from the other's.

Done when
- The target is met in the whole system, for the slow ones too.
- A test shows that old and new give the same answers.
- The simplest version that meets the target is the one that stays.
- The hand-over has the figures, the case where it loses, and what would change the answer.

Then open
- the skill in the table that fits the largest part
- `subjects/goals_that_can_be_checked.md` when nobody can say how fast is fast enough
- `subjects/find_the_cause.md` when it was fast until a certain day
- `cache/slow_or_stuck/memory_that_grows.md` when it gets slower from day to day, and a restart helps
- `cache/storage/which_one_fits_separate_reads_and_writes.md` before you plan a copy for reading
- `cache/concurrency/python_without_the_gil.md` when our own code computes, and threads should share that work
- `cache/running/monitoring.md` when somebody should hear that it's getting slow again
