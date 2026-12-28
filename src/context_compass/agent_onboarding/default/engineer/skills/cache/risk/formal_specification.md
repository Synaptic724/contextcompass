# Formal specification: coding version

Purpose
- Write a model that is able to fail, read what it finds, and tie the checked design to the code that runs.

Use it when
- The design entry or the ticket names a checked property, a check record or a counterexample
- You build or change a step, a lock, a transaction or a retry that an expensive rule depends on
- You fix a race, or something that happens twice
- You find a writer that the model doesn't know
- The architect needs a design checked before it is agreed

## Don't use it when
- **One guard settles the rule for every writer:** a constraint at the write, one coarse lock, or one transaction that puts the writers in line. Build that. Write in a few sentences why it is enough, and attack it with competing requests.
- **The rule breaks inside a single request.** That is an ordinary failing test.
- **The question is speed, load or a spiral of retries.** Measure.
- **People don't agree yet on what the rule means.** Ask for examples first.
- **The unknown is what an outside service does.** Read its documentation, or try it.

## What it looks like in code
The pieces, whatever the language:
- **A model:** an immutable state, a start, and a function that yields every step that may come next. It lists what may happen. It isn't a program that does one thing after the other.
- **A search** over every reachable state, with a property that is able to fail.
- **One name for the property** in the model, in an assertion and in the check on the real data.
- **One guard where the effect happens.**
- **Tests that force an order,** with the trace in their docstring.

A voucher pays for one order. Two requests use it at the same time. This is the model of "read, then write", with its search:

```python
from collections import deque
from typing import Callable, Iterator, Optional

State = tuple[str, ...]  # one entry for each request: "start", "saw_unused", "redeemed" or "refused"
Step = tuple[str, State]


def used_at_most_once(s: State) -> bool:
    """The property. It counts redemptions, not the confirmations that we sent."""
    return s.count("redeemed") <= 1


def read_then_write(s: State) -> Iterator[Step]:
    """Every step that may come next. The code makes two calls, so the model has two steps."""
    for i, at in enumerate(s):
        if at == "start":
            seen = "refused" if "redeemed" in s else "saw_unused"
            yield f"{i} reads", s[:i] + (seen,) + s[i + 1:]
        elif at == "saw_unused":
            yield f"{i} writes", s[:i] + ("redeemed",) + s[i + 1:]


def check(start: State, steps: Callable[[State], Iterator[Step]],
          holds: Callable[[State], bool]) -> Optional[list[str]]:
    """Visit every reachable state, level by level. Return a shortest bad trace, or None."""
    traces: dict[State, list[str]] = {start: []}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        if not holds(s):
            return traces[s]
        for label, after in steps(s):
            if after not in traces:
                traces[after] = traces[s] + [label]
                queue.append(after)
    return None
```

The second candidate reads and writes in one step. The last two lines ask for witnesses: they claim that the good outcome never happens, and expect to be proved wrong.

```python
def one_step(s: State) -> Iterator[Step]:
    """Read and write as one step: a constraint at the write, or a transaction that keeps others out."""
    for i, at in enumerate(s):
        if at == "start":
            result = "refused" if "redeemed" in s else "redeemed"
            yield f"{i} is {result}", s[:i] + (result,) + s[i + 1:]


TWO = ("start", "start")
assert check(TWO, read_then_write, used_at_most_once) == ["0 reads", "1 reads", "0 writes", "1 writes"]
assert check(TWO, one_step, used_at_most_once) is None
assert check(TWO, one_step, lambda s: "redeemed" not in s) is not None  # witness: someone redeems
assert check(TWO, one_step, lambda s: "refused" not in s) is not None  # witness: someone is refused
```

How to read it:
- `None` means: no bad state in this model, with two requests. It doesn't mean more than that.
- The search visits states, not histories. A state that many orders lead to is visited once.
- It goes level by level, so the first bad trace is one of the shortest.
- A check is only as good as the combinations in it. A lock on the customer holds when one customer sends both requests. It fails in four steps when two customers share the code.

The guard in the real code sits at the write:

```python
import sqlite3


def redeem(db: sqlite3.Connection, voucher: str, order_id: str) -> bool:
    """Write the redemption. UNIQUE (voucher) decides, at the moment of the write."""
    try:
        with db:
            db.execute("INSERT INTO redemption (voucher, order_id) VALUES (?, ?)", (voucher, order_id))
    except sqlite3.IntegrityError:
        return False
    return True
```

A unique constraint fits "at most one row for each key". It doesn't fit times that overlap, eight bookings a day, or two vouchers for each customer. For overlap, a constraint can still do it: one on ranges, if the database has that, or a unique one, if every start is on a shared grid and each booking saves a row for every step that it covers. Otherwise, put the writers in line:
- Every writer locks the same parent record first, reads the rows that the rule counts, checks, and writes, all in one transaction. The parent has to cover the whole rule.
- Or the transaction runs at serializable isolation. The database then refuses an order that couldn't have happened one transaction at a time, or makes one writer try again.
- Read in your database's documentation what it really locks, and what it does when two writers conflict. Don't build on what you remember.

