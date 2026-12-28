# Where the time goes: coding version

Purpose
- Find the slow place inside a program, and see when a profiler points at the wrong one

Use it when
- The split says that the time is in our own code, and you can't name the function
- "One processor core is at 100%, and nobody knows what it's doing"
- You have a flame graph or a table of calls in front of you, and have to say what it means
- All requests of an `asyncio` service get slow at the same moment
- The program takes long to start

Don't use it when
- Nobody has split the wait into its parts yet, or there is no target. Start with `subjects/make_it_faster.md`. This page is only the tool.
- One query takes the time. Open `cache/slow_or_stuck/slow_queries.md`.
- It doesn't get on at all. Open `cache/slow_or_stuck/a_process_that_hangs.md`.
- You compare two versions of one function. Time them (`cache/data/data_oriented.md`). A profiler isn't a stopwatch.

What it looks like in code

**First: does it compute, or does it wait?** Two clocks tell, before you start any tool:

```python
from time import perf_counter, thread_time
from typing import Callable


def clock_and_cpu(work: Callable[[], object]) -> tuple[float, float]:
    """Return the seconds that went by, and the seconds in which this thread really computed."""
    clock, cpu = perf_counter(), thread_time()
    work()
    return perf_counter() - clock, thread_time() - cpu
```

- Nearly the same: it computes. Look for less work.
- The second one is near zero: it waits, for a network, a disk, a lock or another thread. A faster loop changes nothing.
- Give it at least a second of work. On Windows, the second clock moves in steps of 16 milliseconds, so short work shows 0 too.

**Then the tool that answers your question:**

| Question | Tool | What it hides, or costs |
| --- | --- | --- |
| Where does the time go? | A sampling profiler. It looks at the call stack from outside, 1,000 times a second | How often something is called, and functions that are over between two looks. It costs the program next to nothing |
| How often is this called? | A tracing profiler. It notes every call | It slows down every Python call, and it's wrong with several threads |
| Which line is it? | The sampling one, with `--heatmap` | |
| Is it Python, or a C extension? | The sampling one, with `--native` | Without that, time in C counts for the Python function that called it. For the name of the C function, take `perf` on Linux, or `py-spy record --native` on Linux and on Windows with x86-64. With `--native`, py-spy always pauses the program |
| What do the `asyncio` tasks wait for? | The sampling one, with `--async-aware --async-mode=all` | Without that, you see mostly the event loop. It doesn't go together with `-a` or `--mode=cpu` |
| Which step holds up the event loop? | `asyncio` in debug mode. It logs every step of more than 100 milliseconds | It's meant for the test place |
| Why is the start slow? | `python -X importtime` | Its output can break with several threads |

From Python 3.15 on, both kinds are built in: `profiling.sampling`, and `profiling.tracing`, which used to be `cProfile`:

```
python -m profiling.sampling run -a report.py                             # a table, on the clock
python -m profiling.sampling run -a --mode=cpu report.py                  # only what computes
python -m profiling.sampling attach -a -d 30 --collapsed -o stacks.txt 4711   # a program that is running
```

For older versions, py-spy does nearly the same: `py-spy record --idle --duration 30 --format raw -o stacks.txt --pid 4711`. It looks 100 times a second, and pauses the program each time. Without `--duration`, it goes on until somebody stops it. The options are new and still move, as of December 2026. Look at `--help` first.

**You read text better than pictures.** A flame graph is for people. Take the table, or the collapsed stacks: one line for each stack, with its number of samples at the end. **Both count each line of a function by itself.** So a function with many busy lines falls into small pieces, and a short one that takes less stands above it. This puts the pieces together:

```python
import re
from collections import Counter


def add_up(collapsed: str) -> tuple[Counter[str], Counter[str]]:
    """Count the samples of each function: at the top of a stack, and anywhere in it."""
    own: Counter[str] = Counter()
    total: Counter[str] = Counter()
    for line in collapsed.splitlines():
        stack, _, samples = line.rpartition(" ")
        # each frame ends with the line that ran. Cut that off, and keep the number of the thread
        frames = [re.sub(r"^(?!tid:)(.*):\d+(\)?)$", r"\1\2", frame) for frame in stack.split(";")]
        own[frames[-1]] += int(samples)
        for frame in set(frames):  # a function that calls itself counts once for each stack
            total[frame] += int(samples)
    return own, total
```

**One report, measured in three ways:**

| | Waits for the supplier | Adds up |
| --- | --- | --- |
| Sampling, on the clock | 73% | 27% |
| Sampling, only what computes | Not there | 100% |
| Tracing | 40% | 60% |

Only the first one is what people feel. The second would let you tune the adding up. The third counted 12 million tiny calls, and each one paid for being counted. So the adding up seems to take four times as long as it does.

