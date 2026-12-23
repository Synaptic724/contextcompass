# Microservices: coding version

Purpose
- Build a service that ships alone, works beside older versions, and stays right when replies get lost and messages repeat.

Use it when
- The design entry or the design ticket says that the part is a service of its own, or that it calls one.
- You change a contract, an event or stored data that another version still uses.
- Your code calls another service of the system over the network, and the reply can get lost.
- You write code that handles events from another service.

## Don't use it when

- **The call stays inside one service.** A plain function call needs no key, no retry and no event.
- **One piece of work can wait, in the same service.** Save it in a work table together with the change, and let one worker do it.
- **The design says "one application".** Then open `cache/deployment/modular_monolith.md`. Don't let two modules talk over the network, just in case one becomes a service.

## What it looks like in code

**A remote call has three results,** and the third one is "unknown".

```python
from dataclasses import dataclass
from time import monotonic
from typing import Callable, Union


@dataclass(frozen=True)
class Accepted:
    pickup: str


@dataclass(frozen=True)
class Refused:
    reason: str


@dataclass(frozen=True)
class Unknown:
    key: str


Outcome = Union[Accepted, Refused, Unknown]
Send = Callable[[dict[str, str], float], dict[str, str]]


def book_pickup(send: Send, key: str, parcel: str, window: str, deadline: float) -> Outcome:
    """Ask Pickups for one pickup. A repeat passes the same key and the same inputs."""
    left = deadline - monotonic()
    if left <= 0:
        return Unknown(key)  # an earlier send with this key may have worked
    try:
        body = send({"key": key, "parcel": parcel, "window": window}, left)
    except (TimeoutError, ConnectionError):
        return Unknown(key)
    if "pickup" in body:
        return Accepted(body["pickup"])
    if "refused" in body:
        return Refused(body["refused"])
    return Unknown(key)  # such as an error page from a gateway: Pickups didn't answer
```

- **Only the service's own answer counts.** Everything else is unknown.
- **On "unknown", keep the key.** Ask the service what happened, or repeat with the same key while the contract allows it. Show "We're checking", not "Failed".
- **Pass on the time that is left.** A fresh limit for each call outlives the caller who is waiting. Add up the steps, and run reads side by side when they don't need each other.

**Inside the service, one transaction,** in this order:
1. Check who asks, and whether they may do this.
2. Claim the key, with a unique constraint on it. A lookup alone lets two copies of one request through. If the key is taken, read its receipt, which is the saved result. Same inputs: return it. Other inputs: report a conflict.
3. Check the rule in the write itself, or with a database constraint.
4. Save the change, the receipt and the event. Commit.
5. Reply. A separate worker, the relay, sends the event afterward.

Save a refusal too, if the contract promises the same answer to a repeat. Otherwise roll back, so that the key is free again.

**The inquiry belongs to the operation.** Build both together. It takes the original key, checks the caller again, reads the service's main record, and answers "accepted", "refused" or "still open".

**A consumer saves the event ID together with its effect.** The table of the event IDs that it has handled is its inbox.

```python
from sqlite3 import Connection

SAVE = """INSERT INTO notices VALUES (?, ?, ?) ON CONFLICT(pickup) DO UPDATE
    SET revision = excluded.revision, due = excluded.due WHERE excluded.revision > notices.revision"""


def apply(db: Connection, event_id: str, pickup: str, revision: int, due: bool) -> str:
    with db:  # acknowledge the message only after this block has committed
        new = db.execute("INSERT OR IGNORE INTO inbox VALUES (?)", (event_id,))
        if new.rowcount == 0:
            return "duplicate"
        changed = db.execute(SAVE, (pickup, revision, due))
        return "applied" if changed.rowcount else "stale"
```

Check the sender and the version of the form before this. When the same event ID arrives with other content, stop and ask the team that sends it. Don't pick one of the two.

**A new field stays optional for the reader,** because older events are still on their way.

```python
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class PickupChanged:
    event_id: str
    pickup: str
    revision: int
    depot_label: Optional[str]  # new in version 2, so older events in the queue lack it


def read(raw: dict[str, str]) -> PickupChanged:
    return PickupChanged(raw["event_id"], raw["pickup"], int(raw["revision"]), raw.get("depot_label"))
```

**One request that needs two services is a saga.** Each service commits its own step, and a later step settles an earlier one when the rest fails.
- Save which step was reached, so that a restart can go on.
- A step that settles another one, such as a refund, has a key of its own.
- Check a deadline where you commit, not where you read. A hold that became a booking stays a booking, even when the reply arrives after the deadline.
- Before you undo something, ask both services what really happened. A clock isn't proof.

## Rules

The architect has the same rules, in the same words.

1. **Each service can be deployed alone, beside the versions that are already running.**
   - Why: this is what the extra cost pays for. In every rollout, old and new copies run side by side, and callers update when they are ready.
   - What breaks: a request field that is suddenly required, or a reader that understands only the new form. From then on, two services ship together.
