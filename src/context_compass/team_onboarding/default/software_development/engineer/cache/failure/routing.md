# Message routing: coding version

Purpose
- Send every message to the right place by rules that live in one spot, and split and rejoin work without losing a piece.

Use it when
- A message can go to different places, and something in the message decides which.
- You split a file or a batch into single pieces, and someone has to know when all of them are done.
- You combine several results or replies into one.
- A flow has several steps, and has to remember where it is while it waits.
- The design entry or the design ticket names a Content-Based Router, a Recipient List, a Splitter, an Aggregator, a Scatter-Gather or a Process Manager.

## Don't use it when
- There is one destination. Send straight to its channel. Every extra step adds latency and hides the flow a little more.
- The interested parts change often, and each one can decide for itself. Publish the message. A router has to know every destination, and changes with each of them.
- The flow is a single step. It needs no Process Manager.
- The choice is a business decision, such as whether a customer may still cancel. Ask the part that owns the rule.

## What it looks like in code
Inside one application, a router is a lookup and a splitter is a loop. The names still earn their place. They say where the rule lives, and they raise two questions: where does a message go that no rule matches, and when is a set complete?

| Pattern | What it does | In code |
| --- | --- | --- |
| **Content-Based Router** | Picks one channel by what is in the message | A mapping from a value to a channel, with a default |
| **Message Filter** | Lets through what fits, and drops the rest | One condition and one output |
| **Recipient List** | Works out who gets the message, and sends each a copy | A function that returns the list |
| **Splitter** | Turns a message with repeated elements into one message for each element or group | A loop that stamps each part with the set's identifier and its position. The size of the set travels with the parts, or goes to the Aggregator first |
| **Aggregator** | Collects related messages, and publishes one | Stored state for each set, a completeness condition and a deadline |
| **Scatter-Gather** | Asks several repliers, and combines the replies | A Recipient List when you choose whom to ask, or a Publish-Subscribe Channel when anyone may answer. An Aggregator behind it |
| **Process Manager** | Keeps the state of a sequence, and decides the next step | A state table, and a stored state for each case |

A router with a route for everything else:

```python
CHANNEL_BY_METHOD = {"courier": "courier requests", "locker": "locker requests"}


def route(header: dict[str, str]) -> str:
    """Return the channel for a parcel. The message itself doesn't change."""
    return CHANNEL_BY_METHOD.get(header.get("delivery_method", ""), "invalid messages")
```

A Splitter and its Aggregator:

```python
from dataclasses import dataclass, field
from typing import Optional


@dataclass(frozen=True)
class Part:
    run_id: str  # new for every run: a failed run can be repeated on the same day
    position: int
    body: str


def split(run_id: str, items: list[str]) -> list[Part]:
    return [Part(run_id, position, item) for position, item in enumerate(items, start=1)]


@dataclass(frozen=True)
class Report:
    run_id: str
    missing: list[int]
    rejected: list[int]


@dataclass
class RunAggregator:
    """Open one for each run when you split it."""

    run_id: str
    size: int
    outcomes: dict[int, str] = field(default_factory=dict)

    def add(self, position: int, outcome: str) -> Optional[Report]:
        if position in self.outcomes:
            return None  # a repeat, already counted
        self.outcomes[position] = outcome
        return self.report() if len(self.outcomes) == self.size else None

    def report(self) -> Report:  # the deadline calls this too
        missing = [n for n in range(1, self.size + 1) if n not in self.outcomes]
        rejected = sorted(n for n, outcome in self.outcomes.items() if outcome != "applied")
        return Report(self.run_id, missing, rejected)
```

When both lists are empty, the whole run was applied. The Aggregator knows the size before any result arrives. If it took the size from the first result, a run without any result would never be reported. When the last part arrives after the deadline, this Aggregator reports a second time, and that report is complete. The other way is a closed set, which puts late parts aside. In a real system, store its state. In memory, a restart loses every set that is still open.

When is a set complete?

| Strategy | It is complete when | Watch for |
| --- | --- | --- |
| **Wait for All** | Every expected part has arrived | It needs the expected count, and a timeout |
| **Time Out** | A set time is over | It decides on whatever has arrived |
| **First Best** | The first answer is there | It ignores all others |
| **Time Out with Override** | A good enough answer arrives, or the time is over | Someone has to say what is good enough |
| **External Event** | A business event arrives, such as the end of the day | It decides on whatever has arrived |

