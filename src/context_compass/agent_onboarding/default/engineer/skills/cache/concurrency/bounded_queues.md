# Bounded queues: coding version

Purpose
- Helps you connect a fast stage to a slow one, so that the amount of waiting work is a number that somebody chose, and nothing gets lost when it stops.

Use it when
- Two stages in one process run at different speeds, and the faster one can wait.
- The design entry or the ticket names a bounded queue.
- You see `asyncio.Queue()` without a `maxsize`, or memory that grows during an outage.
- A run loads "everything that's pending" before it starts.

## Don't use it when
- The items already sit in a table. Let each worker read its next batch when it's ready. The table is the queue, and there's no second copy to keep in step. This is often the simplest way.
- One producer and one consumer take turns. Write a loop.
- The work is a small, fixed set. It needs no flow control.
- The producer can't wait, such as a customer's message or a web request. A bound creates no capacity. It only moves the question of what happens to the rest to a place where the design has to answer it:

| The situation | What to do | What the sender hears |
| --- | --- | --- |
| The work can be done later | Save it as it arrives, and work it off at a steady pace (rate limiting) | "Received", not "done" |
| Somebody needs an answer now | Refuse fast when it's full (load shedding). Inside a process, `put_nowait` and `QueueFull` can do this | "Busy, please try again". Nothing was saved, so trying again is safe |

Both change what we promise people. If the design doesn't mention them, ask the architect.

## What it looks like in code
The example: a shop prints shipping labels. One task selects the orders, and two workers call the slow label service. This sample needs Python 3.11.

```python
import asyncio
from typing import Awaitable, Callable, Iterable, Optional

Handle = Callable[[str], Awaitable[None]]
WAITING, WORKERS = 5, 2                        # in memory: 5 waiting, 2 in work, 1 that select() wants to add

async def select(queue: asyncio.Queue[Optional[str]], order_ids: Iterable[str]) -> None:
    for order_id in order_ids:
        await queue.put(order_id)              # waits here while the queue is full
    for _ in range(WORKERS):
        await queue.put(None)                  # "no more", once for each worker

async def work(queue: asyncio.Queue[Optional[str]], handle: Handle) -> None:
    while (order_id := await queue.get()) is not None:
        await handle(order_id)                 # saves the order's status in the database

async def print_labels(order_ids: Iterable[str], handle: Handle) -> None:
    queue: asyncio.Queue[Optional[str]] = asyncio.Queue(maxsize=WAITING)
    async with asyncio.TaskGroup() as group:   # when a worker fails, the group also stops a waiting select()
        group.create_task(select(queue, order_ids))
        for _ in range(WORKERS):
            group.create_task(work(queue, handle))
```

- **On Python 3.10:** keep the handles of all these tasks, cancel the rest when one fails, and wait for all of them. Otherwise `select()` waits forever once the workers have failed.
- Pass `order_ids` as something that reads as it goes. A list of everything that's pending is in memory already, whatever the queue's limit says.

What each part promises:

| Part | What it does | What it doesn't say |
| --- | --- | --- |
| `Queue(maxsize=n)` | At most `n` items wait. The default, 0, means no limit | How much the workers and the producer hold |
| `await queue.put(item)` | Waits while the queue is full | |
| `queue.put_nowait(item)` | Raises `QueueFull` when it's full, for a producer that must not wait | What to do with the item. Keep it elsewhere, or refuse it visibly |
| `await queue.get()` | Takes an item, and frees its place right away | That the work on it is finished |
| `queue.task_done()` and `await queue.join()` | Every item that goes in raises a count, and `task_done()` lowers it. `join()` waits for zero | That anything happened outside |
| `queue.shutdown()`, documented for Python 3.13 | Takes no more items. Workers finish what's waiting, and then `get()` raises `QueueShutDown`. It can replace the "no more" markers | |
| `queue.shutdown(immediate=True)`, also for Python 3.13 | Also throws away what's waiting, and counts it as finished | That those items were done. They weren't |

## Rules
The architect's version has rules 1 to 3 in its list for the whole family.

1. **Every place where work waits has a stated bound, or a stated reason why it needs none.** A small, fixed set is such a reason.
   - Why: during an outage, the bound is the only thing that stops the pile from growing.
   - Without it: a run that adds everything pending every five minutes, with one new item each time, holds 2,628 entries for 72 items after six hours. When the provider comes back, the first customer gets 72 messages.
2. **A producer never sends more than the receiver allowed.**
   - Why: the slow stage sets the pace. Otherwise the difference piles up somewhere that nobody looks at.
   - In code: a free place in the queue is the permission. `put` waits for one.
   - Without it: the pile only moves. A list in front of a full queue grows just like a queue without a limit.
3. **Each item's lasting record lives outside memory.** The queue holds working copies. A table or a file holds what's still owed.
   - Why: then a small bound costs nothing, because whatever doesn't fit simply stays pending. A crash costs nothing either.
   - Without it: a crash or an immediate shutdown loses work that somebody was promised.
