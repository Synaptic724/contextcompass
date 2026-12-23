# Responsibility-driven design: coding version

Purpose
- Turn the responsibilities in the design into code where every rule has one home, every channel asks it, and a change to one object stays inside it.

Use it when
- You add or change a rule that several places reach, or a new channel to an old rule.
- The design entry or the design ticket says that this part uses responsibility-driven design (RDD).
- One "manager" class reads the fields of the others and decides everything.
- The same business condition shows up in a page, a message handler and a job.
- You have to decide where a check belongs, or who recovers from a failure.

## Don't use it when
- The code mostly moves data between a form and a record. One procedure for each action is shorter, and a newcomer can read it from top to bottom.
- There are two rules and one screen. One class that holds both is easier to follow than four that ask each other.
- The work is a pipeline: read, check, translate, save. Write the steps, not a set of cooperating objects.
- The design doesn't name this method. Don't bring it in on your own. Suggest it in your plan, and show the places that repeat the rule.
- The design chose the centralized style for this task. Keep the decisions in that controller. Don't spread them out on your own.
- A shared function for each rule, inside a transaction, already gives one answer everywhere. Move the rule into an object only when you have a reason: the fields that it reads keep changing, or copies keep turning up.

## What it looks like in code

| In the design | In the code |
| --- | --- |
| An object with a purpose | Usually a class. With one responsibility and no state, a function. Small ones can share a module |
| The purpose sentence | The docstring of the class |
| A responsibility | One or more methods that read as requests, such as `reserve`, `cancel` and `deliver` |
| Knowing something | Store it, work it out, or ask whoever knows. Clients can't tell which one it is, so you can change it later |
| A collaborator | Passed in from outside. Everybody can see the dependency, and a test can replace it |
| A role, which is a set of responsibilities that different objects can play | An interface (a `Protocol` in Python) when several objects play it, or when you want to name what a client relies on. Otherwise just the methods that the client calls |
| A contract | The signature gives the shape, the docstring gives the terms, and tests check the promises |
| A walk-through | A test that replays it |
| A refusal that the contract names | An ordinary answer, with its reason |
| A broken precondition (something that had to be true before the request) | A mistake in the program. It fails loudly |
| A failure from outside | Caught where the outside is touched, and reported in the words of the role |

**One rule, one home.** The order decides about its own life. The stock decides about the last item. The desk decides nothing.

```python
from threading import Lock
from typing import Dict, List, Union

class Order:
    """Knows where it is in its life, and decides what that still allows."""
    def __init__(self, item: str) -> None:
        self._item, self._state = item, "reserved"
    def holds(self, item: str) -> bool:
        return self._item == item and self._state != "canceled"
    def cancel(self) -> bool:
        if self._state != "reserved":
            return False
        self._state = "canceled"
        return True

class Stock:
    """Knows which order holds which item. The only one that decides whether one is left."""
    def __init__(self, on_hand: Dict[str, int]) -> None:
        self._on_hand, self._lock = dict(on_hand), Lock()
        self._orders: List[Order] = []
    def reserve(self, item: str) -> Union[Order, str]:
        with self._lock:  # decide and record in one step
            if sum(order.holds(item) for order in self._orders) >= self._on_hand[item]:
                return "none left"
            self._orders.append(Order(item))
            return self._orders[-1]
    def release(self, order: Order) -> bool:
        with self._lock:  # the stock holds the step, and the order still decides
            return order.cancel()

class OrderDesk:
    """Receives each request, from any channel, and hands the decision to its owner."""
    def __init__(self, stock: Stock) -> None:
        self._stock = stock
    def cancel(self, order: Order) -> str:
        return "canceled" if self._stock.release(order) else "can no longer be canceled"
```

- The stock never reads the order's state. It asks `holds`. The order can store a date instead of a state tomorrow, and nothing else changes.
- Only the stock calls `order.cancel()`. A page that calls it directly goes around the step.
- After a yes, the desk tells whoever has to react, such as the waiting list. The stock and the order know nothing about that.
- An unknown item raises a `KeyError`. The edge has already checked the name, so this is a mistake in the program, and it fails loudly.
- The lock works for one running program. With several copies, the step has to move into the database: a transaction that takes a lock before it checks, or a constraint that rejects the clash. A transaction alone can still save an old decision.

**An interfacer at the edge.** It speaks the provider's language on one side, and the role's language on the other.

```python
from typing import Callable

class TextGateway:
    """Talks to the text provider. Translates, and holds no business rule."""
    def __init__(self, send: Callable[[str, str], None]) -> None:
        self._send = send
    def deliver(self, address: str, text: str) -> bool:
        try:
            self._send(address, text)
        except ConnectionError:
            return False  # the role's own word for a failure, not the provider's
        return True
```

**Whoever asked recovers.** The gateway only reports. The sender knows what the message was for, so it knows what to try next.

