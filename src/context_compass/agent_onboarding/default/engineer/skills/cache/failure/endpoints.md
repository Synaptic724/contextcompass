# Message endpoints: coding version

Purpose
- Take messages off a channel so that a crash loses nothing and a repeat does no harm, and keep messaging out of the business code.

Use it when
- You write code that takes messages from a channel, or calls from an outside service (a webhook).
- The effect of a message must not happen twice, such as a charge, a refund or a text to a customer.
- A worker calls an outside provider, and can crash before it writes down the result.
- Business code builds messages or provider requests itself.
- The design entry or the design ticket names a Transactional Client, an Idempotent Receiver, Competing Consumers, a Polling Consumer, an Event-Driven Consumer or a Messaging Gateway.

## Don't use it when
- A direct call inside one transaction does the job. It has no message that could get lost or come twice.
- The effect is the same when it runs twice. Then leave out the record of processed messages, but keep the rest. "Mark this parcel as delivered" needs no record. "Credit this account" does.

## What it looks like in code
| Pattern | In code | Choose it when |
| --- | --- | --- |
| **Messaging Gateway** | A class with business verbs, such as `notices.schedule(parcel)`. Only it knows the channel | Business code has to send something |
| **Polling Consumer** | A loop that asks for the next message | The worker has to set its own pace, for example because a provider limits the rate |
| **Event-Driven Consumer** | A callback that gets each message as it arrives | A message should be handled at once |
| **Competing Consumers** | Several workers on one Point-to-Point Channel | One worker isn't enough, and the order doesn't matter |
| **Transactional Client** | Taking the message, its effect and its removal are one transaction | Losing a message would do harm |
| **Idempotent Receiver** | An effect that can be repeated, or a record of processed identifiers | Always. Repeats come sooner or later |

Repeats come even when the sender sent only once:

| What happens | What follows |
| --- | --- |
| Your worker calls a provider, and crashes before it commits "sent" | Its next attempt calls the provider again |
| Your answer to a provider's callback gets lost | The provider calls again |
| A worker does the work, and crashes before it removes the message | It meets the message again |
| A relay moves rows from your outbox table to a messaging product, and crashes before it marks a row as done | It hands the row on again |
| A product hides a message while you work on it, and you don't delete it in time | The message becomes visible again |

A callback that is stored first, and a receiver that is safe against crashes and repeats:

```python
import sqlite3

SCHEMA = """
    CREATE TABLE returned_parcel (message_id TEXT PRIMARY KEY NOT NULL, customer TEXT, cents INTEGER);
    CREATE TABLE processed (message_id TEXT PRIMARY KEY NOT NULL);  -- without it, SQLite takes an empty one
    CREATE TABLE account (customer TEXT PRIMARY KEY, cents INTEGER);
"""


def store_callback(db: sqlite3.Connection, message_id: str, customer: str, cents: int) -> None:
    """Channel Adapter: store the callback, so that the caller gets an answer at once."""
    with db:
        db.execute(
            "INSERT OR IGNORE INTO returned_parcel VALUES (?, ?, ?)", (message_id, customer, cents)
        )


def handle_next(db: sqlite3.Connection) -> bool:
    """The record, the effect and the removal commit together, or none of them does."""
    row = db.execute("SELECT message_id, customer, cents FROM returned_parcel LIMIT 1").fetchone()
    if row is None:
        return False
    message_id, customer, cents = row
    with db:
        is_new = db.execute("INSERT OR IGNORE INTO processed VALUES (?)", (message_id,)).rowcount == 1
        if is_new:  # crediting the account twice would be wrong
            credit = db.execute("UPDATE account SET cents = cents + ? WHERE customer = ?", (cents, customer))
            if credit.rowcount != 1:
                raise LookupError(f"no account for message {message_id}")  # the message stays
        db.execute("DELETE FROM returned_parcel WHERE message_id = ?", (message_id,))
    return True
```

This short version stops at a message that fails every time. Yours has to set it aside, as `cache/failure/dead_letters.md` says, and go on with the others.