2. **Each service owns its data. No other service reads or writes its tables.**
   - Why: you can't warn a reader that you don't know about.
   - What breaks: a report joins your tables, and your next column change breaks it. Or one migration changes the tables of two services, and ties their releases together.
3. **No rule that must hold at once spans two services.**
   - Why: two local commits can't succeed or fail as one.
   - What breaks: the van is held and the driver isn't. Or you check in one service and write in the other, and another request gets in between.
4. **A lost reply means "unknown", not "failed".**
   - Why: the other side may have committed just before the connection dropped. Your time limit doesn't undo its commit.
   - What breaks: the page says "failed, try again", and the customer books a second pickup.
5. **One intention keeps one key, through every repeat.**
   - Why: the key is how the service recognizes a repeat, together with the caller and the operation. Each attempt can still have its own trace ID.
   - What breaks: a key that is made inside the retry loop. Each attempt then counts as a new intention. A rule against overlaps doesn't catch a second pickup on another day.
6. **The change, its receipt and its event commit together.**
   - Why: separate commits leave gaps.
   - What breaks: the receipt first, then a crash: the key is taken, and there is no result. The change first, then a crash: a pickup exists that no repeat can find.
7. **An event can arrive twice, late or out of order, and the consumer still gets it right.**
   - Why: the relay can send an event and stop before it notes that. Then it sends the event again.
   - What breaks: you acknowledge first, and a crash loses the event. Or you save the event ID in a separate step, and a crash leaves one without the other.
8. **An old contract stays until its last caller and its last piece of old work are gone.**
   - Why: old work outlives old programs. Events wait in queues, links sit in emails, and requests still have no answer.
   - What breaks: the old form goes on the day of the last deployment, and nobody can read yesterday's events.
9. **Services decide. Brokers and gateways only carry.**
   - Why: a decision belongs beside the data that it depends on.
   - What breaks: a gateway's error page is read as a refusal. A broker's "received" is read as "done".
10. **The service that owns the data checks permission for every operation. A valid service identity isn't enough.**
    - Why: the identity says who calls. It doesn't say that they may cancel this pickup.
    - What breaks: every program on the network can change every record. Or a request key is treated as a permission to see the result.
11. **One layer retries each dependency, within the caller's deadline.**
    - Why: retries multiply. Three layers with three attempts each send 27 calls for one request.
    - What breaks: a service that is just coming back is flooded again. Or a caller with 80 ms left starts a call with a fresh limit of 170 ms, and nobody waits for the result.
12. **Every service has a named operator who can recover it.** The operator is a person or an outside team that the owner names. An agent can't be one, because it loses its memory.
    - Why: stuck work stays stuck until someone may act on it.
    - What breaks: every health check is green, while events sit unread and the customers' messages are late.

## Steps

Plan
1. Check that the change can ship alone. Go through all four pairs:

| Caller | Service | What it has to show |
| --- | --- | --- |
| Old | Old | Today's contract works, and a repeat from before still gets its result |
| Old | New | The service may ship first |
| New | Old | The caller survives the rollout, and a step back |
| New | New | The new behavior works, and old records still resolve |

2. List the old work that is still open: waiting events, requests without an answer, saved links, and jobs from an older version.
3. For each remote call, write down the time limit, what people see on "unknown", and the one layer that retries.
4. Cut a change of the contract into three releases. Expand: both forms work. Migrate: the callers move over. Contract: the old form goes, once nothing uses it.

Build
1. Teach every reader the new form before anything writes it.
2. Write the operation in the order above, and the consumer for the oldest event that can still arrive.
3. Give one kind of work its own limit where it could starve another. Keep the inquiry working under load.
4. When a copy shuts down, let it refuse new work itself, also on connections that are still open. It finishes what it has accepted. Check the new copy over the route that real callers use. A health page can answer while the service can't decide anything.
5. Build the alert on overdue work from two lists: what the owning service says is due, and what you have done. Your own list can't show an event that never arrived. When one list can't be read, report that, and not "zero late".
6. Log the event ID and the reference of the record, so that one intention can be followed through all its attempts. Keep personal data and secrets out of the log.

Hand over
1. Write the release record: both versions, the first small share of traffic (a canary), what you check there, when you stop, and how you go back. Stop when a repeat gets another result, a rule breaks, someone gets access who shouldn't, or an event can't be read.
2. Tell the design engineer what changed: contracts, supported versions, events, accounts, and who can recover the service.
3. Say what your tests can't show, such as which versions really run in production.

## Tests that prove it

