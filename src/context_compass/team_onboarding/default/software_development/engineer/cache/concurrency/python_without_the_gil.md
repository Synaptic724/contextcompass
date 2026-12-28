# Python without the GIL: coding version

Purpose
- Get right results and a real gain from threads on the build of Python without the GIL, the lock that lets only one thread at a time run Python code.

Use it when
- Somebody wants to run it on "3.14t", "free-threaded" or "no GIL", because it should get faster.
- It runs on that build, and eight threads are no faster than one.
- You see `The global interpreter lock (GIL) has been enabled to load module ...`.
- You change a package that has to be right on both kinds of Python.
- After the move to that build, a loop raises `dictionary changed size during iteration`, or some items are handled twice.

## Don't use it when
- **One thread does all the work.** Then this build (called "free-threaded") is slower: by 1 to 10% from 3.14 on, on average in a set of benchmarks. Your program can lose more or less. It also needs more memory: 15 to 20% in a measurement of 2025.
- **You only need to guard one value.** `cache/concurrency/shared_state_in_threads.md` has the guard, and it's the same on both builds.
- **One of the first five lines of this table fits.** Go down, and take the first one that does:

| Your work | Take | What to know |
| --- | --- | --- |
| It waits for a network, a disk or a database | `asyncio` or threads, on the normal build | The GIL is let go while a thread waits |
| Its heavy part runs in compiled code that lets go of the GIL, such as `zlib` or much of NumPy | Threads, on the normal build | Measure first. Often it's enough |
| Thousands of tiny jobs | A loop, or fewer and bigger jobs | 2,000 tiny jobs took longer in every kind of pool |
| One bad job mustn't take the others down | A process for each job, and no shared pool | A crash ends a process with all of its threads. In a `ProcessPoolExecutor`, it also fails every job that isn't done, and the pool takes no new ones |
| It computes in Python, and little goes in and out | Processes. Or `InterpreterPoolExecutor` from 3.14 on, when every package that it imports can run there | Input and output get copied. With a million numbers for each job, both were slower than a loop |
| It computes in Python on data that the jobs share | Threads, without the GIL | Nothing gets copied. Every package has to be ready |
| Many requests, and each one computes | One event loop in each thread, without the GIL | `asyncio` can do that from 3.14 on |

- One measurement, with eight jobs that take about a second in a loop: threads took as long with the GIL, and 0.13 to 0.2 seconds without it.
- Measure before you use interpreters on the free-threaded build. On one Windows machine, they were slower than the loop there in most runs.
- As of December 2026, this build is officially supported (since 3.14). It isn't the default, and there's no date for that. The one for 3.13 was an experiment, and much slower. Look at "What's new" of your version before you decide.

## What it looks like in code

**Is the GIL really off?** These are two questions, because an import can switch it on again.

| Ask | What it tells you |
| --- | --- |
| `sysconfig.get_config_var("Py_GIL_DISABLED")` | 1 when this build can run without the GIL. Nothing about now |
| `sys._is_gil_enabled()`, from 3.13 on | Whether the GIL is on at this moment |
| `sys.flags.gil` | Only what somebody asked for at the start. An import that switches the GIL on doesn't change it |

```python
import sys
import sysconfig

def gil_is_off() -> bool:
    """Right on every build. Ask after the last import, and again while it runs."""
    return bool(sysconfig.get_config_var("Py_GIL_DISABLED")) and not sys._is_gil_enabled()
```

- **What switches it on:** importing a compiled module that hasn't declared that it can do without. That holds for the whole process, until it ends.
- **What you see:** one `RuntimeWarning` on stderr, for the first such module. The others stay silent. `python -v` prints "which requires the GIL" for each of them. `logging.captureWarnings(True)`, called before that import, brings the warning into your log.
- **When:** maybe hours after the start. An import inside a function runs late, and so does a `lazy import` (3.15).
- **`PYTHON_GIL=0`** keeps the GIL off, at your own risk. Then nothing names the module that isn't ready.
- **A single "on"** can come from an import that's running right now. Ask again before you raise an alarm.

**One step, or several?** Other threads can get in between any two steps, at any moment.

