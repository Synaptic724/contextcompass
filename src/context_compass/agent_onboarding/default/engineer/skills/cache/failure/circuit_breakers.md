# Circuit breakers: coding version

Purpose
- Stop calls to a dependency that keeps failing, and let one small trial find out when it works again

Use it when
- A fault lasts, calls keep coming, and each one holds a worker until its timeout
- The design entry or the design ticket names a circuit breaker for your part
- The other side can't recover, because everyone keeps calling it
- You find a switch such as "provider disabled" that a person has to turn back by hand

## Don't use it when
- Few calls use the path, and they run in the background. A short timeout, a small retry budget and evenly spaced attempts can waste just as little and recover just as fast. If the design demands no calls at all during a pause, that simpler way has to pause new sends too.
- The dependency or its client already gives you the same protection.
- Measured timeouts and pacing already keep the waste and the recovery time inside the limits of the design.

A breaker isn't free. A wrong limit or a stuck state keeps refusing useful work after the other side has recovered.

## What it looks like in code
The adapter first sorts the other side's answers. Only one kind counts as a failure. A valid "no" has to come back as a return value, because this breaker learns nothing from other exceptions.

```python
import time
from threading import Lock
from typing import Callable, Optional, TypeVar

Answer = TypeVar("Answer")


class DependencyDown(Exception):
    """The adapter raises this for a timeout or an outage, never for a valid "no"."""


class RefusedHere(Exception):
    """The breaker is open. This call never left."""
```

The breaker has three states. Closed lets calls through. Open refuses them here. Half-open lets one trial through and refuses the rest.

```python
class Breaker:
    def __init__(self, limit: int, cooldown: float, clock: Callable[[], float] = time.monotonic) -> None:
        self._limit, self._cooldown, self._clock, self._lock = limit, cooldown, clock, Lock()
        self._failures, self._trial_running = 0, False
        self._try_at: Optional[float] = None  # None means closed

    def call(self, operation: Callable[[], Answer]) -> Answer:
        trial = self._enter()
        worked: Optional[bool] = None  # stays None after a cancel, which proves nothing
        try:
            answer = operation()
            worked = True
        except DependencyDown:
            worked = False
            raise
        finally:
            self._leave(trial, worked)
        return answer

    def _enter(self) -> bool:
        with self._lock:  # check and reserve in one step
            if self._try_at is None:
                return False
            if self._trial_running or self._clock() < self._try_at:
                raise RefusedHere
            self._trial_running = True
            return True

    def _leave(self, trial: bool, worked: Optional[bool]) -> None:
        with self._lock:
            if trial:
                self._trial_running = False
            elif self._try_at is not None:
                return  # a late answer from before the opening decides nothing
            if worked:
                self._failures, self._try_at = 0, None
            elif worked is False:
                self._failures += 1
                if trial or self._failures >= self._limit:
                    self._try_at = self._clock() + self._cooldown
```

This one opens after a number of failures in a row, and one good trial closes it. When one success proves too little, ask for several.

The retry sits outside. It tells a refusal from a timeout.

```python
def look_up(breaker: Breaker, lookup: Callable[[], str]) -> Optional[str]:
    """None means: put it off to a later run."""
    for _ in range(2):
        try:
            return breaker.call(lookup)
        except RefusedHere:
            return None  # nothing was sent, so stop here and don't use up attempts
        except DependencyDown:
            continue
    return None
```

