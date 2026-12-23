# Task scopes: coding version

Purpose
- Helps you run work side by side so that nothing is still running, and no error is lost, when your code moves on.

Use it when
- You start two or more tasks that wait for files, networks or providers, and something has to happen after all of them have ended.
- The design entry or the ticket names a task scope, a task group or a nursery.
- You see `asyncio.create_task(...)` on a line of its own, or a list of tasks that gets canceled by hand in an `except` block.
- Somebody reports a job that "finished" and kept running, or an error that nobody knew about until they read a log.

## Don't use it when
- There's one thing to wait for. Write one `await`.
- The steps have to happen in order, or the time that you'd save doesn't matter. Write a loop.
- The work computes instead of waiting. A task that never awaits holds up every other task on the loop, so overlapping gains nothing. `cache/slow_or_stuck/where_the_time_goes.md` shows which one it is.
- Every part should run to its end, whatever happens to the others. Take `asyncio.gather(..., return_exceptions=True)`, and look at every result, because errors come back as values.
- The work is still owed after the caller has gone, or after a restart. Save it, and let something that lives longer pick it up.

## What it looks like in code
The example: a shop reads price lists from its suppliers every night. It publishes all of them, or keeps the old prices. This sample needs Python 3.11.

```python
import asyncio
from typing import Any, Callable, Coroutine

PriceList = dict[str, int]                                     # product number -> price in cents
Read = Callable[[str], Coroutine[Any, Any, PriceList]]

class BadPriceList(Exception):
    """A supplier's file can't be read as prices."""

async def read_all(suppliers: list[str], read: Read) -> dict[str, PriceList]:
    async with asyncio.TaskGroup() as group:                   # the scope opens
        members = {name: group.create_task(read(name)) for name in suppliers}
    # The join point: from here on, nothing that was started is still running.
    return {name: member.result() for name, member in members.items()}

async def nightly_import(suppliers: list[str], read: Read, publish: Callable[[dict[str, PriceList]], None]) -> str:
    report = "published"
    try:
        publish(await read_all(suppliers, read))               # every list, or nothing
    except* BadPriceList as errors:
        report = "kept the old prices: " + "; ".join(str(error) for error in errors.exceptions)
    return report
```

- **On Python 3.10:** keep every task handle, and wait with `asyncio.wait(tasks, return_when=asyncio.FIRST_EXCEPTION)`. In a `finally`, cancel what's left, and wait for all of it with `asyncio.gather(*tasks, return_exceptions=True)`. Only then raise the first real error.
- The **parent** is the code that opens the scope and waits. The **members** are the tasks that it starts. The **join point** is the end of the block. ("The owner" always means the person that the software is for.)
- Only tasks from `group.create_task` are members. The group doesn't wait for a task from `asyncio.create_task`, even when you start it inside the block, and doesn't stop it either.
- A running member can add more members to its group. Once the group has begun to handle a failure, it takes no more.
- When a member fails, the group cancels the others and waits until all have ended, cleanup included. Then it raises their errors together, as an `ExceptionGroup`. `except*` catches them.
- Read that group as the causes that occurred, not as a count of what failed. A member that was only canceled adds no error. `KeyboardInterrupt` and `SystemExit` come through as themselves.

**A failure that you expect in one branch is a result.** Handle it inside the member, so that the other branches carry on:

```python
class ProviderDown(Exception):
    """The provider refused the call, so it has taken nothing."""

async def send_channel(channel: str, send_pending: Callable[[str], Coroutine[Any, Any, None]]) -> str:
    try:
        await send_pending(channel)
    except ProviderDown:                       # expected: the rest of this channel stays pending
        return f"{channel}: provider down"
    return f"{channel}: finished"              # any other error still stops the whole run
```

**Other forms:**
- **A scope inside a scope.** A member opens its own scope for work that only it cares about. The inner one closes first. A failure in one region then stops that region's work, and reaches the parent of the whole night.
- **A scope that lives as long as a service**, with one task for each request, for example. The parent waits for them at shutdown. A background loop belongs in such a scope. It borrows nothing from code that ends sooner.
- **By hand.** Keep every handle, and on an error cancel the others and await them. Once is fine. The third time you write it, use the group.

## Rules
The architect's version has rules 1 to 3 in its list for the whole family.

1. **Every task has a parent that waits for it.** Work starts through a scope. Where that's impossible, a named piece of code keeps the handle and awaits it.
   - Why: an error can only reach somebody who is still waiting.
   - Without it: "done" is reported too early, a failure disappears, and half of the work stays behind and looks complete.
2. **A parent reports nothing until its scope has closed.**
   - Why: inside the block, a member may still be running, or may not have started. So read results after the block.
   - Without it: half a result gets published.