**What people read wrong**

| It looks like | What it is |
| --- | --- |
| This frame is wide, so it's slow | It was on the stack often. Perhaps it only calls the slow one. Look at the own time: the frames with nothing on top of them, the first number under `nsamples`, or `tottime` |
| First this ran, and then that | Left to right is the alphabet or the size, and not time. Only a flame chart has time there, and it looks the same |
| It's wide, so it's called often | Width is time. Only tracing counts calls |
| It's only 2% | It may be called from ten places, and stand there ten times. Add it up by name |
| The threads mostly wait, so nothing is slow | Threads of a pool that have no work count like the busy ones. In one run, four threads shared a pool, and the one that everybody waited for had 13% of the samples. Look at each thread by itself |
| The top of the picture is empty | Many tools draw it upside down. The own time is then at the bottom edge |
| It went from 12% to 11% | That's chance. With 1,000 samples, 5% can be anything from 3% to 7% |

Rules
- **Measure on the clock first, and only what computes second.** People feel the clock. A profile of the processor leaves out every wait, so it always finds something to tune, and the page stays slow.
- **Sample first. Trace only to count calls, and only with one thread.** Tracing makes small functions look slow and C functions cheap. You'd merge five small functions, and nobody would notice a gain.
- **Take in every thread and every process that does the work.** Without `-a`, you get the main thread. In a server with a pool of threads, that one only waits. With `asyncio`, it does the work. Child processes need `--subprocesses`.
- **Collect enough samples, and write down how many.** With few of them, chance decides what's on top. 10 to 30 seconds of real work is a good start. A run of less than a second gives too few, so repeat the work in a loop.
- **Go down to the own time, and then back up the path.** The function at the end is often fine. The one that calls it 10,000 times is the one to change.
- **Time the change without the profiler.** The profile says where. Only the clock says how much it helped, and only for the whole wait.

On the live system
- **Attaching changes nothing in the program, but it takes rights on the machine that reach every process there.** So it needs the owner's yes, or a line in `live_system.md` that covers it. Ask once, for the tool, the process, how long, and where the file goes.
- **Say whether it stops the program.** `--blocking` does so at every look. py-spy does too, unless you add `--nonblocking`.
- **Don't loosen a protection on the way.** On Linux, `ptrace_scope` guards every process of that person. In a container, the right is called `SYS_PTRACE`, and adding it to a Kubernetes Deployment replaces the running copies. Then the state that you wanted to see is gone.
- The profiler needs the same minor version as the program, such as 3.15 for 3.15, and the same kind of build, with the GIL or without.

Steps
1. Take the part of the wait that you're looking for, with the amount of data that the slow case has.
2. Use the two clocks. When it waits, look for what it waits for, and skip the rest.
3. Sample it on the clock, with all threads. Keep the file.
4. Write down the three functions with the largest own time, and the path that leads to each one.
5. Say what you expect from a change, and go back to `subjects/make_it_faster.md` for the choice.
6. Hand over the command, the Python version, the number of samples, the three places with their shares before and after, and the time without a profiler.

Tests that prove it
- **The tool sees the right place.** Put a sleep of half a second into the path, in the test place. It has to show up, with about its share. When it doesn't, you're looking at the wrong thread or process.
- **The profiler didn't change the picture.** The run takes about as long with it as without it.
- **A second run gives the same three places,** in about the same shares.

When to push back
- The profile is flat: forty functions with 2% each. No repair in one place helps. Bring the profile, and ask what could be left out as a whole.
- The ticket wants a part rewritten in a faster language, and the profile says that it waits.
- Most of the time belongs to another part. Bring its share, and don't build around it.

Watch for
- Time under `<GC>`. The program makes and drops very many objects. The cure is to make fewer.
- py-spy leaves out threads that it takes for idle. Without `--idle`, waiting isn't in its picture.
- The first call after a start. It loads modules and fills caches, so profile the second one too.
- Old habits. The module `profile` goes away in Python 3.17. `cProfile` stays as another name for the tracing one.

Done when
- You can name the function, the path to it, its share on the clock, and whether it computes or waits.
- A second run agrees.
- The gain is measured without the profiler, in the whole wait.

Then open
- `subjects/make_it_faster.md` to choose the repair, and to know when to stop
- `cache/slow_or_stuck/slow_queries.md` when the time is spent waiting for the database
- `cache/concurrency/task_scopes.md` when waits that don't need each other stand in line
- `cache/data/data_oriented.md` when a loop over very many rows computes
- `cache/concurrency/python_without_the_gil.md` when it computes on one processor core, and the others have nothing to do
- `cache/slow_or_stuck/memory_that_grows.md` when it gets slower from day to day
