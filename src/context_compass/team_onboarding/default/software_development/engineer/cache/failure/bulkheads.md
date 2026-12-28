# Bulkheads: coding version

Purpose
- Keep capacity for important work that slow or heavy work can't take

Use it when
- Slow or less important work uses up workers, connections or memory that other work needs
- The design entry or the design ticket names a bulkhead, a reserved share, or a cap for one kind of work
- You add a background job to a process or a database that also answers people
- One dependency hangs, and requests that don't use it fail too

## Don't use it when
- Nobody has shown that the important work starves. Measure first. A split leaves capacity idle and adds something to run.
- The heavy work can wait for a quiet hour, and never overlaps with the important work. Another start time is cheaper than another pool.
- You plan more than a hard cap on the background work in one shared pool, and the cap is enough. The important work can then use everything that is idle. This holds only when every request for the resource goes through the cap.

Take the first line of this table that holds back the fault you have:

| Split | What it holds back | What still gets through |
| --- | --- | --- |
| A cap in a shared pool | Too much background work at once | Every path that doesn't go through the cap |
| A pool of its own, same process | One kind of work that uses up all connections | A crash, a stuck scheduler, shared CPU and memory |
| A process of its own | A crash and a stuck scheduler too | The shared host and the shared database |
| A host or a service of its own | Faults of the host too | Everything that is still shared, such as the database. This one costs the most |

## What it looks like in code
A share is a counter of permits. Work takes a permit before it uses the resource, and always gives it back.

```python
from contextlib import contextmanager
from threading import BoundedSemaphore
from typing import Callable, Iterator, Optional, Protocol


class ShareFull(Exception):
    """This kind of work has used up its share. Nothing was started."""


class Share:
    def __init__(self, permits: int) -> None:
        self._permits = BoundedSemaphore(permits)

    @contextmanager
    def hold(self, wait: float) -> Iterator[None]:
        if not self._permits.acquire(timeout=wait):
            raise ShareFull
        try:
            yield
        finally:  # also after a timeout, a cancel or an error
            self._permits.release()


class Catalog(Protocol):
    def claim_due_page(self) -> Optional[str]: ...  # one short transaction

    def record_sent(self, page: str) -> None: ...  # another short transaction


def export_next_page(catalog: Catalog, upload: Callable[[str], None], exports: Share) -> None:
    with exports.hold(wait=0.0):
        page = catalog.claim_due_page()  # takes a database connection and gives it back
        if page is not None:
            upload(page)  # slow, and holds no database connection
            catalog.record_sent(page)
```

When `exports` is full, the page stays in the database and a later run picks it up. The checkout never waits for an upload, because it has connections of its own.

## Rules
- **Split the resource that really runs out, at the place where it is used up.** Two queues with two names and one pool of workers are still one pool. The slow work fills it, and the other queue stands still.
- **All shares together have to fit inside the limit that they share.** Two pools of 60 connections, on a database that allows 100, are a split on paper. Add up every process and every copy, not only your own.
- **Send every request for the resource through its share.** With one path around the cap, the reserve is gone.
- **Give the permit back on every way out.** That means after success, a timeout, a cancel and an error. Each lost permit makes the share smaller, until that kind of work stops.
- **Don't hold a database connection during a slow outside call.** Take one to claim the work, and give it back. Make the call. Take one again to record the reply. Otherwise each slow call keeps a connection for as long as it lasts, and other work can run out of them.
- **Know what happens when a share is full.** Take it from the design. If it isn't there, ask. People get an answer within their time limit. Background work stays in durable storage, with its age in view. Without a decision, everything waits in a line that nobody sees.
- **Lend idle capacity only if it comes back in time.** A share that's lent out when the important work arrives breaks the promise.
- **Take the cheapest split that still keeps the capacity that the important work needs.** A stronger split adds queues, pools and releases that somebody has to run.

## Steps
Plan
1. Trace the important path and the heavy path. Write down what each one holds, and from where to where: worker, connection, lock, memory.
2. Find the resource that runs out. Use a measurement or a load test.
3. Choose the split from the table, and size each share from that measurement. Add up what all shares may use together, across all processes. Compare that with the real limit.
4. Put in the plan: each kind of work, its share, and what happens when the share is full.

Build
5. Take the permit before the slow part, and give it back in one place.
6. Count the wait for a permit as part of the operation's time budget.
7. For each share, count what is in use, what waits, and what was refused.

Hand over
8. Tell the design engineer which resource is split, who owns each share, and what is still shared.

## Tests that prove it
- Fill the background share with calls that hang. Then run the important operation from start to end. It gets its connection and commits before its deadline. This is the test that justifies the split.
- Run that test with the real limit of the database and with all processes up.
- Let one call time out, cancel one, and let one fail. The number of free permits is the same as before.
- Offer more background work than there are permits. The rest stays pending, and a later run picks it up.

```python
def test_a_failed_upload_gives_the_permit_back() -> None:
    exports = Share(permits=1)
    for _ in range(3):  # a permit that leaked would raise ShareFull in the second round
        try:
            with exports.hold(wait=0.0):
                raise TimeoutError
        except TimeoutError:
            continue
    with exports.hold(wait=0.0):
        pass
```

## What a break looks like
- New queue names, but the same workers.
- The pool sizes add up to more than the database allows.
- A transaction is open while the code waits for another system.
- `acquire` without a `finally` that releases.
- A second client or a script that opens its own connections to the same resource.

## When to push back
- The split is around the wrong resource. Show what the important work was waiting for when it starved.
- The design asks for a process or a service of its own, and a cap would do. Show the same load test with the cap, and the target that it still meets.
- The shares don't fit. Show their sum and the real limit.

## Watch for
- What is still shared. A slow database or a busy host reaches both sides. Measure the wait for connections, the time that locks are held, and the load on the host.
- A process of its own on the same host still shares CPU and memory, unless the platform enforces separate shares.
- A weaker split later. First show, with a load test or numbers from real use, that the important work still meets its target.
- A split that is taken for security. It holds back some faults. Who may read which records is a separate decision (`cache/access/many_customers_in_one_system.md`).

## Done when
- The important operation meets its target while every other share is full of hanging calls
- The sum of all shares fits inside the real limit, and somebody owns that sum
- Every kind of work has a known answer for "my share is full"

## Then open
- `cache/failure/timeouts.md` so that nothing holds a permit forever
- `cache/failure/rate_limiting.md` when the limit is about starts over time
- `cache/failure/load_shedding.md` when even the important share is full
- `cache/concurrency/bounded_queues.md` for the line in front of a share
