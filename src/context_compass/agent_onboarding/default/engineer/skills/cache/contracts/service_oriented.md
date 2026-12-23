# Service-oriented design: coding version

Purpose
- Build services that keep their promises, and consumers that rely on nothing but those promises.

Use it when
- The design entry or the design ticket says that your part offers a service or uses one.
- You are about to read or write another part's table, because it's faster.
- A consumer needs several calls for one business goal.
- A call got no answer, and you don't know whether it worked.
- You add or change an operation, a field or an outcome that others rely on.
- You connect a job, an import or an outside provider.

## Don't use it when
- One screen uses one database, and there's no outside provider. Write the functions, and keep a short list of modules. Say so in your plan.
- A helper has one caller, and no outsider needs it. It stays a function.
- The question is how the code inside a service is built. This method leaves that open.

"Service" doesn't mean a separate program. Don't add HTTP, a registry or a bus because the design uses the word. Where a service runs is another decision, and the design says so.

## What it looks like in code
- **One module for each service,** named after a business task, such as `pickups`. It has a small public module, such as `pickups.api`. Everything else is private.
- **Types for the contract.** The request, each outcome and the reasons for a refusal are types that the consumers import.
- **One operation for one business goal,** with the check and the change inside it.
- **An adapter around each outside system.** It belongs to the service that uses the system.
- **A worker** that calls the outside providers, and sends the events that were saved with a change.

A coarse operation that survives a retry. A real one saves the change, the key and the answer in one database transaction:

```python
from dataclasses import dataclass
from typing import Literal, Union

RefusalReason = Literal["no place left", "key reused"]


@dataclass(frozen=True)
class BookPickup:
    request_key: str  # made by the consumer, and the same on every retry
    window: str  # the hours in which the van comes


@dataclass(frozen=True)
class Booked:
    reference: str


@dataclass(frozen=True)
class Refused:
    reason: RefusalReason


class Pickups:
    """Owns how full each window is. The check and the change are one operation."""

    def __init__(self, places: dict[str, int]) -> None:
        self._places = dict(places)
        self._answers: dict[str, tuple[BookPickup, Union[Booked, Refused]]] = {}

    def book(self, request: BookPickup) -> Union[Booked, Refused]:
        if request.request_key in self._answers:
            first, first_answer = self._answers[request.request_key]
            return first_answer if first == request else Refused("key reused")
        answer: Union[Booked, Refused] = Refused("no place left")
        if self._places.get(request.window, 0) > 0:
            self._places[request.window] -= 1
            answer = Booked(f"pickup-{len(self._answers) + 1}")
        self._answers[request.request_key] = (request, answer)
        return answer
```

This one saves refusals too, so a customer who tries again after a refusal needs a new key. It looks a key up without its consumer, so every key has to start with the consumer's name.

## Rules
Rules 1 to 11 are the architect's rules too, with the same words and numbers.

1. **Every exposed service traces to a need.** It names its consumers, and links to a goal or a use case. One that has neither is removed or stays internal.
   Why: services that nobody needs are costly to manage. What breaks: you maintain and test promises that serve nobody.
2. **Every service has one provider that answers for it:** for its description, its behavior and its failures, even when others do part of the work.
   Why: otherwise a wrong promise or a failure belongs to nobody. What breaks: a handler writes into the data of three services, and none of them notices.
3. **Every exposed service has a description.** It says what the service does and with what effect, how to use it, which policies apply, and what isn't promised.
   Why: consumers rely on whatever they can see, even on accidents. What breaks: a screen keeps this morning's list of open windows, and offers full ones.
4. **Consumers rely only on the interface and the description.** They never read the provider's tables or import its private code.
   Why: then the provider can change how it works, and nobody else has to change. What breaks: a new column in one service stops the others.
5. **Each service owns its data.** No other service writes it. Others ask through the interface.
   Why: a second writer brings a second and weaker copy of the rules. What breaks: a nightly import skips the rules, and nobody sees that it failed.
