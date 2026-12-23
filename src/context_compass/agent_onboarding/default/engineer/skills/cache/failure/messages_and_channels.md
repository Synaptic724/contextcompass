# Messages and channels: coding version

Purpose
- Build channels that say what they carry, who reads them and what a crash can lose, so that no message goes missing by surprise.

Use it when
- One part hands work or news to another part, and must not wait for it.
- You are about to write to a queue, a topic, a callback or a table that other code reads.
- Another application can't send or receive messages, and you have to connect it.
- The design entry or the design ticket names a channel, Guaranteed Delivery, a Channel Adapter, a Messaging Bridge or a Message Bus.

## Don't use it when
- Both sides are in one application, are released together and are always up together. Call the other part directly, inside one transaction. It is simpler and easier to reason about.
- Someone is waiting for the answer. Make a call. It gives an answer or an error now.
- You move bulk data. A file or a bulk-loading tool moves it better than messages do.
- A table would do the job of a separate message broker. Then leave out the broker, not the channel. When the volume is low and the channel is internal, a table in your own database carries the messages, with the transactions that it already has. A broker is one more thing to run and secure.

## What it looks like in code
- A **message** has a header and a body. The messaging code reads the header: identity, type, expiry, and where a reply goes. The body is the application's data. The messaging code passes it through unchanged.
- A **channel** is a one-way logical address. In code it is a table, a queue, a topic or a table of stored callbacks.

| What you need | Pattern | In code |
| --- | --- | --- |
| One receiver does each piece of work | **Point-to-Point Channel** | A table or a queue. Several workers on it are **Competing Consumers**: they share the work, and each message goes to one of them |
| Every interested part hears about it | **Publish-Subscribe Channel** | Each subscriber gets its own copy |
| The receiver knows what it takes | **Datatype Channel** | One type for each channel, checked when something is sent |
| Messages survive a crash | **Guaranteed Delivery** | The messages are stored on disk |
| An application has no messaging of its own | **Channel Adapter** | Your code at its edge: a worker that calls its interface, or a callback handler that stores each call as a row |
| Two messaging products have to exchange messages | **Messaging Bridge** | Matching channels in both products, connected so that a message on one appears on the other |
| Applications come and go without touching each other | **Message Bus** | Shared infrastructure, one command structure and one data model for all of them |

A Datatype Channel in a table. It refuses every other type, and it joins the transaction of the change that causes the message. The tables `parcel` and `labels_to_print` exist already:

```python
import json
import sqlite3
from dataclasses import dataclass
from uuid import uuid4


@dataclass(frozen=True)
class Message:
    header: dict[str, str]  # for the messaging code: identity and type
    body: dict[str, str]  # for the application, passed through unchanged


class LabelsToPrint:
    """A one-way channel that carries only "print label" commands."""

    CARRIES = "print label"

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db

    def send(self, message: Message) -> None:
        """Join the caller's transaction. Never commit here."""
        if message.header["type"] != self.CARRIES:
            raise ValueError(f"this channel carries only {self.CARRIES!r} messages")
        self._db.execute(
            "INSERT INTO labels_to_print (message_id, header, body) VALUES (?, ?, ?)",
            (message.header["message_id"], json.dumps(message.header), json.dumps(message.body)),
        )


def accept_parcel(db: sqlite3.Connection, labels: LabelsToPrint, parcel: str) -> None:
    """The parcel and its message commit together, or neither does."""
    with db:
        db.execute("INSERT INTO parcel (number) VALUES (?)", (parcel,))
        header = {"message_id": str(uuid4()), "type": LabelsToPrint.CARRIES}
        labels.send(Message(header, {"parcel": parcel}))
```

The header is cut short here. `cache/failure/commands_documents_events.md` has the rest of it: the intent, the format and the expiry.

## Rules
- **Make each channel one-way, give it one type of message, and name it for what it carries.** Why: the receiver knows how to process what it takes, and the sender doesn't need to know who reads. What breaks: with one "events" channel for everything, every receiver has to work out the type of each message. A channel called "billing queue" ties the sender to one reader. A conversation needs two channels, one each way.
- **Put work that exactly one receiver must do on a Point-to-Point Channel. Put announcements on a Publish-Subscribe Channel.** Why: the first gives each message to one receiver, and the second gives every subscriber a copy. What breaks: work is done twice, or not at all.
- **Put what routes, traces and expires a message in its header.** Why: a router or a monitor can then do its job without opening the body. What breaks: every tool on the way reads data that it has no use for, and some of that data may be protected.
- **Say for each channel whether its messages survive a crash.** Why: an in-memory queue loses everything when the process restarts. What breaks: a sender counts on a message that is gone. Store messages where losing one costs something, because storing costs speed. Don't promise more than storing gives. A disk can fail, and a long outage can fill the disk of the sending computer.
- **When a channel is a table in the system's own database, write the message in the same transaction as the change that causes it.** Why: the change and the message commit together, or not at all. What breaks: a crash between two commits leaves a parcel without a label, or a label for a parcel that was never accepted.
- **Connect an application that has no messaging through a Channel Adapter, and use its programming interface if it has one.** Why: this is usually the most stable way in, and the application itself doesn't change. What breaks: an adapter that reads the screen is brittle. One that writes the other application's database works until that schema changes.
- **Join two messaging products with a Messaging Bridge.** Why: two products can offer the same programming interface, such as JMS, and still not exchange messages. What breaks: the code looks portable, but a message on one product never reaches the other.
- **Take a new channel back to the plan.** Why: other parts are built around the known set of channels, and every channel costs memory, and disk when it is stored. New ones do turn up while you build, so say so. What breaks: a channel that is in no inventory. Nobody decided what a crash or a bad message does to it.

