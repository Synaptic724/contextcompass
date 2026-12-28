# Publish and subscribe: coding version

Purpose
- Tell every interested part that something happened, without the publisher knowing who they are, and without losing news that is costly to miss.

Use it when
- Several parts react to one fact, and the publisher would have to change each time a new one appears.
- You add a subscriber to an event that already exists.
- You have to say what a subscriber misses while it restarts.
- The design entry or the design ticket names a Publish-Subscribe Channel or a Durable Subscriber.

## Don't use it when
- Exactly one receiver has to do the job. Two subscribers would do it twice. Use a Point-to-Point Channel, with Competing Consumers when one worker isn't enough.
- The sender needs an answer. Use Request-Reply.
- The sender has to control who gets the message. Use a Recipient List: a router works out the recipients of each message, and sends a copy to each.
- One known part of the same application listens, and both are released together. Call it directly. That is simpler.

## What it looks like in code
- There is one input channel. Each subscriber gets its own copy. The copy is removed when that subscriber has consumed it.
- The publisher doesn't know who subscribes.

| Subscriber | While it is away | Choose it when |
| --- | --- | --- |
| **Durable Subscriber** | Its messages wait for it | Missing one costs something, such as a van that drives to a canceled pickup |
| Non-durable subscriber | It misses them | It can rebuild from the part that owns the fact, as a screen does when it opens. Or events are frequent, and each one replaces the last |

The durable part of a channel, in a table. Both the subscription and the copies are stored:

```python
import json
import sqlite3
from typing import Callable

SCHEMA = """
    CREATE TABLE durable_subscriber (name TEXT PRIMARY KEY);
    CREATE TABLE pickup_canceled (
        subscriber TEXT, message_id TEXT, event TEXT, PRIMARY KEY (subscriber, message_id));
"""


def publish(db: sqlite3.Connection, event: dict[str, str]) -> None:
    """Join the caller's transaction. Write one copy for each durable subscriber."""
    db.execute(
        "INSERT INTO pickup_canceled SELECT name, ?, ? FROM durable_subscriber",
        (event["message_id"], json.dumps(event)),
    )


def consume_one(
    db: sqlite3.Connection, subscriber: str, handle: Callable[[dict[str, str]], None]
) -> bool:
    """Remove this subscriber's copy when its work commits. The others keep theirs."""
    row = db.execute(
        "SELECT message_id, event FROM pickup_canceled WHERE subscriber = ? LIMIT 1",
        (subscriber,),
    ).fetchone()
    if row is None:
        return False
    message_id, event = row
    with db:
        handle(json.loads(event))
        db.execute(
            "DELETE FROM pickup_canceled WHERE subscriber = ? AND message_id = ?",
            (subscriber, message_id),
        )
    return True
```

This works with one worker for each subscriber. For several, add the record of processed messages from `cache/failure/endpoints.md`.

## Rules
- **Put work that exactly one receiver must do on a Point-to-Point Channel. Put announcements on a Publish-Subscribe Channel.** Why: the first gives each message to one receiver, and the second gives every subscriber a copy. What breaks: work is done twice, or not at all. Two notice workers that both subscribe to "parcel accepted" send two notices.
- **Make a subscriber durable when missing a message costs something. Leave it non-durable when it can rebuild from the part that owns the fact.** Why: an ordinary subscriber misses whatever is published while it is disconnected, and every release disconnects it. What breaks: a pickup is canceled during a restart, and the van still goes there. The other way around, copies pile up for a screen that would have read the current list anyway.
- **When a channel is a table in the system's own database, write the message in the same transaction as the change that causes it.** Write one row for each durable subscriber. Why: the change and the message commit together, or not at all. What breaks: a durable subscription that lives only in memory. It isn't durable.
- **Give each subscriber its own copy.** Why: each one works at its own pace, and none can change what another sees. What breaks: one careless subscriber edits a shared object, and the rest act on the edit.
- **Treat an event as a reason to act, not as the current state. Check with the part that owns the fact before acting.** Why: channels promise delivery, not when it happens or in which order. What breaks: a freed time slot is given away again, although someone took it before the event arrived. When the subscriber goes through that part, the part refuses, and nothing goes wrong.
- **When you can't ask the part that owns the fact, compare sequence numbers.** The one sender that owns a thing raises a number with each change to it, and puts the number in the header. Each receiver stores the highest number that it has applied for each thing, and ignores a message whose number isn't higher. Why: a late message then can't bring an old state back. What breaks: without the number, a late "accepted" overwrites a "canceled". This keeps the latest state, but it skips steps. A receiver that needs every step in order needs a **Resequencer**, which holds later messages until the gap is filled.
- **Restrict who can subscribe, and keep protected data out of what is published.** Why: everyone who subscribes gets the traffic. What breaks: anyone who manages to subscribe holds a copy of the data.
- **Give waiting copies an expiry when a late one is worthless.** Why: keeping every message until each subscriber has it can take a lot of storage. What breaks: one subscriber stays away, and its copies fill the disk. Each copy can expire on its own.