6. **Every decision about exposure is recorded:** for whom, at which level, and why. That includes the candidates that were turned down or put off.
   Why: whoever comes later can see that it was decided, and for which reason. What breaks: an internal operation gets an outside caller, and nobody agreed to it.
7. **Every contract covers failure:** what a refusal means, what an unknown outcome means, and what the consumer may do next.
   Why: after a lost reply, a consumer that knows only "yes" and "no" has to guess, and both guesses can hurt. What breaks: two pickups, or none.
8. **A contract changes in the design first.** Its consumers are listed, and the change is checked against each of them before it ships.
   Why: all consumers usually share one running service, so a change reaches them all at once. What breaks: the consumer that nobody thought of.
9. **The check and the change are one operation of the service that owns the rule.** A consumer may look first, but what it saw decides nothing.
   Why: between the look and the change, another consumer can get the same yes. What breaks: a van with more stops than places.
10. **Every outcome that spans services has one owner.** It notices when the process stops halfway, and takes the step that makes it right.
    Why: each step is already committed in its own service, so nothing rolls back by itself. What breaks: an offer that nobody answered stays open, and the next customer never hears of it.
11. **A new outcome breaks every consumer that takes the unexpected for a success.** Version the behavior, not only the fields. A new field that consumers may ignore is usually fine.
    Why: all the fields can stay the same while the meaning changes. What breaks: an old page says "You're booked" to a customer who still has to pay.

These rules are only about the code.

Offering a service
- **Give every outcome its own type, and every refusal a reason from a fixed list.** Then each consumer can prove that it handles them all.
- **Take everything that you need in the request.** With two running copies, the next call can reach the other one. A half-finished choice stays on the screen. A hold or a quote is saved under its own identifier, with an end time, so any copy can serve it.
- **Guard the rule with one transaction or one constraint for each operation.** Otherwise two calls at the same moment both pass the check.
- **Save the request key and the answer in the same transaction as the change.** The same key with the same details gets the first answer. The same key with other details is refused. Otherwise a reused key books something else, and nobody notices.
- **Say how far a key reaches, how long it lasts, and which answers you don't save.** Outside that reach or after that time, a repeat is a new request. A request whose answer wasn't saved, such as one that was refused before any work began, can simply be sent again.
- **Check the policy and log the access inside the service** that owns sensitive data. Otherwise every screen has to do it, and one missed check is a leak.
- **Don't call an outside provider inside the transaction.** Save the work, and let the worker do it. Otherwise the provider's outage stops your core operation.
- **Save events in the same transaction as the change.** Each subscriber is a consumer, and has to cope with repeats.
- **Check who is calling before you record anything from an outside party.** Refuse a call that fails the check, and log it.
- **Read the contract version from each outside request.** Return a new outcome only to a caller that names a version that has it. That caller can't import your types, so publish them, or an example for every outcome.

Using a service
- **Make the key before the first try, and keep it for every retry.** A new key means a new intention. Only you know whether two tries mean the same one.
- **Handle every outcome by name, and never take one that you don't know for a success.** An `else` that means "it worked" turns the next new outcome into a false success. If you're released together with the service, fail on it. If the service can change before you do, give it a careful text instead.
- **Give "no answer" a status of its own.** What comes next depends on the provider's terms:

| The provider... | After no answer |
| --- | --- |
| Recognizes a repeated key, and still remembers it | Try again with the same key |
| Doesn't, but can tell you the status | Ask. Use another route only if it wasn't done |
| Can do neither | Do what the design says: risk a duplicate, or risk a gap. The owner chose that, so don't choose it yourself |

- **Read how far the provider's key reaches.** It may hold for one region only, or for one day. Outside that, your retry is a new order.
- **Don't use a second provider to settle an unknown outcome.** It can't know what the first one did.
- **Treat a copy of another service's facts as advice.** That service's events feed it, the design says how old it may be, and it never decides what that service decides. A report reads through the interfaces too, or from a reporting copy, and never from the tables.