A gateway, and the stand-in for tests:

```python
from typing import Protocol


class Notices(Protocol):
    def schedule(self, parcel: str) -> None:
        """Ask for a delivery notice. The caller can't see how it is sent."""


class RecordedNotices:  # for tests: no provider, and it shows what was asked for
    def __init__(self) -> None:
        self.scheduled: list[str] = []

    def schedule(self, parcel: str) -> None:
        self.scheduled.append(parcel)
```

An effect at an outside provider can't be in your transaction. Work in this order:

1. Store the request with its idempotency key, before the first attempt. The provider recognizes a repeat by this key.
2. Call the provider with the key.
3. Commit "sent" together with the removal of the message.
4. After a crash, call again with the same key. A provider that honors keys returns the first result, and doesn't act again.
5. When the provider has no keys but can say what became of a request, ask before you call again. An empty lookup is not permission to send. Call again only when the first call can't still arrive, and nobody else is sending. Otherwise it stays unknown, and the design says what follows.

## A call from an outside service (a webhook)
Check it, store it, answer, and work afterward.

1. **Check the bytes as they came,** before the framework parses the body. The signature covers them, often with a time and an identifier. A body that was read and written again has other spaces, and fails the check. Don't switch the check off then. Of several signatures, one that fits is enough. `cache/access/keys_and_secrets.md` has the comparison. An empty secret lets anybody in.
2. **Look at its age at the door.** Five minutes are usual. It's the time of this attempt, so each repeat has a new one. When no time is signed, as at GitHub, the stored identifier has to stop a replay. But there it's in a header that nobody signed, so a stranger can change it. Store the signature too. When a known one comes under a new identifier, set the call aside, and ask the service.
3. **When they sign nothing,** ask for a password, over HTTPS. Then the call is only a hint. Read its number, and ask the service.
4. **Refuse only what fails the check.** A kind or a field that you don't know gets a good answer, and is set aside where somebody sees it. So does an unknown number, because a call can overtake the answer to your own request. When the fault is yours, answer 500. After a 400, some services never call again. Count the refusals: your own wrong secret looks like an attack.
5. **Ask before you move money or give a right.** The call says that something happened, and not how things stand now.
6. **Some calls never come.** A job regularly asks the service for everything since the last time, and hands it to the same code. The identifier keeps it from counting twice.
7. **Look up how fast to answer, how long they repeat, and when they give up.** As of December 2026, Slack waits 3 seconds. GitHub never repeats by itself, Shopify does for 4 hours and then drops the subscription, and Stripe for 3 days. After a longer stop, run that job by hand.

Tests: a wrong sender, a changed byte, an old time, the same call twice, the same call under a new identifier, an old one after a new one, an unknown kind, and one that never came.

## Rules
- **Acknowledge or delete a message only after its effect commits.** Why: until then, the message is the only thing that remembers the work. What breaks: a consumer that acknowledges on receipt loses the message when it crashes. Look for settings that acknowledge automatically.
- **Make every receiver idempotent, or record the processed message in the same transaction as the effect.** Idempotent means that a second run changes nothing. Why: a repeat can come at any time. What breaks: the effect without the record is done again. The record without the effect is lost work.
- **Look for the duplicate inside that same transaction.** Why: a crash or a second worker fits into any gap. What breaks: two workers both see "not processed yet", and both do the work.
- **Where the provider honors idempotency keys, send one key for each logical request, and the same key with every retry.** Why: no transaction of yours covers the provider. What breaks: a key that is made inside the retry loop. Each attempt looks like a new request.
- **Store a callback first, answer at once, and work on it afterward.** Why: the provider gets a quick answer, and a crash loses nothing. What breaks: the work runs before the answer, the answer gets lost in a crash, and the provider calls again. Check who sent it before you store it, and refuse it when that fails. If it brings protected data, store it with the part that guards that data, and put a reference in the channel.
- **Keep messaging behind a Messaging Gateway.** Why: business code then says what it wants, and a test needs no provider. What breaks: when business code builds provider requests, every change at the provider touches it.
- **Give each endpoint one channel and one direction.** Why: it either sends or receives, and only it changes when the channel changes. An application that uses several channels has several endpoints. What breaks: one worker for many channels has to change whenever any of them does.
- **Add Competing Consumers only where the order doesn't matter.** Otherwise, keep related messages with one consumer, or check the current state before acting. Why: two workers finish in any order. What breaks: "accepted" and "canceled" for one pickup go to two workers, and the cancellation is done first.
- **Keep each processed identifier longer than the sender can repeat the message.** Why: the table grows forever if you never prune it. What breaks: an identifier that is pruned too early. The late repeat looks new. How long a provider repeats is a fact from its documentation.

