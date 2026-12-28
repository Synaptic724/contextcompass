# Shared state in threads: coding version

Purpose
- Keep a value in memory right while several threads read and change it.

Use it when
- Two or more threads use the same value in memory, and at least one of them changes it.
- A count is sometimes one too low, or the last item gets sold twice, and nobody can make it happen again.
- Somebody says that the GIL (the lock that Python itself puts around running code) protects a value.
- You're about to write `self.count += 1` or `if key not in self.cache:` in an object that threads share.

Don't use it when
- Nothing that the threads share ever changes. Hand each thread its input, and put the results together after all of them have ended. That's the plain way, and it needs no guard.
- The value is in a database, or a second process changes it too. A lock in memory reaches only its own process. Open `subjects/rules_that_must_never_break.md`.
- The work is `asyncio` tasks that wait side by side in one thread. Open `cache/concurrency/task_scopes.md`.
- You want to run it on Python without the GIL, or to know what that still guarantees for a single call. Open `cache/concurrency/python_without_the_gil.md`. Nothing below counts on the GIL, and your code shouldn't either. Guard the value.

What it looks like in code
- Take the first way that fits:

| Way | Fits when | What it costs or misses |
| --- | --- | --- |
| Share only what never changes, such as a tuple of numbers. Each thread returns its result | No thread has to know what the others have done so far | Something has to put the results together |
| One lock around the read and the change, in the one object that holds the value | The decision needs the current value, and is quick | Everyone else waits. A second process has a lock of its own |
| One thread that owns the value, such as a `ThreadPoolExecutor(max_workers=1)`. The others `submit` a request, and wait for the answer | Every read and every change can be a request | Everyone else waits here too, and a second process has a thread of its own. A request that waits for another request hangs |

- The object holds the numbers, their lock and the rule. Nothing else touches the numbers:

```python
from threading import Lock

class Stock:
    """An order gets all of its items or none, and nothing is sold twice."""

    def __init__(self, on_hand: dict[str, int]) -> None:
        self._on_hand, self._lock = dict(on_hand), Lock()

    def take(self, order: dict[str, int]) -> bool:
        with self._lock:  # the check and the change, for the whole order
            if any(self._on_hand[item] < wanted for item, wanted in order.items()):
                return False
            for item, wanted in order.items():
                self._on_hand[item] -= wanted
            return True

    def count(self) -> dict[str, int]:
        with self._lock:  # a reader waits too, and gets a copy
            return dict(self._on_hand)
```

Rules

| Rule | Why | How it gets broken |
| --- | --- | --- |
| **Check and change in one step, under one guard.** | Two calls are two steps, and another thread fits in between. Each call can be right, and the pair is still wrong | The lock is around the write, and not around the read before it. Or callers ask `is_free()`, and then call `take()` |
| **The guard covers every fact that the rule reads and that can still change.** | It stops only those who need the same guard | A lock for each item. Each lock does its job, and two orders still end up with half each |
| **Every writer of those facts goes through the guard. In memory, every reader does too.** | One that skips it is enough. A reader without it can see half a change | An import that writes straight to the dictionary. A method that returns the real list, and not a copy |
| **What you read is old once you let go of the guard.** You can show it. To act on it, decide again inside | Another thread can change it before you act | `if stock.count()["lamp"] > 0:`, and then a promise to the customer |
| **Do nothing slow under a lock, and wait there for nothing that needs the same lock.** | Everyone else waits. And a thread can wait for itself forever, because a `Lock` doesn't let its own holder in twice | A web call inside the block. One public method that calls another |
| **Create what threads share before they start.** If it has to wait for its first use, check, create and store it under one lock, and hand it out only when it's ready | Two first calls both find nothing, and create two | `if self._client is None:` without a lock. Or the belief that this lock also protects what is changed later |
| **Keep what belongs to one request out of a shared object.** Pass it with each call | A lock puts the calls in order. It can't tell whose value it is | `prices.country = "CH"`: every access is locked, and the next order gets Swiss tax |
| **When somebody may stop waiting for a thread, it returns its result and writes nothing shared.** Whoever waited for it writes it, if it still counts | Nobody can stop a thread from outside. A timeout ends the wait, and the thread goes on | A late result overwrites a newer one |