The check for a sequence number. Store the number in the same transaction as the change that it allows:

```python
def is_newer(applied: dict[str, int], parcel: str, number: int) -> bool:
    """Say whether this message is newer than everything applied to the parcel."""
    return number > applied.get(parcel, 0)
```

## Steps
Plan
1. List the parts that care about the fact. Ask for each one: what does a missed message cost? Can it rebuild, and from whom? Take the cost from the design. If it isn't there, ask the architect.
2. Look for a job that exactly one receiver must do, such as paying a refund. Send that as a command. A part that only must not miss the news stays a subscriber, and a durable one.
3. Decide who chooses the receivers. When each part can decide for itself, and the set changes, publish. Each subscriber drops what it doesn't want with a Message Filter. When the sender has to be in control, use a Recipient List.
4. Write the result on the design ticket:

| Subscriber | Durable? | Why |
| --- | --- | --- |
| Routes | Yes | A missed cancellation sends a van for nothing |
| Depot screen | No | It reads the day's list from Pickups when it opens |
| Refunds | Yes | A missed cancellation is a refund that is never made |

Build

5. Publish inside the transaction of the change. Don't name a subscriber in the publisher.
6. In each subscriber, ask the part that owns the fact for the current state, and then act. Remove the copy when the work commits.
7. Give each non-durable subscriber a way to rebuild when it starts.

Hand over

8. Tell the design engineer the event, its subscribers, which ones are durable, and why.

## Tests that prove it
- Stop a durable subscriber, publish, and start it again. It gets the event.
- Stop a non-durable subscriber, publish, and start it again. It misses the event, and still shows the right state.
- Add a subscriber. It gets its copy, and the publisher's code didn't change.
- Change the event inside one subscriber. The others see the original.
- Roll the change back after publishing. No copy is left.
- Deliver two events about one parcel in the wrong order. The final state is right.
- Change the fact before the event is handled. The part that owns it refuses, and the subscriber copes with the refusal.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| The publisher imports its subscribers, or calls them by name | Every new subscriber changes the publisher |
| Durable subscribers register themselves in memory when they start | The one that is down isn't on the list, and misses the event |
| Two subscribers do the same job | The job belongs on a Point-to-Point Channel |
| One subscriber, and its absence would be a bug | A command dressed as an event |
| A subscriber acts straight on the event's data | It acts on a state that may be old |
| The event has fields such as `phone` or `email` | Every subscriber holds protected data |

## When to push back
- **The design leaves a subscriber non-durable, but a missed message costs something.** Show an event that is published during a restart, and what is lost.
- **The design makes every subscriber durable.** Show the one that can rebuild, and the copies that would pile up for it.
- **The design counts on the order of events.** Show two events in the wrong order, and the wrong result. Offer the check with the part that owns the fact. If it can't be asked, offer sequence numbers.
- **The design publishes an event to get one job done.** Show what happens with two subscribers, and with none. Ask for a command.

## Watch for
- The usual advice for events is no durable subscription, and no Guaranteed Delivery, which stores messages on disk. It suits frequent events that replace each other, such as a van's position. It is wrong for an event that happens once and costs something when it is missed.
- More workers that each subscribe don't share the work. Each one gets a copy. They share it only when they read the copies of one subscriber.
- A subscriber may listen to several channels with a wildcard. A publisher always sends to one specific channel.

## Done when
- Every subscriber has a row that says durable or not, and what a missed message costs.
- Every durable subscriber has a restart test.
- Adding a subscriber changes nothing in the publisher.
- No subscriber treats the event as the current state without a check.

## Then open
- `cache/failure/endpoints.md`: to make each subscriber safe against crashes and repeats.
- `cache/failure/commands_documents_events.md`: when you aren't sure that it is an event.
- `cache/failure/routing.md`: for a Recipient List, or for a flow with several steps.
- `cache/failure/transformation.md`: to keep protected data out of the event.
- `cache/failure/choreographed_sagas.md`: when several parts finish one piece of business by reacting to each other's events.
- `cache/communication/event_driven_architecture.md`: when events are the main structure of the whole system.
