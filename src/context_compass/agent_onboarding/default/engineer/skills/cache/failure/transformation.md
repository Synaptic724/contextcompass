# Message transformation: coding version

Purpose
- Keep other systems' formats at the edge, and send each message with only the data that its receiver needs.

Use it when
- Another system's field names, codes or formats are about to enter your code.
- A message needs data that its sender doesn't have.
- A message would carry protected data, or more than its receiver needs.
- The same information arrives in several formats.
- The design entry or the design ticket names a Message Translator, a Content Filter, a Content Enricher, a Claim Check, a Normalizer or a Canonical Data Model.

## Don't use it when
- Both sides are parts of one application, and share one model. Pass the object. There is nothing to translate.
- Every outside system talks only to yours. Then leave out the Canonical Data Model, not the translators. One translator for each is enough. A shared model in the middle is one more format to maintain, and it saves no translator.

## What it looks like in code
| Pattern | What it does | In code |
| --- | --- | --- |
| **Message Translator** | Turns one format into another | A function at the edge. Their shape goes in, and yours comes out |
| **Content Filter** | Removes what the receiver doesn't need. It can also flatten a nested structure | The translator builds a new object from the fields that it names |
| **Content Enricher** | Adds data that the sender lacks: computed, taken from the environment such as the time, or looked up in another system by a key in the message | A step right before the data is needed |
| **Claim Check** | Stores data under a key, sends the key, and gets the data back later | A reference in the message, such as a customer number |
| **Normalizer** | Brings one meaning in several formats into one format | A lookup from the recognized format to its translator |
| **Envelope Wrapper** | Wraps data in what the messaging system asks for, such as header fields or encryption, and unwraps it at the other end | A pair of functions around sending and receiving |
| **Canonical Data Model** | One format that belongs to no application, and that all of them use | Two translators for each application |

Two systems can differ at four levels. Check each one. When several differ, chain one translator for each:

1. **Structures:** what the things are, and how many belong to each other.
2. **Types:** field names, data types, allowed values and codes.
3. **Representation:** format, character set, encryption and compression.
4. **Transport:** the protocol. A Channel Adapter handles this one.

A Message Translator that is also a Content Filter:

```python
from dataclasses import dataclass


class UntranslatableMessage(ValueError):
    """Moves the message to the Invalid Message Channel, with the reason."""


STATUS_BY_CODE = {
    "DLV": "delivered",
    "RTN-C": "returned by the customer",
    "RTN-D": "returned by the depot",  # the refund rule has to tell these two apart
}


@dataclass(frozen=True)
class DeliveryReport:
    parcel: str
    status: str


def translate(courier_report: dict[str, str]) -> DeliveryReport:
    """Name the fields to keep. What the courier adds later stays outside."""
    try:
        return DeliveryReport(
            parcel=courier_report["ConsignmentNo"],
            status=STATUS_BY_CODE[courier_report["EvtCd"]],
        )
    except KeyError as unknown:
        raise UntranslatableMessage(f"nothing known for {unknown}") from unknown
```

A Claim Check with its Content Enricher. The command carries a customer number, and the phone number is read in the last step:

```python
from typing import Protocol


class Contacts(Protocol):
    def phone_of(self, customer: str, reader: str, purpose: str) -> str:
        """Return the phone number, and log who read it and why."""


def text_request(command: dict[str, str], contacts: Contacts) -> dict[str, str]:
    phone = contacts.phone_of(command["customer"], "notice worker", "delivery notice")
    return {"to": phone, "text": f"Your parcel arrives {command['window']}."}
```

