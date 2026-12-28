# What happens when it fails: coding version

Purpose
- Build calls and message handlers so that a slow, lost, repeated or late answer never does the work twice, loses it, or reports something untrue.

Use it when
- Your code calls something that can be slow, silent or down.
- A call timed out, and you're about to send it again.
- Messages or callbacks come in that can be repeated, late or out of order.
- Saving a change has to start work in another system.

Don't use it when
- Everything that changes is in one store, and the caller can't lose the answer. One transaction is enough.
- A repeat changes nothing. It sets the same value again, sends nothing and moves no money. Set a time limit, and skip the key.
- The work can wait for the next run of a scheduled job. Skip the retry loop, and make one safe attempt in each run. The rest still holds.

What it looks like in code
- Sending: one short transaction saves the change, the owed work and its key (a transactional outbox). The key is an ID that marks every repeat as the same request (an idempotency key). After the commit, a worker makes the call. Another transaction saves what is known.

| You saw | You know | What you do |
| --- | --- | --- |
| It provably never left, or your own limiter stopped it | Not sent | Try later |
| A refusal that by contract comes before any effect | This attempt did nothing | Try later, with growing waits (backoff) and a random part (jitter). A wait that they ask for is the minimum |
| A refusal that won't change, such as a wrong address | It can't work | Stop. Save the reason where a person sees it |
| Silence after it may have left | Unknown | Show the design's words for it, never "failed". Use the list below |
| "Accepted" | They have it. It may not be done | Save "accepted". Save "done" only when they say so |

A refusal is only about its own attempt. An earlier unknown attempt stays unknown.

When it's unknown, stop at the first line that's true:
1. A lookup says "done" or "in progress". Save that, and don't send.
2. The receiver recognizes your key for this operation, still remembers it, and treats two requests at once as one. Send the same key with the same content.
3. A lookup says "not found", the first request can't still arrive, and only one sender can send. Send it. "Not found" alone isn't enough: two workers can both find nothing, and both send.
4. None of these. Leave it unknown, and give it to the person that the design names.

The sending side. `limit` is at most what is left of the budget. `charge` returns "accepted", "refused" or "not sent":

```python
import sqlite3
from typing import Callable

def charge_once(db: sqlite3.Connection, key: str, limit: float, charge: Callable[[str, float], str]) -> None:
    """One row for each attempt. It starts as "unknown", so a crash or a lost reply leaves the truth."""
    with db:
        attempt = db.execute("INSERT INTO attempt (key, state) VALUES (?, 'unknown')", (key,)).lastrowid
    try:
        state = charge(key, limit)
    except TimeoutError:
        return
    with db:
        db.execute("UPDATE attempt SET state = ? WHERE id = ?", (state, attempt))
```

The receiving side, for a message that can come twice (an idempotent receiver):

```python
import sqlite3

def on_delivered(db: sqlite3.Connection, message_id: str, parcel: str) -> None:
    """Save the receipt and the effect together. A repeat then does nothing."""
    with db:
        receipt = db.execute("INSERT INTO receipt VALUES (?) ON CONFLICT DO NOTHING", (message_id,))
        if receipt.rowcount == 1:
            db.execute("INSERT INTO email_due (parcel) VALUES (?)", (parcel,))
```

For a message that can come late, compare versions in the same write: `UPDATE parcel SET status = ?, version = ? WHERE id = ? AND version < ?`. That keeps the latest state and skips steps. If every step counts, hold the later ones until the gap is filled.

Rules

When there's an architect, that role has these in the same words:
- **Every remote call has a time limit, inside one budget for the whole operation.** Background jobs too. Without a limit, waiting calls end up holding every worker.
- **A lost reply means unknown, not failed.** The other side may have done the work, or may still do it. Only a request that provably never left counts as not sent.
- **One place retries an operation, up to a limit.** Layers multiply: three layers that each try twice make eight attempts.
- **Repeat only when a repeat can't do the work twice.** Either the receiver is known to recognize the same key. Or the first attempt did nothing, can't still arrive, and nobody else is sending.
- **Save a change and the work that it owes in one transaction.** Do the work after that. A crash between two saves loses the work, or starts work for a change that was never saved.
- **When a record changes, taking back what was set up outside for it, such as a payment link, is owed work.** "Canceled here" isn't "closed there" yet.
- **A late answer never overwrites a newer one.** Messages and stopped workers come back in any order. A message is a reason to act, not the current state. Ask the part that owns the fact, or compare versions in the same write.
- **Promised work stays visible until it is settled.** Work that came too late to be useful is closed with a reason. Under pressure, refuse new work, not promised work.
- **Undo with a new change, never by putting the old value back.** Others have used or changed it since.
- **What can't be read goes to its own place, with an alert and someone to look at it.** A request that can be read but is wrong gets a normal refusal instead.
- **Numbers inside the budget belong to the developer. Promises belong to the design.** Time limits, polling and worker counts can change while every promise holds. What unknown means, which part owns a rule, what people see and whether owed work survives a restart change only with the design.