| One step, and that's promised | Looks like one, and isn't |
| --- | --- |
| `d[k]`, `d.get(k)`, `k in d`, `len(d)` | `if k in d:`, and then `d[k]` |
| `d[k] = v`, `d.pop(k, None)`, `d.setdefault(k, v)` | `d[k] += 1`, `self.count += 1` |
| `d.copy()`, `dict(d)`, `items.copy()` | Every loop, and every call that loops: `max(d.values())`, `tuple(d)`, `", ".join(d)`, `json.dumps(d)` |
| `items.append(x)`, `items.pop()`, `items[5]` | `items[-1]`, and `if items: items.pop()`. During `items.sort()`, others see an empty list |
| `put` and `get` of a `queue.Queue` | `if not q.empty(): q.get()`, and `next()` on an iterator that threads share |
| | `functools.cache` and `cached_property`: the function can run twice when two ask first |

- The promises for `d` need keys such as `str` or `int`. A key class with an `__eq__` of its own lets others in while it compares.
- For anything else, look at "Thread Safety Guarantees" in Python's documentation. What isn't there can change with any version.

**Read all the time, changed now and then:** build a new object, and swap it in. This is the exception to the rule that every reader takes the lock.

```python
from threading import Lock
from typing import Mapping

class PriceList:
    def __init__(self, cents: Mapping[str, int]) -> None:
        self._now, self._one_writer = dict(cents), Lock()

    def now(self) -> Mapping[str, int]:
        return self._now                      # one read. Nobody ever changes this dictionary

    def change(self, new: Mapping[str, int]) -> None:
        with self._one_writer:                # or two writers start from the same old one
            self._now = {**self._now, **new}
```

- Call `now()` once for each job, and work with that. Two calls can give you two different lists.

**Are the packages ready?** A yes to one question says nothing about the next.

| Question | How you find out |
| --- | --- |
| Can it be installed? | Its wheel's name has a `t`: `cp314-cp314t`, or `abi3t` from 3.15 on. `py3-none-any` fits every build, and a plain `abi3` doesn't fit this one. With `--only-binary :all:`, pip refuses instead of building it itself |
| Does the GIL stay off? | Import all that the program imports, and ask `gil_is_off()` |
| May threads share its objects? | Only its own documentation says so. NumPy is ready, and resizing an array while another thread reads it can still crash the process |

```python
from importlib.metadata import distributions

def compiled_packages() -> dict[str, str]:
    """Every package that came as a wheel with compiled code, and the level that it claims, if any."""
    found: dict[str, str] = {}
    for dist in distributions():
        if "Root-Is-Purelib: false" in (dist.read_text("WHEEL") or ""):
            says = [c for c in dist.metadata.get_all("Classifier") or [] if ":: Free Threading ::" in c]
            found[dist.name] = says[0].split(" :: ")[-1] if says else "says nothing"
    return found
```

- "Says nothing" isn't a no. NumPy is ready, and claims no level there. Go and read. A package that wasn't installed from a wheel isn't on the list at all.

**When others install your package:**
- They may run it on this build without telling you. Say for each class which one holds: one thread only, an object for each thread, or one object for all.
- Compiled code needs its own wheels: `cp314-cp314t` for 3.14, and from 3.15 on one `cp315-abi3.abi3t` for both builds, if the source can do that.
- Declaring a module as ready is a promise. Nothing checks it. Run its tests in many threads first.

## Rules

