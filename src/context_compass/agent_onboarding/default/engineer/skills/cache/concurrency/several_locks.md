# Several locks: coding version

Purpose
- Do a step that needs two locks, and never end up with two threads that wait for each other.

Use it when
- One step needs two locks, such as moving items from one shelf to another.
- You have the stacks of a program that hangs, and two threads each stand at a line that takes a lock.
- You're about to turn a `Lock` into an `RLock`, because something hangs.
- Under a lock, you call something that isn't yours: a callback, a listener, a log line.
- A `__del__` method or a signal handler uses something that has a lock.

Don't use it when
- One lock can cover everything that the rule reads. Put it all into one object with one lock. That's the plain way, and it can't go in a circle. Open `cache/concurrency/shared_state_in_threads.md`.
- The rows are in a database. It has locks of its own. Open `cache/storage/two_changes_at_once.md`.
- It hangs, and nobody has saved the stacks yet. Open `cache/slow_or_stuck/a_process_that_hangs.md` first.

What it looks like in code
- Everybody who needs two locks takes them in the same order. Here it's the smaller number first:

```python
from threading import Lock

class Shelves:
    def __init__(self, items: list[int]) -> None:
        self._items, self._locks = items, [Lock() for _ in items]

    def move(self, source: int, target: int, count: int) -> bool:
        if source == target or min(source, target) < 0:  # -1 is a second name for the last shelf
            raise ValueError("a Lock doesn't let its holder in a second time")
        first, second = sorted((source, target))     # whoever calls, and in whichever direction
        with self._locks[first]:
            with self._locks[second]:                # its own line, so a stack shows which one is missing
                if self._items[source] < count:
                    return False
                self._items[source] -= count
                self._items[target] += count
                return True
```

- You learn only under the first lock which second one you need? Let go, take both in order, and look again whether it's still that one.

Rules

| Rule | Why | How it gets broken |
| --- | --- | --- |
| **One order for all locks, written down in one place.** Kinds first, such as customer before order before stock. Within a kind, by a number that never changes | Two threads that each hold what the other one needs wait forever | `with source.lock:`, then `with target.lock:`, and two moves in opposite directions |
| **Under a lock, call nothing that isn't yours.** Note what has to happen, let go, and call it then | You don't know which locks it takes, so it can break the order | A callback that calls you back. Or a log line: a handler has a lock of its own, and builds the text while it holds it. When a `__str__` in there takes your lock, that's the opposite order |
| **Under a lock, wait for nothing else.** No `result()`, no `join()`, no `put()` into a full queue, no `await` | What you wait for may need your lock | A `threading.Lock` that's held across an `await`. The next task that wants it stops the whole event loop, and the first one never gets to let go |
| **A wait on a `Condition` holds no other lock.** Make it with a plain one: `Condition(Lock())` | `wait()` lets go of its own lock only. And `Condition()` makes an `RLock`, which `wait()` opens completely, also for the method that called yours | A public method calls another one, both say `with self._ready:`, and the inner one waits. Another thread gets into the middle of the outer one. With a plain lock, that hangs in the first test |
| **An `RLock` repairs nothing.** Split the method: the public one takes the lock, and the private one expects it | It lets the same thread in again. Two threads still wait for each other. And it lets a callback into a change that's half done | The hang is gone since the swap, and now a number is wrong |
| **Finalizers and signal handlers take no lock.** They put a note into a `queue.SimpleQueue`, and a thread does the rest | They run in the middle of any code, maybe in the thread that holds the lock. Then it waits for itself. `SimpleQueue.put()` is made for this place, and `queue.Queue` isn't | A `__del__` that puts a connection back into its pool. Or `stop.set()` in a signal handler: it works nearly always, and an `Event` has a lock inside |
| **A limit on a wait is an alarm, and no repair.** `acquire(timeout=5)` answers `False`. Then let go of everything, say what you waited for, and fail | Without a limit, the wait has no end. Going on without the lock breaks the rule that it guards | Nobody looks at the answer. Or it tries again forever, and keeps the first lock |

