# Aspect-oriented design: coding version

Purpose
- Build a policy that runs around other code so that it covers the right calls, once each, and never changes their result by accident.

Use it when
- The design entry or the design ticket names `aspect_oriented`, or a policy that runs around several parts.
- You are about to add timing, logging, tracing, a retry or a check as a decorator, as middleware, as a proxy or as an aspect.
- You change the signature, the registration or the overloads of a function that such a policy covers.
- A count is wrong: two records for one request, or none.

## Don't use it when
- One function needs it. Write the calls before and after the work.
- Every caller goes through one operation. Put the calls there. This is the plain way, and a decorator on that one operation does no more.
- It is a business rule, or a required check or record. Write it in the part that owns the data or the write.
- You would bring in a weaver for a few functions that you can edit. Mark each one with a decorator. A weaver would add tools and a check at every release, and win nothing.

## What it looks like in code
A best-effort timer and a retry, as two wrappers:

```python
from functools import wraps
from typing import Callable

Step = Callable[[], str]


class NotStarted(Exception):
    """The try failed before it changed anything, so another try is safe."""


class RecorderDown(Exception):
    """The recorder could not take a record."""


def timed(step: Step, clock: Callable[[], int], record: Callable[[int, str], None]) -> Step:
    """Record one duration and one outcome for each call. Never change the result."""
    @wraps(step)
    def wrapped() -> str:
        started, outcome = clock(), "error"
        try:
            outcome = step()
            return outcome
        finally:
            try:
                record(clock() - started, outcome)
            except RecorderDown:
                pass  # best effort: the recorder counts its own losses
    return wrapped


def retry_once(step: Step, wait: Callable[[], None]) -> Step:
    """Try once more, and only after a failure that changed nothing."""
    @wraps(step)
    def wrapped() -> str:
        try:
            return step()
        except NotStarted:
            wait()
            return step()
    return wrapped
```

The order decides what gets counted. Say that the first try fails after 10 ms, the retry waits 5 ms, and the second try works in 20 ms:

| Order | The timer records |
| --- | --- |
| `timed(retry_once(change_day, wait), clock, record)` | 35 ms, moved |
| `retry_once(timed(change_day, clock, record), wait)` | 10 ms, error. Then 20 ms, moved |

- The caller gets "moved" both times. When the first try works, both orders record the same thing.
- With the `@` form, Python applies the decorator nearest to the function first. The one on top is the outermost. It starts first, and it sees the result last.
- The sample writes "error" for every exception. When the design has a result named "unknown", set it in an `except` for that one error, and raise the error again.
- The sample catches only `RecorderDown`. Any other error from the recorder would hide the result. So the recorder has to turn its expected failures into that one type.
- The explicit form is the body of `timed`, written straight into the one entry.

What each mechanism sees

| Mechanism | It sees | It misses | How to check |
| --- | --- | --- | --- |
| Explicit calls in a shared entry | Every caller of that entry | Work before the entry, and routes that go around it | Follow each route to the entry, jobs included |
| Decorator | Calls through the wrapped name | The bare function: a reference from before the wrapping, `__wrapped__`, or a registration that holds the original | Look at the function that the application really registered |
| Proxy object | Calls that cross it from outside | Calls that the object makes to itself. Private and final methods, when the proxy is a subclass. Objects that were built without it | Follow how the object is built |
| Middleware | Requests that cross the host, in the order of its settings | Jobs and direct calls. The layers behind an early reply. Everything after the reply | Read the installed order. Send a request that is refused, and one that fails |
| Woven aspect | Selected places in woven code, calls inside a part included | Code that was loaded without weaving. A method whose signature no longer fits the rule | Compare the report of the weaver with the matches that you expect, in each process |

Work that finishes later: calling an `async` function only creates a coroutine. Nothing has run yet. A wrapper has to await it to see the work.

```python
import time
from functools import wraps
from typing import Awaitable, Callable


def timed_async(step: Callable[[], Awaitable[str]], record: Callable[[float], None]) -> Callable[[], Awaitable[str]]:
    @wraps(step)
    async def wrapped() -> str:
        started = time.monotonic()
        try:
            return await step()
        finally:
            record(time.monotonic() - started)
    return wrapped
```

This one leaves out the outcome and the guard around `record`. Put both in as above. Without the guard, a failing recorder replaces the result.

With a weaver such as AspectJ
- A pointcut is the rule that selects places. Advice is the code that runs there. Weaving builds it in.
- `call` selects the place that calls. `execution` selects the body that runs. One invocation has both, so select only one of them.
- A `call` rule goes by the type that the caller knows. A rule for the concrete class misses a call through its interface. An `execution` rule on the body sees that call, and also the calls that an object makes to itself.
- Put the argument types and the declaring class into the rule: `execution(public Result WebEntry.submit(AdmittedChange)) && within(WebEntry)`. That leaves out an overload of `submit` that takes a preview.
- Declare the order with `declare precedence`. Without it, the order of two unrelated aspects is undefined.
- `proceed` runs the next layer. Around advice that never calls it suppresses the work. Around advice that calls it twice repeats the work.
- With weaving at load time, the aspect has to be known before the class is loaded, to the loader that defines the class. A child loader can't weave a class that its parent has defined.
- A flag can switch advice that is already built in. It can't add advice to code that was never woven.
- Leaving out nested matches with `cflowbelow` removes a double record. It also hides a nested operation that was admitted on its own. One outer entry with private helpers is clearer.

