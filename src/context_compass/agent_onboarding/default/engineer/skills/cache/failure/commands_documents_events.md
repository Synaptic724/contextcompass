# Commands, documents and events: coding version

Purpose
- Make each message say what it is, who has to act, how long it is good for and which format it has, so that no receiver has to guess.

Use it when
- You add or change a message that other code reads.
- You can't say whether a message means "do this", "here is this" or "this happened".
- A message can arrive so late that acting on it would be useless or confusing.
- Old and new versions of a message have to work side by side.
- The design entry or the design ticket names a Command Message, a Document Message, an Event Message, Message Expiration or a Format Indicator.

## Don't use it when
- One part calls another directly, and both are released together. The function's name and parameters already say everything. It needs no header, no version and no expiry.

## What it looks like in code
| Intent | It says | It goes on | What counts most |
| --- | --- | --- | --- |
| **Command Message** | "Do this" | Usually a Point-to-Point Channel, so that it is done once | That it gets done. It can be retried until it is, where a direct call would just fail |
| **Document Message** | "Here is this" | No fixed kind. A reply is usually a document | The content. It has to arrive, so it may need Guaranteed Delivery, which stores it on disk. It probably needs no expiry |
| **Event Message** | "This happened" | Usually a Publish-Subscribe Channel, to everyone who is interested | The timing. The body can even be empty. An expiry can help a lot |

One place builds every message and fills in its header:

```python
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional
from uuid import uuid4


@dataclass(frozen=True)
class Header:
    message_id: str  # unique for each message
    intent: str  # "command", "document" or "event"
    type: str
    format: str  # Format Indicator: type and version
    sent_at: datetime
    expires_at: Optional[datetime] = None


@dataclass(frozen=True)
class Message:
    header: Header
    body: dict[str, str]


def new_message(
    intent: str,
    type_: str,
    body: dict[str, str],
    now: datetime,
    version: int = 1,
    time_to_live: Optional[timedelta] = None,
) -> Message:
    expires_at = None if time_to_live is None else now + time_to_live
    header = Header(str(uuid4()), intent, type_, f"{type_}/{version}", now, expires_at)
    return Message(header, body)


def is_expired(message: Message, now: datetime) -> bool:
    return message.header.expires_at is not None and now >= message.header.expires_at
```

A receiver that reads two formats while a second depot is introduced:

```python
class UnknownFormat(ValueError):
    """Moves the message to the Invalid Message Channel."""


def canceled_pickup(format_: str, body: dict[str, str]) -> tuple[str, str]:
    """Return the pickup and its depot."""
    if format_ == "pickup canceled/1":
        return body["pickup"], "north depot"  # version 1 knew only one depot
    if format_ == "pickup canceled/2":
        return body["pickup"], body["depot"]
    raise UnknownFormat(format_)
```

## Rules
- **Give every message an identifier, an intent and a format version in its header. Give a time-sensitive message an expiry.** Why: receivers find duplicates and match replies by the identifier, and tell old from new by the version. What breaks: without a version, every receiver has to change on the same day. Without an expiry, work that waited through an outage gets done when it can only confuse people.
- **Put work that exactly one receiver must do on a Point-to-Point Channel. Put announcements on a Publish-Subscribe Channel.** Why: the first gives each message to one receiver, and the second gives every subscriber a copy. What breaks: work is done twice, or not at all. "Label needed", published to everyone, prints two labels or none.
- **Send a command when one particular receiver has to act, even if the name is in the past tense.** Why: an event only promises that something happened. It doesn't promise that anyone reacts. What breaks: the one subscriber that matters is missing, and nothing reports it.
- **Announce the fact, and let each subscriber decide what to do.** Why: the reaction is the subscriber's own policy. What breaks: "pickup canceled, so give the slot to the next customer" puts the policy of Routes into Pickups.
- **Push the details when receivers need them at once and the details may travel. Otherwise send a small notice, and let receivers ask for the rest.** Why: push makes messages bigger, and pull costs more channels and more messages. What breaks: pushed protected data ends up in every copy. A pulled detail costs every receiver another exchange.
- **Set the expiry at the moment when the work stops being useful.** Why: a delivery notice that comes after the parcel only confuses people. The sender gives a time to live, and the header holds the absolute time. The expiry counts only until the message is consumed. Each subscriber's copy can have its own. What breaks: an outage ends, and everything that waited goes out, useful or not.
- **Fail on a format that you don't know.** Why: the error moves the message to the Invalid Message Channel, where someone sees it. What breaks: a guess turns a new format into wrong data.
- **Change a format in this order: receivers learn the new one, senders switch, and the old one goes once no message in it remains.** Why: old and new have to live side by side while messages are still on their way. What breaks: a sender that switches first sends messages that nobody can read.
- **Carry a reference in place of protected data, and fetch the data at the last step that needs it.** Why: a message travels further, and is kept longer, than its sender expects. What breaks: a phone number that was handy to include sits in every copy and every failure channel.