Working across services
- **Go through the service that owns the rule, every time.** A customer who accepts a freed window books through the same operation as everybody else, and can be refused.
- **Look for your own stalled work on a schedule.** The service that owns an outcome checks its own open offers and holds. It doesn't wait for a person to notice. If the offer's message was refused, end the offer at the next check. If nobody knows whether the message went out, wait until the offer ends. Don't send it again.
- **Make the step that fixes it safe to repeat.** Derive the refund's key from the payment, such as `refund-` and the payment's number, so that a retried refund can't pay twice. Never send it under the payment's own key. The provider would answer with the old payment, and pay nothing back.

## Steps
Plan
1. Find the service in the design: its owner, the facts that it owns, its description, its version and its consumers. The design entry says where the description is. If your part will be a new consumer, say so.
2. List every outcome that you will return or receive, with the refusals and with "no answer".
3. Say where the rule is guarded, and what that transaction saves: the change, the key with its answer, and the events.
4. If you change a contract, go through its consumers one by one. Say which ones change, and why the others don't have to. One that hears only of finished bookings never meets a new outcome such as "held until it's paid".
5. If you rely on an outside provider, find that behavior in its terms, and note the date.

Build
1. Write the request, the outcomes and the reasons as types.
2. Build the operation with its guard. Test it alone, with fakes for the other services.
3. Build each consumer against a fake, with a check that it handles every outcome.
4. Add the adapters and the worker.
5. Run the boundary check below. Then run the whole path with the real neighbors.

Hand over
1. Name each operation, outcome, event and consumer that you added or changed.
2. Name the provider terms that the code relies on, and how long keys and statuses last.
3. Say who notices a stalled case, and how.

## Tests that prove it
Each consumer has a check like this one. It fails as soon as the contract gets a reason that the screen has no words for. `RefusalReason` comes from the contract above.

```python
from typing import get_args

COUNTER_SCREEN = {
    "no place left": "That window is full. Offer another one.",
    "key reused": "Start this booking again.",
}


def test_the_counter_screen_has_words_for_every_refusal() -> None:
    assert set(COUNTER_SCREEN) == set(get_args(RefusalReason))
```

| Do this in a test | It has to end like this |
| --- | --- |
| Run each service with fakes in place of the others | It passes. If it can't run, it depends on more than their interfaces |
| Run a consumer against a fake provider that's built differently | It still passes |
| Let two consumers take the last place at the same moment, against the real storage | One is booked and one is refused. Neither sees an error |
| Send the same request again with the same key, as if the reply got lost | The first answer, and one change |
| Send the same key with other details | A refusal, and no change |
| Send two halves of a conversation to two running copies | The second half still works |
| Let the provider give no answer | The status is "unknown", staff can see it, and nothing goes out by another route |
| Let the provider refuse | The status is "refused", which isn't "unknown". The other route may start |
| Stop a process between two services | The service that owns the process finds it on its own check, and makes it right once |
| Accept an offer after its end | A refusal, because the offer is over |
| Call as a partner with a bad signature | Refused and logged. Nothing is recorded |
| Call with an old contract version | No outcome that the old version doesn't have |
| Run the whole path under load, with both sides present | The promised time, measured where the contract says |

