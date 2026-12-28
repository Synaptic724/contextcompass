# Request and reply: coding version

Purpose
- Match every answer to the request that caused it, and have a plan for the answer that never comes.

Use it when
- An answer comes back later, as a message or a callback, and your code has to find the request that it belongs to.
- A provider says "accepted" now, and reports the result later.
- A person answers by text or email, and the answer carries no identifier.
- A worker can restart while it still waits for answers.
- The design entry or the design ticket names Request-Reply, a Return Address or a Correlation Identifier.

## Don't use it when
- Someone is waiting, and a direct call returns the answer. The call itself ties the answer to the request, so no identifier is needed.
- Nobody needs an answer. Send a command and go on.
- Several parts have to hear the same thing. Publish it.

## What it looks like in code
- A channel goes one way, so an exchange needs two. The **requestor** sends on a request channel, and the **replier** answers on a reply channel.
- The reply channel is usually Point-to-Point, because only the requestor should get the reply. The request channel can be either kind.
- A reply is a bare notice that the work is done, a result, or an error.

| | Block until the answer comes | Handle the answer when it comes |
| --- | --- | --- |
| In code | The requesting thread waits | A separate handler receives the replies. Many open requests share one reply channel |
| Choose it when | Someone is waiting | Nobody is waiting, or the answer comes much later |
| After a crash | The waiting thread is hard to restore | Start the handler again, and it goes on |
| What it asks of you | Little. It is simple | The handler has to find the request's context again, so that the reply reaches the right piece of work |

The requestor's side. Open requests are stored, so a restart loses none of them:

```python
import sqlite3

SCHEMA = """
    CREATE TABLE clearance (message_id TEXT PRIMARY KEY, parcel TEXT, sent_at REAL, status TEXT);
    CREATE TABLE invalid_message (correlation_id TEXT, reason TEXT);
"""


def record_request(db: sqlite3.Connection, message_id: str, parcel: str, now: float) -> dict[str, str]:
    """Store the request first. Then send it with these fields in its header."""
    with db:
        db.execute("INSERT INTO clearance VALUES (?, ?, ?, 'waiting')", (message_id, parcel, now))
    return {"message_id": message_id, "return_address": "customs answers"}


def handle_reply(db: sqlite3.Connection, correlation_id: str, decision: str) -> None:
    with db:
        row = db.execute(
            "SELECT status FROM clearance WHERE message_id = ?", (correlation_id,)
        ).fetchone()
        if row is None:  # it answers nothing that we sent
            db.execute("INSERT INTO invalid_message VALUES (?, 'no such request')", (correlation_id,))
        elif row[0] in ("waiting", "unknown"):  # a repeat to a settled one changes nothing
            db.execute(
                "UPDATE clearance SET status = ? WHERE message_id = ?", (decision, correlation_id)
            )


def mark_overdue(db: sqlite3.Connection, now: float, wait: float) -> list[str]:
    """Silence isn't a failure. Return every request to ask the other side about."""
    with db:  # one guarded write, so that it can't overwrite a reply that comes in meanwhile
        db.execute(
            "UPDATE clearance SET status = 'unknown' WHERE status = 'waiting' AND ? - sent_at >= ?",
            (now, wait),
        )
    rows = db.execute("SELECT message_id FROM clearance WHERE status = 'unknown'").fetchall()
    return [message_id for (message_id,) in rows]
```

The replier's side. It copies the identifier, and takes the channel from the request:

```python
from uuid import uuid4


def reply_to(request: dict[str, str], result: str) -> tuple[str, dict[str, str]]:
    """Return the channel to answer on, and the reply."""
    reply = {
        "message_id": str(uuid4()),  # its own identity, so it can start a new exchange
        "correlation_id": request["message_id"],  # copied, and never interpreted
        "result": result,
    }
    return request["return_address"], reply
```

