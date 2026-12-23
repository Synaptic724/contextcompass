# Cancellation and timeouts: coding version

Purpose
- Helps you stop work at a deadline, or because something else failed, so that it cleans up after itself and nobody reads "stopped" as "didn't happen".

Use it when
- You call anything outside the process, such as a provider, a service or another system. It can hang.
- The design entry or the ticket names a deadline.
- A scope or a caller can stop your code halfway.
- You see `except asyncio.CancelledError`, or a handler for a timeout that sends again.
- A run hung, or one slow call held up everything behind it.

## Don't use it when
- The step is local, fast and in memory. The timeout adds an error path that can never usefully fire.
- The client that you call has its own timeout setting, and it covers the whole call. Use that. Don't build cancel-and-retry logic around it. When it runs out, the result is still "unknown": see rules 2 and 4.
- You want to protect a whole operation from being stopped. Then nobody can stop it when it hangs.

## What it looks like in code
Stopping is a request. The task gets a `CancelledError` at its next `await` that has to wait. Its `finally` and `with` blocks run, the error goes on, and the parent sees that the task was stopped. Code that never awaits can't be stopped until it does. (The parent is the code that started the task and waits for it.)

**A call with a deadline.** The example: a shop sends an order confirmation. The samples need Python 3.11.

```python
import asyncio
from typing import Protocol

class NotTaken(Exception):
    """The provider refused the message, so it hasn't taken it."""

class Provider(Protocol):
    async def send(self, key: str) -> None: ...

class StatusStore(Protocol):
    def save(self, key: str, status: str) -> None: ...

async def send_once(provider: Provider, store: StatusStore, key: str, seconds: float) -> str:
    store.save(key, "attempting")              # before the call, so that a crash leaves a trace
    outcome = "unknown"                        # until there is proof of something else
    try:
        async with asyncio.timeout(seconds):
            await provider.send(key)
        outcome = "sent"
    except NotTaken:
        outcome = "pending"                    # proof that it wasn't taken: safe to send again
    except TimeoutError:
        outcome = "unknown"                    # it may have been taken: ask, don't send again
    finally:
        store.save(key, outcome)               # on every path, also when it's canceled
    return outcome
```

- **On Python 3.10:** write `await asyncio.wait_for(provider.send(key), timeout=seconds)`, and catch `asyncio.TimeoutError`, which isn't the built-in `TimeoutError` there. For a whole scope, put `wait_for` around the function that holds it.
- Start from "unknown", and let only proof change it. Then a cancellation, a dropped connection and an error that you didn't think of all end up right.
- "Sent" means that the provider took it. It doesn't mean that it arrived.

**Record a stop, and pass it on.** This one needs `logging` imported, and `log = logging.getLogger(__name__)`.

```python
async def read_first_line(host: str, port: int) -> bytes:
    reader, writer = await asyncio.open_connection(host, port)
    try:
        return await reader.readline()
    except asyncio.CancelledError:
        log.info("stopped while reading from %s", host)
        raise                                  # always, or the stop ends here
    finally:
        writer.close()                         # on every path
```

**One deadline for a whole scope.** It goes around the group. Everything that's still running gets stopped, and the error arrives when all of it has ended.

```python
async def read_all_by(seconds: float, reads: list[Coroutine[Any, Any, bytes]]) -> Optional[list[bytes]]:
    try:
        async with asyncio.timeout(seconds):
            async with asyncio.TaskGroup() as group:
                members = [group.create_task(read) for read in reads]
    except TimeoutError:
        return None                            # nothing is still running, and nothing gets used
    return [member.result() for member in members]
```

**A short write that has to finish.** `asyncio.shield` protects it from the caller's cancellation. The caller is still stopped. The write carries on, so somebody has to wait for it.

```python
async def finish_writing(write: Coroutine[Any, Any, None]) -> None:
    task = asyncio.create_task(write)          # keep the handle: this function waits for it
    try:
        await asyncio.shield(task)
    except asyncio.CancelledError:
        await task                             # the short write still finishes
        raise                                  # and then the stop goes on
```

The last two samples need `Any`, `Coroutine` and `Optional` from `typing`.

## Rules
The architect's version has rules 1 to 3 in its list for the whole family.

1. **Cancellation always propagates.** Code may catch it to clean up or to record something, and then passes it on.
   - Why: scopes and timeouts work by canceling. Whoever swallows it switches them off.
   - In code: every handler that can catch a `CancelledError` ends with `raise`.
   - Without it: the task carries on, and saves its result after the job has already failed.
2. **A stop is not an outcome.** After a cancellation or a timeout, the result of an outside call is "unknown" until somebody has checked.
   - Why: the provider may have taken the message before the deadline, and only its reply was slow.
   - Without it: "failed" goes into the status, the next run sends again, and the customer gets it twice.
3. **Every call that leaves the process has a deadline.** A local, fast step needs none.
   - Why: the other side can hang, and nothing on your side will notice.
   - Without it: one stuck call holds a worker, a connection, and everything behind it.
