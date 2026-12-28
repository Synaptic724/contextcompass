# Who creates it, who owns it, who cleans it up: coding version

Purpose
- Write code in which every thing that has to be ended has one owner, and ends in the right order, also when something fails halfway.

Use it when
- Your class keeps a connection, a thread, a task, a file, a lock, a subscription or another object with a cleanup.
- You're about to build something inside a constructor, or to take it from a global place.
- A program doesn't stop, or says "closed" about something that others still use.

Don't use it when
- It lives inside one function. Then `with` is enough.
- It's a plain value. It has nothing to end.

What it looks like in code

The root makes what lives long, and hands it in. The job borrows the pool, and owns its log:

```python
from typing import Callable, List, Protocol


class Closable(Protocol):
    def close(self) -> None: ...


class Pool:
    """Connections that several parts share."""

    def __init__(self) -> None:
        self.open = True

    def close(self) -> None:
        self.open = False


class SendTexts:
    """Send texts. Borrows the pool, and never closes it. Opens its own log, and owns it."""

    def __init__(self, pool: Pool, open_log: Callable[[], Closable]) -> None:
        self._pool = pool
        self._closed = False
        self._log = open_log()

    def close(self) -> None:
        """End what this job owns. It can run twice."""
        if self._closed:
            return
        self._closed = True
        self._log.close()
        del self._log, self._pool  # the pool stays open for whoever lent it


def close_all(things: List[Closable]) -> None:
    """End the things in the reverse order of their making, and report every error at the end."""
    errors: List[Exception] = []
    for thing in reversed(things):
        try:
            thing.close()
        except Exception as error:
            errors.append(error)
    if errors:
        raise ExceptionGroup("not everything could be closed", errors)


def start(open_log: Callable[[], Closable]) -> List[Closable]:
    """The composition root. When something can't be made, end what was made before."""
    made: List[Closable] = []
    try:
        pool = Pool()
        made.append(pool)
        made.append(SendTexts(pool, open_log))
        return made
    except Exception as error:
        try:
            close_all(made)
        except ExceptionGroup as more:
            error.add_note(f"The cleanup failed, too: {more.exceptions}")
        raise
```

- `SendTexts` opens its log last. An open log that was handed over would stay open when the constructor fails.
- It doesn't build a `Pool`, and doesn't look for one. So a test can hand in another one, and everybody sees who ends it.
- The order of the list is the order of the making. Backward, the job goes before the pool that it uses.
- One error in `close_all` doesn't keep the others open. When the start fails and the cleanup fails too, the caller still sees the first error, with a note about the second. `ExceptionGroup` and `add_note` need Python 3.11.

Rules

| Rule | Why | What breaks |
| --- | --- | --- |
| **Take what you need in the constructor.** Build only what is yours alone | Everybody sees what the class needs, and a test can replace it | A hidden client talks to the real system in a test |
| **Close what you made or what was handed over, and nothing else.** | The others still use it | "Pool is closed", in a part that did nothing wrong |
| **Say in the docstring what you own and what you borrow.** | The type doesn't show it | The next change closes it twice, or never |
| **A cleanup can run twice.** | A stop and an error both call it | The second call raises, and hides the first error |
| **Children first, then your own things, and what the cleanup itself still needs last,** such as the log | They use each other in that order | The cleanup can't report its own error |
| **One failing step doesn't stop the next ones.** | Each one holds something else | One bad socket keeps ten files open |
| **When the constructor fails, end what it has made already.** Nobody has the object yet, so nobody else can | The caller got an exception, and no object | A connection leaks with every failed start |
| **Whoever starts a task or a thread waits for it.** | Otherwise it outlives its owner | It writes into something that is closed |
| **Whoever subscribes, unsubscribes.** | The publisher holds on to the listener | A dead view gets called, and never freed |
| **After the end, a call fails loudly.** | A quiet answer looks right | Lost work that nobody hears about |
| **Don't rely on `__del__` or the garbage collector.** | Nobody knows when it runs, or in which thread | It hangs on a lock at the end of the program |

Steps

Plan
1. For each field of the class: did I make it, was it handed over, or is it lent? Write the word beside it in the plan.
2. Name what ends it, and when. When the design says something else, or nothing, ask.

Build
1. Write the cleanup right after the constructor, field by field, in the same order as the fields, and run it backward.
2. Connect it in the composition root, and not at the place where it's used.

Hand over
1. Tell the design engineer what the part holds, who ends it, and in which order.

Tests that prove it

| Claim | Test |
| --- | --- |
| It ends what it owns, and not what it borrows | After `close()`, the log is closed, and the pool is still open |
| It can run twice | Call it twice. The second call does nothing |
| A failed start leaves nothing open | Let the second thing fail while it's being made. The first one is closed |
| One error doesn't keep the rest open | Let one `close` raise. All others ran, and the error arrives |
| Nothing goes on afterward | Stop with work under way. No thread and no task is left |

What a break looks like
- `self._client = Client()` in a class that isn't the only one to use that client.
- `close()` on something that came in through the constructor, without a word about a handover.
- A module that creates a connection when it's imported.
- `except Exception: pass` around a cleanup.
- A thread with `daemon=True`, because the program wouldn't end otherwise.

When to push back
- The design gives one thing two owners, or none. Show who closes it first, and who still needs it.
- The design wants a swap while the program runs, and callers keep the old one. Show the call after the swap.
- A stop has to finish everything, and has no limit in time. Show the case that never ends.

Watch for
- **`with` across a handover.** The block closes what the receiver still needs.
- **A cache that keeps things alive.** It owns them, so it needs a limit and a cleanup.
- **A callback that holds `self`.** The object lives as long as whoever has the callback.
- **A cleanup that waits for itself:** a thread that joins itself, or a lock that it holds already.

Done when
- For every field, you can say who ends it, and there is one line that does.
- A failed start, a second cleanup and a stop with work under way each have a test.

Then open
- `cache/concurrency/task_scopes.md` when tasks share an end
- `cache/concurrency/cancellation_and_timeouts.md` when the stop has a limit in time
- `cache/objects/factory_method.md` and `cache/objects/builder.md` when making it takes more than a constructor
- `subjects/work_in_the_background.md` for work that is owed at the stop
