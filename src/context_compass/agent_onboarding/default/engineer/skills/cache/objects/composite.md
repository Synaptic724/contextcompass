# Composite: coding version

Purpose
- Give one operation to a single thing and to a group of things, with agreed rules for combining results and for changing the groups.

Use it when
- Callers keep doing the same meaningful thing to one item, to a group, and to a group of groups.
- Several places branch on `is_group`, or each has its own recursive loop.
- A change in how a group adds up edits every caller.

## Don't use it when
- You only need rows under a heading. Use a list with a grouping function, or a dictionary keyed by group.
- The data is nested, but the items need no behavior of their own. Keep plain nested data and one recursive function.
- People have one fixed, flat view. Keep the list.
- The operation has no honest answer for a group. Settle its meaning first, or leave the operation on the single item.

## What it looks like in code
The **Component** is the shared operation. A **Leaf** is a single thing. A **Composite** holds children, which can be leaves or other groups. Here crates hold parcels and other crates.

```python
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Optional, Protocol

@dataclass(frozen=True)
class Parcel:  # the Leaf
    reference: str
    grams: Optional[int]  # None until it has been weighed

    def parcels(self) -> Iterator["Parcel"]:
        yield self

class Load(Protocol):  # the Component
    def parcels(self) -> Iterator[Parcel]: ...

@dataclass(frozen=True)
class Crate:  # the Composite
    label: str
    contents: tuple[Load, ...] = ()

    def parcels(self) -> Iterator[Parcel]:
        for item in self.contents:
            yield from item.parcels()

class NoTotal(Exception):
    """A parcel has no weight yet, or was reached twice."""

def total_grams(load: Load) -> int:
    grams: dict[str, int] = {}
    for parcel in load.parcels():
        if parcel.grams is None or parcel.reference in grams:
            raise NoTotal(parcel.reference)
        grams[parcel.reference] = parcel.grams
    return sum(grams.values())
```

The combining rules are visible here. Parcels come in the order in which they were packed. An empty crate weighs zero. A missing weight or a parcel that is reached twice means that there is no total.

There are three ways to let someone change the children:

| Form | Who has `add` and `remove` | The price |
| --- | --- | --- |
| Read-only, as above | Nobody. A separate step builds the tree | The build step and the way to publish a new version need their own checks |
| Safe | Only the group | Editing is a second way in, next to reading |
| Transparent | Every object, so callers see one interface | A single item has to refuse the call loudly |

## Rules
1. **Write down how results combine: the order, an empty group, a missing child, and a thing that is reached twice.** Why: a caller gets one number or one list, and can't see how it was made. What breaks: one screen counts a parcel twice, another counts it once, and both look right.
2. **Decide whether a visit counts a place or a thing.** Drawing visits every place, even when two places hold the same thing. A count of distinct things takes each one once. Why: both are useful, and they give different numbers. What breaks: a `seen` set for the whole walk, used while drawing, drops the second place.
3. **Say when a child didn't answer.** Keep each child's own result and time, or answer "unavailable" for the whole group. Why: nobody can see from outside that a child is missing. What breaks: "the latest scan in this crate", taken from the children that answered, says nothing about how current the crate is. "The oldest scan in a complete crate" does have a clear meaning, as long as a missing child makes the answer unavailable.
4. **Give each place its own identity when people can select or edit it.** Share only data that never changes. Why: a selection or an edit is meant for one place. What breaks: two places hold one object, and selecting one selects both.
5. **Look for a loop along the current path, not among everything seen so far.** Why: the same thing can have two places without any loop. What breaks: a legitimate second place is reported as a loop.
6. **Check the whole shape when a change is published, against the version that is still current.** This applies as soon as groups can be edited, or arrive from outside. Look for loops, and for a second parent when the design calls for a tree. Why: two moves can each be valid and make a loop together.

   ```text
   both planners read version 7
   planner one: put crate A into crate B    valid against version 7
   planner two: put crate B into crate A    valid against version 7
   both moves are stored: A is in B, and B is in A
   ```

   Publish a complete new version, and only if the version you checked is still the current one. The second planner then reloads and checks again. Or let every writer hold the same lock from the read, through the check, to the publication.
7. **Refuse an edit that an object can't carry out.** Why: the caller believes that a quiet call has worked. What breaks: `add` on a single item does nothing, and the new part is lost.
8. **Don't let a total promise more than it counts.** The weight of the parcels describes the list. Whether the van can take them is for the part that manages the van. Why: another load may already have the space. Say what the number counts, too. Two vans that are each free for 30 minutes give 60 van-minutes, and not one free hour.

The loop check runs from every crate of the new version. Two crates that hold each other no longer hang under the top crate, so a check that starts only there never reaches them.

```python
from collections.abc import Mapping

class LoopFound(Exception):
    """A crate would end up inside itself."""

def check_no_loop(contents: Mapping[str, tuple[str, ...]], crate: str, path: tuple[str, ...] = ()) -> None:
    if crate in path:
        raise LoopFound(" > ".join((*path, crate)))
    for inner in contents.get(crate, ()):
        check_no_loop(contents, inner, (*path, crate))
```

## Steps
**Plan**
1. Write down today's flat result: its order, its totals and what it shows for nothing.
2. Settle the four cases in rule 1. Ask the architect when the design doesn't say.
3. Settle who may change groups, and what happens with two changes at once, before any screen uses the tree.

**Build**
1. Put the same single items into one group. Check that one item and the whole still give the old results.
2. Add an empty group, a nested group and a repeated item.
3. Move the callers, and delete their loops and their `is_group` branches.

**Hand over**
1. Give the combining rules, and say how a changed tree gets published.
2. Say which identifiers people use to select or store a group.

## Tests that prove it
- The same call works on one item, on a nested group and on the whole, with the old order and totals.
- An empty group gives the agreed empty result.
- An item that is reached twice is refused or counted, as the rule says.
- A child that can't answer shows in the group's answer.
- Two overlapping moves that are each valid: the second one is refused, reloads, and then finds the loop.
- The rules for reading and the rules for changing have separate tests.

## What a break looks like
- A caller asks whether it has an item or a group.
- `add` on a single item does nothing and raises nothing.
- A total leaves out the children that didn't answer, and doesn't say so.
- A move updates one parent link, and nobody checks the whole shape.
- Every screen walks the tree by itself, in its own order.

## When to push back
- The design asks for one answer for a group, and doesn't say what a missing child does to it. Bring one tree and the two answers that it could give.
- Several people can edit nested groups, and the design has no rule for two edits at once. Bring the two moves above.
- The data has one level. Bring the list and the grouping function, with the same output.

## Watch for
- **A Decorator isn't a small Composite.** It surrounds one object and adds something. A Composite combines any number of children, even when a group happens to hold one. When you use both, check whether the added step runs for each item, for each group or once for the request.
- **Readers of an old version.** A reader that holds an unchangeable old version can finish with it, as long as old versions may be kept that long.
- **Removing it.** When the nesting goes away, flatten the tree into a stable order and keep the identifiers. If people still use group totals, or open a group by its reference, move them first.

## Done when
- No caller branches on item or group.
- The order, the empty group, the missing child and the repeated item are written down and tested.
- Two people can't make a loop together.
- The flat results from before still come out the same.

## Then open
- `cache/objects/decorator.md` when parts of the tree need an optional extra step.
- `cache/objects/flyweight.md` when thousands of items repeat the same heavy data.
- `subjects/rules_that_must_never_break.md` when several writers change the groups.
- `cache/principles/refactoring.md` when you replace loops that exist in several screens.
