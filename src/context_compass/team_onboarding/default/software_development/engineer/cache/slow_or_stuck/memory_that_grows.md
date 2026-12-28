# Memory that grows: coding version

Purpose
- Tell memory that keeps growing from memory that is only high, find what holds it, and recognize a program that was killed for it

Use it when
- "We restart it every few days, because it gets slower and slower"
- It's gone in the morning, with exit code 137, `OOMKilled` or "Killed", and there's no error in the log
- The chart of its memory only goes up
- The memory stays high after one large job, and somebody calls it a leak

Don't use it when
- You know what piles up, such as a queue in front of a slow step. Open `cache/concurrency/bounded_queues.md`.
- One run needs too much at once, and it's fine again afterward. Open `cache/data/data_oriented.md`.
- It stands still. Open `cache/slow_or_stuck/a_process_that_hangs.md`.

First: does it grow, or is it only high?

Do the same work again, three times, and look after each one:

| After each time | What it means |
| --- | --- |
| As high as after the first | It's only high, and the space gets used again. Set the limit above it, or make the peak smaller |
| Higher each time, by about the same | Something holds on to what it should let go. Go on below |
| Higher only with new customers, words or files | A cache or a list without a limit |

**Memory that stays high is normal.** Python gives it back in whole pieces, and only when nothing in a piece is used any more. In one run on Linux, a million small records took 294 MiB. After all of them were dropped, 12 were left. When every 1,000th was kept, all 294 stayed, and the next million fit into the same space. Without the GIL, nearly everything stayed, even when all records were dropped.

What it looks like in code

**Compare two moments, and not the start with the end:**

```python
import gc
import tracemalloc
from typing import Callable

def growth(step: Callable[[], object], rounds: int = 200) -> list[tracemalloc.StatisticDiff]:
    """Repeat a step, and return the lines whose memory grew in the second half, the largest first."""
    def moment() -> tracemalloc.Snapshot:
        for _ in range(rounds):
            step()
        gc.collect()
        return tracemalloc.take_snapshot()
    tracemalloc.start()
    try:
        before, after = moment(), moment()  # the first one fills what may fill, such as a cache with a limit
    finally:
        tracemalloc.stop()  # also after an error, or everything after it stays slow
    return [line for line in after.compare_to(before, "lineno") if line.size_diff > 0]
```

- Take more rounds than the largest limit of a cache. The step is an ordinary function. An `async` one never runs here, and the test passes all the same, so wrap it in `asyncio.run`.
- `str(line)` gives the file, the line and the size.
- **It names the line that asked for the memory, and not whoever holds it.** With the object in hand, `gc.get_referrers(it)` shows who refers to it. Go up two or three steps, until you meet something that lives as long as the program.

**What usually holds it:**

| What | How to recognize it | What to do |
| --- | --- | --- |
| A cache without a limit | `functools.cache`, `lru_cache(maxsize=None)`, or a dictionary at module level | Give it a limit |
| `lru_cache` on a method | It also holds the object, with all that it has, until the entry falls out. By default, that's the last 128 of them. With `maxsize=None`, each new object of 50 kB stayed in one run | Keep the value in the object (`cached_property`), or cache a function that takes only the id |
| Saved errors | A list of exceptions. Each one holds every local variable of the functions that it came through | Save the text, with `traceback.TracebackException` |
| Somebody who signed up, and never signed off | A list of callbacks that only grows | Sign off, or hold them weakly (`weakref`) |
| Tasks, threads or connections that never end | Their number grows too | Give each wait a limit |
| Names from outside in `sys.intern()`, without the GIL | They stay until the program ends. With the GIL, they go | Intern only names from your own code |
| Python 3.14.0 to 3.14.4 | A new garbage collector let the memory of some live systems grow a lot | 3.14.5 or later |