4. **After a timeout, ask. Don't repeat.** Send a key with each request, so that you can ask about it later.
   - Why: asking changes nothing. Repeating may do it twice.
   - Without it: a slow reply becomes a second order.
   - Repeating is safe only when the receiver honors the key, so that a second send does nothing. When you can neither ask nor repeat, put the item on a list for a person.
5. **The deadline is when stopping starts.** The caller gets its answer later, after the cleanup.
   - Why: `asyncio.timeout` and `asyncio.wait_for` both wait until the canceled work has ended.
   - Without it: the caller waits longer than anybody promised.
   - So plan three times: when stopping starts, how long cleanup may take, and when the caller needs an answer. Set the first one early enough for the other two.
6. **Cleanup belongs in `finally` or in a `with` block, and it's short.**
   - Why: it has to run however the task ends. Cleanup that awaits can be interrupted itself, can fail, and can take longer than you think.
   - Without it: a stopped task leaves its connection open.
7. **Shield one short write, never a whole operation.** Keep its task, and wait for it.
   - Why: shielded work outlives its caller. Without a parent it's a loose task again.
   - Without it: a write that nobody waits for, or an operation that nobody can stop.

## Steps

Plan:
1. List every call that leaves the process. For each, write the deadline, the time for cleanup, what the caller is told, and where an unknown result goes. If the design doesn't say what the caller is told, ask the architect.
2. Find out whether each provider accepts a key, and whether you can ask it about one afterward.

Build:
3. Save "attempting" before the call. Save what you know after it, on every path.
4. Put the deadline around the call, and pass it in as an argument so that a test can make it short.
5. Go through every `except` that can catch a cancellation, and check for the `raise`.
6. Write the way out of "unknown": an inquiry by key, or a list for a person.

Hand over:
7. Tell the design engineer the deadlines, what the caller is told at each one, and who settles what stays unknown.

## Tests that prove it

| Claim | Test | What it can't show |
| --- | --- | --- |
| A timed-out send isn't sent again | A fake that takes the message and never replies. Check for "unknown", and that the fake got it once | Whether the real provider honors a key |
| A refused send can go again | A fake that raises `NotTaken`. Check for "pending" | That the real provider's errors mean "not taken" |
| A stop leaves the truth behind | Cancel the call halfway. Check for "unknown", and that the task ended as canceled | A crash of the whole process. For that, "attempting" has to be in the database before the call |
| Stopping closes what it holds | Cancel while it reads. Check that the connection was closed | |
| The caller waits for the cleanup too | Give a fake a slow cleanup, and check that it has finished when the call returns | How long the real cleanup takes |

Keep the deadline in a test very short. Check what was saved and in which order, not how many seconds passed.

## What a break looks like

| In the code | What goes wrong |
| --- | --- |
| `except asyncio.CancelledError:`, `except BaseException:` or a bare `except:`, and no `raise` | The work goes on after its scope has failed |
| A handler for `TimeoutError` that sets "failed" and sends again | A second message, or a second payment |
| A status that's saved only after the call | A crash in between leaves no trace |
| An outside call with no deadline anywhere | A run that hangs |
| `await asyncio.shield(save(...))` with nothing that keeps the task | A write that nobody waits for |
| A long loop with no `await` in it | It can't be stopped, and it holds up every other task |

## When to push back
Bring the proof, and propose something:
- **The design has only "sent" and "failed".** Show the fake that takes the message and replies too late. Ask for "unknown", and for somebody who settles it.
- **The design says "retry on a timeout".** Show what the provider does with the same key twice. When it doesn't honor keys, a retry is a second message.
- **The answer is due at the deadline itself.** Show how long the cleanup takes, and propose an earlier deadline.
- **The design wants a timeout on a local step.** Show that it never fires.

## Watch for
- **Three things that look like one.** Our task ended. The shared connection was released. The provider did it, or didn't. Each needs its own proof.
- **What a stop can't do.** It doesn't take back a message or undo a save in another system.
- **Several kinds of timeout.** The client may raise its own `TimeoutError`. The answer is the same: unknown.
- **A timeout that has become useless.** When the call has become local, take it out. Keep it on everything that still crosses a network.

## Done when
- Every call that leaves the process has a deadline, and a test in which it runs out.
- No handler swallows a cancellation.
- Each outside effect ends as done, not done or unknown, and "unknown" has a way out that isn't sending again.
- The caller's own deadline leaves room for the cleanup.

## Then open
- `cache/failure/timeouts.md`: you're choosing how long to wait for a provider
- `cache/failure/idempotency_keys.md`: the key that makes asking and repeating safe
- `cache/failure/retries.md`: the call was refused for certain, and may be tried again
- `cache/concurrency/task_scopes.md`: several calls run side by side
- `cache/concurrency/bounded_queues.md`: a stop leaves items waiting in a queue