```python
from typing import List, Mapping, Protocol, Sequence, Tuple

class NoticeChannel(Protocol):
    def deliver(self, address: str, text: str) -> bool: ...

class NoticeSender:
    """Asked for the delivery, so it recovers: the next channel, and then a person."""
    def __init__(self, channels: Mapping[str, NoticeChannel]) -> None:
        self._channels = channels
        self.to_phone: List[str] = []
    def send(self, customer: str, contacts: Sequence[Tuple[str, str]], text: str) -> None:
        if not any(self._channels[name].deliver(address, text) for name, address in contacts):
            self.to_phone.append(customer)
```

## Rules
- These thirteen rules have the same words in the architect's version, so that you can argue about the same sentence. Under each one is the reason, and what breaks without it.

1. **Each decision has one owner.** Everyone else asks that owner and acts on the answer. Nobody repeats the check.
   - Why: copies of a rule drift apart. One owner protects every channel at once, with one set of tests.
   - What breaks: the new mobile page drops one state from its copy. Customers there can't cancel an order that the website still lets them cancel.
2. **A decision goes to the object that has the facts.** When the facts belong to several objects, the one that relates them holds the step, and asks each owner while it holds it.
   - Why: an object that decides with borrowed fields depends on how others store them. And an answer that was given before the step can be old when you use it.
   - What breaks: someone stores a length instead of an end time, and every rule that read the end time has to change.
3. **Only an object changes its own state,** through an operation that first checks whether its life allows the change. Nobody sets another object's state.
   - Why: the check and the change belong together. A setter goes around the check.
   - What breaks: a job marks an order as canceled after the customer has picked it up.
4. **A shared limit is checked and saved in one step.** Every writer goes through that step, and it reads the facts after the step has begun.
   - Why: a check and a later save are two half-decisions. Someone else fits in between.
   - What breaks: the website and the counter both hear "one left", and both sell it.
5. **A coordinator asks, passes on and reports.** It holds no business rule.
   - Why: every channel passes through it, so a rule there looks handy. With each rule, it learns more about the others, and soon every change goes through it.
   - What breaks: you get the "manager" back that the design took apart.
6. **Each control center has one chosen style,** with its reason, and similar tasks work alike.
   - Why: a reader who knows one of them can find their way in the next.
   - What breaks: control turns up anywhere, and nobody can say where a rule lives.
7. **The edge checks form and identity once, and the inside trusts it.** A business rule is not a form check, and it stays with its owner.
   - Why: repeated checks fall out of step, make the code brittle and slow it down.
   - What breaks: checks sit everywhere, and nobody knows which one counts. Or someone removes "none left" as a double check, and the last item is sold twice.
8. **Every precondition is checked at a named edge, or the object that owns the decision refuses it.** Nothing falls in between.
   - Why: the inside relies on it without looking.
   - What breaks: a well-formed request with an unknown kind gets in, and fails in a way that nobody planned.
9. **A client relies on what a role promises,** never on the data inside the object that plays it.
   - Why: then the object can change its inside, and another object can take its place.
   - What breaks: a screen sorts the stored rows by itself, and the next storage change breaks it.
10. **An interfacer translates, and holds no business rule.** It reports a failure in the words of its role.
    - Why: a reply, a link and a page have to meet the same rule. And the caller shouldn't have to learn the provider's status codes.
    - What breaks: the chat assistant has its own idea of when an order can be canceled.
11. **A failure is handled as close to it as possible:** where the outside is touched, then by whoever asked, and only last by whoever directs the work.
    - Why: the closest one knows what failed. The one who asked knows what it was for.
    - What breaks: a gateway retries forever, or hides the failure, and nobody phones the customer.
12. **A rule that changes on its own schedule gets its own owner.**
    - Why: the change stays in one small place, with its own tests.
    - What breaks: the refund period sits inside the order, and a new refund policy means changing how orders live.
13. **Nothing is built for a case that nobody has yet.**
    - Why: every extra object is one more stop on the way to the rule.
    - What breaks: an interface with one implementation, and everybody has to look through it.

## Steps

**Plan**
1. Read the walk-throughs, the contracts and the decisions, not only the list of objects. They carry the reasons.
2. Walk your change through the objects as they are now. Use only what each one knows. Write down each gap: a missing responsibility, or a missing collaborator.
3. Name the owner of each rule that you touch, and the request that you will send it.
4. Name the edge that makes each precondition true for your channel.
5. Say what keeps "decide and record" together, and for how many running copies that works.
6. Say who recovers from each failure, and after how many tries it stops.
7. List what stays untouched. If your change reaches into a second part, say why.

**Build**
1. Write the purpose sentence as the docstring first. If you can't write it, the object isn't clear yet.
2. Build what the object does for others. Then add the private helpers that this needs.
3. Move a rule to its owner before you use it from a second place.
4. Pass the collaborators in.
5. Replay the walk-throughs as tests, the failing ones included.
6. Decide last how the facts are stored.

**Hand over**
- Say which rule lives where, which walk-through each test replays, and what you decided about storage and locking.
- Say where the order of the messages differs from the walk-through. That is fine as long as no decision has moved to another owner.