For the code:
- **One key for one intention.** Make it and save it before the first attempt. A new key in the loop makes every attempt a new order. The same key with other content is a conflict, so refuse it.
- **Acknowledge a message after its receipt and effect are saved.** Acknowledge first, and a crash loses it. Save the two apart, and a crash does the work twice or never.
- **Match a reply by the request, not by the person.** One customer can have two requests open.
- **Hold no transaction during a call, and no worker between attempts.** Save the next time to try. Others need the room.
- **Save what was set up outside with the version that it belongs to.** A late result for an old version is only taken back. Otherwise the old link replaces the new one.

Steps
1. Plan: list every call that leaves the process, and every message that comes in.
2. Read in the design who knows the outcome, who retries, what people see and what is owed. If it isn't there, ask the architect. Don't choose it yourself.
3. Read the other side's contract for keys, lookups and what "accepted" means.
4. Look for retries in the client, the proxy and the job runner. Keep one, and switch off the rest.
5. Build: start with the two lost-reply tests.
6. Hand over: say which promises of the other side you checked, and which you assumed. Name the alert for late work.

Tests that prove it
- Lose the request on the way in. Then lose the reply after the work was done. Your code sees the same silence. Read the other side's own records: no effect, then one. Repeat with the same key: one effect each.
- Stop the worker between the call and the save. Start it again: still one effect.
- Deliver a message twice, and then an older one: nothing changes.
- Change a record while its link is still being made. The late link gets taken back.
- Run two workers on one item, against the real store. A fake can't show this race.
- Lose a reply on purpose in a contract test with the provider. A fake only proves your side.
- Block every slow call: what has to go on still finishes in time.
- Stall the worker without stopping it: the alert on the oldest open work goes off.

What a break looks like
- `except TimeoutError` that saves "failed", or sends again with a new key
- A remote call next to `commit()`, with nothing saved that a restart can find
- "Seen it before?", then the work, then the receipt, as separate steps
- `except Exception: pass`, or a log line as the only trace of a message

When to push back
- The design says "retry" or "exactly once", but the other side neither recognizes keys nor answers lookups. Bring its contract, and a test that loses the reply after the work was done.
- The budget is shorter than the call normally takes. Bring the time in which 99 of 100 calls finish, new connections included.
- A saved row and a scheduled job pass the same failure tests as the broker or the coordinator in the design.

Watch for
- **A time limit that doesn't cover the whole call.** Some start over with every byte. Some leave out the wait for a connection.
- **Work that goes on after you stop waiting.** Closing the connection doesn't call it back. A worker whose claim ran out can still have a request on the way.
- **Two messages with different IDs about one payment.** Tie the effect to the payment too.
- **A limit on attempts that drops good work in a long outage.** Set it so high that the work expires first.

Done when
- The lost-reply tests pass, and you've seen every time limit stop a slow reply.
- Owed work and unreadable messages can be found, with their age and someone who looks at them.

Then open
- When something slow holds everything up, start with a time limit (`cache/failure/timeouts.md`). Take a breaker when the fault lasts and calls keep coming (`cache/failure/circuit_breakers.md`), a share of its own when other work starves (`cache/failure/bulkheads.md`), and shedding when there is more work than the system can finish (`cache/failure/load_shedding.md`).
- `cache/failure/retries.md` to repeat a call
- `cache/failure/idempotency_keys.md` to build either side of a key
- `cache/failure/transactional_outbox.md` when a change has to start work elsewhere
- `cache/failure/orchestrated_sagas.md` when two systems have to finish one job
- `cache/failure/endpoints.md` when you receive messages or a webhook
- `cache/failure/request_and_reply.md` when an answer comes later
- `cache/failure/dead_letters.md` when messages can't be delivered or read
