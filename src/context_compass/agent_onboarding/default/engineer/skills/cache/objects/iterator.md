# Iterator: coding version

Purpose
- Let callers walk the same collection independently, and make it clear what a finished walk has covered when the collection changes.

Use it when
- Two callers walk the same data at their own pace, and one must not move the other's position.
- The data can change during a walk, and someone relies on having seen all of it.
- A walk has to stop and resume, or it covers more data than you want in memory.
- Callers reach into the storage, or repeat the same index arithmetic.

## Don't use it when
- A loop over a small, unchangeable sequence does the job. The language already gives each loop its own position. Return the sequence in a fixed order, and write no iterator class.
- You only expect to need paging. Add it when the amount of data calls for it.

## What it looks like in code
Decide first what a change does to an open walk. Hiding the list behind `next` leaves that question open.

| Promise | When the data changes | What the caller may conclude |
| --- | --- | --- |
| Snapshot | The walk keeps the old items, the old order and the old values | A finished walk covers the named version |
| Restart | The walk ends as stale, and the caller starts again | The partial walk and the full one after it can be told apart |
| Live view | The walk goes on with the current data | Good for browsing. An item that moves behind the position is missed, and another can come twice |

- The **aggregate** is the collection that hands out iterators. An **iterator** holds the position of one walk.
- With an external iterator, the caller asks for the next item. With an internal one, the collection calls your function for each item. Then say what it means when that function finishes, asks to stop or fails.

A driver and a report both read the stops of a delivery route, while someone moves a stop. This is the snapshot promise, with a **checkpoint**, a saved position for resuming:

```python
from collections.abc import Iterator
from dataclasses import dataclass


@dataclass(frozen=True)
class Stop:
    parcel: str
    minute: int


@dataclass(frozen=True)
class Checkpoint:
    route: str
    revision: int
    after_parcel: str


@dataclass(frozen=True)
class RouteSnapshot:
    """One version of a route. The stops are unchangeable and in order."""

    route: str
    revision: int
    stops: tuple[Stop, ...]

    def __iter__(self) -> Iterator[Stop]:
        return iter(self.stops)

    def resume(self, checkpoint: Checkpoint) -> Iterator[Stop]:
        if (checkpoint.route, checkpoint.revision) != (self.route, self.revision):
            raise ValueError("The checkpoint belongs to another version")
        done = [stop.parcel for stop in self.stops].index(checkpoint.after_parcel)
        return iter(self.stops[done + 1 :])
```

Every change makes a new snapshot. One function fixes the order for all of them, so this checkpoint doesn't have to name it:

```python
def take_snapshot(route: str, revision: int, stops: list[Stop]) -> RouteSnapshot:
    if len({stop.parcel for stop in stops}) != len(stops):
        raise ValueError("A parcel appears twice")
    in_order = sorted(stops, key=lambda stop: (stop.minute, stop.parcel))
    return RouteSnapshot(route, revision, tuple(in_order))
```

## Rules
1. **Each walk has its own position.** With one shared "current item", a report that starts over sends the driver back to the first stop.
2. **The order is stated, with a tie-break.** Otherwise two items with the same time can swap places between two reads. A resumed walk then skips one and repeats the other.
3. **The walk says what a change does to it: snapshot, restart or live view.** The caller draws a conclusion from a finished walk. Without the promise, "I have seen everything" may be wrong.
4. **A snapshot keeps the values too, not only the order.** If it keeps a list of names and fetches today's values, it shows a mix that never existed.
5. **A checkpoint names the collection, its version, the order and the last item that was finished.** A bare position points to another item in another version.
6. **The checkpoint is written after the output is known to have succeeded.** Getting the next item proves that a row was read. It doesn't prove that anyone processed it. If the output and the checkpoint can't be saved together, make a repeat recognizable, or report that the result is uncertain.
7. **Empty, finished and failed look different.** An error that looks like the end gives a short report that seems complete.
8. **Someone closes what the walk has opened, also after an early exit or an error.** The caller can leave in the middle. An internal iterator can keep a file or a connection inside one call.

## Steps
1. **Plan:** ask what each caller concludes from a finished walk. The answer picks the promise.
2. **Plan:** check whether a plain loop over an unchangeable sequence already keeps it. Compare the memory for kept versions with the real amount of data.
3. **Build:** unchangeable items first, then the snapshot with its order, then the iterator. Add checkpoints only if someone has to resume.
4. **Hand over:** tell the design engineer the promise, the order, how long old versions and checkpoints are kept, and who closes what the walk opens.

## Tests that prove it
- Two walks in turns: each one gets every item.
- Change the order and a value while a walk is open: the walk still gives the old ones. This catches a design that freezes only the list of names.
- Resume: the rest comes, and nothing comes twice. A checkpoint from another version is refused.
- An empty collection, and a finished walk that is asked again.
- Paged reads: a later page still comes from the version where the walk began.
- Leave early, and fail in the middle: the file or the connection is closed.

```python
import pytest


def test_an_open_walk_keeps_the_old_order_and_the_old_values() -> None:
    first, second, third = Stop("A", 10), Stop("B", 20), Stop("C", 30)
    monday = take_snapshot("monday", 1, [third, first, second])
    driver, report = iter(monday), iter(monday)
    assert next(driver) == first and next(driver) == second
    changed = take_snapshot("monday", 2, [first, second, Stop("C", 5)])
    assert next(iter(changed)) == Stop("C", 5)
    assert list(driver) == [third] and list(report) == [first, second, third]
    with pytest.raises(ValueError):
        changed.resume(Checkpoint("monday", 1, "B"))
```

## What a break looks like
- A `current` field on the collection itself.
- An offset into a list that changes.
- A checkpoint that holds only a row number, or that is saved before the output.
- A method that returns the internal list.
- A generator that swallows an error and simply ends.

## When to push back
- The design asks for an iterator class, and a loop would do. Proof: the size of the data, and the fact that no caller resumes or reads during a change. Offer an unchangeable sequence in a fixed order.
- The design promises "every item" on a live view. Proof: a test that moves one item behind the position and loses it. Ask for a snapshot or a restart.
- The store can't keep an old version for as long as a walk takes. Proof: a later page that comes from a newer version. Ask which weaker promise is acceptable.

## Watch for
- Built-in iterators. Many leave open what a change during the walk does. Read what yours promises.
- Walks that look alike but differ in their order or their promise. Offer them under separate names. One name for all of them hides the difference.
- Removing a custom iterator. Keep the public way to loop. Checkpoints that are still valid have to work until their agreed lifetime is over.

## Done when
- The promise, the order and the tie-break are written down, and each has a test.
- A change in the middle of a walk is tested with a new order and a new value.
- Every way out of a walk closes what it opened.
- No caller sees the storage.

## Then open
- `cache/objects/visitor.md`: several operations run over the same items.
- `subjects/work_in_the_background.md`: the walk is a long job that has to survive a restart.
