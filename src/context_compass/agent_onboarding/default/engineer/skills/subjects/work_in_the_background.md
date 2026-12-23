# Work in the background: coding version

Purpose
- Build work that goes on by itself so that something waits for it, its errors get heard, and no item is lost or done twice.

Use it when
- You plan a piece that starts work that goes on by itself.
- Calls overlap, or a fast step feeds a slow one.
- A job has to get through a crash, an outage or a repeat.
- A job says "done", and items are missing, doubled or late.

Don't use it when
- A loop that handles one item at a time meets the deadline. Then leave overlap out, and write the loop as a row of named functions. That gives most of what separate steps give, at almost no cost.
- Each step needs the one before it, or the work computes and hardly waits. On one event loop, overlap doesn't make computing faster, and a stop can't reach it until it waits.
- Both cases only rule out overlap. The rules on saved work, outcomes, keys and retries still hold for a plain loop.

What it looks like in code
- **Start here.** A job reads the saved rows without a final outcome and handles them one by one. The table is the queue. It reads the next batch when it is ready.
- **Overlap, when one failure makes the rest useless.** One function starts the tasks and stays until all of them have ended. Use a task scope if your runtime has one, such as `asyncio.TaskGroup` from Python 3.11 on. Without one, do it by hand:

```python
import asyncio
import logging
from typing import Any, Coroutine, List, Sequence

async def run_together(jobs: Sequence[Coroutine[Any, Any, str]]) -> List[str]:
    """Run a small, fixed set of jobs. One failure stops the rest, then gets raised."""
    tasks = [asyncio.create_task(job) for job in jobs]
    try:
        return await asyncio.gather(*tasks)
    finally:
        for task in tasks:
            task.cancel()
        ends = await asyncio.gather(*tasks, return_exceptions=True)
        logging.info("Errors: %s", [end for end in ends if isinstance(end, Exception)])
```

- **A long list.** Don't start a task for each item. Start a few workers that read from the table, or from a queue with a limit.
- **Overlap, when every result counts on its own.** Use `gather(..., return_exceptions=True)`, and look at each result.
- **A call with an outside effect.** Save the attempt before the call. Here, `status` stands for saved rows:

```python
import asyncio
from typing import Awaitable, Callable, Dict

async def send_once(key: str, status: Dict[str, str], send: Callable[[str], Awaitable[None]]) -> None:
    """Send one message. A lost answer is not a failure."""
    status[key] = "attempting"
    try:
        await asyncio.wait_for(send(key), timeout=10)
        status[key] = "sent"
    except asyncio.TimeoutError:
        status[key] = "unknown"
    except asyncio.CancelledError:
        status[key] = "unknown"
        raise
```

- A crash runs no handler, so the next run reads "attempting" as "unknown" too. Ask the provider about the key first. Send again only if it recognizes a repeat, or if the owner chose twice over missed.
- Read an error as "not taken" only if the provider's contract says so.

Rules

| Rule | Why | What breaks |
| --- | --- | --- |
| **Never start something that nobody waits for.** A loop may run as long as the service, if the service waits for it at shutdown | Nobody hears its error or knows when it ended | It dies in silence, or writes after the job said "done" |
| **Don't report a job as done until everything it started has ended.** | An earlier result can be half a result | Half a batch gets published |
| **Every place where work waits has a limit, and an answer for when it is full.** Only a small, fixed set needs no limit | The limit makes the faster side wait | An outage fills the memory, and each run loads it all again |
| **Save owed work outside memory. A queue in memory holds only copies.** | A crash empties memory | Waiting items are gone, and nothing shows it |
| **A stop is not an outcome. After a timeout or a cancel, the status is "unknown" until someone has checked.** | The other side may have done it before the answer got lost | The resend does it twice |
| **Every item ends in exactly one saved outcome, and the totals add up.** | A dropped item makes no noise | An item vanishes, or a rejected one comes back in every run |
| **If an item can change while it waits, check it again right before the effect.** | Waiting makes facts old | People hear about a delivery that has moved |
| **Give each outside effect a key that stays the same on a repeat and changes when the facts change.** | Repeats are normal after a crash. The key only helps if the other side honors it | It happens twice. A key without the new date drops a real change |
| **Give each retry one place, and cap the tries across all layers.** | Retries in several layers multiply | Three tries in each of three layers make 27 calls |
| **Say which order the reader needs: none, per key, or one order for everything.** | Several workers finish in any order, even behind one queue | The older of two changes lands last and wins |
| **Let a stop go through.** Catch the cancel only to clean up or record it, then raise it again | A cancel is how the group stops the rest | A task goes on writing after its group has failed |
| **Move a checkpoint only when everything before it is saved.** | A restart goes on from there and skips what lies before | Item 19 ends first, the checkpoint passes 18, and a crash loses 18 |
| **When a batch is only useful whole, write it aside and switch to it in one transaction.** If it is already live, change nothing | Readers never see half of it | Old and new rows mix, or a rerun undoes the switch |