## Rules
- **Translate at the edge of each connection.** Why: the outside format stops there, and a change on the other side reaches one translator. What breaks: a core part stores the courier's field names, and every change at the courier reaches into it.
- **Name the fields to keep, not the fields to drop.** This matters most for a filter that guards protected data. Why: when the other system adds a field, it stays out by default. What breaks: a list of fields to drop lets the next sensitive field through.
- **Carry a reference in place of protected data, and fetch the data at the last step that needs it.** Why: a message is copied to every subscriber, into stores and into failure channels. Nobody who reads those copies goes through the part that guards the data and logs each read. What breaks: a phone number that is added when the command is created sits in every copy and in every dead letter.
- **Fetch data early, and store it, when it comes from an outside system that may be down later.** This is the other side of the rule above, and it holds only for data that isn't protected. Why: enriching at sending time makes the sending depend on that system. What breaks: a notice can't go out because another provider is down.
- **Keep every distinction that someone needs later.** Why: a translation may change the form, but not the meaning. What breaks: "returned by the customer" and "returned by the depot" both become "returned". Then the refund rule can't tell who pays.
- **Send what you can't translate to the Invalid Message Channel, unchanged and with the reason.** Why: when the translator is fixed, the stored messages can run through it again. What breaks: a guessed value turns a new code into wrong data. On a connection that brings protected data, keep the original with the part that guards it, and put a reference in the channel.
- **Add a Canonical Data Model only when many applications exchange data directly with each other.** Why: when each of n applications talks to all others, direct translation needs n times (n - 1) translators, and a shared model needs 2 times n. For two applications that is 2 against 4. For three it is 6 against 6. For six it is 30 against 12. What breaks: in a star, where everything passes through one system, the model adds work and saves nothing.
- **Agree on what each field means, not only on its format.** Why: two systems can both use XML, and still mean different things by the same field. What breaks: a message is read without an error, and a weight in pounds is taken for kilograms.

## Steps
Plan
1. List the translations on the design ticket, one row for each connection and direction:

| Connection | Direction | Translation | Dropped or added |
| --- | --- | --- | --- |
| Courier reports | in | the courier's codes become "delivery report" | everything but the parcel and the status is dropped |
| Text provider | out | "send notice" becomes the provider's request | the phone number is added when it is sent |
| Customs office | in | the decision becomes "customs decision" | the officer's notes are dropped |

2. For each message, name every field and who needs it. Mark the protected ones. The design lists them. If it doesn't, ask the architect.
3. For each code list, ask which distinctions a rule needs. If two outside values become one, name the person who agreed.

Build

4. Put each translator in the adapter that owns the connection. Nothing else knows the outside names.
5. Build your own object from named fields.
6. Add protected data in the last step before it leaves, through the part that guards it.

Hand over

7. Tell the design engineer what each message carries, what stops at the edge, and where protected data is read.

## Tests that prove it
- Translate a real example of each outside message, and compare the result with the object that you expect.
- Add a field that you have never seen to the outside message. It doesn't show up inside.
- Send a code that you have never seen. The message lands in the invalid messages.
- Check that two outside values which mean different things stay different inside.
- Check in the build that no message type has a field from the list of protected data.
- Run the last step, and read the access log. The read is there, with a reader and a purpose.
- Fix a translator, and run a stored invalid message through it. It comes out right.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| A provider's field names in a core part | The translation isn't at the edge |
| Copy everything, and then delete a few keys | New fields slip through |
| Message classes with fields such as `phone` or `email` | Protected data was added too early |
| A code list with a default for unknown codes | New codes turn into wrong data |
| A "common format" between your system and one other | A shared model that saves no translator |

## When to push back
- **The design puts protected data in a message.** List the places where a copy stays: the channel, each subscriber, the stores and the failure channels. Offer a reference.
- **The design asks for a common format for all systems.** Draw who talks to whom, and count the translators both ways.
- **The design merges values that a rule needs apart.** Show the rule, and two cases that it could no longer tell apart.
- **The design fetches protected data late from a system that is often down.** Show both costs: copies in every message, or notices that wait. The owner decides.

## Watch for
- A Normalizer has to recognize each incoming format first. A format that it doesn't recognize is an invalid message.
- A provider that rejects your request because you built it wrongly. That is a fault in the translator, not in the provider or the data.

## Done when
- Every connection has its translators in its adapter, and no outside name appears anywhere else.
- Every field in every message has a receiver that needs it.
- No message, store or failure channel holds protected data.
- Unknown fields stay out, and unknown codes end up where someone sees them.

## Then open
- `cache/failure/dead_letters.md`: for messages that can't be translated.
- `cache/failure/endpoints.md`: to build the adapter that the translator lives in.
- `cache/failure/commands_documents_events.md`: when the format of your own messages changes.
- `cache/objects/adapter.md`: for the same idea between two objects.
- `subjects/security.md`: to guard the data behind a reference, and to log who reads it.
