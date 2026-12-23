# Retries with backoff and jitter: coding version

Purpose
- Repeat work only where a repeat is safe and can help, without making the failure worse

Use it when
- A call failed or went silent, and another attempt at the same work could succeed
- The design entry or the design ticket asks for retries, or names who owns them
- A client, a proxy, a queue or a job runner on your path has a setting that repeats requests
- Work has to get past a short fault without a person starting it again

## Don't use it when
- The refusal is permanent, such as an address that doesn't exist. It will be refused again. So is a language model's refusal, and that one comes back as a success (`cache/language_models/a_language_model_inside.md`).
- A scheduled job already makes one safe attempt in each run, and the next run is soon enough. That is the plain way for work that can wait.
- An earlier attempt may have worked, and you can't make a repeat safe. Keep the work as "unknown" and ask the other side.
- Repeats recover little, or they finish after the work has stopped being useful.
- The other side can report the final result later, with less traffic.

Two smaller versions are often enough:
- Someone waits for a read. Repeat it once, inside the time limit.
- A cheap read fails now and then, and you have evidence that callers don't compete for the same thing. Repeat it at once, without a wait.

## What it looks like in code
One owner holds the policy. The client below it makes one bounded request for each call. The work is saved as "attempting" before each request, and with its outcome afterward. So a restart goes on where the last run stopped. If the work still says "attempting", that attempt counts as silence.

```python
from dataclasses import dataclass
from enum import Enum

MAX_ATTEMPTS = 3  # only an example, step 4 says how to choose it


class Reply(Enum):
    ACCEPTED = "accepted"
    REFUSED_FOR_NOW = "refused for now"  # the contract says that nothing happened
    REFUSED_FOR_GOOD = "refused for good"
    SILENCE = "silence"  # it may have happened


@dataclass
class Pickup:
    """Saved before and after each attempt. The key never changes."""

    key: str
    useful_until: float
    repeat_safe: bool  # the courier prevents a second effect for the same key
    attempts: int = 0
    maybe_done: bool = False
    state: str = "due"  # "attempting" while a request is out
    next_at: float = 0.0


def after_attempt(pickup: Pickup, reply: Reply, now: float, wait: float) -> None:
    pickup.attempts += 1
    if reply is Reply.ACCEPTED:
        pickup.state = "accepted"
        return
    pickup.maybe_done = pickup.maybe_done or reply is Reply.SILENCE
    pickup.next_at = now + wait
    can_help = reply is not Reply.REFUSED_FOR_GOOD
    is_safe = pickup.repeat_safe or not pickup.maybe_done
    in_time = pickup.attempts < MAX_ATTEMPTS and pickup.next_at < pickup.useful_until
    if can_help and is_safe and in_time:
        pickup.state = "due"
    else:
        pickup.state = "unknown" if pickup.maybe_done else f"stopped: {reply.value}"
```

The wait is a saved time, not a sleep. The worker gives its connection back and takes other work.

```python
import random
from typing import Callable

BASE, CEILING = 0.5, 30.0


def wait_before(repeat: int, asked: float = 0.0, draw: Callable[[], float] = random.random) -> float:
    """Any time from zero to the allowance, on top of the wait that the other side asked for."""
    allowance = min(CEILING, BASE * 2**repeat)  # repeat 0 is the first repeat
    return asked + allowance * draw()
```

Other kinds of jitter keep a minimum wait, or build on the last wait. The kind is your choice, as long as the deadlines still hold.

| What came back | What to do |
| --- | --- |
| A refusal that the contract calls temporary, before any effect | Save the next time, with backoff and jitter |
| A permanent refusal | Stop. Record the reason. Give it to a person, if the design says so |
| "Wait this long", such as `Retry-After` with seconds or a date | Don't go earlier. If the wait doesn't fit in the budget, leave the work for a later run |
| Silence after the request may have left | Record "unknown", and ask about the original request. Repeat only if the receiver prevents a second effect. Or prove that nothing happened and nothing can still arrive, and that nobody else can submit |
| No attempts left, or no longer useful | Stop. Record the last result, or keep "unknown" in view until someone settles it |

## Rules
- **Decide whether another attempt is safe before you decide how long to wait.** Waiting doesn't make a repeat safe. Without this check, silence after a send becomes a second parcel or a second refund. In HTTP, GET, PUT and DELETE are meant to be repeatable. Repeat a POST only when its own contract allows it, or when you can detect that the first one was never applied.
- **Give repeats one owner, a finite number of attempts and an overall deadline.** Repeats multiply. Three layers that each try twice turn one send into eight requests. One owner with three attempts never makes more than three.
- **Keep one saved identity for every attempt.** A repeat is the same work. A key made inside the loop turns each attempt into new work that nobody recognizes.
- **A later refusal does not settle an earlier attempt whose result is unknown.** The first request may have worked before the second was refused. If you record "refused", a pickup that exists disappears from view.
- **Save the outcome before you plan the next attempt.** Otherwise a crash during the wait forgets the count and starts again at one.
- **Give back the worker and the connection while background work waits.** Sleeping work holds what fresh work needs.
- **Start an attempt only when its whole time limit fits in the time that is left.** Otherwise you turn work that you could have put off into an unknown.
- **Spread the waits.** Backoff makes each wait longer, up to a ceiling. Jitter varies it, so callers that failed together don't come back together. When the other side gives everyone the same wait, add a small spread on top of it, if the budget allows. Give jobs that run on a schedule a fixed offset for each host. That spreads them too, and the load looks the same each time.
- **Cap repeats across all the work, as well as for each item.** This cap is called a retry budget. Without it, a pile of old failures crowds out fresh work. Give first attempts a budget of their own.
- **Send every attempt through the other gates too.** A rate limit, a full share or an open breaker can put an attempt off. None of them turns an unknown into a failure.