| Test | What it catches |
| --- | --- |
| The old caller against the new service, and the new caller against the old one. Include a repeat, a changed input and a known refusal, not only the fields | A release that isn't independent |
| A request that was saved before the release, repeated after it with an empty cache | Receipts that didn't survive |
| The same key with other inputs, and a key exactly at the end of its life | A repeat that acts again |
| Two writers at once, in two copies of the service, on the real database | A lock that works only inside one process |
| A crash after the writes and before the commit | A receipt or an event without its change |
| A reply that gets lost after the commit. The inquiry has to find the result | "Failed" where it should say "unknown" |
| The same event twice, an older one late, and one from the oldest supported version | A consumer that repeats, goes backward or can't read |
| The service's own account on another service's table. It has to be denied | Data that isn't private |
| One copy that shuts down under traffic | Lost requests, and callers that still use the old address |
| All retries on, with one slow dependency | Load that multiplies |
| A few critical paths over the real route, with real login and real rights | Routing, rights and wiring that contract tests don't see |

## What a break looks like

- A timeout handler that returns "failed", or that makes a new key.
- Receipts that live only in a cache. A restart empties it, and an old repeat counts as new.
- An inquiry that reads from a lagging copy, finds nothing, and says "doesn't exist".
- A join, a report or a script on another service's tables.
- A parser that rejects unknown fields, or a list of states without a branch for a new one.
- An event with its old name and a new meaning.
- Retry loops in the client, in the gateway and in the service.
- A replay under a new event ID.
- Release notes that say "deploy these two together".

**When a result is missing,** follow the chain, and repair the first broken link:
1. The owning service: did it happen, and was the event saved?
2. The broker: was the event delivered, or is it parked?
3. Your inbox and your work table: was it applied?
4. Your log of attempts: was it sent?
5. The provider: did it accept?

Then replay with the original event ID and the original key. First look at the inbox and the log of attempts, so that you don't do again what was already done.

## When to push back

Bring proof, and say what you would change.

- **A rule spans two services.** Show two requests in the order that breaks it.
- **Routine changes need two releases.** List the last ones. Propose to merge the two services, or to move the boundary.
- **The contract is silent.** It doesn't say what a lost reply means, how long a repeat is accepted, or whether an event carries the full state or only the change. Show the case that you can't build.
- **A provider can't recognize a repeat, and can't say what happened.** No code can promise "exactly once" then. The owner has to choose between a possible second message and a possible gap.
- **The time limit can't hold.** Add up the measured steps.
- **The old version can't read the new data.** Then there is no way back. Propose to expand first.
- **A smaller move would do.** Show the measurement with a worker process from the same release.
- **The fast way is to write another service's data.** Don't build it. Name the rule that it breaks, and ask for a decision.

## Watch for

- **Only the service that could have saved it can settle an unknown result.** An empty cache proves nothing. Neither does an inquiry while the first request may still be running.
- **A refusal at the gate counts for one attempt.** An earlier attempt with the same key may have worked.
- **Three clocks run separately:** the caller's deadline, the life of the key, and the business deadline, such as the end of a hold. The life of a key starts when it is issued, and repeats don't extend it.
- **What your service chose isn't an input.** Save the chosen van in the receipt. A repeat gets the same van, even if you would pick another one now.
- **Full state, or only the change?** With the full state, the newest revision wins. With only the change, wait for a missing one within a limit, or fetch the current state. A consumer that has to react to every event can't skip any.
- **A new field is safe only for callers that ignore it.** Test the real caller.
- **Some errors don't deserve a retry.** Invalid input and missing rights need a correction. Spread the waits between retries, so that callers don't all come back at the same moment.
- **A check before a send leaves a gap.** The pickup can be canceled in between. A key doesn't close this gap. Let the link in the message show the current state.
- **A page that asks several services can get half an answer.** Say which part is missing.
- **Equal counts prove little.** Compare by key and by state.
- **A canary that saw no repeat and no old event proves little too.**
- **Going back changes only the program.** Saved data, sent messages and payments stay. When the old version can't read the current data, pause and repair forward.
- **A read-only copy lags.** Never promise something from it. Ask the service that owns the data at the moment of the write.

## Done when

- The change can ship while every other service stays on its version.
- All four pairs pass, with a repeat and an old event among the tests.
- Every remote call has a time limit, a result for "unknown" and one layer that retries.
- A forced crash left no change without its receipt and its event.
- Your account reaches no other service's tables, and no other account reaches yours.
- The alert fires on overdue work, and a replay was tried once.
- The release record says when to stop and how to go back.

## Then open

- `cache/failure/idempotency_keys.md` for keys, receipts and their life.
- `cache/failure/transactional_outbox.md` to save events and deliver them.
- `cache/failure/timeouts.md` and `cache/failure/retries.md` for every remote call.
- `cache/failure/circuit_breakers.md`, `cache/failure/bulkheads.md` and `cache/failure/load_shedding.md` when a slow neighbor can take your service down.
- `cache/failure/orchestrated_sagas.md` or `cache/failure/choreographed_sagas.md` when one request needs several services.
- `cache/failure/dead_letters.md` for events that can't be processed.
- `cache/contracts/api_design.md` when you change the contract.
- `cache/data/schema_evolution.md` when stored data changes while two versions run.