## Steps
Plan
1. Name each endpoint on the design ticket, with its channel, its consumer style and its effect.
2. Look the provider's promises up. Does it honor keys, and for how long? Can it say what became of a request? How long does it repeat a callback?
3. For each effect, ask: what happens when it runs twice? Then write down what stops that: it can be repeated, the record of processed messages, or the provider's key.

Build

4. Write the gateway, and let the business code use only that.
5. Store what comes in. Then handle it in one transaction: record, effect, removal.
6. For an outside effect, store the key before the first attempt.
7. Prune the record of processed messages on a schedule.

Hand over

8. Tell the design engineer the endpoints, what makes each one safe to repeat, and which provider promises you rely on.

## Tests that prove it
- Crash after the effect and before the commit. The effect is gone, the message is still there, and the next attempt succeeds.
- Deliver the same message twice. The effect happens once.
- Give one message to two workers at the same time. The effect happens once.
- Crash after the provider's answer and before the commit. The next attempt sends the same key.
- Send the same callback twice. The provider gets a good answer both times, and there is one effect.
- Test the business code with the recording gateway. No provider is needed.
- Check in the build that every consumer records processed identifiers, or is on a list of effects that can be repeated.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| A setting that acknowledges automatically, or a delete before the commit | A crash loses the message |
| A check for "seen before?" that runs in its own step | A second worker fits in between |
| The effect in one commit, and its record in another | A crash separates them |
| A consumer that charges, refunds or sends, and records nothing | A repeat does it again |
| A key that is created right before each call | Every retry is a new request |
| The provider's client in business code | There is no gateway |

## When to push back
- **The design says "exactly once" for an effect outside your database.** Show the crash between the provider's answer and your commit. Show what the provider offers: keys, a lookup or neither. With neither, the owner has to choose between a possible second time and a possible miss.
- **The design puts several workers on messages that depend on their order.** Show two messages that finish the wrong way around.
- **The design relies on one transaction, but the channel is a product without them.** Many cloud services avoid them because they can slow a widely distributed system down badly. Show how the product removes messages, and ask for the record of processed messages in your own database.

## Watch for
- A messaging product without transactions. Commit the record and the effect together in your database, and delete the message after that. A crash in between brings a repeat, and the record catches it.
- A product that hides a message for a visibility timeout shows it again when the time is over, even if you are still working on it.
- Extra consumers that each subscribe to a Publish-Subscribe Channel don't share the work. Each gets a copy.
- A repeat that arrives after the state has moved on. "Mark as delivered" is safe to repeat, but not after the parcel was returned. Check the current state.

## Done when
- Every endpoint has a crash test and a repeat test.
- The record, the effect and the removal commit together, or the delete follows the commit.
- Every call to a provider has a stored key, a way to ask what became of it, or the owner's choice between twice and not at all.
- No business code knows a channel or a provider.

## Then open
- `cache/failure/idempotency_keys.md`: when a provider honors keys, or when you offer them to others.
- `cache/failure/transactional_outbox.md`: for the sending side, and for a relay to a messaging product.
- `cache/failure/dead_letters.md`: for messages that keep failing.
- `cache/failure/retries.md`: to choose when and how often to try again.
- `cache/failure/rate_limiting.md`: when the provider limits your pace.
- `cache/storage/unit_of_work.md`: when the effect touches several objects in one transaction.
