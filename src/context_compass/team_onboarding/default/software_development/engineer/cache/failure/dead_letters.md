# Dead letters and invalid messages: coding version

Purpose
- Send each failed message to the place where someone can act on it, and move it back only when that is safe.

Use it when
- You write code that handles a message which can't be delivered or can't be processed.
- A consumer catches an error, and then only logs it or goes on.
- You set a delivery limit, a number of retries or an expiry.
- You are about to move messages out of a dead-letter queue.
- The design entry or the design ticket names a Dead Letter Channel or an Invalid Message Channel.

## Don't use it when
- The message is fine, but it asks for something wrong in business terms. Answer it, or record the outcome on the business object.
- The failure can end, such as an outage. Leave the message on its channel, and try again until it expires.
- You make a direct call. The caller gets the error now and handles it.

## What it looks like in code
| Failure | Who notices | What happened | Where it goes |
| --- | --- | --- | --- |
| **Dead letter** | The messaging system | It couldn't deliver the message, or shouldn't: it expired, the channel isn't set up, or a problem in the header stops it | **Dead Letter Channel** |
| **Invalid message** | The receiver | It got the message, but can't make sense of it. The body can't be parsed or validated, the type is wrong, a header field is missing or makes no sense, or it is the wrong channel | **Invalid Message Channel** |
| **Application error** | The application | The message is valid, but the request is wrong, such as redirecting a parcel that is already delivered | An answer, or an outcome on the business object. No failure channel |

Ask these questions in order:

1. Could it be handed to the receiver? If not, it is a dead letter.
2. Could the receiver make sense of it? If not, it is an invalid message. One receiver's invalid message can be valid for another.
3. Does it ask for something that your business rules refuse? Then it is an application error. Answer it, or record the outcome.
4. Did a provider refuse it? If it refused for a business reason, such as a number that can't receive texts, that is an application error too. Record "not sent" and the reason on the parcel. If it refused because you built the request wrongly, it is an invalid message, and a developer has to look.
5. Can the failure end? Then leave the message where it is, and try again.

When a table is the channel, your polling code plays the messaging system. It checks the expiry before it hands a row over. A row that expired while it waited is a dead letter. A message that the receiver finds expired after the handover is an invalid message.

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Callable


class TryAgain(Exception):
    """The failure can end, such as a provider that is down."""


class InvalidMessage(Exception):
    """It was delivered, but this receiver can't make sense of it."""


@dataclass
class Message:
    body: dict[str, str]
    expires_at: datetime
    deliveries: int = 0
    last_problem: str = ""


def deliver(
    message: Message, handle: Callable[[dict[str, str]], None], now: datetime, limit: int
) -> tuple[str, str]:
    """Return where the message belongs now, and the reason."""
    if now >= message.expires_at:
        return "dead letters", "expired"  # never handed over
    if message.deliveries >= limit:
        return "dead letters", f"delivery limit: {message.last_problem}"
    message.deliveries += 1  # store both before the handover, so that a crash counts too
    message.last_problem = "the handler stopped without a known reason"
    try:
        handle(message.body)
    except InvalidMessage as problem:
        return "invalid messages", str(problem)
    except TryAgain as problem:
        message.last_problem = str(problem)
        return "same channel", message.last_problem
    return "done", ""