**It grows, and `tracemalloc` shows nothing:**
- An extension module holds it. `tracemalloc` sees only what Python itself hands out. `memray run --native` also sees C, C++ and Rust, on Linux and macOS. For its report on leaks, start the program with `PYTHONMALLOC=malloc`, or Python's own free space looks like one.
- On Linux, every thread can get a store of its own. Try a low `MALLOC_ARENA_MAX` in the test place.
- In a container, files in a volume that lives in memory count too.

**When it was killed:**
- The system ends it from outside. So there's no `MemoryError`, no `finally` runs, and the log just stops. The silence is the sign. In Kubernetes, the last state says `OOMKilled`. Without that word, 137 can also be a program that didn't react to a stop (`cache/slow_or_stuck/a_process_that_hangs.md`). `kubectl logs --previous` has the log.
- Sometimes only a worker process is killed, and nothing restarts. `ProcessPoolExecutor` raises `BrokenProcessPool`. `multiprocessing.Pool` waits forever for the result.
- When the whole machine runs out, it mostly hits the program with the most memory. That isn't always the one that grew, so look at the others too.
- A soft limit (`memory.high`) doesn't kill. It slows the program down more and more.

Rules
- **Whatever lives as long as the program has a limit.** That goes for caches, lists, registers and queues. Without one, the number of customers decides when it's killed.
- **Look for what holds it, and not for what made it.** The line that made it is often right. You'd rebuild a good part, and the memory would still grow.
- **Raise the limit only when the memory is high, and not when it grows.** Otherwise it's killed on Thursday instead of Tuesday.
- **Replacing workers after so many tasks is a way around.** `max_tasks_per_child` does it from Python 3.11 on, and servers such as Gunicorn have a setting for it. It's fair for an extension that you can't repair. Give it a ticket and a day, because it hides every new leak too.

On the live system
- `tracemalloc` slows a program down, about nine times in a run that made nothing but small objects. Repeat the work in the test place instead.
- `memray attach` puts code into the running program, and can crash it or lock it up. It's a tool for development machines.
- `gc.set_debug(gc.DEBUG_LEAK)` keeps everything that it finds, so the memory grows because of it.
- Each of them needs the owner's yes, or a line in `live_system.md` that covers it. Better: let the program log its own counts every few minutes, such as `cache_info()`, the length of each queue, `threading.active_count()` and `len(asyncio.all_tasks())`, which only works inside the event loop. Then the chart says which one grows, and nobody has to attach anything.

Steps
1. Put the times of the kills or restarts next to the load, the releases and the size of the data.
2. Repeat the same work in the test place, and decide: growing, or only high.
3. Run `growth()` around one step at a time, until one of them keeps something in every round.
4. Find who holds it, and give it a limit, or let go.
5. Hand over what held it, the bytes for each round before and after, the new limit, and what happens when it's reached.

Tests that prove it

```python
def test_showing_a_page_leaves_nothing_behind() -> None:
    kept = sum(line.size_diff for line in growth(show_page))
    assert kept < 200 * 100  # less than 100 bytes for each of the 200 rounds
```

- `show_page` is the step under suspicion. Take the limit out again, and the test has to fail.
- On the live system, the memory is flat for longer than it used to live, under at least the same load.

When to push back
- The design keeps everything in memory, and names no limit. Show the bytes for each item, and the sum for a year.
- The ticket asks for a nightly restart. Say what that hides.

Watch for
- `sys.getsizeof` counts the object alone, and not what it refers to.
- Two different figures. What the system shows for the process also holds free space, and is shared with its children. Say which one you measured.
- The garbage collector as the suspect. It frees circles late, and it can't free what somebody still holds.

Done when
- You can say whether it grew or was only high, and what held it.
- A test fails without the limit, and passes with it.
- The program has lived longer than before, with a flat line.

Then open
- `cache/storage/stored_answers.md` when the cache that needs a limit has to stay useful
- `cache/running/monitoring.md` when somebody should hear before it's killed
- `subjects/work_in_the_background.md` when work was lost in the kill
