# Memento: coding version

Purpose
- Give an object undo for edits that change several values together, without opening its inside to the code that keeps the history.

Use it when
- One edit changes several values that only make sense together, and people expect to take it back.
- History code reaches into an object's fields to rebuild an old state.

## Don't use it when
- One old value describes the whole change. Keep that value, and put it back under the same guard: only if nobody has edited since. When a third small inverse like this turns up, share a helper. That is still no reason to copy the whole object.
- The effect has left the draft: a message was sent, or a place was given away. That needs an operation of its own, with today's checks.
- Someone needs to know what happened over time. That is an audit or a record of events, not undo.

## What it looks like in code
- The **originator** owns the state. It captures it, checks it and restores it.
- The **memento** is the record. In the sample it is a token, an object without content that stands for a snapshot inside the originator. The other form is a sealed value that carries the data.
- The **caretaker** keeps the memento together with the edit that it belongs to. It can't read it.

A teacher moves several pupils on a seating plan at once, and wants to take it back.

```python
from collections.abc import Mapping
from types import MappingProxyType


class SeatingPlan:
    """The originator. Only this class knows what a snapshot holds."""

    def __init__(self, seats: Mapping[str, str]) -> None:
        self._snapshots: dict[object, Mapping[str, str]] = {}
        self.seats: Mapping[str, str] = {}
        self.revision = 0
        self.replace(seats)

    def replace(self, seats: Mapping[str, str]) -> int:
        if len(set(seats.values())) != len(seats):
            raise ValueError("Two pupils share a seat")
        self.seats = MappingProxyType(dict(seats))
        self.revision += 1
        return self.revision

    def capture(self) -> object:
        token = object()
        self._snapshots[token] = self.seats  # safe to share: nobody can change it
        return token

    def restore(self, token: object, expected_revision: int) -> int:
        if self.revision != expected_revision:
            raise ValueError("The plan has changed since this edit")
        if token not in self._snapshots:
            raise ValueError("This plan doesn't have that snapshot")
        return self.replace(self._snapshots[token])

    def forget(self, token: object) -> None:
        self._snapshots.pop(token, None)
```

The caretaker's side, for one level of undo:

```python
def edit(plan: SeatingPlan, seats: Mapping[str, str]) -> tuple[object, int]:
    """Returns the undo entry. A refused edit leaves the older entry valid."""
    token = plan.capture()
    try:
        return token, plan.replace(seats)
    except ValueError:
        plan.forget(token)
        raise


def undo(plan: SeatingPlan, entry: tuple[object, int]) -> None:
    token, expected_revision = entry
    plan.restore(token, expected_revision)
    plan.forget(token)  # only now: a refused restore keeps the entry
```

Once a newer edit has gone through, forget the token of the older one. Otherwise the snapshots pile up.

## Rules
1. **Only the originator reads a snapshot. The caretaker carries it.** The inside can then change without breaking the history. A history panel that rebuilds a state from old fields can build one that the originator would refuse.
2. **A snapshot shares nothing that can still change.** Copy all the way down, or use unchangeable values. If the outer list is copied and the items in it are shared, an edit changes the snapshot too. Undo then brings back the edited state.
3. **A restore needs the revision that the tracked edit made.** The revision is a number that goes up with every change. If it has moved on, someone else has edited, and a restore would wipe that out. In a shared store, check and write in one step. Otherwise another edit slips in between.
4. **A restore passes the same checks as an edit.** A way around them would let undo create a state that no edit could.
5. **A refused edit or restore changes nothing and keeps the undo entry.** Drop the old entry only after the new step has worked. Otherwise one failed attempt takes away the only way back.
6. **A restore makes a new revision.** It never goes back to the old number. Others compare revisions, and they have to see that something has changed.
7. **Undo covers the draft only.** What was published, sent or given away stays as it is, because others may have acted on it. Publishing a restored draft runs today's checks again.
8. **Every snapshot has a limit.** Write how many there are, how long they live, who may hold them, and what happens to an old format. Leave personal data out of them, or limit and log the access.

## Steps
1. **Plan:** ask which edits undo has to cover, and list the values that each one changes. If every edit has one value, plan an inverse instead.
2. **Plan:** write what happens after someone else's edit, after a restart, and when a snapshot is too old.
3. **Build:** capture and restore in the originator first, then the caretaker.
4. **Build:** if undo has to survive a restart, save the identity of the document, the format version, the data and the expected revision. A token in memory is gone by then.
5. **Hand over:** tell the design engineer what undo covers, the guard on the revision, the lifetime, and where snapshots are kept.

## Tests that prove it
- An edit that changes several values, then undo: all of them are back, under a new revision.
- An edit from another screen after the tracked one: undo is refused, the newer values stay, and the entry is still there.
- A refused edit: the older undo entry still works.
- A snapshot from another draft: refused.
- Change an inner value after the capture: the snapshot doesn't move.
- Something was published before the undo: it stays as it was.
- Stored snapshots, through the real store: too old, foreign, in an old format, and removed on time.

```python
import pytest


def test_undo_never_overwrites_a_newer_edit() -> None:
    plan = SeatingPlan({"Ann": "A1", "Bo": "B2"})
    undo(plan, edit(plan, {"Ann": "B2", "Bo": "A1"}))
    assert plan.seats == {"Ann": "A1", "Bo": "B2"} and plan.revision == 3

    entry = edit(plan, {"Ann": "C3", "Bo": "A1"})
    plan.replace({"Ann": "C3", "Bo": "C4"})  # another screen
    with pytest.raises(ValueError):
        undo(plan, entry)
    assert plan.seats == {"Ann": "C3", "Bo": "C4"}
```

## What a break looks like
- History code that reads or sets the fields of the object.
- A copy of the list, with items in it that are still edited in place.
- An undo entry that is dropped before the restore has worked.
- A restore that writes the old revision number back.
- An undo button on something that has already been sent.

## When to push back
- The design asks for snapshots, and each edit has one prior value. Proof: the list of edits with the values that they change. Offer the inverse, with the same guard and the same tests.
- The design promises undo after publishing. Proof: what others can already have done with the published version. Offer a new operation that corrects it.
- The snapshots of a large draft cost too much. Proof: the measured size and the number of edits. Offer stored differences or inverses that still restore a complete state.
- The design doesn't say what undo does after someone else's edit. Ask.

## Watch for
- More than one level of undo. A restore makes a new revision, so the next older entry no longer matches its guard. Decide how the entries move along before you promise several levels.
- A command that holds a memento, so that an action and its undo stay together. If the action also sent a message, undo and the correction of that message are two things, each with its own result.
- Removing it. When compound edits go away, replace them with guarded inverses, and keep the tests for conflicts. Old entries stay usable until their time is up, and people can see when that is.

## Done when
- Undo brings back every value of a compound edit, or refuses and changes nothing.
- The history code never touches a field of the object.
- What undo covers, its guard and its lifetime are written down.
- Nothing outside the draft claims to be undone.

## Then open
- `cache/objects/command.md`: the action itself has to be stored, repeated or queued.
- `cache/storage/which_one_fits_history_or_current_state.md`: people ask what happened, not only how to go back.
- `cache/data/schema_evolution.md`: stored snapshots have to survive a new format.