3. **A member's failure stops its siblings and reaches the parent.** This applies when the results are worth something only together. An expected failure that leaves the other results useful is a result of its own branch.
   - Why: once the whole can't succeed, the rest of the work is wasted, or does harm.
   - In code: raise what makes the whole run useless. Return what concerns only this branch.
   - Without it: siblings keep writing after the job has failed. Used in the wrong place, it lets one provider's outage stop everybody's work.
4. **What members share stays open until the scope has closed.** Open the connection or the file before the scope, and close it after the block.
   - Why: only the join point proves that nobody still uses it.
   - Without it: a member reads from a connection that somebody has already closed.

## Steps

Plan:
1. Time the work one at a time, and hold that against the deadline. When it fits, plan a loop and stop here.
2. List what overlaps: the parent, the members, what they hold, and what must not happen before they've ended.
3. Sort the failures of each member. Which are a result of that branch, and which stop everything? If the design doesn't say, ask the architect.
4. Check what limits the number of members. A scope sets no limit. When the number of items is open, use a fixed number of workers and a bounded queue.

Build:
5. Start every task through the group. Give each member a `finally` or a `with` for what it holds.
6. Collect the results after the block. Do the one thing that can't be undone, such as publishing, after that.
7. Give each outside call its own deadline.

Hand over:
8. Tell the design engineer which work overlaps now, who waits for it, and what one failure does to the rest.

## Tests that prove it

| Claim | Test | What it can't show |
| --- | --- | --- |
| One failure stops the rest | A member that waits forever beside one that fails. The test ends only when the group stops the first one | How a real provider fails |
| Nothing is published after a failure | The same run. Check that `publish` wasn't called, and that the report gives the cause | That no other code publishes |
| Nothing is left running, and everything is closed | Note in each member's `finally` that it ended. Check the notes after the call | That a remote system stopped too |
| An outage in one channel leaves the other alone | One fake that raises `ProviderDown` and one that works. Check both results | How the real provider reports an outage |
| An unexpected error still stops the run | A fake that raises something else. Check that the run fails, and that the other member recorded what it doesn't know | Every error that a real client can raise |
| A stop from outside gets through | Cancel the parent while the members wait. Check that all have ended | |

```python
def test_a_bad_file_stops_the_import() -> None:
    ended: list[str] = []
    published: list[dict[str, PriceList]] = []
    async def read(name: str) -> PriceList:
        try:
            if name == "bad":
                raise BadPriceList("bad: line 3")
            await asyncio.Event().wait()                       # only a cancellation ends this
            return {}
        finally:
            ended.append(name)
    report = asyncio.run(nightly_import(["slow", "bad"], read, published.append))
    assert report == "kept the old prices: bad: line 3"
    assert sorted(ended) == ["bad", "slow"] and published == []
```

- Use fakes whose failure you choose. Check state and order, not how long something took.

## What a break looks like

| In the code | What goes wrong |
| --- | --- |
| `asyncio.create_task(...)` as a line of its own, or a handle that nobody awaits | The work outlives its starter, and its errors are lost |
| `asyncio.create_task(...)` inside a group's block | A stray task. The group neither waits for it nor stops it |
| `await asyncio.gather(...)` around results that belong together | The caller gets the first error and moves on, while the others keep writing |
| `task.result()` inside the block | A result of something that's still running |
| `return_exceptions=True`, and nobody looks at the results | Errors that count as answers |
| A log line that says "finished" above the end of the block | A report about work that hasn't happened |

A script can find most of these. It can't find a handle that's kept and never awaited. That takes a reader.

## When to push back
Bring the proof, and propose something:
- **The overlap buys nothing.** Show the time that a loop takes, next to the deadline.
- **The design stops everything for a failure that the other results don't care about,** or lets work go on that's useless without the rest. Show the run that proves it.
- **The work is still owed after the caller has gone.** A scope is the wrong home for it. Propose a saved row with a status.
- **The work computes.** Show that the total time doesn't change.

## Watch for
- **"The scope has closed" read as "it's done".** It says that our own tasks have ended. It doesn't say that a provider took a message, or that another system saved something.
- **The wait at the end.** The parent waits for the slowest member and for its cleanup. Keep cleanup short.
- **A member that swallows a cancellation.** The group still waits for it, and it still writes after the job has failed.
- **A scope that has shrunk to one member.** Replace it with a plain `await`.

## Done when
- Every task in the change has a parent, and you can point to the line where it has certainly ended.
- Results are read after the block, and nothing gets published from inside it.
- Each expected failure is a result or a stop, on purpose.
- The tests cover a failing member, a stop from outside, and what gets closed.

## Then open
- `cache/concurrency/cancellation_and_timeouts.md`: members call something outside the process, or hold something that has to be closed
- `cache/concurrency/bounded_queues.md`: one member brings work to others
- `cache/concurrency/which_one_fits_concurrency_and_lifetimes.md`: you aren't sure that the work should overlap
- `cache/failure/bulkheads.md`: two channels compete for the same connections
- `subjects/work_in_the_background.md`: the work is still owed after the request