## Rules
1. **State the properties before the design, and let the owner fix what their words mean.**
   Why: whether touching times overlap is a business decision. Without it, you check your own reading of the rule. When a word is open, ask. Don't choose it in the code.
2. **Write a property over the real effect, never over a report of it.**
   Why: a message or a status flag can be right while the effect is wrong. Without it, one confirmation went out, two orders were paid, and the check is green.
3. **Where the code makes two calls, the model has two steps.**
   Why: something can come between two calls. Without it, the model can't show the race that the code has. One step is right only when nothing that comes between can matter, as inside one transaction that holds its lock from the read to the write.
4. **Every writer is in the model, or is named as a premise.**
   Why: the argument only covers the steps that it knows. Without it, an import breaks a rule that was "proved".
5. **The guard covers everything that the rule covers, and it acts at the moment of the effect.**
   Why: under a narrower lock, two requests pass each other without meeting. An earlier check is only true for the moment when it ran. Without it: the status says "not done yet", you send again, the first request was still on its way, and both take effect.
6. **Every check comes with a witness that the good outcomes can happen.**
   Why: a design that refuses everything breaks no rule. Without it, a step that you forgot makes the check pass.
7. **Keep every counterexample, and check each fix against all orders again.**
   Why: a fix often closes one order and leaves the next one open. Without it, the regression test is green and the same damage comes back another way.
8. **Only the owner of a promise may weaken it.**
   Why: a narrower property is a new promise to people. Without it, the check is green, and nobody decided that.
9. **Write down every assumption about what keeps running and what comes back, with the name of whoever can support it.**
   Why: a system that stops breaks no "never" rule, and keeps no "eventually" promise. Your own job can't bring an outside service back. Without it, "eventually" is an empty word.
10. **Say what kind of evidence a claim has: checked for these sizes, proved under these premises, or tested on these runs.**
    Why: each kind leaves something else open. Without it, somebody relies on a "verified" that covered two requests.
11. **Change the specification before the code.**
    Why: a stale model approves a design that the code has left. Without it, the next "is this safe?" gets a wrong yes.

For the model itself:
- **You write and run it,** as a small program, in TLA+ or in Alloy. The architect keeps the table of steps and the property. Ask before you change either.
- **Start with the smallest model that can fail:** two requests that want one thing. Then add requests, combinations and failures. States multiply: in the model above, each further request makes about four times as many.
- **Include what the surroundings do:** a lost reply, a late or a repeated message, a crash, a restart. What isn't in the model can never show up.
- **Break it on purpose.** Take the guard out, and see the check fail. A property that has never failed may not be able to.
- **Say whether you searched everything or sampled.** Random runs find a common bad order. They rarely hit a long, special one.
- **Say in the model that finishing is allowed.** TLC reports a state with no next step as a deadlock. Add a step that is possible only in the finished states and changes nothing. Turning the deadlock check off is quicker, but then a request that is really stuck goes unreported.
- **For "eventually", look for an endless loop that never gets there.** Weak fairness rules a loop out when the step is possible in all of its states and never taken. Strong fairness rules it out when the step is possible in at least one of them and never taken. A smaller loop that avoids those states can still be allowed.
- **Don't limit the outages with a counter** if the loop that worries you is a service that keeps going up and down. The counter removes that loop from the model.
- **Never write "first come, first served" as a fairness assumption.** That assumes it. It is a property, so check it.
- **For a proof, start from every state that the types allow,** not from the reachable ones. When a step breaks the invariant, ask whether that state can occur. If it can't, add the missing fact to the invariant. If it can, the design is wrong.

## Steps

**Plan**
1. Read the property, the check record and the kept traces. Look hardest at "Left out", the premises and "Open again when".
2. Search the code for every write to the data that the rule covers, and to the data that the rule depends on. Compare that list with the writers in the model.
3. Map each step of the model to the one operation in the code that makes it happen. Where the code needs more steps, such as a hold, a queue or a cache, say for each one which model step it is, or that the model can't see it. If it is neither, the model changes first.
4. Name the guard, its key, and why the key covers the whole rule.
5. List the traces to replay, and the check on the real data.

**Build**
1. Turn the trace into a test that forces its order. See it fail without the guard.
2. Put the guard at the write. See the test pass for the right reason: one request won, and the other one was refused.
3. Add the property as an assertion, or as a check that runs over the real data regularly. Keep its name.
4. If the model is a program, run its check in the build.
5. If the code forces a step that the model doesn't have, stop, and take it to the architect. The model changes first.

**Hand over**
- Where the guard sits, what it covers, and how every writer goes through it.
- Which traces are replayed, and where.
- A check record, if you ran a model: the version, the part, the properties, the witnesses, the scenarios, the sizes, the steps, the assumptions, what was left out, how the search ended, the result, and what opens it again.
- Premises that nobody has confirmed yet, with the name of whoever can.

## Tests that prove it

The property, as a check on the real table:

```python
def is_unused(db: sqlite3.Connection, voucher: str) -> bool:
    return db.execute("SELECT 1 FROM redemption WHERE voucher = ?", (voucher,)).fetchone() is None


def used_at_most_once(db: sqlite3.Connection) -> bool:
    """The property as a check on the real table, under the name that it has in the model."""
    twice = db.execute("SELECT voucher FROM redemption GROUP BY voucher HAVING count(*) > 1")
    return twice.fetchone() is None
```

The kept trace, replayed against the real code:

```python
def test_both_requests_read_before_either_writes() -> None:
    """Replays the kept trace: 0 reads, 1 reads, 0 writes, 1 writes."""
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE redemption (voucher TEXT UNIQUE, order_id TEXT)")
    assert is_unused(db, "SPRING")  # request 0
    assert is_unused(db, "SPRING")  # request 1
    assert redeem(db, "SPRING", "order 0") is True
    assert redeem(db, "SPRING", "order 1") is False
    assert used_at_most_once(db)
```

Take `UNIQUE` away, and this test fails. A test that finishes one request before the next one starts passes with and without the constraint, so it can't tell the two apart.

For a retry, the stand-in has to be able to keep a request waiting. One that answers at once can't show the failure:

```python
class SlowCarrier:
    """A stand-in that charges when the test says so, not when the request arrives."""

    def __init__(self) -> None:
        self.waiting: list[str] = []
        self.charged: list[str] = []

    def request_label(self, key: str) -> None:
        self.waiting.append(key)

    def process_next(self) -> None:
        key = self.waiting.pop(0)
        if key not in self.charged:
            self.charged.append(key)
```

Send the request, let the reply get lost, send it again, and only then process both. With one key for both tries there is one charge. With a new key for each try there are two. This tests your side. Whether the real carrier recognizes a key, and for how long, is a premise.

| Test | What it shows | What it leaves open |
| --- | --- | --- |
| The model check with witnesses | The design keeps the rule in every order, for these sizes | Larger sizes, and whether the code follows the design |
| The replay of a kept trace | The real code survives this one order | Every other order |
| Real competing requests through the installed routes | The guard works in the real setup. Compare both replies with what is stored: the last row alone can hide a false success | Rare orders that didn't come up |
| A failure before the commit | Nothing is left half done | What happens when only the reply gets lost |
| The property over the real data | The rule holds in what is stored now | Whether it can break tomorrow |
| A stand-in that is late, loses replies or changes the order | Your retry doesn't double the effect, if the service behaves like the stand-in | What the service really does |

## What a break looks like
- `if is_unused(...)` and then a write, with no constraint, and no transaction that keeps other writers out in between.
- A lock on the customer, the session or the page, while the rule covers something that several of them share.
- A lock that lives in one process, while a second process or a job writes the same data.
- A second place that writes the table: an import, an admin action, a script.
- A retry with a new key for each try, or a retry after "status: not done yet".
- A refusal that the caller can't tell from a success.
- A test that is named after a race, and runs its calls one after the other.
- A hold that has no end, or an expiry job that nothing starts.
- A property in the model that has no counterpart in the code, or has other words there.
- Behavior in the code that the model doesn't mention.

## When to push back
Bring the proof to the architect, not only the doubt.

| What you found | What to bring |
| --- | --- |
| One step in the model is two in the code or in the database | The two operations, and a trace with another request between them |
| A writer that the model doesn't have | The place in the code, and a trace with that writer in it |
| A premise about an outside service is wrong | Its documentation, or a run against it |
| The property forbids something that is fine | The trace, and the question for the owner |
| The trace can't happen in reality | Evidence that the surroundings never do that |
| One constraint or one coarse lock would settle the rule | The short argument with its premises. Then nobody needs the model |
| The guard makes unrelated work wait | A measurement on the real path |

Until it is settled, don't touch the property, don't merge steps, and don't leave an event out.

## Watch for
- **Making the check pass.** Weakening the property, merging two steps, dropping a failure and adding a limit that hides a loop all give a clean result. None of them makes the design better. After each edit of the model, say which of these you did, if any.
- **A rule that only counts.** "At most one" stays true when a late message replaces the right holder with the wrong one. Check who holds it too.
- **One side of the edge.** Check a case that has to be refused, and a near one that has to be allowed. A guard that forbids too much passes every check for doubles.
- **A replay that is reported as a proof.** It shows one order. The model covers the others, and only for the design.

## Done when
- Every kept trace runs as a test with a forced order, and each one failed before the guard was there.
- Every writer goes through the guard, or is named as a premise. The list comes from a search of the code.
- The property has the same name and the same meaning in the model, the code and the data check.
- Every check has its witnesses and its record.
- Every step of the code can be told in the words of the model.
- What isn't shown is written down.

## Then open
- `subjects/rules_that_must_never_break.md`: when one guard is enough
- `cache/failure/idempotency_keys.md`: when a request can be sent twice
- `cache/failure/retries.md`: when you decide whether and how to try again
- `cache/failure/transactional_outbox.md`: when recording and delivering are two steps
- `cache/construction/test_driven.md`: when a failing trace should drive the code
- `cache/risk/which_one_fits_critical_correctness.md`: when you doubt that a model is the right evidence