Steps

Plan
1. List everything that the piece starts: what waits for it, what it holds, what one failure stops, and what must not happen before it has ended.
2. List every place where work waits: the limit, what happens when it is full, and where the lasting record is.
3. For each outside call, write down the deadline, the time for cleanup, what the caller hears, and where an unknown outcome goes.

Build
1. Build the plain loop with its saved outcomes first, and test a stop between any two steps.
2. Add overlap only where the deadline needs it. Add the limit in the same change.
3. Sort failures before you handle them. Retry only what is temporary, with growing pauses and a limit. Set aside what is bad or refused, as a saved outcome. Stop the run for a defect. After several failures in a row on different items, stop, leave the items due, tell someone, and try one at intervals (circuit breaker).

Hand over
1. Give the design engineer each limit, each status, and what to do after a stop at each point.
2. Name each promise of a provider that the code relies on and nobody has confirmed. Fakes can't prove those.

Tests that prove it
- Use fakes whose failure you choose. Check state and order, not time. Pass the pause in as a function, so that tests run at once.

| Claim | Test |
| --- | --- |
| One failure stops the rest | The fake fails after a few items. The other tasks have ended, their cleanup ran, and nothing was published |
| A timeout isn't a failure | The fake accepts and answers late. The status is "unknown", and the fake accepted one message |
| A rerun loses nothing and repeats nothing | Stop between any two steps and run again. Each item has one outcome and one effect |
| The limit holds | After each `put`, items handed over minus items finished is never more than the limit plus one for each worker |
| Old news loses | Deliver version 2 before version 1. Version 2 stays |
| An outage leaves items due | The fake always fails. No item gets a final outcome |

What a break looks like
- `asyncio.create_task(...)` on a line by itself, or a task that is kept and never awaited.
- A plain `gather` around work that only makes sense together. It raises the first error while the other tasks go on writing.
- `asyncio.Queue()` without `maxsize`.
- `except asyncio.CancelledError` without `raise`.
- `except Exception: continue`, or a step that drops items and counts nothing.

When to push back
- The design has a queue and a worker, and a loop over the table meets the deadline. Show the measured run and the crash test.
- The design promises "never twice and never missed", and the provider has no key and no way to ask. Show its contract. The owner has to choose.
- The design adds workers behind one shared limit. Show the rate with one and with two.
- A rule that must always hold is split over two commits. Show the state in between.
- The sender can't wait, and the design has no answer for a full queue. Show the item that gets lost.

Watch for
- A free place in a queue means "taken", not "done". Five places and two workers make seven open items, plus the one that the sender holds.
- Order per key: if the latest state is enough, write only a newer version. If every change counts, send each key to one worker.
- Cleanup runs after the timeout, so the caller waits longer than it says.
- A run can last longer than the time to the next one, and two copies of the program can start the same run. So a run starts with a claim on the job: one conditional update in the database, which works only when nobody holds it. A lock in memory counts in one copy only. The claim has an end, and every later write checks that it's still its own (`cache/failure/transactional_outbox.md`).
- An empty queue and a finished group say nothing about the other system. Report from the saved outcomes.
- The place for rejected items can fail too. Then stop the run, or the item vanishes.
- Error records leak personal data. Save an id, the field and the rule, not the value.

Done when
- Everything that the code starts has a line that waits for it.
- Every queue has a limit, and every outside call has a deadline.
- After a stop at any point, the saved rows show what is done, what is owed and what is unknown.

Then open
- `cache/concurrency/task_scopes.md` when tasks overlap
- `cache/concurrency/cancellation_and_timeouts.md` for deadlines and clean stops
- `cache/concurrency/bounded_queues.md` when a fast step feeds a slow one
- `cache/processing/pipes_and_filters.md` for a chain of steps
- `cache/failure/idempotency_keys.md` when an effect may repeat
- `cache/failure/transactional_outbox.md` when a saved change has to start other work
- `subjects/what_happens_when_it_fails.md` for retries and outages
