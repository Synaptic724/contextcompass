# Facade: coding version

Purpose
- Give callers one entry point for a common use of several parts, with a result that is honest about what it checked.

Use it when
- Several callers repeat the same calls to the same parts, and mean the same thing by the result.
- Two screens show different versions of the same thing, because each one puts it together itself.
- Files change together whenever the way to put the result together changes.

## Don't use it when
- One caller needs two independent answers, and decides what to do with each. Call the parts directly.
- It's one sequence with the same failure handling everywhere. A plain function is the same entry point. A class helps when several related operations share the same parts.
- The callers mean different things by "complete". Keep an entry point for each, and share the lookup.
- You would wrap a whole subsystem and don't know its common uses yet. Wait for a real one. Two callers that need the same check are enough for one function.

## What it looks like in code
The **Facade** knows which parts can answer, and how their answers fit together. Here a shop's pickers need an order with a shelf for each item. The order names the revision of the shelf map that it was planned with. A revision is a named version that never changes.

```python
from collections.abc import Mapping
from typing import NamedTuple, Optional, Protocol

class Order(NamedTuple):
    number: str
    shelf_revision: str
    skus: tuple[str, ...]

class ShelfMap(NamedTuple):
    revision: str
    shelf_of: Mapping[str, str]

class PickingList(NamedTuple):
    shelf_revision: str  # the rows are true for this shelf map
    rows: tuple[tuple[str, str], ...]

class Orders(Protocol):
    def snapshot(self, number: str) -> Optional[Order]: ...

class ShelfMaps(Protocol):
    def at_revision(self, revision: str) -> Optional[ShelfMap]: ...

class NotReady(Exception):
    """A required input is missing, or belongs to something else."""

class PickingDesk:  # the Facade
    def __init__(self, orders: Orders, shelf_maps: ShelfMaps) -> None:
        self._orders, self._shelf_maps = orders, shelf_maps

    def open(self, number: str) -> PickingList:
        order = self._orders.snapshot(number)
        if order is None or order.number != number:
            raise NotReady("There is no verified order")
        shelves = self._shelf_maps.at_revision(order.shelf_revision)
        if shelves is None or shelves.revision != order.shelf_revision:
            raise NotReady("There is no matching shelf map")
        if any(not shelves.shelf_of.get(sku, "").strip() for sku in order.skus):
            raise NotReady("An item has no shelf")
        return PickingList(shelves.revision, tuple((sku, shelves.shelf_of[sku]) for sku in order.skus))
```

An order that really has no items gives a list without rows, and that is a success. An order that can't be read gives `NotReady`.

## Rules
1. **Say what "ready" means, and answer "ready" only when every required input was checked.** Why: callers act on a positive result without looking behind it. What breaks: a picker leaves with a list that lacks two shelves.
2. **Never show a missing input as an empty one.** Empty is an answer only when the part itself says that there is nothing. Why: both look the same on a screen, and lead to different actions. What breaks: an order that couldn't be read looks like an order without items.
3. **Name an optional input that is missing.** Give the rest, and say what isn't there. Do this only when people can do useful work with the rest. Why: they can work around a gap that they see. What breaks: a missing count looks like a count of zero.
4. **Get agreement from a shared version, not from the order of the calls.** This matters when the parts change separately. Ask the second part for the version that the first one names, and check the version that comes back. Why: reading one part after the other proves only that you read them in that order. Either can change in between. What breaks: two pickers see different shelves for the same order. The check itself is worth nothing when a part changes the content of a version that should be fixed.
5. **Several writes behind one call don't take effect as one unit.** Use one transaction, or written steps that can each be recovered. Say in the outcome which of them happened. Why: one call around two writes only hides that there are two. What breaks: the order was saved and the message wasn't, the caller hears "failed", and saves again.
6. **Leave the parts their own jobs.** The Facade knows the parts. The parts don't know the Facade. Why: each part has to know only its own job. What breaks: parts start to send each other messages through it. Then it coordinates them, and that is the job of a Mediator.
7. **Say which other ways in stay open.** Special callers can still use the parts directly, if that is agreed. When the Facade is the only allowed way in, enforce it with references, permissions and tests. Why: a convention closes nothing.
8. **Give each Facade one use.** Callers who may see less get a smaller one of their own. Why: every unrelated method widens what all its callers depend on. What breaks: a general `OrderFacade`, where partial results get lost among methods for unrelated work.

## Steps
**Plan**
1. Put the callers' own versions side by side. Compare what each does when an input is missing. If they differ for a good reason, keep separate entry points.
2. Write what "ready" means: every required input, every optional one, and the version that ties them together.
3. Ask what each part really guarantees about a version, and how long an old version can still be read.
4. For writes, list what the caller hears after each step that can fail.

**Build**
1. Write one operation with a named result and a named "not ready".
2. Keep in the result the version that it rests on.
3. Move one caller at a time, and delete the code that put the result together there.

**Hand over**
1. List the required and the optional inputs, and the ways to the parts that stay open.
2. For writes, list the outcome after each step that can fail.

## Tests that prove it
- Every required input is missing or wrong once: no order, another order, no shelf map, another revision, an item without a shelf or with a blank one. Each gives "not ready".
- An order that has no items gives an empty list, as a success.
- A part changes between the two reads: the result still belongs to one version, or it's "not ready".
- Every old caller still gets the outcomes that it had, for missing and for valid inputs.
- The second of two writes fails: the outcome says that the first one happened, and what is still pending.

## What a break looks like
- `or []` or `or {}` follows a call that can return nothing.
- Two parts are asked for their "current" version, one after the other.
- A caller uses the Facade, and then goes to a part for one more field of the same result.
- Two writes end in a single `True`.
- A part imports the Facade.
- The name covers a whole subsystem, and methods for unrelated work keep arriving.

## When to push back
- The design promises one consistent view, but the parts share no version. Bring the case where one part changes between the two reads. The ways out are a shared snapshot or a weaker promise.
- The design promises "save and notify" as one step. Bring the outcome when the second write fails.
- The design gives one entry point to callers with different ideas of "complete". Bring one missing input, and the two results that they need.

## Watch for
- **Lookalikes.** An Adapter translates an interface. A Proxy controls how one thing is reached. A Facade offers a simpler use of several things. It can call the other two without taking over their jobs.
- **Repeats.** Reading a named version again is safe. Repeating a write needs an answer of its own.
- **Removing it.** One part may later publish the complete view itself. Keep the outcomes the same during the move. Check missing and valid inputs through every caller, and delete the Facade when nobody depends on it.

## Done when
- No caller puts the result together itself.
- Every reason for "not ready" has its own test, and so has the valid empty result.
- When the parts change separately, the result names the version that it rests on.
- After a failed write, the outcome says what happened.

## Then open
- `cache/objects/adapter.md` when one of the parts has the wrong interface.
- `cache/objects/mediator.md` when the parts have to coordinate with each other.
- `cache/storage/service_layer.md` when the whole application needs such entry points.
- `cache/storage/unit_of_work.md` when several changes have to be saved as one.
- `cache/failure/transactional_outbox.md` when something has to be sent after a save.