## Steps
Plan
1. Read the other side's contract. Which refusals come before any effect? Does it recognize a repeat, and for how long? Can you ask about an earlier request?
2. Look for repeats that exist already, in the client, the proxy, the queue and the job runner. Multiply them to get the worst case.
3. Take the one owner from the design. If it names none, ask the architect. Switch the others off, or lower them to one attempt.
4. Put the table of answers and actions in the plan, with the number of attempts, the waits, the deadline and the latest useful time. For saved work, choose the attempts and the waits so that they last until the latest useful time. If the work never gets too old, they have to outlast a long outage. Otherwise it stops while it's still useful.

Build
5. Save the work with its key before the first attempt, and "attempting" before each request.
6. Keep "put off", "stopped" and "unknown" apart in the saved state.
7. Count first attempts and repeats separately. Count how many repeats recovered something.

Hand over
8. Tell the design engineer who owns the repeats on this path, how many requests one item can cause at most, and what is left behind when the attempts are spent.

## Tests that prove it
- Lose the reply to work that can't be repeated safely: one request, and the state is "unknown".
- Lose the first reply to work that can be repeated: every request carries the same key, and the receiver has one effect.
- Ask for a wait that doesn't fit: no attempt now, and the work is still there for a later run.
- Stop the process during a wait: the next run knows the count, the key and the next time.
- Stop the process while a request is out: the next run counts it as silence, and work that can't be repeated safely isn't sent again.
- Take the other side down completely, and count the requests that arrive there for one item. The number is at most the owner's maximum, never a multiple of it.
- Let many old items fail, and add fresh work: the fresh work still gets its first attempt.

```python
def test_a_refusal_after_silence_stays_unknown() -> None:
    pickup = Pickup(key="pickup 7", useful_until=3600.0, repeat_safe=True)
    after_attempt(pickup, Reply.SILENCE, now=0.0, wait=2.0)
    assert (pickup.state, pickup.next_at) == ("due", 2.0)
    after_attempt(pickup, Reply.REFUSED_FOR_GOOD, now=2.0, wait=4.0)
    assert pickup.state == "unknown"


def test_silence_stops_work_that_cannot_be_repeated() -> None:
    pickup = Pickup(key="pickup 8", useful_until=3600.0, repeat_safe=False)
    after_attempt(pickup, Reply.SILENCE, now=0.0, wait=2.0)
    assert (pickup.attempts, pickup.state) == (1, "unknown")
```

## What a break looks like
- A retry loop around a client that also repeats requests.
- A new key, a new refund or a new order number is made while a timeout is being handled.
- One `except` that treats every error the same, so permanent refusals are repeated too.
- `sleep` inside a worker that holds a connection.
- The number of attempts lives only in memory.
- The other side sees waves of requests at even distances. The waits have no jitter.

## When to push back
- The design asks for a retry, but the other side can't recognize a repeat. Show its contract, and a test in which one lost reply leads to two effects.
- Another layer repeats as well, and you can't switch it off. Show how many requests arrived at the receiver for one item.
- The wait that the other side asks for never fits in the time that the design allows. Show both numbers.
- Repeats don't help. Show first attempts, repeats, and how many repeats recovered something during a real fault. Offer the scheduled job.

## Watch for
- More attempts, but no more useful results. The repeats have become part of the problem.
- A later run that starts from nothing. Only its short time budget is new. The key, the attempts already used, the backoff and the latest useful time carry over.
- A proxy that repeats requests on its own. It must never do that with requests that aren't repeatable.
- A change of the retry policy while uncertain writes are open. Settle those first.

## Done when
- One place decides about repeats, and the highest number of requests for one item is known and tested
- Every attempt carries the same saved identity, also after a restart
- No path records "failed" or "refused" while an earlier attempt is still unknown

## Then open
- `cache/failure/timeouts.md` for the limit of each attempt
- `cache/failure/idempotency_keys.md` to make a repeat safe
- `cache/failure/circuit_breakers.md` when a fault lasts and calls keep coming
- `cache/failure/rate_limiting.md` when repeats share an allowance
- `cache/running/a_bill_that_grows.md` when each repeat costs money
- `cache/failure/dead_letters.md` for work whose attempts are spent