## Rules
- **Give every router a route for messages that match no rule.** Why: values turn up that nobody planned for. What breaks: the message vanishes without an error. Send it to the Invalid Message Channel. Only a Message Filter may drop messages, because that is its job.
- **Route on facts in the message. Leave business decisions with the part that owns them.** Why: that part has the rule and the current state. What breaks: a router that decides whether a pickup may still be canceled has taken over the job of Pickups.
- **Leave the message as it is.** Why: a router only says where a message goes. Changing it is a translator's job. What breaks: a message changes on its way, and nobody looks for that in a router.
- **Take a message and pass it on in one transaction.** Why: a router that crashes between the two has consumed the message and published nothing. What breaks: the message is lost.
- **Give every Aggregator a correlation key, a completeness condition and a timeout.** Why: one lost message stalls a set that waits for all. What breaks: a nightly file stops halfway, and the next morning looks normal but is wrong. Decide too how the parts are combined into one result.
- **Correlate a set by an identifier for the run, not by its date.** Why: a run that failed can be repeated on the same day. What breaks: the results of two runs end up in one report.
- **Report missing and rejected parts separately.** Why: a missing part was lost on the way, and a rejected one has bad data. They need different work. What breaks: "incomplete" alone tells nobody what to do.
- **Use a Process Manager only for a sequence with state, waits or branches. Give each state a timeout, and say what happens then.** Why: the whole flow runs through it, so it can become a bottleneck. It can solve almost any routing problem, which makes it tempting everywhere. What breaks: a coordinator for single steps adds work, and hides the real design question.
- **Undo a finished step with a compensation.** Why: no transaction covers your database and an outside provider, so a finished step can't roll back. A **compensation** is a later step that reverses an earlier one in business terms. A refund is one. Ending the process isn't, because it reverses nothing. What breaks: a flow that counts on a rollback leaves a customer charged for a pickup that no longer exists.
- **Let the Process Manager send its decisions as commands.** It subscribes durably to the events that it needs, and sends each job to one receiver. Why: a job such as a refund must be done by exactly one. What breaks: a separate subscriber that pays refunds on its own. It has to repeat what the Process Manager knows, and its absence would be a bug.

## Steps
Plan
1. Write the **routing table** on the design ticket:

| Router | Input | Rule | Outputs |
| --- | --- | --- | --- |
| Delivery router (Content-Based Router) | parcels to deliver | The delivery method in the header | courier requests, locker requests, and invalid messages for anything else |
| Shipment splitter (Splitter) | the nightly shipment file | One message for each parcel | parcels to register |
| Shipment aggregator (Aggregator) | results from Parcels | By run. Wait for All, with the count from the file. Deadline at 5:30 | shipment report: complete, or what is missing and rejected |

2. Set each deadline before the moment when people start to rely on the result. Take that moment from the design.
3. For a Process Manager, write a **state table**. Take the states and the timeouts from the design. If one is missing, ask the architect. Here is one for a parcel that owes import duty:

| State | Waiting for | Timeout | On timeout or failure |
| --- | --- | --- | --- |
| duty asked | "duty paid", which leads to released, or "duty refused". Matched by the duty request's identifier | 5 days | After a refusal, send the parcel back to the sender. After a timeout, ask the provider first whether the duty was paid |
| released | "delivered", which ends the process, or "refused at the door", which leads to refund asked | 3 days | Put it on the depot's list |
| refund asked | the outcome of the refund | 1 hour | Ask the provider what became of it. Then send the same command with the same idempotency key, so that the provider recognizes the repeat. After three attempts, put it on a person's list |

Build

4. Keep each rule in one mapping or one function.
5. Make each routing step one transaction.
6. Store the state of every Aggregator and every Process Manager.

Hand over

7. Give the design engineer the routing table and the state table as you built them.

## Tests that prove it
- Send one message for each route, and one that no rule matches. The last one lands in the invalid messages.
- Compare a message before and after the router. It is the same.
- Crash between taking a message and passing it on. The message is still on the input channel.
- Let all parts arrive, in any order. There is one report.
- Lose one part. Nothing is reported before the deadline. Then the report names the missing part.
- Lose all parts. The deadline still brings a report.
- Repeat one result. It counts once.
- Run the same file twice on one day. There are two reports.
- For each state of a Process Manager, test the message that it waits for, the timeout and the failure.
- Check in the build that every router has a default route.

## What a break looks like
| In the code | What is wrong |
| --- | --- |
| A dispatcher without a default case | Unknown messages vanish |
| Business conditions in the routing rules or in a broker's configuration | The router decides for the part that owns the rule |
| Open sets that no deadline ever closes | One lost message stalls them |
| Results that are grouped by date | Two runs get mixed |
| One "workflow" service that every message passes through | A Process Manager for flows that need none |

## When to push back
- **The design puts a business rule in a router or a broker.** Show the part that owns the rule. Ask to route on the fact, and to let that part refuse.
- **The design splits a batch, and doesn't say when it is complete.** Show what people see the next morning when one part got lost. Ask for the deadline, and for who gets the report.
- **The design puts a Process Manager on a flow with one step.** Show that there is no state and no wait. Ask for a plain command.
- **The design expects a step at an outside provider to roll back.** Show that no transaction covers it. Ask what the compensation is.

## Watch for
- Routers hide the overall flow. Keep a list of each component's channels, or let messages record their history.
- One central Message Broker for everything can become the bottleneck. Several specialized ones avoid that, but their connections can turn into a tangle.
- A part that has to be handled in its original order. Routing and parallel workers don't keep the order.

## Done when
- The routing table matches the code, and every router has a default route.
- Every set has a key, a completeness condition, a deadline and someone who gets the report.
- Every state has a timeout, and a next step.
- No router makes a business decision or changes a message.

## Then open
- `cache/failure/endpoints.md`: to take a message and pass it on in one transaction.
- `cache/failure/dead_letters.md`: for messages that no rule matches.
- `cache/failure/publish_and_subscribe.md`: when the receivers should decide for themselves, or when order matters.
- `cache/failure/orchestrated_sagas.md`: when a Process Manager has steps to compensate.
- `cache/describing/state_machines.md`: to write the states and what moves between them.
- `cache/processing/pipes_and_filters.md`: when the flow is a chain of steps that each change the data.
