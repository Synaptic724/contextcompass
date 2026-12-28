# Timeouts: coding version

Purpose
- Put a real upper limit on every wait, and record honestly what you know when the time runs out

Use it when
- A call leaves your process, and nothing limits the whole wait for it
- The design entry or the design ticket names a time limit, a deadline or a latest useful time for your part
- Workers or connections are all busy waiting for one slow dependency
- Code catches a timeout and records the work as failed

## Don't use it when
- Nobody has to wait for the answer, and "pending" is an acceptable reply. Move the call to a background worker. That protects the caller just as well. The worker still needs a limit for each attempt.
- The client already has one deadline for the whole call. Use it instead of timers of your own, if it covers the wait for a pooled connection and every network phase.
- Several timers would enforce the same limit, and nobody acts on the difference. Keep a timer for one phase only when a bad connection and a slow reply lead to different actions, or when one phase takes an unreasonable share of the total.

## What it looks like in code
One budget starts when the operation starts. Every wait gets the smaller of its own cap and the time that is left.

```python
import time
from typing import Callable


class Deadline:
    """One budget for the whole operation, on a clock that never goes backwards."""

    def __init__(self, seconds: float, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._ends_at = clock() + seconds

    def left(self, cap: float) -> float:
        return max(0.0, min(cap, self._ends_at - self._clock()))
```

The adapter is the code that translates between your part and the other side. It turns each expiry into what is known.

```python
from enum import Enum
from typing import Protocol


class Outcome(Enum):
    NOT_SENT = "not sent"  # it never left, so a later attempt can't add a second pickup
    UNKNOWN = "unknown"  # it may have left, so the courier may have booked it
    BOOKED = "booked"


class Courier(Protocol):
    def connect(self, timeout: float) -> None: ...

    def book(self, order_id: str, timeout: float) -> None: ...


def book_pickup(courier: Courier, order_id: str, deadline: Deadline) -> Outcome:
    """Both courier calls raise TimeoutError when their time is up."""
    try:
        courier.connect(timeout=deadline.left(cap=0.5))
    except TimeoutError:
        return Outcome.NOT_SENT
    wait = deadline.left(cap=2.0)
    if wait == 0.0:
        return Outcome.NOT_SENT  # no time left for a reply, so don't create an unknown
    try:
        courier.book(order_id, timeout=wait)
    except TimeoutError:
        return Outcome.UNKNOWN
    return Outcome.BOOKED
```

| Where the time ran out | What you know | What to record |
| --- | --- | --- |
| Waiting for a free worker or a pooled connection | Nothing was sent | "Not sent". Try again later, if the work is still useful |
| Connecting | Nothing was sent, if the adapter can prove that the request never left | "Not sent", as above. Without that proof, "unknown" |
| Waiting for the reply | The other side may have done it, or may still do it | "Unknown". Ask the other side about this same request, or repeat it in a way that can't add a second effect |
| Nowhere, the reply came in time | Exactly what the reply says | Its own words. "Accepted" is not "delivered" |

## Rules
- **Give the whole operation one time budget. Cap each phase and each attempt by the time that is left.** Separate timers add up. Without one budget, a lower layer quietly makes time that the caller above doesn't have.
- **Start the budget before the wait for a worker or a connection.** The caller waits through that part too. A timer that starts later looks fine, while callers stand in line for much longer.
- **Know which phases your client's timeout covers.** Waiting for a pooled connection, looking up the host name, opening the encrypted connection, sending, and reading can each have their own limit. A read timeout that starts again with every byte lets a slow reply run far past the number in your code.
- **When time runs out after the request may have left, the result is unknown. Never record it as failed.** The other side can still accept the work after you stop waiting. "Failed" leads to a second pickup, or to telling a person something wrong.
- **Keep an expired attempt apart from expired work.** The attempt has a short limit. The work has a latest useful time, which is a business decision. If you mix them, one slow connection cancels work that could still be done in an hour.
- **Treat a cancel as letting go, not as undoing.** It frees your own worker and connection, if the code cooperates. It can't take back a request that the other side already has. Even a confirmed cancel means only what the other side's contract says.
- **Measure waits with a clock that never goes backward. Between machines, pass the time that is left, or the deadline that the protocol defines.** A reading from that clock means nothing in another process.
- **Take the number from measurements.** Start with a high percentile of the real call times, such as the time in which 99 of 100 calls finish. Add room for the network path and for other work. A limit that's too short makes false failures and extra requests. One that's too long keeps workers busy and people waiting.
- **Keep back enough time to record the outcome or to answer the person.** An attempt that uses the last moment leaves nobody to write down what happened.

