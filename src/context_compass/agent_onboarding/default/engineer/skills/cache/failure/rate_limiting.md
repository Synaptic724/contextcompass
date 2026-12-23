# Rate limiting: coding version

Purpose
- Keep the work that starts inside a real allowance, across every sender that shares it

Use it when
- Someone else allows only so many calls, bytes or units in a period
- The design entry or the design ticket names a rate, a quota or a pace
- The other side answers "too many requests" (HTTP 429)
- A replay or a backlog could go out all at once
- Each caller of your own service may only use so much

## Don't use it when
- You want to limit how much is in progress. That's a concurrency limit, and a share of permits does it.
- You want to limit what it costs, and not how fast it goes: `cache/running/a_bill_that_grows.md`.
- There is one sender, and a fixed pace meets the quota and the deadlines. Send one item every so often. That needs no saved tokens and no coordination.
- More work arrives than the allowance lets through, for good. A limiter then only moves the problem into a line that keeps growing. Tell the architect.

## What it looks like in code
A gate stands in front of the call. It answers "start now" or "not yet". It never sends anything itself.

```python
import time
from threading import Lock
from typing import Callable


class TokenBucket:
    """One gate for one allowance. Everything that starts under this account asks it first."""

    def __init__(self, burst: float, per_second: float, clock: Callable[[], float] = time.monotonic) -> None:
        if burst <= 0 or per_second <= 0:
            raise ValueError("the burst and the refill rate must be positive")
        self._burst, self._per_second, self._clock = burst, per_second, clock
        self._tokens, self._filled_at = burst, clock()
        self._lock = Lock()

    def try_start(self, cost: float = 1.0) -> bool:
        if not 0 < cost <= self._burst:
            raise ValueError("a start with this cost could never go out")
        with self._lock:
            now = self._clock()
            self._tokens = min(self._burst, self._tokens + (now - self._filled_at) * self._per_second)
            self._filled_at = now
            if self._tokens < cost:
                return False
            self._tokens -= cost
            return True
```

With one sender, this is often all you need:

```python
def look_up_all(addresses: list[str], look_up: Callable[[str], None], every: float) -> None:
    """One sender at a fixed pace. The other side sees at most one start in each interval."""
    for address in addresses:
        look_up(address)
        time.sleep(every)
```

Match the mechanism to the limit that the other side really applies:

| Mechanism | What it lets through | Watch out |
| --- | --- | --- |
| Fixed pace | One start in each interval | A burst has to wait, even when the allowance is free |
| Fixed window | A number of starts in each calendar second | Two bursts can meet at the edge between two seconds |
| Sliding window | A number of starts in the latest second, at any moment | It has to remember more times |
| Token bucket | A saved burst, and then a steady rate | The burst and the refill add up. See the test below |

## Rules
- **Say which work is counted, over what time, and whose work shares the allowance.** Read it in the other side's contract. Look for separate limits for each route or recipient too. With the wrong unit or scope you go over the limit, or you waste part of it.
- **Every start that uses the allowance passes the same gate: first attempts, retries, replays and sends by hand.** The other side counts all of them. One path around the gate spends what the gate believes is still there.
- **Count all processes together.** A counter in one process knows only that process. Two processes with the full allowance each can send twice as much. Give each one a part, or let them share one gate. A part stands idle when its sender has nothing to do. A shared gate needs coordination and has to be up.
- **A rate limits what starts over time. A concurrency limit caps what is in progress. Neither replaces the other.** Ten workers with calls of two seconds start about five a second. With calls of a tenth of a second, the same ten start about a hundred.
- **Take from the allowance when the work starts.** That is what the other side counts, whatever comes of the call. A retry pays again.
- **Keep waiting work in durable storage, with its original due time.** If each new attempt gets a new due time, old work looks young, and nobody sees that it's late.
- **Check that waiting work is still wanted before it goes out.** After a long wait, it may be about something that has changed, or come too late to be useful. The design says what happens then.
- **Read "too many requests" for what it says.** This call was refused. It doesn't tell you whose counter was full. It doesn't settle an earlier call that went silent either. Wait at least as long as `Retry-After` says, and then pass the gate again.

## Steps
Plan
1. Read the contract. Write down the unit, the period, the scope and the burst that is allowed.
2. Find every place that starts work under the same account: jobs, retries, replays, other processes, people.
3. Compare the work that arrives with the allowance. Work out how long a backlog takes to drain, and whether that fits the latest useful time.
4. Choose the smallest mechanism that keeps the limit. Put in the plan who owns the gate, and what waits where.

Build
5. Put the gate right before the call, behind one function that every sender uses.
6. Let a refusal of your own gate look different from a refusal by the other side.
7. Take a permit for the work in progress as well, when calls can be slow.
8. Count what was started, put off, and refused by the other side, for each route. Record the age of the oldest work that is due.

Hand over
9. Tell the design engineer the allowance, its scope, the gate's owner, and where the waiting work is kept.

## Tests that prove it
- Count the starts at the fake on the other side, over every window of the real length. Run all senders and processes together.
- Start a replay of old work next to new work: the total stays inside the allowance.
- Let calls fail and repeat: every repeat has taken from the allowance.
- Close the gate: no call goes out, and the work is still there with its original due time.
- Let work wait past its latest useful time: it isn't sent, and the record says why.

```python
def most_in_any(window: float, starts: list[float]) -> int:
    return max(sum(first <= start < first + window for start in starts) for first in starts)


def test_a_bucket_of_8_with_8_a_second_starts_15_in_one_second() -> None:
    now = [0.0]
    bucket = TokenBucket(burst=8, per_second=8, clock=lambda: now[0])
    starts: list[float] = []
    for tick in range(32):
        now[0] = tick / 16
        while bucket.try_start():
            starts.append(now[0])
    assert most_in_any(1.0, starts) == 15
```

So a bucket with the numbers of the contract can break a limit of 8 in any second. Lower the burst, or the rate, until the count fits.

## What a break looks like
- The other side refuses calls, although every process is under its own limit.
- The number of workers is used as the rate limit.
- Retries or an admin screen call the client directly.
- The oldest due work looks young, because its due time moves with every attempt.
- The other side refuses calls around the turn of each second or minute.

## When to push back
- More work arrives than the allowance lets through. Show both numbers, and how fast the line grows: arrivals minus starts. A gate can't fix that.
- The design gives each process the full allowance. Show the count at the receiver with two processes.
- The contract doesn't say what is counted, or for whom. Ask before you build. A guess can be wrong in both directions.
- The design wants a shared limiter, but there is only one sender. Show that a fixed pace keeps the limit and the deadlines.

## Watch for
- The age that counts. Measure it from the original due time of the oldest work that is due and not finished. Include work that is claimed, put off or unknown. Count future work separately.
- An allowance that slow calls never reach. The number of workers is then the real limit.
- Limits for each caller of your service, or for each customer in a system that they share (`cache/access/many_customers_in_one_system.md`). They need a reliable way to know who is calling, and a rule for how long counters are kept.
- Two limits for the same thing. When there are fewer senders, or the contract changes, take one away.

## Done when
- One gate, or a split that adds up, covers every start under the allowance
- A count at the receiver proves it for any window of the real length, with all processes running
- Work that waits survives a restart and keeps its original due time

## Then open
- `cache/failure/retries.md` for the repeats that share this allowance
- `cache/failure/bulkheads.md` for the limit on work in progress
- `cache/failure/load_shedding.md` when you have to refuse work yourself
- `cache/concurrency/bounded_queues.md` for the line in front of the gate
