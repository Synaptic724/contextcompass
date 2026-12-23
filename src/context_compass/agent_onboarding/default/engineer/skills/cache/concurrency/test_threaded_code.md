# Test threaded code: coding version

Purpose
- Write tests that turn red when a guard is missing, on Python with the GIL and without it.

Use it when
- A test with several threads is green, and nobody knows whether it could ever be red.
- You know that two threads are to blame for a fault, and no test shows it every time.
- You're about to write `time.sleep()` into a test, so that the other thread goes first.
- The checks should also run on the build without the GIL, such as `3.14t`.
- You want to write "safe to use from several threads" into the docs of a class.

Don't use it when
- You need one certain order for one value. The test in `cache/concurrency/shared_state_in_threads.md` forces it.
- The tasks are `asyncio` tasks in one thread. Open `cache/concurrency/task_scopes.md`.
- The guard is in a database. Then test with the real one. Open `subjects/rules_that_must_never_break.md`.
- A test run hangs right now. Open `cache/slow_or_stuck/a_process_that_hangs.md`.

What it looks like in code
- Threads that only start together mostly miss each other. So shake them: a trace function pauses now and then between two small steps, and another thread gets in there. The code under test stays as it is.

```python
import random
import time
from types import FrameType
from typing import Any

import stock                                         # the module under test

def shake(frame: FrameType, event: str, arg: Any) -> Any:
    """Pauses now and then between two small steps, but only in the module under test."""
    if frame.f_code.co_filename != stock.__file__:
        return None
    frame.f_trace_opcodes = True                     # also inside one line, such as n += 1
    if event == "opcode" and random.random() < 0.2:
        time.sleep(1e-6)                             # another thread goes on here
    return shake
```

```python
import threading
from concurrent.futures import ThreadPoolExecutor
from typing import Callable, TypeVar

T = TypeVar("T")

def all_at_once(work: Callable[[], T], threads: int = 4) -> list[T]:
    """The same call in several threads, shaken. An error in one of them comes out here."""
    before, gate = threading.gettrace(), threading.Barrier(threads, timeout=10)
    threading.settrace(shake)                        # for all threads that start from now on
    try:
        with ThreadPoolExecutor(threads) as pool:
            calls = [pool.submit(lambda: (gate.wait(), work())[1]) for _ in range(threads)]
            return [call.result() for call in calls]
    finally:
        threading.settrace(before)
```

```python
def test_the_last_lamp_is_sold_once() -> None:
    for _ in range(50):
        shop = stock.Stock({"lamp": 1})
        assert sorted(all_at_once(lambda: shop.take({"lamp": 1}))) == [False, False, False, True]
        assert shop.count() == {"lamp": 0}
```

- `take()` says whether the order went through, and `count()` says what's left.
- What it finds, tried on this class with no lock, with a lock around the change alone, and with a lock that's let go between the check and the change:

| 50 rounds with four threads | With the GIL (3.13) | Without it (3.14 and 3.15) |
| --- | --- | --- |
| Threads that only start together | Green in all 18 runs | Red in all 36 runs |
| The same, shaken | Red in all 9 runs | Red in all 18 runs |

- You need both, the shaking and both builds. Where the check and the change were two short lines, 2,000 rounds without shaking saw the fault at most 14 times, and sometimes never, even without the GIL. And a fault inside one call, such as `max(d.values())` while others change `d`, shows only without the GIL.
- With the GIL, a short switch interval (`sys.setswitchinterval(1e-6)`) didn't show the fault between the two short lines either.
- **A guard that ends too early can hide from shaking.** The pauses slow the other call down as well, and it comes too late to see a short gap. With a gap of one line, and a loop of ten rounds between taking the lock and reading, the shaken test was green in all 433 rounds, with the GIL and without it. So for this break, hold the first call back right after it lets go, and send the second one through:

```python
import pytest                                        # the others as above

class HoldsBack:
    """A lock for tests. The first call to let go waits until the other one is through."""
    def __init__(self) -> None:
        self.lock, self.let_go, self.through = threading.Lock(), threading.Event(), threading.Event()

    def __enter__(self) -> None:
        self.lock.acquire()

    def __exit__(self, *error: object) -> None:
        first = not self.let_go.is_set()
        self.lock.release()
        if first:
            self.let_go.set()
            assert self.through.wait(5), "the other call never got through"

def test_the_guard_lasts_until_the_change(monkeypatch: pytest.MonkeyPatch) -> None:
    shop, lock = stock.Stock({"lamp": 1}), HoldsBack()
    monkeypatch.setattr(shop, "_lock", lock)
    with ThreadPoolExecutor(1) as pool:
        first = pool.submit(shop.take, {"lamp": 1})
        assert lock.let_go.wait(5)
        second = shop.take({"lamp": 1})
        lock.through.set()
    assert [first.result(), second] == [True, False]
    assert shop.count() == {"lamp": 0}
```

- With a guard that ended too early, it was red in each of 300 runs on both builds, and with the right one in none.

**Both builds in the checks.** Run the same suite with the oldest Python that you support, the newest normal one, and the newest one without the GIL. Leave `3.13t` out, because it was an experiment. An import can switch the GIL on, and the run stays green. So check at the end, in `conftest.py`:

```python
import sys
import sysconfig
from typing import Iterator

import pytest

@pytest.fixture(scope="session", autouse=True)
def the_gil_stayed_off() -> Iterator[None]:
    yield                                            # the whole run
    if sysconfig.get_config_var("Py_GIL_DISABLED"):
        assert not sys._is_gil_enabled(), "an import has switched the GIL on"
```

- And in `pyproject.toml`:

```toml
[tool.pytest.ini_options]
faulthandler_timeout = 60                # seconds for each test. Then the stacks of all threads
faulthandler_exit_on_timeout = true      # and the run ends. From pytest 9 on
filterwarnings = [
    "error::pytest.PytestUnhandledThreadExceptionWarning",
    "error:The global interpreter lock:RuntimeWarning",
]
```

- The last line names the module that isn't ready. With `PYTHON_GIL=0`, nothing names it. Set that only to go on testing until the package is ready.
- Give the whole job a limit too. pytest's own limit ends with the last test.

Rules

| Rule | Why | How it gets broken |
| --- | --- | --- |
| **See it red first, on both builds.** Take the guard out. Then let it end too early, and hold the first call back to see that | Green runs show the orders that happened, and not the ones that can | "It passed a hundred times", with the GIL on |
| **An error in a thread has to reach the test.** Ask each future for its `result()` | An `assert` that fails in a `Thread` of its own leaves the run green. pytest only shows a warning | `Thread(target=check).start()`, and the `assert` is in `check` |
| **Make an order, and don't hope for one.** Use a `Barrier`, an `Event`, or a stand-in that waits for one | A `sleep` is too short on a busy machine, and slow everywhere else | `time.sleep(0.1)`, so that "the other one can start" |
| **Every wait has a limit, and you look at the answer.** `event.wait(5)` says `False`. `join(5)` always says `None`, so ask `is_alive()` | A test that hangs tells nobody why. One that goes on after a missed wait tests nothing | `worker.join(timeout=5)`, and then the next line |
| **No thread outlives its test** | pytest says "passed", and the process never ends | A thread that still waits for a lock |
| **pytest's own tools stay in the main thread:** `raises`, `warns`, `monkeypatch`, `capsys` | They change things for all threads at once | `with pytest.raises(...)` in a worker |

Steps
1. **Plan.** List each step that has to be one for other threads, and what must hold after it. Each one gets a shaken test, except where one forced order is enough (`cache/concurrency/shared_state_in_threads.md`).
2. **Build.** Write the test, and see it fail without the guard. Then put the guard in.
3. Two locks in one step? A stress test nearly never sees a wrong order. Take the ranked locks from `cache/concurrency/several_locks.md`.
4. Run your other tests in many threads too. The plug-in `pytest-run-parallel` does that. It finds hidden global state, and not faults in an object that threads share. Tests with `capsys` or `monkeypatch` still run in one thread. With `-v`, the others say `PARALLEL PASS`.
5. Compiled code of your own? Build it and Python with the thread sanitizer, and run the tests that use threads. That's 5 to 15 times slower, and doesn't work on Windows. Run them on an ARM processor too, because some faults show only there.
6. **Hand over.** Name the builds and versions, which steps have a shaken test, and what nobody tested.

Tests that prove it
- What a green run proves, and what it doesn't:

| Green run | It shows | It doesn't show |
| --- | --- | --- |
| Shaken, on both builds, and it was red without the guard | This step has a guard | A guard that ends too early. A step that no test calls. A wrong order of two locks |
| The first call held back, right after it let go | The guard lasts until the change is there | Another place that writes the same value |
| Many threads, with the GIL | Next to nothing about guards | A missing lock |
| Many threads, without the GIL | Loops and long gaps are guarded | Short gaps |
| The suite with `pytest-run-parallel` | Your tests hit no hidden global state | Objects that threads share |
| The thread sanitizer | The compiled code that ran had no unguarded access | Steps in Python, such as `n += 1`. Code that didn't run |

What a break looks like
- A test is red now and then, and somebody lets it run again until it's green. The red run is the one that saw the fault. Open `subjects/find_the_cause.md`.
- The run says "passed", and the job ends hours later at its limit. A thread was left over.
- The checks without the GIL are as slow as the others and just as green. The GIL was on.

When to push back
- **The ticket wants a test that proves a class safe.** No test can. Offer the list of its steps with a guard and a shaken test for each. When there are more orders than you can test, open `cache/risk/formal_specification.md`.
- **The red build without the GIL should go, because "it's flaky".** Show the same test, shaken, with the GIL. When the fault is between two steps of our own code, it's red there too.

Watch for
- Shaking belongs in tests only. A trace function isn't part of the language, and each round takes longer. In those threads, it takes the place of a coverage tool that uses a trace function too. For coverage.py, that's the default up to Python 3.13.
- The module name in `shake`. When the code moves to another file, nothing gets shaken any more, and the test stays green. Seeing it red once more shows that.

Done when
- Each step that threads share has a test that was red without its guard, with the GIL and without it, and one that was red when the guard ended too early.
- The checks run on both builds, and the GIL was off at the end of the one without it.
- A test that hangs prints all stacks, and ends.

Then open
- `cache/concurrency/shared_state_in_threads.md`: the test is red, and the guard is missing
- `cache/concurrency/several_locks.md`: the run hangs, and two threads each hold a lock
- `cache/concurrency/python_without_the_gil.md`: a package switches the GIL on, or it isn't any faster
- `cache/practices/ci_cd.md`: a second build in the checks