What to do with a message that is too late depends on when it is noticed:

| When | What to do |
| --- | --- |
| It expired while it waited in the channel | Don't hand it over. It is a dead letter. Some products discard it instead |
| The receiver was handed a message that had already expired | The receiver moves it to the Invalid Message Channel |
| It arrived in time, but can't be processed before it expires | Discard it, and record that it was too late |

## Steps
Plan
1. Say each message as one sentence. "Do this" is a command, "here is this" is a document, and "this happened" is an event.
2. Write the **message catalog** on the design ticket:

| Message | Intent | Channel | Body | Expires | Format |
| --- | --- | --- | --- | --- | --- |
| print label | Command | labels to print | parcel, service level | when the van leaves | version in the header |
| pickup canceled | Event, push | pickup canceled | pickup, depot, time window | never for the copy that Routes gets | version in the header |
| customs decision | Document, a reply | customs answers | declaration number, decision | never | the customs office's version |

3. Take each expiry from the design. It is the owner's answer to "How late is this still worth doing?" If the design doesn't say, ask the architect.
4. Go through each body field, and name the receiver that needs it. Drop what nobody needs. Replace protected data with a reference.

Build

5. Fill in headers in one place, so that no sender can forget a field.
6. Read the format first, and the body after it.
7. Check the expiry before the work starts.

Hand over

8. Give the design engineer the catalog as you built it. List the formats that are still read, and what has to be true before the old one can go.

## Tests that prove it
- A message is handled just before its expiry. At its expiry it isn't.
- Each receiver reads every format that can still be on its way.
- An unknown format is refused, and lands in the invalid messages.
- Two messages never share an identifier.
- No message type has a field from the project's list of protected data. Run this in the build, over all message types, so that it catches the next one too.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| An event with one subscriber, whose absence would be a bug | A command dressed as an event |
| An event whose name or body says what to do | The publisher decides for its subscribers |
| A consumer that never looks at the expiry | Late work gets done |
| A reader that expects only the newest format | Messages that are still on their way fail |
| Message classes with fields such as `phone` or `email` | Protected data travels |

## When to push back
- **The design calls it an event, but one receiver has to act.** Show the list of subscribers, and what goes wrong when that one is missing. Ask for a command.
- **The design has no expiry for a message that can wait through an outage.** Show what the receiver does with it a day later. Ask how late is too late.
- **The design puts protected data in a message.** List the places where a copy stays: the channel, each subscriber, the stores and the failure channels.
- **The design changes a message, and the two sides aren't released together.** Show an old message that meets the new receiver. Ask for a version, and for an order of release.

## Watch for
- A correct update that comes too late can do harm too. Once people work with a plan, don't change it quietly under them. Let the update expire, and tell them that the plan may be wrong.
- The version doesn't have to be a number. It can be a key to a format description that is kept elsewhere, or the description itself, carried in the message. A number or a key usually belongs in the header.
- Data that is too large for one message. Send it as an ordered sequence of parts (Message Sequence).

## Done when
- Every message has a row in the catalog, and its intent matches its channel.
- Every time-sensitive message has an expiry that the owner agreed to.
- Every receiver refuses a format that it doesn't know.
- The build fails when a message type gets a protected field.

## Then open
- `cache/failure/messages_and_channels.md`: to set up the channel that carries the message.
- `cache/failure/publish_and_subscribe.md`: for an event that several parts hear.
- `cache/failure/request_and_reply.md`: for a request and the document that answers it.
- `cache/failure/transformation.md`: when a message has to lose, gain or translate fields.
- `cache/failure/watching_and_changing.md`: to change a format while messages are on their way.
- `cache/data/schema_evolution.md`: when the stored data changes along with the message.