**When you inherit a class that does too much.** Pull it up a level before you change it.
1. Write what each method is responsible for, as knowing, doing or deciding.
2. Give each line the kind of object that it implies: information holder, structurer, service provider, coordinator, controller or interfacer.
3. Several kinds in one class show what to split out. A class that sells the stock, sends the texts and reads the supplier's list has three reasons to change.
4. Check your summary against what the code really does.
5. Pick the cases to replay before and after. Then move one responsibility at a time.

## Tests that prove it

| What must hold | The test |
| --- | --- |
| The cooperation | Replay each walk-through with the real objects: the good case, the known failures and the edge cases |
| A contract, after yes | The new claim is there, and no limit is broken |
| A contract, after no | Everything is exactly as it was. Compare the state before and after |
| One owner | Ask the same thing through every channel. The website, the counter, the text reply and the link give the same answer |
| One step | Two requests for the last item start at the same moment. One gets it, and one is refused |
| The edge | Each malformed request stops there, with a reply that helps. The inside is never called |
| The log | One request leaves one entry, with the person and the reason |
| Recovery | Let the first channel fail. The next one is used. With no other channel, a person gets the task |
| The clock | Work that is due runs once, also when the clock ticks twice. Work that isn't due stays |
| A policy on its own | Test both sides of the limit, such as one minute before and one minute after the refund period ends |
| A hidden inside | Change how one object stores its data. No other file changes, and the same tests pass |

- Test one responsibility through its contract, and replace its collaborators with stand-ins.
- The same results prove nothing about the style. A central controller and a delegated design can pass the same tests. The difference shows in what the next change touches.

## What a break looks like

| In the code | What is wrong |
| --- | --- |
| Classes with fields only, and one manager that reads them and decides | The data came first, and the behavior never moved in |
| One class that imports most of the domain and branches on other objects' states | The overgrown controller |
| The same condition in a page, a handler and a job | Nobody owns the rule |
| `if order.state == ...` followed by `order.state = ...`, outside the order | Someone else decides about the order's life |
| A screen that checks, and then saves | Two half-owners |
| Every method checks the same ids and names again | Nobody has decided where the edge is |
| A method that calls one other method with the same arguments and returns its result | An object that only passes on |
| `manage`, `process`, `handle` or `do`, with several unrelated jobs inside | The responsibility was never stated |
| Classes named after the kinds, such as `OrderStructurer`, that do little | The kinds were used as a template |
| An interface with one implementation, and no second one planned | Built for an imagined need |
| A business condition in a page, a gateway or an import | A rule in an interfacer |

## When to push back
- Bring the walk-through or the test that shows it.

| What you found | The proof to bring |
| --- | --- |
| The rule's owner lacks a fact, and can only get it from inside another object | The step where it gets stuck. Name the object that relates the facts |
| A precondition that no edge checks, and that no object refuses | A well-formed request that gets in and fails |
| A rule that needs more than its owner can know, such as a limit for the whole shop | The rule, and the facts that it needs |
| A responsibility that doesn't fit the purpose sentence | Both sentences |
| A chain where most objects only pass the request on | The chain, and the shorter one |
| The task has few rules and one path | The list of callers, with one name on it. Offer one object, or one procedure |
| The lock in the design doesn't cover every running copy | How many copies write, and the order of events that sells one item twice |
| A subclass that cancels something its parent promised | The promise, and the client that relies on it |

## Watch for
- **"May you?" outside the step.** The order says yes, another request cancels it, and then you act on the old yes. Ask inside the step.
- **One reply for two causes.** The inside trusts the edge, so it may not tell an unknown item from one that is sold out. When a new channel forgets the check, the answer is wrong and looks normal.
- **A fix in the channel that complained.** The report comes from the mobile page. The rule lives in the order. Fix it there.
- **The word "controller".** In GRASP it is the first object that receives an operation. Here it is the object that decides and directs others.
- **Names.** Write `Order`, not `OrderRecord`, when it decides something. "Manager" hides what a class does.
- **Trust in something outside your region.** Hand it a copy, check the result afterward, and have another way ready when it fails.
- **A second decision about something that is settled.** A refund that was paid stays paid. Let the object that knows refuse the second one.
- **Work that the clock starts.** It needs a receiver like any other event, and the receiver decides what is due.

## Done when
- You can point to one place for each rule that you touched, and every channel asks it.
- No class sets the state of another, or decides from its fields.
- Every collaborator is passed in, and every class has a purpose sentence.
- Pages, gateways and imports only translate.
- Every walk-through is a test, the failing ones included, and all of them pass.
- The step that decides and records is whole for the number of copies that really run.
- Every failure from outside ends with a named one who recovers.

## Then open
- `cache/principles/grasp.md` when you look for the owner of a new rule.
- `cache/principles/refactoring.md` when you take an overgrown class apart.
- `cache/objects/adapter.md` when you wrap an outside system.
- `cache/failure/retries.md` when a failed call may be tried again.
- `cache/storage/unit_of_work.md` when the step has to hold across several objects in a database.
- `cache/storage/transaction_script.md` when a plain procedure is enough.
- `cache/construction/test_driven.md` when you would rather find the roles through tests.
- `cache/domain/object_oriented.md` when identity, states and late answers are the hard part.
- `subjects/contracts_between_parts.md` when you change what a request promises.