| Rule | Why | How it gets broken |
| --- | --- | --- |
| **The same guard on both builds** | The fault is there on both. The GIL only hides it: four threads that counted to 100,000 each lost nothing with it, and half or more without it | "The GIL protects that." Or a lock that exists on one build only, so the other one never tests it |
| **Your own lock around what threads share, also where one call would do** | This build still has faults that end the whole process. As of December 2026, several threads in `update()` on one `Counter` can do that in 3.14 and 3.15 | "It's only a dict, and that's thread-safe." Or an old patch release: nearly every new one repairs crashes |
| **Copy first, then go through the copy.** Copy under your lock when several facts have to fit together | With the GIL, `max(d.values())` ran through in one go. Without it, it raises `dictionary changed size during iteration` | A shared dictionary goes straight into `json.dumps`. On 3.14.7, that ended the process |
| **Hand out work with `pool.map` or a queue,** never with a shared iterator | Iterators have no lock, so items come out twice, or never. Four threads shared the iterator of one list, and each item came out about three times. With a `range`, some were missing | `for order in orders:` in every worker, on the same `orders`. From 3.15 on, `threading.serialize_iterator` makes one safe |
| **Give each job its context yourself:** an argument, or `pool.submit(copy_context().run, job)` | On this build, a worker in a pool starts with the context variables of whoever started it, and keeps them for its later jobs. On the normal build it has none | `pool.submit(job)`, and `job` reads the current customer from a `ContextVar`. The second customer gets the first one's data |
| **Keep threads away from the same object in a tight loop.** Each one gets its own sum, its own copy, its own `Random` | Each use changes the object's reference count, also when nobody changes the object. Then the processors wait for each other | A lock around each tiny step: four threads together did a third of what one does, or less. Looking into one shared `frozenset`: half. With a local name for it: two to four times as much |
| **Close things with `with`** | Objects can live longer here, and `__del__` comes later | A connection that should go away with its last variable |

## Steps

Plan:
1. Time the work on the normal build with one thread. Does it wait, or does it compute? Then take a line from the first table.
2. Ask the three questions for each package. One that isn't ready decides for the whole process.
3. List what the threads share: values, iterators, caches, context variables. Each one gets a guard, or goes away.

Build:
4. Give each thread its own part of the work, and put the results together at the end.
5. Set the number of threads. `ThreadPoolExecutor()` takes the processors plus 4, at most 32, and that's meant for waiting. For computing, start with `os.process_cpu_count()` (from 3.13 on).
6. Run the same tests on both builds.

Hand over:
7. Name the build and its exact version, the gain, the packages that aren't ready, and the way back to the normal build.

## Tests that prove it

| Claim | Test |
| --- | --- |
| Nothing is lost or doubled | The shaken test in `cache/concurrency/test_threaded_code.md`, on both builds |
| The GIL stays off | `gil_is_off()` at the end of the whole test run. In the live program, after each kind of job has run once |
| It pays | The real work on the real machine: the normal build with one thread, against this one with all threads. Comparing this build with itself hides what it costs |

## What a break looks like

| What you see | Where to look |
| --- | --- |
| Eight threads are as fast as one | The GIL is on. Or the work waits |
| They're slower than one | A lock or a shared object in the innermost loop |
| It was fast, and since noon it isn't | A late import has switched the GIL on |
| Some orders are handled two or three times, or never | An iterator that the workers share |
| One customer sees another one's data | A `ContextVar` that's read in a pool |
| The process is gone, with a segmentation fault or an access violation | A compiled package, or a shared container without a lock. The crash report shows only one thread |

Run the same build with `PYTHON_GIL=1`. When the fault goes away, it needs threads that really run side by side. It isn't repaired by that.

## When to push back
- **The design wants this build for work that waits.** Show how the time splits.
- **A package that it needs isn't ready.** Show the warning with its name. Propose the normal build, with processes for the heavy part.
- **All threads go through one object in the middle.** Show the figures for one, four and eight threads.

## Watch for
- A green run on this build that had the GIL on all the time. pytest shows a warning, and still reports success.
- A measurement with one thread, or with made-up tiny jobs. Neither tells you about the real work.
- A `threading.local()` that gets its value at import. Only the thread that imported has it, and the others get an `AttributeError`. Set it in the `__init__` of a subclass of `threading.local`, which runs once in each thread.

## Done when
- `gil_is_off()` is true after everything has been imported and used.
- Everything that threads share has a guard, and the tests pass on both builds.
- The gain is measured against the normal build, and the way back is written down.

## Then open
- `cache/concurrency/shared_state_in_threads.md`: the guard for a value
- `cache/concurrency/several_locks.md`: a step needs two locks, or it hangs
- `cache/concurrency/test_threaded_code.md`: tests for both builds
- `cache/slow_or_stuck/where_the_time_goes.md`: you don't know whether it waits or computes
- `cache/contracts/a_package_for_others.md`: the next version number, when a promise about threads changes