Steps
1. **Plan.** List the locks that the step can hold at once, also those inside a queue, an event, a log handler or a connection pool. Can one lock do?
2. Find the place of each in the one order. When there is no order yet, write it, and send it to the design engineer.
3. **Build.** Take the locks in one function, and nowhere else. Move calls to others behind the `with` block.
4. Write the test below for each step that takes two.
5. **Hand over.** Name the order, each new lock with its place in it, and what happens when a limit runs out.

Tests that prove it
- Don't wait for the hang. With the wrong order and two threads that started together, 300 tries hung not once with the GIL, and once without it. Test the order itself. One thread is enough:

```python
from threading import Lock, get_ident

class RankedLock:
    """For tests. Raises when a thread takes locks against the order, also when nothing hangs."""
    held: dict[int, list[int]] = {}                  # for each thread, the ranks that it holds

    def __init__(self, rank: int) -> None:
        self.rank, self.lock = rank, Lock()

    def __enter__(self) -> None:
        mine = self.held.setdefault(get_ident(), [])
        if mine and mine[-1] >= self.rank:
            raise RuntimeError(f"lock {self.rank} after lock {mine[-1]}")
        self.lock.acquire()
        mine.append(self.rank)

    def __exit__(self, *error: object) -> None:
        self.held[get_ident()].pop()
        self.lock.release()
```

```python
import pytest

def test_both_directions_take_the_same_order(monkeypatch: pytest.MonkeyPatch) -> None:
    shelves = Shelves([5, 5])
    monkeypatch.setattr(shelves, "_locks", [RankedLock(0), RankedLock(1)])
    assert shelves.move(0, 1, count=1) and shelves.move(1, 0, count=1)
```

- Each pair of locks has to come up once in a test. The unlucky moment doesn't.
- Take the `sorted` out once. The test has to fail.

What a break looks like

| What you see | Where to look |
| --- | --- |
| All stacks end at a `with`, and nothing moves | A circle |
| It hangs now and then, while objects get cleaned up or while it shuts down | A finalizer or a signal handler |
| The event loop stands still, and a task is at a `with` | A `threading.Lock` across an `await` |
| Only the child process hangs | It was forked while other threads ran. Take `spawn` or `forkserver`. From 3.14 on, `fork` is the default nowhere |
| Everything is locked, and a number is still wrong | An `RLock` that lets a callback in, or a nested wait on a `Condition()` |
| Ctrl+C doesn't end it | On Windows before 3.14, a signal can't interrupt a wait for a lock |

**Who waits for whom?** Read it from the stacks of all threads:
1. The top of a waiting stack says which lock that thread wants. For each line further down, look in the code which `with` blocks it stands in. Those are the locks that it holds.
2. Draw an arrow from each thread to the one that holds what it wants. A circle is the fault, and more than two can be in it.
3. There's no circle? Look at the thread at the end of the arrows. It does something slow, or it never let go.
- A `Lock` can't say who holds it. The `repr()` of an `RLock` can: its `owner` is the `ident` of a thread.
- Give threads names: `name=`, or `thread_name_prefix=` for a pool. From 3.14 on, they stand in the stacks.

When to push back
- **Two parts hold the facts of one rule.** Show the step that needs both locks. The architect says which part takes the whole step, or writes the order into the design.
- **The design tells others in the same step.** Show the listener that calls back. Propose to note it under the lock, and to tell them after.
- **A new lock fits nowhere in the order.** Show the circle. Maybe the parts are cut in the wrong place.

Watch for
- Many small locks "for speed". Each one makes more orders possible. Measure first whether one lock keeps anybody waiting.
- "It hasn't hung for weeks." The order is right or wrong, however often it went well.

Done when
- The order of all locks is written down once, and each step that takes two passes with ranked locks.
- Under a lock, nothing foreign is called, and nothing else is waited for.

Then open
- `cache/concurrency/shared_state_in_threads.md`: one lock turns out to be enough
- `cache/concurrency/test_threaded_code.md`: a test run that hangs should print all stacks and end
- `cache/slow_or_stuck/a_process_that_hangs.md`: you need the stacks of a program that's running
- `cache/failure/transactional_outbox.md`: what you noted under the lock has to survive a crash
