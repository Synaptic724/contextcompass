# Watching and changing a messaging design: coding version

Purpose
- See what a running flow does, prove that it works from end to end, and change it without breaking the messages that are on their way.

Use it when
- Work crosses several channels, and nobody can say where a message is.
- You add or change a field in a message that is already in use.
- You add a subscriber, an outside system or a flow with several steps, or you remove a channel.
- You build the alert for a flow.
- The design entry or the design ticket names a Wire Tap, a Message Store, a Message History, a Smart Proxy, a Test Message or a Control Bus.

## Don't use it when
- The parts call each other directly, and are released together. The flow is visible in the code, and nothing is on its way while you change it.

## What it looks like in code
Loose coupling hides the flow, because no single part knows all of it. Choose by the question that you need to answer:

| Question | Pattern | In code |
| --- | --- | --- |
| Does the work that people wait for get done? | **Message Store**, filled by **Wire Taps** | Copy the key fields of each message where the flow starts and where it ends. Watch the age of the oldest one that hasn't ended |
| Is an outside service slow? | **Smart Proxy** | Code in the gateway that puts its own Return Address in the request, passes each reply on to the original one, and records the time between |
| Does the whole path work, or does it only run? | **Test Message** | A known input at the start, and a check of the known answer at the end |
| Where did this message go? | **Message History** | Each component adds its name to the message |
| Did the whole batch arrive? | The report of the **Aggregator** | An alert when the report is incomplete at the deadline |
| Can we switch a route without a release? | **Control Bus** | A way to change a router's rules without changing code, for example from test to production |
| Can we check messages on the way for a while? | **Detour** | A route through extra steps for validation, testing or debugging |
| Do old messages disturb the tests? | **Channel Purger** | Empty the channel before the test |

A Wire Tap, a Message Store, and the number to put the alert on:

```python
from dataclasses import dataclass, field
from typing import Callable

Send = Callable[[dict[str, str]], None]


@dataclass(frozen=True)
class Seen:
    """Key fields only. A full copy would be a second store of everything."""

    message_id: str
    channel: str
    due: int  # in minutes


@dataclass
class MessageStore:
    seen: list[Seen] = field(default_factory=list)

    def oldest_overdue(self, start: str, ends: set[str], now: int) -> int:
        """How many minutes the oldest unfinished message is overdue."""
        finished = {entry.message_id for entry in self.seen if entry.channel in ends}
        overdue = [
            now - entry.due
            for entry in self.seen
            if entry.channel == start and entry.message_id not in finished
        ]
        return max([0, *overdue])


def wire_tap(channel: str, send: Send, store: MessageStore) -> Send:
    """Send as before, and copy the key fields. The flow itself doesn't change."""

    def tapped(message: dict[str, str]) -> None:
        send(message)
        store.seen.append(Seen(message["message_id"], channel, int(message["due"])))

    return tapped
```

Put the failure channels into `ends` too. Otherwise one dead letter keeps this alert on forever. The failure channels have their own alert.

## Rules
- **Alert on the symptom that users feel, not only on the health of each component.** Why: every component can be up while the work isn't done. What breaks: all checks are green, and no notice has gone out since yesterday. Take the threshold from the design. It follows from the owner's answer to "How late is this still worth doing?"
- **Keep only key fields in a Message Store, never protected data.** Why: the identifier, the channel and a time are enough to see the flow. What breaks: full copies become a second store of the data that nobody guards, with no log of who reads it. They also add traffic.
- **Watch with a copy. Never read from the channel itself.** Why: on a Point-to-Point Channel each message goes to one receiver. What breaks: a monitor that reads from the channel takes messages away from the worker.
- **Send a Test Message with a known answer, and check the answer.** Why: a component can keep running and garble its output. What breaks: a check that only looks whether a reply came. Use a test customer whose address and number belong to you.
- **Change a format in this order: receivers learn the new one, senders switch, and the old one goes once no message in it remains.** Why: old and new have to live side by side while messages are still on their way. What breaks: a sender that switches first sends messages that nobody can read.
- **Say what happens to the messages that are on their way.** Why: a change doesn't only meet new messages. What breaks: messages that were queued before the release fail after it.
- **Drain a channel before you remove it.** Stop the senders, let the receivers finish, look through the dead letters and the invalid messages, and only then remove it. Why: a channel can still hold work. What breaks: a purge that throws useful messages away.