```

The caller moves the message in one transaction. The handler raises `TryAgain` or `InvalidMessage` only for what it recognizes. Any other error surfaces, the message stays, and the limit keeps it from coming back forever. A message over the limit was delivered, so it isn't a true dead letter. Its reason tells it apart.

A product's dead-letter queue is wider than a Dead Letter Channel. It also collects messages that were delivered and failed again and again:

| Product | What lands in its dead-letter queue | What to know |
| --- | --- | --- |
| RabbitMQ | A message that a consumer rejects without requeueing, whose own time to live is over, whose queue is over its length limit, or that passes a quorum queue's delivery limit | The queue, the reason, a count and the times are recorded with it. Its time to live is removed, so check its age yourself before you move it back |
| Amazon SQS | A message that was received `maxReceiveCount` times and never deleted | Set the count high enough for your retries. On a standard queue the message keeps its first enqueue time, so the dead-letter queue has to keep messages longer than the queue does. Don't use one with a FIFO queue when the exact order must be kept |

## Rules
- **Keep dead letters, invalid messages and application errors apart.** Why: each kind needs another person and another action. What breaks: mixed together, a developer gets called for a customer's typing error, and a provider's format change goes unnoticed until customers complain. When one product queue holds all kinds, sort them by the recorded reason.
- **Never let a failed message disappear.** Why: nobody can fix what nobody sees. What breaks: a catch-all `except` that only logs, while the caller is told that all is well.
- **Retry a failure that can end, until the message expires. Stop at once on a failure that retrying can't fix.** Why: an outage ends, but a refused phone number stays refused. What breaks: endless attempts on a hopeless message, or a good message that is given up in the first minute of an outage.
- **Set the delivery limit so high that a long outage reaches the expiry first.** The limit times the pause between two attempts has to be longer than the message's lifetime. For a message that never expires, take the longest outage that you expect in place of the lifetime. Why: the limit counts every failed delivery alike. What breaks: good messages land among the dead letters while the provider is only down for an hour.
- **Write the reason with every message that you set aside.** Why: the first thing that anyone does with a failed message is to read why. What breaks: a full dead-letter queue, and nobody can say which messages still matter.
- **Give every failure channel an owner, an alert and a first action.** Why: a failure channel only helps when someone looks. What breaks: the channel fills up for weeks, and nobody knows.
- **Move a failed message back only when its cause is fixed, it is still useful, and processing it out of order does no harm.** Why: it arrives after messages that were sent later. What breaks: a late "pickup accepted" brings a canceled pickup back. It does no harm when the receiver checks the current state before acting, or compares a sequence number. Fix by hand what you can't make safe. If the message was recorded as processed, take that record away first. Otherwise it counts as a repeat.
- **Carry a reference in place of protected data, and fetch the data at the last step that needs it.** Why: whoever looks into a failure would otherwise read the data without the part that guards it. What breaks: a phone number lies in a failure channel for weeks, and no log shows who read it.

## Steps
Plan
1. List every way in which a message can fail here. Sort each one with the questions above.
2. Take the owner, the alert and the first action of each failure channel from the design. If one is missing, ask the architect.
3. Write the **runbook** on the design ticket:

| Where | What lands there | Owner | Alert | First action | Then |
| --- | --- | --- | --- | --- | --- |
| dead letters | Notices that expired before they were sent | a developer | Any new entry in working hours | Read the reason | Don't send it again. The depot gets a list of customers without a notice |
| invalid messages | Callbacks that can't be parsed or matched, and requests that a provider refused because we built them wrongly | a developer | Any new entry | Compare it with the provider's current format | Fix the translator, and run the stored messages through it |
| on the parcel, in no failure channel | Notices that a provider refused for good, with its reason | the depot | A list each morning | Check the number with the customer | Correct it. Schedule the notice again if the parcel hasn't arrived |

4. Work out the delivery limit from the pause between attempts and the longest lifetime.

Build

5. Check the expiry before the handover. Store the delivery count before it too.
6. Give the handler one error for "try again" and one for "invalid".
7. Put a failed message on its new channel, and remove it from the old one, in one transaction.
8. Set the alert up, and let it fire once.

Hand over

9. Give the design engineer the failure channels, their owners and the runbook rows.

## Tests that prove it
- Let a message expire while it waits. It lands in the dead letters as "expired", and the handler was never called.
- Send a malformed message. It lands in the invalid messages after one delivery.
- Take the provider down and bring it back. The message that still counts goes out, and the expired one is a dead letter.
- Let the provider refuse for good. The outcome is on the business object, there is no second attempt, and both failure channels are empty.
- Send a valid message with a wrong request. The sender gets an answer, and both failure channels are empty.
- Raise an unexpected error in the handler. The message is still there. After the limit it is a dead letter with a reason.
- Move an old message back after a newer one was processed. The state stays right.
- Put an entry in each failure channel. The alert fires.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| A catch-all `except` that passes, or only logs | Failures are swallowed |
| A failure channel without a metric or an alert on its size | Nobody will look |
| Typing errors of customers among the invalid messages | An application error in the wrong place |
| A retry loop that treats every error the same | Hopeless messages are retried, and good ones run out of attempts |
| A job that moves everything back on a schedule | Nobody checked the three conditions |
| Phone numbers or addresses in a failure channel | Protected data is stored where nobody guards it |

## When to push back
- **The design has no failure channel, or no owner for one.** Show a message that would vanish, or one that nobody would find.
- **The design's delivery limit is over before a normal outage is.** Show the arithmetic: limit, pause and lifetime.
- **The design wants failed messages to go back automatically.** Show a message that is too old, and one that would arrive in the wrong order.
- **The design sends business refusals to the dead letters.** Show who would get the alert, and who can really fix it.

## Watch for
- A provider that changes its format. The first sign is a rising number of invalid messages.
- An expired message that is moved back. It isn't useful any more, even if its cause is fixed.
- Many application errors of one kind. Count them. The wording may confuse customers.

## Done when
- Every kind of failure has one place, and a test that shows it.
- Every failure channel has an owner, an alert that has fired once, and a first action.
- The delivery limit outlasts the longest lifetime. Where messages never expire, it outlasts a long outage.
- No failure channel holds protected data.

## Then open
- `cache/failure/endpoints.md`: to remove a message only when its work commits.
- `cache/failure/retries.md`: to choose the pause and the number of attempts.
- `cache/failure/transformation.md`: when invalid messages point to a translator.
- `cache/failure/publish_and_subscribe.md`: for sequence numbers, when messages come back out of order.
- `cache/failure/watching_and_changing.md`: to build the alerts.