## Steps
Plan
1. Trace the call from the entry point through the queue, the pool and the client. List every wait on the way.
2. Read what the client's timeout covers, whether it starts again while the reply comes in, and whether it stops the work or only the waiting.
3. Take the total budget and the latest useful time from the design. If one is missing, ask the architect. How late is too late is the owner's decision.
4. Put a small table in the plan: each wait, its cap, what is known when it expires, and what gets recorded.

Build
5. Pass one deadline down through every layer. No layer starts a total of its own.
6. Translate expiries in the adapter. Keep "not sent" and "unknown" apart all the way up to the caller.
7. Log how long each phase took, together with the outcome. Keep new and reused connections apart, and calls that worked and calls that didn't. Leave personal details out.

Hand over
8. Tell the design engineer where the budget starts, what it covers, and which outcomes your part can return.

## Tests that prove it
- Connecting takes too long: the outcome is "not sent", and the fake never saw a request.
- The reply comes after the limit: the outcome is "unknown", and the fake did the work.
- The remaining budget is smaller than the cap of a phase: the budget wins.
- The reply comes at exactly the limit: it counts as too late. Test this edge, so that every layer treats it the same way.
- The reply trickles in piece by piece: the whole wait still ends on time.
- With the real client, hold the reply back after the request has left: the worker and the connection are free again at the limit.
- A new connection and a reused one: both fit in the limit.

```python
class LateCourier:
    booked = False

    def connect(self, timeout: float) -> None: ...

    def book(self, order_id: str, timeout: float) -> None:
        self.booked = True
        raise TimeoutError


def test_a_late_reply_is_unknown_although_the_pickup_exists() -> None:
    courier = LateCourier()
    assert book_pickup(courier, "order 7", Deadline(3.0)) is Outcome.UNKNOWN
    assert courier.booked
```

## What a break looks like
- A number called `timeout` that nobody can explain. Nobody knows what it covers or what happens to running work, and no test shows the whole wait.
- `except TimeoutError` followed by "failed", by an empty result, or by a new request with a new identity.
- Each layer has its own fixed limit, and the limits below add up to more than the caller above will wait.
- The wait for a pooled connection has no limit.
- A gateway gives up, while the worker behind it goes on with the same request.

## When to push back
- The limit in the design is shorter than a new connection needs. Show the time for each phase, for new and for reused connections.
- The design knows only "worked" and "failed". Show the test in which the other side does the work after the caller has stopped waiting.
- The limits of the lower parts don't fit into the limit above them. Show the numbers side by side.
- The design asks for several timers that enforce the same limit. Show that nobody acts on the difference, and offer one deadline.

## Watch for
- Timeouts right after a deployment. A new secure connection can take much longer than a warm one. Raise the limit, or open connections before you take traffic.
- A log line that only says "timed out". It doesn't tell you which wait to fix. The time for each phase does.
- A longer limit as the cure for overload. The same pool then serves fewer requests, and people look at a stuck screen for longer.

## Done when
- Every wait on the path is inside one budget, including the wait for a worker or a connection
- "Not sent", "unknown" and the other side's own answer are different outcomes, in the code and in the records
- A test with a late reply shows that the caller is free again and that the result is recorded as unknown

## Then open
- `cache/failure/retries.md` when another attempt may follow
- `cache/failure/idempotency_keys.md` when an unknown write has to be repeated safely
- `cache/failure/circuit_breakers.md` when a long fault makes every call wait for its timeout
- `cache/concurrency/cancellation_and_timeouts.md` for stopping work inside your own process