## Rules
- **Give every reply a Correlation Identifier that names the request, not the person.** Why: one person can have several requests open. What breaks: two parcels are on their way to one phone number. A "yes" from that number confirms the wrong one, or both.
- **Choose an identifier that no other open request has.** Why: it is all that ties the reply to its request. The request's own message identifier is the simplest. A business identifier, such as the number of a customs declaration, is often more useful, because it leads straight to the business object. When that number has to stay private, send the message identifier, and keep a map from it to the business identifier. What breaks: two open requests share an identifier, and a reply settles the wrong one.
- **Keep the message identifier and the correlation identifier in two fields.** Why: the reply then has an identity of its own, and can start the next exchange. What breaks: chains of exchanges, because each reply looks like the request before it.
- **Name the reply channel in the request, as a Return Address.** Name a channel, not an application. Why: one replier can then serve several requestors that want their replies in different places. What breaks: a reply channel that is written into the replier. A second requestor can't use it, and moving the reply handler means changing the replier.
- **Store every open request before you send it.** Why: a restarted worker has to match replies to requests from before the restart. What breaks: open requests in memory. After a restart, every reply looks like a stray.
- **Block only when someone is waiting.** Why: a crash loses the state of a blocked thread, while a reply handler just starts again. What breaks: a background flow forgets what it was waiting for.
- **Treat a missing reply as unknown, not as failed. Find out what happened before sending again.** Why: the other side may have done the work and lost the report, or it may never have got the request. What breaks: sending again blindly can do the work twice, and giving up can leave it undone. After a set wait, mark the request as unknown. Ask the other side what became of it, if it offers that. Only then decide whether to send again.
- **Ignore a repeated reply to a settled request. Move a reply that matches nothing to the Invalid Message Channel.** Why: the stray one is evidence of a misrouted reply or of a bug. What breaks: dropped silently, it is never looked into.
- **When an answer can't carry an identifier, act only if exactly one request to that person is open.** Otherwise, send the person something that carries its own token, such as a link. Why: with two open requests, the answer doesn't say which one it means. What breaks: the handler guesses, and changes the wrong parcel. First check whether the provider links an incoming answer to the message that it answers. That link is better than a phone number.

## Steps
Plan
1. Write one row for each exchange on the design ticket:

| Exchange | Correlation | Waiting | When no reply comes |
| --- | --- | --- | --- |
| Customs clearance: clearance worker and customs office | declaration number | reply handler | After two days: unknown. Look the status up |
| "Leave it with a neighbor?": notice worker and customer, by text | none supplied. Act only when one question is open | reply handler | Deliver as planned |
| Address check: order page and address service | none needed while the call waits | blocking | Show the error, and let the customer go on |

2. Find out what the other side promises. Does it recognize a repeated request? Can it say what became of one? Does it link answers to messages? Its documentation answers this, not the owner.
3. Take the wait, and what happens after it, from the design. If they are missing, ask the architect.

Build

4. Store the request, and then send it.
5. Write the reply handler: find the request, restore its context, and settle it.
6. Write the job that marks overdue requests as unknown, and what follows.

Hand over

7. Tell the design engineer both channels, the identifier, the wait, and what "unknown" leads to.

## Tests that prove it
- Replies arrive in another order than the requests. Each one settles its own request.
- The same reply arrives twice. The second one changes nothing.
- A reply names a request that nobody sent. It lands in the invalid messages.
- No reply arrives. After the wait the request is unknown, and nothing was sent again.
- The process restarts between request and reply. The reply still settles the request.
- One person has two open requests, and answers without an identifier. Neither request changes, and the person gets a link.
- Two requestors use two Return Addresses. Each gets only its own replies.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| A reply handler that looks up by `phone`, `email` or `customer_id`, and takes the first row | It matches by person |
| The name of the reply channel inside the replier | No Return Address |
| Open requests in a dictionary | A restart forgets them |
| A timeout that marks the request as failed, or sends it again at once | Silence is treated as a failure |
| A background worker that blocks until the answer comes | A crash loses the exchange |
| An unknown identifier that is skipped without a trace | A misrouted reply stays hidden |

## When to push back
- **The design matches answers by a phone number, an email address or a customer.** Show one person with two open requests. Ask for an identifier, or for the rule with exactly one open request.
- **The design knows only "done" and "failed".** Show a report that gets lost after the work is done. Ask for "unknown", and for who decides what happens then.
- **The design promises that a request is carried out exactly once.** Show that the provider neither recognizes a repeated request nor offers a lookup, if that is so. Then no code can keep the promise. Ask which is worse: twice, or not at all. That is the owner's decision.
- **The design blocks in a flow where nobody waits.** Show what a restart loses.

## Watch for
- A temporary reply queue disappears with the connection that created it. It can't give Guaranteed Delivery, so a crash can lose the reply. Use it only when that does no harm.
- When replies can expire, one may never arrive. The requestor then can't tell whether its request was received. Treat it as unknown.

## Done when
- Every exchange has an identifier that names one request, and a stored record of what is open.
- Every exchange has a wait, and a next step when the wait is over.
- Strays land in the invalid messages, and repeats change nothing.
- A restart in the middle of an exchange loses nothing.

## Then open
- `cache/failure/endpoints.md`: to build the reply handler, and to send a request again safely.
- `cache/failure/idempotency_keys.md`: when the other side recognizes repeated requests.
- `cache/failure/dead_letters.md`: for replies that match nothing.
- `cache/failure/timeouts.md`: for the time limit, when you block until the answer comes.
- `cache/failure/routing.md`: when one request goes to several repliers, or when an exchange is one step of a longer flow.