## What a break looks like
| In the code | What it means | Fix |
| --- | --- | --- |
| An endpoint for each table, with create, read, update and delete | The rules end up in the consumers | One operation for each business goal |
| A consumer calls "is there room?" and then "reserve" | Two consumers can both hear yes | Put the check inside the operation |
| Two code paths decide whether a window is full | Each application has its own copy of the service | Send both through one service |
| A handler that writes to the tables of several services | Nobody owns it | Call each of those services, and let one of them own the whole outcome |
| A nightly import that writes a service's tables | It goes around the rules. Its own checks can pass anyway | Let it call the service |
| A retry loop that makes a new identifier for each try | A lost reply becomes a second booking | One key for each intention |
| A timeout that's caught and saved as "failed" | An unknown outcome is hidden | A status of its own, and a rule for it |
| `else: return "You're booked"` | Any new outcome passes for a success | Name each outcome, and never show the rest as a success |
| "Sent" shown to staff as "the customer knows" | The promise says more than the fact | Say what the status means |
| Endpoints generated one for one from existing classes | Technology in place of a design | Start from what the consumers want to get done |

A small check finds the consumers that go around the public module:

```python
import ast

SERVICES = {"pickups", "routes", "customers", "notices"}


def private_imports(service: str, source: str) -> list[str]:
    """List every import of another service that doesn't go through its `api` module."""
    names: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module:
            names += [f"{node.module}.{alias.name}" for alias in node.names]
    return [n for n in names if n.split(".")[0] in SERVICES - {service} and n.split(".")[1:2] != ["api"]]
```

It knows services only as top-level packages. If yours sit inside another one, such as `shop.pickups`, adapt it first, or it finds nothing. Look for the table names of other services in SQL text in the same way. Neither check finds a job in another language, a database user with too many rights, or a meaning that drifted. Pair them with database rights for each service, and with the contract checks.

## When to push back
Bring proof, such as a failing test, a measurement or the provider's terms.
- **You're told to write another service's data, because it's faster.** That breaks rules 4 and 5. Measure it, and propose a faster operation on the service that owns the data.
- **A rule needs facts that two services have to change together.** The line between them is probably in the wrong place. Show the crash or the race between the two writes.
- **The contract doesn't say what a repeat gets back, how long a key lasts, or what "no answer" means.** You can't write the retry without it.
- **The design relies on something that the provider's terms don't say.** Bring the terms, with the date.
- **The operations are so small that each consumer has to put the rule together.** Show two consumers that both get a yes.
- **A new outcome is called compatible.** Show the consumer that turns it into a success.
- **An operation has one caller, no goal and no outsider.** Propose a function.

## Watch for
- **"Stateless" isn't "no data".** The service still saves bookings. It just doesn't remember conversations.
- **A new refusal reason.** It's a new outcome too. Run the check of every consumer.
- **Types that look complete.** They carry the shape, not the meaning. Only the description says that "booked" means a place in the van.
- **A refusal and no answer.** A provider that refuses has said no. One that you can't reach has said nothing.
- **One direction that works.** You can send messages and still never get the replies. Check both directions.
- **Speed that's measured in different places.** Your numbers and the provider's can both be right while the whole is too slow. Your own limiter can also waste what the contract allows, if it counts workers that aren't sending.

## Done when
- No other service's tables or private code are used, and the boundary check is clean.
- Every operation returns the outcomes of its contract, and no others.
- Every consumer passes its contract check.
- A repeat with the same key has one effect.
- "Unknown" is a status that staff can see, with a rule for what comes next.
- Every stalled case is found by the service that owns the outcome.
- Every operation, outcome and consumer that you added or changed is in your handover.

## Then open
- `cache/failure/idempotency_keys.md` - to build request keys
- `cache/failure/retries.md` and `cache/failure/timeouts.md` - when a provider can be slow or go quiet
- `cache/failure/transactional_outbox.md` - to save events or work together with a change
- `cache/contracts/event_driven.md` - when your service publishes events or reacts to them
- `cache/contracts/contract_first.md` - when both sides are built from an agreed contract
- `cache/contracts/component_based.md` - when a provider or a part gets replaced
- `cache/failure/orchestrated_sagas.md` - when one coordinator directs the steps across services
- `cache/objects/adapter.md` - to wrap an outside system
- `cache/deployment/modular_monolith.md` - when several services share one application