## Rules
- **Count only failures that say this dependency can't serve this operation.** A valid "no", such as "unknown tracking number", proves that the other side works. If it counts, one bad order stops the lookups for everybody. A refusal because one account used up its quota belongs to that account's budget. Count it only when the contract and what you see point to a wider problem.
- **Keep one breaker for each route that can fail on its own.** With one breaker for a whole provider, a broken report stops a healthy lookup. A good answer on one route also says nothing about another route.
- **A call that the breaker refused never reached the other side. Earlier calls keep their own uncertainty.** Give the refusal a type of its own. If it looks like a timeout, you record an unknown that isn't one. And a write that went silent before the opening still has to be settled.
- **Reserve the trial in one step, for all callers that share the state.** Otherwise every waiting caller sees that the cooldown is over, and they all go in at once.
- **Try with the real operation.** A health page that goes around the failing route proves little. An answer from a cache or a stand-in proves nothing about recovery.
- **Put the retry outside the breaker, and let it stop on a refusal.** Then every attempt asks the breaker first. A loop that takes a refusal for a timeout burns its whole budget without one call. A breaker around the whole loop counts a group of attempts as one. When those attempts are what hurts the other side, it opens too late.
- **Let the traffic back in under the normal limits.** A good trial shows that the route can work again. It doesn't show that the route can take the whole backlog.
- **Build the way back into the breaker.** A flag that only a person can clear is a switch, not a breaker. You can add a manual switch for an operator who knows more, as long as the normal way back and its monitoring still work.
- **Use a failure rate only over enough calls.** One bad call out of one is 100%.

## Steps
Plan
1. Show why it needs a breaker: how long the faults last, how many calls come in meanwhile, and what each one holds.
2. List the answers of the route. Mark each one as "works", "can't serve", or "says nothing about the route".
3. Choose the limit, the cooldown and the trial. Take from the design what callers do with a refusal: put the work off, show less, or say no.
4. Decide how several processes behave. A breaker in each process is simpler. Then spread the trials in time, or put them under a common rate limit. One shared breaker allows one trial for all, but it is one more thing that has to be up.

Build
5. Translate the other side's errors in the adapter, before the breaker sees them.
6. Reserve the trial under a lock. Release it on every way out, also after a cancel.
7. Start the cooldown when the failure is known, not when the call began.
8. Record each opening with its reason and the earliest time for a trial. Count calls that were refused here apart from calls that were made.

Hand over
9. Tell the design engineer which route the breaker covers, what counts as a failure, and what callers get while it's open.

## Tests that prove it
- Reach the limit: the next call is refused, and the fake on the other side saw no new request.
- Send many valid "no" answers: it stays closed.
- End the cooldown and bring in several callers at once: exactly one request goes out. A simple way to test this is to call the breaker again from inside the trial.
- Let the trial fail: it opens again, and the new cooldown starts at that failure.
- Cancel the trial: the next caller can try again.
- Let a retry loop meet an open breaker: the work is put off, and no attempt is used up.
- Play a long outage and a slow recovery from start to end. Run this test again before you change or remove the breaker.

## What a break looks like
- An `except` around the call counts every error.
- The log says "timed out" for calls that never left.
- Nobody can say how many calls were refused here and how many were really made.
- It stays open although the other side is back. Often a trial never reported its result.
- It opens and closes all the time on a path with few calls. The rate is counted over too few of them.

## When to push back
- The path has little traffic. Show the calls per hour, and the worker time that an outage costs with timeouts and pacing alone.
- The design has one breaker for routes that fail separately. Show a period in which one failed and the other worked.
- The design doesn't say what people get while the breaker is open. They will notice it, so it's a promise that the architect and the owner have to settle.

## Watch for
- The trial uses normal capacity. It needs a connection and a place under the rate limit like any other call.
- A stand-in answer that is counted as a success, so the breaker closes while the route is still down.
- Retries that start together when the breaker closes. Spread them.

## Done when
- A list says which answers count as failures, and a test covers a valid "no"
- One trial at a time goes out, and every way out of a trial releases it
- Callers can tell "refused here" from "timed out", and the records keep them apart
- The outage and recovery test passes, and the backlog comes back under the normal limits

## Then open
- `cache/failure/timeouts.md` for the limit of each call inside the breaker
- `cache/failure/retries.md` for the loop outside it
- `cache/failure/rate_limiting.md` for the pace of the backlog after recovery
- `cache/failure/load_shedding.md` when your own part is the one that's overloaded