## Rules
The architect has the same rules under the same numbers.

1. **Decide what counts as one, and what starts and ends it, before you choose a mechanism.** A request that comes in, an admitted request, an attempt and a delivery are four different things.
   - "Admitted" means that the request has passed the checks on who may do this and whether the input is valid.
   - Reason: each of the four has its own place in the code.
   - What breaks: a retry that worked shows up as one slow request, or as one failure and one success. Both look reasonable, and only one answers the question.
2. **Write down what the policy covers, and what it leaves out on purpose.** Name the overloads, the helpers, the previews, the later entries and the recorder itself.
   - Reason: a selection rule says what matches. It doesn't say whether that was meant.
   - What breaks: a preview counts as a change. A recorder that falls under its own rule records itself.
3. **Select by a named operation or a marker with a stated meaning, not by where the code happens to live.** Check one place that must match, and one nearby that must not.
   - Reason: code moves, and one name can stand for several promises.
   - What breaks: a new public helper in the package gets counted, and nobody touched the policy.
4. **State the order of the layers, and prove it with a failure that is retried.** A timer outside the retry measures the request. A timer inside it measures each attempt.
   - Reason: a first try that works gives the same record in either order.
   - What breaks: the timer slips inside the retry. The tests stay green, and the waits are gone from the numbers.
5. **Count requests by their own identity, not by how often a method ran.**
   - Reason: under one request, a selected method can call itself or another selected method.
   - What breaks: there are more records than requests, although the rule matches exactly what it says.
6. **Give each event exactly one producer.** During a changeover, the second one writes to a separate series.
   - Reason: a wrapper and an aspect can both work around the same call.
   - What breaks: the chart shows twice the traffic, and the business has no more of it.
7. **Let a best-effort policy fail without changing the result.** The caller gets the original result or the original error.
   - Reason: an error from the recorder after a success looks like a failure of the work. Give the recorder an error type of its own, and catch only that one.
   - What breaks: an outer retry repeats a change that was already saved.
8. **Put a required check or record in the part that owns the protected thing.** When the check or the record fails, the action stops.
   - Reason: only that part can make every route go through it. Close the other ways to the data: a general database login, an export, a cache that answers first.
   - What breaks: the night job reads the same data another way, and there is no record of it.
9. **Let the policy see only what it needs.**
   - Reason: a wrapper gets every argument and every result. What it picks up lands in a log with other readers.
   - What breaks: names and addresses show up in the trace.
10. **Keep the state of one request inside its own call, never in the shared aspect.**
    - Reason: one aspect or one wrapper object serves many requests at the same time. One aspect for each receiving object doesn't help, because two requests can share that object.
    - What breaks: the next request overwrites `self.started_at`, and both durations are wrong.
11. **End a measurement at the event that was promised, not at the return of the call.** When the work finishes later, only the part that records the finish can tell.
    - Reason: a call can return a handle, a receipt or a coroutine before any work is done.
    - What breaks: the timer shows 2 ms for a job that failed a second later.
12. **Ask the owner of the write whether a change was saved.** An error can mean "not saved", and it can mean "saved, but the answer got lost".
    - Reason: the exception looks the same in both cases. Ask with the number of the operation.
    - What breaks: a retry after the second kind does the work twice.
13. **Prove coverage on the installed program, on every route.** A test of the wrapper or the advice alone proves only its logic.
    - Reason: the application may have registered the bare function, or loaded a copy without weaving.
    - What breaks: every test passes, and one route records nothing.
14. **Don't read a missing record as a zero.**
    - Reason: the work may not have happened, the producer may be missing, or the record got lost.
    - What breaks: a recorder that is down looks like a quiet day.
15. **Fix the recording settings of a request when it is admitted.** They stay the same until it ends, through a release and through a rollback.
    - Reason: a request that started before the release can end after it.
    - What breaks: only its second attempt shows up in the new series.

## Steps

Plan
1. Take the unit, the start, the end and the names of the results from the design entry. When one is missing, ask the architect.
2. List the routes. For each one, name the function that really runs.
3. Search for something that already records this event.
4. Write down the order of the layers, from the outside in.
5. Name one history that would prove your place wrong. Make it a test.

Build
1. Write the policy once. Hand in the clock and the recorder as arguments, so that a test can control both.
2. Attach it where the design says.
3. Pass on the original result and the original error.
4. Run the histories below on the assembled program.
5. Try one route that is covered, and one nearby that has to stay out.

When you replace one mechanism with another
1. Name the one producer that counts. Do it for each request, before any traffic moves.
2. Let the other one write to a separate series, and compare the two.
3. Let each request finish with the settings that it was admitted with.
4. Before a rollback, check that the old release still has its wrapper or its weaving on every route. Otherwise requests finish, and nobody records them.
5. Mark the gap. "No records before this release" isn't "zero".

