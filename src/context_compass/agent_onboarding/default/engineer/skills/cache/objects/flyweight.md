# Flyweight: coding version

Purpose
- Cut memory when very many things repeat the same heavy data, without mixing up the things themselves.

Use it when
- A measurement shows that most of the memory holds many copies of a few heavy values that never change.
- A screen shows thousands of things that use a small, stable set of shapes, styles or images.
- Something is shared already, and drawing code writes a position or a "selected" flag into it.

## Don't use it when
- Nobody has measured. Counting how often a constructor is called is a start, but it doesn't tell you the bytes.
- A few values are known at startup. Share one unchangeable constant for each. You don't need a pool.
- There are few things, or their values are small. Copies keep behavior and lifetime obvious.
- There are nearly as many variants as things. The extra references and the table then cost more than the sharing saves.

## What it looks like in code
The **Flyweight** holds the intrinsic state: data that means the same wherever it's used. Extrinsic state belongs to one use, such as a position, and is passed in. The **FlyweightFactory** is a pool that hands out one shared object for each key. Here a map shows thousands of parcels with a dozen pin shapes.

```python
from collections.abc import Mapping
from typing import NamedTuple

Points = tuple[tuple[int, int], ...]

class ShapeKey(NamedTuple):  # everything that changes the outline, and nothing else
    kind: str
    revision: str

class Pin(NamedTuple):  # one thing on the map, with its own identity and state
    parcel: str
    at: tuple[int, int]
    selected: bool = False

class PinShape(NamedTuple):  # the Flyweight: unchangeable, nested values included
    outline: Points

    def placed(self, pin: Pin) -> Points:
        left, top = pin.at
        return tuple((left + x, top + y) for x, y in self.outline)

class ShapePool:  # the FlyweightFactory, one for each open map
    def __init__(self, outlines: Mapping[ShapeKey, Points]) -> None:
        self._outlines = dict(outlines)
        self._shapes: dict[ShapeKey, PinShape] = {}

    def shape(self, key: ShapeKey) -> PinShape:
        if key not in self._shapes:
            self._shapes[key] = PinShape(self._outlines[key])
        return self._shapes[key]
```

- A thing with a shape of its own can offer the same `placed` operation without going into the pool. It's then an UnsharedConcreteFlyweight. That's cheaper than inventing keys for shapes that never repeat.
- This pool isn't safe for overlapping callers that need exactly one object for each key. See rule 7.

## Rules
1. **Measure before you share.** Compare peak memory and drawing time under the same workload. Why: the memory may sit somewhere else, or the runtime may share the bytes already. What breaks: you maintain a pool, a key and a release rule, and save nothing.
2. **Share only what means the same everywhere and never changes.** Make it unchangeable all the way down, nested values included. Why: every use sees every change. What breaks: one pin is selected, and all pins of that kind light up.
3. **Keep identity, position and selection with each thing.** Pass them in when the shared value is used. Why: people select and edit things, not shapes. What breaks: a selection by shape picks hundreds of parcels.
4. **Put into the key what changes the shared value, and nothing else.** When a theme changes the outline, the theme belongs in the key. When it only changes a color that the drawing call accepts, pass the color in. Why: the key has to find the right value, and sharing pays only when keys repeat. What breaks: with too little in the key, a thing gets the wrong shape. With too much, hardly anything is shared.
5. **Give the pool a scope and an end.** Use one for each session, theme or device, wherever the values can really be reused together. Why: a pool for the whole program can grow without a limit, and a graphics resource may work on one device only.
6. **Release a value only when nobody uses it any more.** Dropping it from the table doesn't disturb the holders, because they keep their reference. Releasing the device resource behind it has to wait. Why: many things hold the same value. What breaks: a drawing job that is still running loses its shape.
7. **Don't rely on two equal values being the same object.** Why: after an entry was dropped, the next lookup makes a new object. Two callers at the same moment can also make two. When only one may exist, guard the creation, and dispose of a spare one safely.
8. **Keep private data out of the shared value.** Why: everyone who uses the pool can reach it.

## Steps
**Plan**
1. Measure a typical screen. Find out which values take the memory, and how many of them are equal.
2. Estimate. Sharing saves memory when `(N - K) * I > N * E + H`.
   - `N` is the number of things, and `K` is the number of variants.
   - `I` is the size of one heavy value in bytes.
   - `E` is what each thing needs extra for its reference and the passed-in state.
   - `H` is the size of the pool.
3. Try the smaller step first: one unchangeable value that is built once and passed in.
4. If that isn't enough, decide what belongs in the key, when a new revision starts, what stays with each thing, and when a value is released.

An example for step 2: 20,000 pins use 12 shapes of 4,096 bytes. Each pin needs 56 bytes extra, and the pool takes 2,048. That is 81,920,000 bytes without sharing and 1,171,200 with it. With 19,800 different shapes, sharing costs more than it saves.

**Build**
1. Move position and selection out of the shared value.
2. Create the pool where its scope begins, and drop it where the scope ends.

**Hand over**
1. Give both measurements, before and after, with the workload.
2. Name the key, the scope of the pool, and who releases the values.

## Tests that prove it
- Two things with the same key get the same shared value. Moving or selecting one changes nothing about the other.
- A new revision gives a new value, and a holder of the old one can still draw with it.
- Every part of the key, changed alone, gives another value.
- When only one object may exist for each key: overlapping callers get the same one.
- The same workload with and without sharing: peak memory and drawing time.

A test that two references are the same object shows reuse on that path. It says nothing about the bytes that were saved.

## What a break looks like
- A shared object has a field that is written after it was created, such as `last_position` or `selected`.
- A frozen object holds a list or a dictionary.
- A dictionary at module level only grows.
- The key contains the identifier of a single thing.
- Code compares shared values with `is` to find out whether they are equal.
- A customer's name sits in a shared value.

## When to push back
- The design names a Flyweight, and nobody has measured. Bring the profile, and show where the memory really goes.
- One shared constant already meets the memory budget. Bring the numbers.
- The design identifies things by their shared object. Bring two things that turn into one.

## Watch for
- **Time.** Looking up the pool, computing positions again and waiting for a lock cost time. Measure drawing, not only memory.
- **A Proxy solves another cost.** It delays loading a heavy thing. A Flyweight avoids copies of it. Decide which cost you have, and which of them releases the resource.
- **Inside a Composite.** Leaves can share a Flyweight, as long as each keeps its own place and reference.
- **Removing it.** Choose the right version when the screen is put together, and pass the value in directly. Keep the selection tied to the thing. Let running jobs finish with their values before the pool goes.

## Done when
- Both measurements exist, and the saving is worth the pool.
- Nothing in a shared value can change.
- Selecting, moving or editing one thing leaves all others alone.
- The pool ends with its scope, and nothing is released while it's in use.

## Then open
- `cache/objects/composite.md` when the things form a tree.
- `cache/objects/proxy.md` when loading is the cost, not the copies.
- `subjects/goals_that_can_be_checked.md` when you have to prove an agreed memory or speed limit. When there is none, ask the architect.