4. **Exactly one party calls `task_done()` for each item it took, on every path.** This applies only when something waits with `join()`.
   - Why: the count is the queue's own bookkeeping.
   - Without it: when nobody calls it, `join()` waits forever. When two parties call it, `join()` can end before another item is done, or the second call gets a `ValueError`.
5. **Choose how the queue ends: drain it or drop it.** Drain at the normal end of a run. Drop only when rule 3 holds.
   - Why: after an immediate shutdown, `join()` can finish although the dropped items were never done.
   - Without it: accepted work disappears with the queue, and the count still looks right.
   - Canceling the tasks of a group doesn't shut their queue down. These are two separate acts.
6. **Count everything that's in memory.** That's what waits, what the workers hold, what a blocked producer holds, and a batch that was read ahead.
   - Why: `maxsize` covers only the first of these, and it counts items, not bytes.
   - Without it: the number in the design is too low.
   - When sizes vary, limit bytes too. When a stage turns one item into many, limit both sides of it.
7. **A queue orders the taking, not the finishing.**
   - Why: two workers can finish in any order.
   - Without it: an old change lands on top of a newer one.
   - When order matters for one customer, give all of that customer's items to one worker, or check a version right before you act. A worker that reads the item's row again just before the call can skip what has changed since.

## Steps

Plan:
1. Ask first whether the items already sit in a table. If they do, plan batches on request, and stop here.
2. For each place where work waits, write the bound, what happens when it's full, where the lasting record lives, and what happens after a crash.
3. Decide how the queue ends, normally and on a stop.

Build:
4. Give every queue a `maxsize`, and run the producer and the workers in one scope.
5. Save each item's status outside the queue, before and after its outside call.
6. Report from the saved statuses, never from the queue's count.

Hand over:
7. Tell the design engineer the bounds, what happens when each is reached, and where the lasting record of each item lives.

## Tests that prove it

| Claim | Test | What it can't show |
| --- | --- | --- |
| No more than the stated number is in memory | At every `put`, note how many were handed over and how many are finished. Check the largest gap | Bytes |
| Every item is handled once in a normal run | Compare the handled items with the input | A crash in the middle |
| A failing worker stops the run | A fake that fails after a few items. Check that the run fails, and that nothing is left waiting | How the real service fails |
| Nothing that was taken is left as "pending" | The same run. Everything that the fake accepted is "done" or "unknown" | That the real service's errors mean "not taken" |
| A stop loses nothing | Stop with items waiting, settle the unknown ones, run again, and check that each item was accepted once | A crash of the process. That needs the status in the database before the call |
| A full queue refuses | Fill it, call `put_nowait`, and expect `QueueFull` and a visible refusal | |

## What a break looks like

| In the code | What goes wrong |
| --- | --- |
| `asyncio.Queue()` with no `maxsize` | Memory grows for as long as the outage lasts |
| Items that exist only in the queue | A stop or a crash loses them |
| An error path without `task_done()`, while something waits with `join()` | The run never ends |
| A report that says "all sent" because `join()` returned | Dropped and unknown items are counted as done |
| A `maxsize` on items of any size | A few big ones fill the memory |
| A worker outside the scope of its producer | It fails unseen, and the producer waits forever |

## When to push back
Bring the proof, and propose something:
- **The items already live in a table.** Show the query that reads the next batch, and propose it without a queue.
- **The volume doesn't need it.** Show how long a loop takes for a normal day and for the worst day.
- **The producer can't wait.** Show where the request comes from. Ask whether to save the work first or to refuse it.
- **The design expects the queue to keep the order.** Show two workers that finish in reverse.
- **The bound has no reason.** Ask what it protects: memory, the provider's limit, or how old an item may get.

## Watch for
- **A bigger queue as the fix.** It buys time, and costs memory and waiting. When there's too much work for a long time, every queue fills up.
- **A stop while the producer waits.** The item in its hand never got in. It's still the producer's, and so is the rest of the batch. Leave both pending in the table.
- **An unknown item in a new run.** Ask about it first. Don't put it back in with the pending ones.
- **A queue that has outlived its reason.** When both stages have become one step, or batches on request have replaced it, take it out with its counting and its shutdown.

## Done when
- Every queue has a bound with a reason, and the design or the plan names it.
- Nothing that's owed exists only in memory.
- The run ends in the way that you chose, also when a worker fails and also when somebody stops it.
- The report comes from saved statuses, and shows what's done, pending and unknown.

## Then open
- `cache/concurrency/task_scopes.md`: the scope that holds the producer and the workers
- `cache/concurrency/cancellation_and_timeouts.md`: each worker's outside call, and its unknown results
- `cache/failure/rate_limiting.md`: work can wait, but the provider has a limit
- `cache/failure/load_shedding.md`: work can't wait, and you have to refuse some
- `cache/failure/transactional_outbox.md`: the items are messages that follow a save
- `cache/slow_or_stuck/memory_that_grows.md`: every queue has its limit, and the memory still grows