Hand over
- One trace for each route, with the numbers of the request, its attempts and its events.
- What you saw in a local test, and what you saw on the installed program. Keep the two apart.
- The routes that you couldn't check.
- Each place that is newly covered, and each one that stays out.

Restoring what the design says is a repair. Another unit, interval, scope, order or failure rule is a design change. The architect and the owner decide on it first.

## Tests that prove it
Run these through the routes that people use. One successful run proves almost nothing.

| History | A timer for the whole request has to show |
| --- | --- |
| The first try works | One record. The order of the layers is still unproved |
| The first try fails safely, and the second works | One record, with the wait in it. Two records mean that the timer sits inside the retry |
| All tries fail | One failed request |
| The business says no | One record with the result "refused", and no error |
| The answer gets lost after a possible save | No second try. The result is "unknown" |
| The request is refused before it is admitted | No record |
| A preview, or a helper with a similar name | No record |
| The recorder fails after a success | The caller still gets the success, and nothing runs twice |
| Two requests at the same time | Two records, each with its own start |
| A covered function calls another one | One record for the request |

For a required record
- Switch the audit store off. The read has to stop.
- Read through the cache, through a job and with a retry. Each access needs its own record.

With a weaver, first compare the real matches with the expected ones, in each process. Then run the same histories.

## What a break looks like
Find the producer before you change any code. Compare the numbers of the request, the attempt and the event with a list of admitted requests that doesn't come from the timer itself.

| You see | Look at |
| --- | --- |
| One event number twice at the collector | Delivery, and how the collector handles repeats. Leave the producer alone. Removing it would lose real records |
| Two events for one request: first an error, then a success | A timer inside the retry that uses the name of the request series |
| Two events that overlap in time, both successes | `call` and `execution` both selected, an old and a new wrapper both installed, or one covered function inside another |
| A finished request without an event | Whether this route uses the wrapped function or the woven class. After that, lost deliveries |
| Protected data in the trace | What gets picked up at the producer, and also the filter at the destination |
| Errors that count as successes | A layer that turns an exception into a normal reply with an error status |
| A few milliseconds for long work | A timer around a call that returns a handle or a coroutine |

When both the event and the proof of its delivery are missing, the cause is unknown. Say so.

## When to push back
Bring the proof, not the opinion.
- Every caller already goes through one entry. Show the routes, and propose plain calls there.
- The design doesn't say whether it counts requests or attempts. Show both numbers from one run.
- The chosen place can't see the event. Show an error that arrives as a normal reply, or a handle that comes back before the work has started.
- A required record is designed as best effort, or it sits in a wrapper. Show a read that succeeds while the audit store is off, or a route that goes around the wrapper.
- The selection is a pattern over a package. Show the list of what it matches today.
- Nobody can check what one of the processes has loaded. Say that coverage can't be shown there, and propose a call in the owning part.
- The policy hides a need of a part that has to declare everything (`cache/contracts/component_based.md`). Ask which of the two rules wins.

## Watch for
- `functools.wraps`. It copies the name, so a wrapped function and a bare one look the same from outside.
- The name of a decorator. It doesn't tell how often the function runs. Read the body: a wrapper can call it zero, one or many times.
- An error inside `finally`. It hides the original result.
- A web framework that turns exceptions into replies. In Django, an outer layer usually gets an error as a normal return with an error status. Read the status, and don't take "nothing was raised" for a success.
- A callback on a future. Slow work in it can hold up the thread that finishes the job. Some callbacks give you a new future, such as `whenComplete` in Java. An error in the callback turns that new one into a failure. Hand the caller the original.
- A retry around the call that creates a job. It creates a second job. Retry the attempt inside the worker, under the number of the same job.
- A caller that stops waiting. The job may go on. Only the owner of the job can say that it was canceled.
- A variable that is tied to a thread. On the worker it is missing, or left over from another job. Carry the request number and the job number with the work.
- Clocks of two machines. Two readings that aren't coordinated don't give a duration.
- A recorder that writes while the request timer is still open. Its own time then counts as time of the request.

## Done when
- Each history above gives the records that the design promises.
- Every route has a trace from the installed program, or stands in the handover as unchecked.
- A failing recorder changes no result. A failing required check stops the action.
- One producer exists for each event, and you have searched for a second one.
- The records hold no field that the design leaves out.
- Every new entry, overload and helper is on the list of what is covered or on the list of what stays out.

## Then open
- `cache/contracts/which_one_fits_cross_cutting_concerns.md`: when the mechanism is still open.
- `cache/objects/facade.md`: for one shared entry.
- `cache/objects/decorator.md` and `cache/objects/proxy.md`: for a wrapper that is an object.
- `cache/failure/retries.md`: for which failures may be tried again.
- `cache/failure/transactional_outbox.md`: when a record has to be saved together with the change.
- `cache/concurrency/cancellation_and_timeouts.md`: for callers that stop waiting.
- `subjects/security.md`: when the policy is a required check or audit.