## Steps
Plan
1. List the channels. Answer for each one:
   - Is each message for one receiver, or for many?
   - Which one type does it carry?
   - What happens to a message that can't be processed, and to one that can't be delivered?
   - Must it survive a crash?
   - Does one side have no messaging of its own, so that it needs an adapter?
   - Will many applications share these channels as a backbone?
2. Write the answers on the design ticket as a **channel inventory**, one row for each channel:

| Channel | Kind | Carries | Sender | Receiver | Survives a crash? | Built as |
| --- | --- | --- | --- | --- | --- | --- |
| labels to print | Point-to-Point | "print label" commands | Parcels | label worker | Yes | Table, written with the parcel |
| pickup canceled | Publish-Subscribe | "pickup canceled" events | Pickups | Routes, depot screens | Only the copy for Routes | Call inside the process, plus a table for Routes |
| customs answers | Point-to-Point | "customs decision" documents | customs office | clearance worker | Yes, once received | Channel Adapter: callbacks stored as rows |
| invalid messages | Point-to-Point | What a receiver couldn't process | any receiver | a developer, through an alert | Yes | Table |
| dead letters | Point-to-Point | What was never delivered, with the reason | the code that reads the channels | a developer, through an alert | Yes | Table |

3. Compare the names, the types and the crash column with the design entry, and with the inventory that it points to. Raise every difference before you build.

Build

4. Make the sending side refuse every type but its own.
5. Write the message inside the transaction of the change.
6. Store what comes in from outside first, and work on it afterward.
7. Decide what happens when a worker takes a message and stops halfway. `cache/failure/endpoints.md` has the answer.

Hand over

8. Give the design engineer the inventory as you built it. The context docs need each channel's name, type, sender, receiver and crash promise.

## Tests that prove it
- Put several messages on a Point-to-Point Channel with two workers. Every message is handled once.
- Send another type. The channel refuses it and stores nothing.
- Let the business change fail after the send. Neither the change nor the message exists.
- Restart the process while a message waits. It is still there. Do this for every channel with a "Yes" in the crash column.
- Give a message a body that nobody can read. It can still be routed, traced and expired.
- In all other tests, switch storing off if you can. It makes channels easy to clear.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| A long `if` chain on a type field in every consumer | One channel carries everything |
| A channel named after the part that reads it | The sender is tied to one reader |
| An in-memory list or queue behind a channel that has to survive | Nothing is stored |
| The change commits first, and the send follows | Two steps where one transaction is needed |
| An adapter that writes another application's tables | The next schema change breaks it |
| A reply on the channel that the request came from | The channel isn't one-way |

## When to push back
- **The design puts a broker between parts that share one database and one release.** Show the volume, and a table that does the same inside the transaction. Ask what the broker adds.
- **The design promises that a message survives, but its last step is an outside provider.** You can't give that promise alone. It starts to hold when the provider accepts the request. Show what the provider guarantees, or that it guarantees nothing.
- **The design gives one channel several types.** Show the type check that every consumer would need.
- **The design asks for a write into another application's database.** Show which interface exists, and what the next schema change would do to the adapter.

## Watch for
- Two workers on a Point-to-Point Channel share the messages. The same two workers as subscribers each get a copy, and do the work twice.
- A channel that already carries a mixture, while its senders can't change today. Let each consumer pick its type (Selective Consumer), split the mixture with a Content-Based Router, or put one Message Dispatcher in front of the consumers.
- A product's own words. In JMS a queue is a Point-to-Point Channel and a topic is a Publish-Subscribe Channel. Use the pattern names in the inventory.

## Done when
- Every channel has a row in the inventory, and the code matches the row.
- Every channel refuses a message of another type. Only the channels for failed messages take any.
- Every "Yes" in the crash column has a restart test.
- A change that fails leaves no message behind.
- Each outside application is reached through one adapter, and through nothing else.

## Then open
- `cache/failure/commands_documents_events.md`: to decide what each message says, and what its header holds.
- `cache/failure/publish_and_subscribe.md`: when more than one part has to hear it.
- `cache/failure/request_and_reply.md`: when an answer has to come back.
- `cache/failure/endpoints.md`: to build the code that takes messages off a channel.
- `cache/failure/dead_letters.md`: for what can't be delivered or processed.
- `cache/failure/transactional_outbox.md`: when a separate messaging product has to carry what the table holds.
