# State: coding version

Purpose
- Make one object answer the same calls differently as it moves through its life cycle, with every allowed and every refused step in one visible place.

Use it when
- Several operations repeat a switch on the same status field, and the cases need different data or change on their own.
- The same action is allowed on one way in and refused on another.

## Don't use it when
- The life cycle is small and its conditions are stable. Use a table with a row for each state and action. It shows every allowed step at once, behind the same calls and with the same refusals.
- The behavior depends on a setting or a policy, not on what has happened to the object. That is Strategy.

## What it looks like in code
- The **context** is the object that callers know. It hands each call to its current state.
- A **concrete state** holds the behavior for one condition. A **transition** replaces the current state. A **guard** is the condition under which it may.

Fill in the table before you write code, whichever form you choose. For a parcel at a pickup point:

| State | Cancel | Collect |
| --- | --- | --- |
| Registered | Before the pickup time: move to Canceled. From then on: refuse | From the pickup time on: move to Collected. Earlier: refuse |
| Canceled, final | Refuse | Refuse |
| Collected, final | Refuse | Refuse |

As a table in code, the plain way:

```python
from datetime import datetime

NEXT = {  # (state, action, before the pickup time): next state
    ("registered", "cancel", True): "cancelled",
    ("registered", "collect", False): "collected",
}


def step(state: str, action: str, now: datetime, pickup: datetime) -> tuple[str, str]:
    """Returns the next state and the outcome. Everything without a row is refused."""
    following = NEXT.get((state, action, now < pickup))
    if following is None:
        return state, f"can't {action}: {state}"
    return following, following
```

As state objects:

```python
class ParcelState:
    """Refuses everything. A concrete state adds what it allows."""

    name = "unknown"

    def react(self, action: str, now: datetime, pickup: datetime) -> "tuple[ParcelState, str]":
        return self, f"can't {action}: {self.name}"


class Cancelled(ParcelState):
    name = "cancelled"


class Collected(ParcelState):
    name = "collected"


class Registered(ParcelState):
    name = "registered"

    def react(self, action: str, now: datetime, pickup: datetime) -> "tuple[ParcelState, str]":
        if action == "cancel" and now < pickup:
            return Cancelled(), "cancelled"
        if action == "collect" and now >= pickup:
            return Collected(), "collected"
        return super().react(action, now, pickup)


class Parcel:
    """The context. It keeps its identity. Only its state changes."""

    def __init__(self, pickup: datetime) -> None:
        self._pickup = pickup
        self._state: ParcelState = Registered()

    def request(self, action: str, now: datetime) -> str:
        self._state, outcome = self._state.react(action, now, self._pickup)
        return outcome
```

## Rules
1. **Every pair of state and action has an outcome that the caller sees.** That includes a refusal. If a repeat isn't an error, it gets an answer of its own, such as "already collected". A pair that nobody thought of ends as a silent nothing, and the caller reports success.
2. **The object keeps its identity. Only its state changes.** Other code holds on to the object. If a transition makes a new one, that code goes on with the old state.
3. **The state proposes the next state. The context commits it.** The context is also the place for rules that hold in every state. Otherwise each state needs its own copy of them.
4. **Guards and time limits are checked where the change is saved.** Check the expected revision there too, the version that the request was made for. Two requests can both see a state that allows them, and a timer or a screen can be late. A test on one object in memory shows neither.
5. **The data of one object stays with that object.** A state without data can be shared. A state with a counter or a waiting request can't. Otherwise two objects count together.
6. **Saved state holds facts and a version, not a class name.** The name doesn't bring back the waiting request, the time limit or the decision.
7. **Record the new state before you call someone who can answer at once.** Otherwise the answer arrives while the object is still in the old state.
8. **A late answer counts only for the request that is still open.** Keep the identity of that request in the state. Otherwise an answer to an earlier one changes a state that has moved on.

## Steps
1. **Plan:** fill in the whole table: action, guard, next state, outcome. Every empty cell is a question for the architect.
2. **Plan:** choose the form. State objects pay off when the states have data of their own, or when their behavior changes at different times. Otherwise take the table.
3. **Build:** the common call first, with a refusal as its default. Then the states or the rows, then the context.
4. **Build:** put the guard and the revision into the write, and send every way in through the same call.
5. **Hand over:** tell the design engineer the table, the final states, what each state stores, and how stored states are read after a release.

## Tests that prove it
- Every cell of the table, through the public call.
- Each time limit: just before it, exactly at it, and after it.
- The same action twice, and the same action in two states with two different outcomes.
- An old request, with a revision that has moved on.
- Two requests compete, through the real store: one wins, and the other is refused.
- Save and load each state, and go on from there. Load records from the release before.

```python
def test_the_moment_of_pickup_belongs_to_collecting() -> None:
    pickup, before = datetime(2027, 3, 1, 9), datetime(2027, 3, 1, 8)
    parcel = Parcel(pickup)
    assert parcel.request("collect", before) == "can't collect: registered"
    assert parcel.request("cancel", pickup) == "can't cancel: registered"
    assert parcel.request("collect", pickup) == "collected"
    assert parcel.request("collect", pickup) == "can't collect: collected"
    assert step("registered", "cancel", before, pickup) == ("cancelled", "cancelled")
    assert step("registered", "cancel", pickup, pickup)[0] == "registered"
```

## What a break looks like
- Classes that are only labels, while one switch does all the work. The switch is the machine then, and a table is more honest.
- Code that sets the status field directly.
- A guard that exists only on the screen.
- A refusal that returns nothing.
- A shared state object with a counter in it.

## When to push back
- The design asks for state objects, and the life cycle is small. Proof: the filled table, and the fact that no state has data of its own, or behavior that changes at a different time. Offer the table behind the same calls.
- A cell of the table is empty. Proof: the state, the action, and how a caller gets there. Ask. Don't choose the answer yourself.
- Two ways in give different answers for the same action. Proof: both calls, with their results. Ask which one is right before you merge them.
- The design relies on a timer for a limit. Proof: a request that arrives after the limit and before the timer. Offer to check the limit in the write.

## Watch for
- A new action. It can touch every state object. Check that the table is still complete.
- States inside states, or two states at once that don't depend on each other. A statechart describes them better than either form.
- Removing it. When the behaviors shrink to a few stable rows, put the table behind the same calls and run the same tests. Keep the readers for stored states until the records are moved or have expired. If callers rely on a state that would disappear, propose the new contract first.

## Done when
- No cell is empty, and each one has a test.
- Every way in uses the same call, and no other code sets the state.
- Guards, limits and the revision are checked in the write.
- States that the last release stored can still be read.

## Then open
- `cache/describing/state_machines.md`: the life cycle has timers, late answers, requests that cross, or states inside states. An action here is an event there, and final is terminal. A revision there goes up only when the thing that a reply or a timer answers has changed.
- `cache/objects/strategy.md`: the choice comes from outside, not from the object's own past.
- `subjects/rules_that_must_never_break.md`: two requests compete for the same change.