Steps
1. **Plan.** List every value that more than one thread can reach. Can it stay the same, or stay inside one thread?
2. For each one that's left, write its rule in one sentence. List the facts that the rule reads, and everything that reads or writes them, imports and jobs included.
3. Put these facts and one guard into one object. When several objects hold them, the one that relates them takes the lock, and asks the others while it holds it.
4. **Build.** Write the test with the bad order first, and see it fail without the guard.
5. Offer operations that decide, act and say how it went, such as `take()`. Public methods take the lock. The private helpers that they call don't.
6. Send every other reader and writer through that object.
7. **Hand over.** Name the rule, the guard, everything that goes through it, and the Python that you tested, with or without the GIL. Say that it holds inside one process only.

Tests that prove it
- Two threads that start together can still miss each other: one is done before the other one reads. That test passes by luck. So force the bad order: both read, then both change. This goes on from the first sample:

```python
from concurrent.futures import ThreadPoolExecutor
from contextlib import suppress
from threading import Barrier, BrokenBarrierError

def test_two_buyers_want_the_last_lamp() -> None:
    both_have_read = Barrier(2)
    class LastLamp(int):
        def __lt__(self, wanted: int) -> bool:  # take() has read the number, and compares it
            with suppress(BrokenBarrierError):  # nobody else came: the lock kept them out
                both_have_read.wait(timeout=1)
            return int(self) < wanted
    stock = Stock({"lamp": LastLamp(1)})
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sorted(pool.map(stock.take, [{"lamp": 1}] * 2)) == [False, True] and stock.count() == {"lamp": 0}
```

- Take the lock out once. Then put it around the change alone. The test has to fail both times.
- The test pauses inside the check. It doesn't force the case where the lock is let go between the check and the change. The shaken test in `cache/concurrency/test_threaded_code.md` finds that one too, with the GIL and without it.
- Check the answers and what's left. Two buyers can hear yes while the count looks right.
- Test each fact of the rule alone, such as two orders that share only one item.
- When something is created on its first use, let four threads meet at a `Barrier` before the first call. All four have to get the same object.
- Run the tests on the Python that the release uses, without the GIL if the release runs without it. A hundred green runs show the orders that happened, and not the ones that can.

What a break looks like
- A count is off by one now and then, mostly on busy days: a read and a write without one guard.
- The program hangs and does nothing: a thread waits for a lock that it holds itself.
- An order gets the settings of another customer: a value of one request in a shared object.
- An old result is back after a newer one: a thread that nobody waited for anymore.
- It's right with one worker process, and wrong with two: a guard that ends at the process.

When to push back
- **The design lets callers ask first and act later.** Show the test with the forced order. Propose one operation that decides, acts and says how it went.
- **Two parts hold the facts of one rule, each with its own lock.** Show the order that breaks it. The architect says which part takes the whole step. When a step really has to take both locks, open `cache/concurrency/several_locks.md`.
- **The service runs as several processes.** Show the setting. The rule needs a guard where the value is saved.
- **The lock keeps people waiting.** Bring waits measured under the expected load.

Done when
- Every value that threads share never changes, or has one guard, and you can name everything that goes through it.
- The test with the forced order passes, and it fails without the lock.

Then open
- `subjects/rules_that_must_never_break.md`: the value is saved, or a second process changes it.
- `cache/concurrency/bounded_queues.md`: threads hand work to each other, and it can pile up.
- `cache/concurrency/cancellation_and_timeouts.md`: you wait with a limit.
- `cache/objects/singleton.md`: the whole process needs exactly one of something.
- `cache/failure/bulkheads.md`: one slow service can use up all the threads.
- `cache/risk/formal_specification.md`: there are more orders than you can test.
