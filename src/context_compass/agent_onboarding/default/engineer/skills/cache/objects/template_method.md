# Template Method: coding version

Purpose
- Keep one fixed sequence and its checks in one place, while subclasses fill in the steps that differ.

Use it when
- A framework already expects subclasses, and all of them have to follow the same steps.
- Releases keep fixing the same order in workflows that are otherwise separate.
- Subclasses copy the whole public operation to change one step of it.

## Don't use it when
- One step varies, and there is no inheritance yet. Write a function that takes this step as an argument. It keeps the same order and the same checks, with a smaller dependency.
- The variants differ only in labels. One function with options is enough.
- The workflows look alike, but they finish or publish at different moments. They are different procedures.

## What it looks like in code
- The **template method** is the public operation of the base class. It runs the sequence.
- A **primitive operation** is a step that every subclass has to supply. A **hook** is an optional step with a default.

A shop prints a packing list in several formats.

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    code: str
    grams: int


class PackingList(ABC):
    """build() owns the checks and the order. A subclass only formats."""

    def build(self, items: tuple[Item, ...]) -> str:
        if len({item.code for item in items}) != len(items):
            raise ValueError("An item is listed twice")
        in_order = tuple(sorted(items, key=lambda item: item.code))
        return self.heading() + self.render(in_order)

    def heading(self) -> str:
        """An optional hook. The default is no heading."""
        return ""

    @abstractmethod
    def render(self, items: tuple[Item, ...]) -> str:
        """A required step. The items are checked and in order."""


class BoxLabel(PackingList):
    def heading(self) -> str:
        return "Contents\n"

    def render(self, items: tuple[Item, ...]) -> str:
        return "\n".join(f"{item.code}: {item.grams} g" for item in items)
```

The same promise without a base class:

```python
from collections.abc import Callable


def build_packing_list(
    items: tuple[Item, ...], render: Callable[[tuple[Item, ...]], str], heading: str = ""
) -> str:
    if len({item.code for item in items}) != len(items):
        raise ValueError("An item is listed twice")
    return heading + render(tuple(sorted(items, key=lambda item: item.code)))
```

## Rules
1. **The base class owns the order and the checks. A subclass fills in the steps that are left open.** A variant with its own copy of the sequence soon accepts other input, or counts something twice.
2. **The input is checked before the first open step runs.** Otherwise a subclass has already written half of an output for input that is then refused.
3. **A step gets only what it needs.** Pass it the result of the fixed steps, in a form that it can't change. With the raw input, a subclass can count again in its own way, or show what was left out on purpose.
4. **A required step has no default. An optional hook has a deliberate one.** If a required step does nothing when someone forgets it, the gap looks like success.
5. **A step doesn't publish, save or decide the outcome, unless the design says so.** If a hook sends something in the middle and a later step fails, half a result is out. Changing who may publish changes the contract of the whole workflow.
6. **Building a result isn't delivering it.** The caller that stores or sends it has failures of its own, and reports them itself.
7. **Hooks don't pass hidden data to each other.** Otherwise their order becomes a secret contract. Let the fixed sequence hand the data over.
8. **Nobody goes around the public operation.** In Python, a subclass can still redefine it, and every check is gone. Review the subclasses for this, or move the fixed steps into a function of their own.

## Steps
1. **Plan:** write the sequence, and mark each step as fixed, required or optional. For each open step, write what it gets, what it returns and what its failure means.
2. **Plan:** count the open steps. If there is one, and no framework asks for subclasses, plan the function.
3. **Build:** the fixed sequence with its checks first, then the variants.
4. **Build:** register the variants the way the framework does.
5. **Hand over:** tell the design engineer the sequence, which steps are open, which of them may publish, and where variants are registered.

## Tests that prove it
- The same input through two variants: the same content in the same order, in two formats.
- Refused input, with a variant that fails as soon as one of its steps is called.
- A variant that leaves the hook alone, and one that replaces it.
- Each open step fails once: no later step claims success. No step is skipped, and none runs twice.
- The variants as the framework registers them. If a test puts a variant together by hand, it can miss that production calls a redefined operation.

```python
import pytest


class FailsWhenReached(BoxLabel):
    def heading(self) -> str:
        raise AssertionError("Refused input has reached a step")


def test_refused_input_never_reaches_a_step() -> None:
    mug = Item("mug", 300)
    with pytest.raises(ValueError):
        FailsWhenReached().build((mug, mug))
```

## What a break looks like
- A subclass that redefines the public operation.
- A hook called `after_render` that sends an e-mail.
- A field that one hook sets and the next one reads.
- A required step with an empty default.
- A step that gets the whole raw input, although it only formats.

## When to push back
- The design asks for a base class, one step varies, and no framework asks for subclasses. Proof: the variants, with the single method that differs. Offer the function that takes the step.
- The variants finish at different moments. Proof: the point at which each one is complete or published. Offer separate procedures that share only the steps that are really the same.
- The design lets a step publish, and a later step can fail. Proof: a test in which the result is out and the workflow has failed. Ask who may publish, and when.
- The design plans a hook for a variant that nobody has asked for. Offer to leave it out until someone does.

## Watch for
- The cost for others. Everyone who writes a subclass has to understand the sequence and every open step. A new stage can change every subclass.
- A Factory Method, a step in which the subclass chooses the object to create. It can be one of the steps. Creating the object and running the sequence are still two jobs.
- Removing it. Keep the public operation, and replace the base class with one function that takes the step. Move the subclasses that others wrote before you remove their hooks. Run refused input, every format and the real entry point against the new version.

## Done when
- Every open step has its input, its result and its failure written down.
- Refused input reaches no open step.
- Two variants pass the same tests for content and order, through the real registration.
- No subclass redefines the public operation.

## Then open
- `cache/objects/strategy.md`: the varying step is passed in as a function or an object.
- `cache/objects/factory_method.md`: the subclass chooses which object is created.
- `cache/principles/solid.md`: a subclass has to keep the promises of its base class.