The safe order for each kind of change:

| Change | Safe order | What makes it safe |
| --- | --- | --- |
| A new field in a message | Receivers first, then senders. Then retire the old format | Format Indicator, a version in the header |
| A new subscriber | Subscribe it, durably if a missed message costs something. The publisher doesn't change | Publish-Subscribe Channel |
| A new outside system | Add an adapter and its translators at the edge. The inner messages don't change | Channel Adapter, Message Translator |
| A new flow with several steps | Add a Process Manager for this flow only | Process Manager |
| A channel that goes away | Stop, drain, check the failure channels, remove | Channel Purger, once nothing useful is left |

## Steps
Plan
1. Write down the symptom that users would notice first. Name the two points in the flow that show it.
2. For a change, find its row in the table above, and plan the releases in that order.
3. Give the design engineer what the docs patch needs, before you change any code:
   - what the message or the flow is today, and what it will be;
   - why, and which options you dropped;
   - who reads it, and what else is touched;
   - what happens to the messages that are on their way;
   - the tests that will show that the code follows the design patch.

Build

4. Add the taps and the alert together with the flow, not after the first incident.
5. Teach every receiver the new format, and release that. Then switch the senders.
6. Watch the invalid messages after each release. An unknown format shows up there first.
7. Remove the old format when no message in it is left on the channels or in the failure channels.

Hand over

8. Tell the design engineer the taps, the alert with its threshold, the Test Message, and the formats that are read now.

## Tests that prove it
- Take the provider down. The age of the oldest unfinished message rises, and the alert fires at the threshold. Bring the provider back. The age falls to zero.
- Let one message end in the dead letters. This alert doesn't stay on because of it.
- Read the Message Store. It holds no field from the list of protected data.
- Follow one message. Its history names every component that it passed, in order.
- Send one message in the old format and one in the new. Both go through.
- Send a message that breaks the new rule. It lands in the invalid messages.
- Garble the output of one component. The check of the Test Message fails.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| Health checks for processes and ports, and nothing else | Late work stays invisible |
| A monitor that receives from a Point-to-Point Channel | It takes messages away from the worker |
| Whole messages in the logs or in the store | Protected data is copied |
| A Test Message that only waits for any reply | Garbled output passes |
| A release that changes the sender first | Unknown formats among the invalid messages |
| A channel that is deleted with messages in it | Work is lost |

## When to push back
- **The design changes a message, and doesn't mention those on their way.** Show how many can be waiting at a release. Ask whether the old format stays readable, or the channel is drained first.
- **The design names no symptom to watch.** Show a failure in which every component is up. Ask how late is too late.
- **The design wants full copies of messages for debugging.** Show the protected fields in them. Offer key fields and a history.
- **The release plan switches the sender first.** Show the new message at an old receiver.

## Watch for
- A threshold that nobody chose. Without the owner's answer it is only a guess, so mark it as one.
- An alert that fires at night for work that nobody needs before the morning. Take the hours from the design too. If they are missing, ask the architect.

## Done when
- One alert follows the symptom, and it has fired once in a test.
- You can say for any message where it has been.
- Every receiver reads all formats that can still be on their way.
- Every removed channel was empty, and its failure channels were checked.

## Then open
- `cache/failure/commands_documents_events.md`: for the format version and the expiry.
- `cache/failure/dead_letters.md`: for the failure channels and their runbook.
- `cache/failure/routing.md`: for the Aggregator's report and for a new Process Manager.
- `cache/data/schema_evolution.md`: when stored data changes with the message.
- `subjects/changing_what_exists.md`: when the change is larger than one flow.
