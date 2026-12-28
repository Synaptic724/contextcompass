# Observer: coding version

Purpose
- Tell interested parts about a change while they come and go, without letting them decide whether the change succeeds, and without losing work that someone is owed.

Use it when
- Views or listeners open and close independently of the thing they watch.
- The code that makes a change keeps a growing list of parts to call, and has to track which ones are open.

## Don't use it when
- One known recipient lives as long as the caller. Call it.
- Several recipients always open and close together. A short list of calls is easier to follow.
- The caller needs the answer before it goes on. Call directly, and look at the result.
- The reaction is owed even after a crash, such as a refund. Save a task together with the change, and give it to a worker.
- The reactions have to run in a fixed order. Put them in one handler or a mediator.

## What it looks like in code
- The **subject** is the thing that changes. An **observer** wants to hear of it. A **subscription** is one registration, with a token that ends it.
- With **push**, the notice carries the facts that a view needs. With **pull**, the view reads them when it is told. A read can return a later version than the one that set it off. That suits a view of the latest state. A part that must see every change needs the exact version or an ordered history.

A depot has a stock board, and screens that open and close at any time.

```python
from collections.abc import Callable
from dataclasses import dataclass


class ViewError(Exception):
    """A view could not take an update."""


@dataclass(frozen=True)
class StockSummary:
    revision: int
    free: int
```

```python
class StockBoard:
    """The subject. It saves the change first, then tells whoever is watching."""

    def __init__(self) -> None:
        self._current = StockSummary(0, 0)
        self._watching: dict[object, Callable[[StockSummary], None]] = {}
        self._telling = False

    def watch(self, show: Callable[[StockSummary], None]) -> tuple[object, StockSummary]:
        token = object()
        self._watching[token] = show
        return token, self._current

    def unwatch(self, token: object) -> None:
        self._watching.pop(token, None)

    def publish(self, free: int) -> list[object]:
        """Returns the registrations whose view failed."""
        if self._telling:
            raise ViewError("A view can't change the board while it is being told")
        self._current = StockSummary(self._current.revision + 1, free)
        failed: list[object] = []
        self._telling = True
        try:
            for token, show in tuple(self._watching.items()):
                if token not in self._watching:
                    continue  # closed by an earlier view in this round
                try:
                    show(self._current)
                except ViewError:
                    failed.append(token)
        finally:
            self._telling = False
        return failed
```

```python
class StockPanel:
    """An observer. It takes only what is newer than what it shows."""

    def __init__(self) -> None:
        self.shown = StockSummary(-1, 0)

    def show(self, update: StockSummary) -> None:
        if update.revision > self.shown.revision:
            self.shown = update
```

## Rules
1. **An observer can't decide whether the change succeeds.** Save the change first, then tell the others. A broken screen must not undo a sale, or make it look failed. People would then do it twice.
2. **Work that is owed doesn't go through an observer. It is saved with the change and has one owner.** An observer can fail after it has begun, and the program can stop before it runs. Then nobody is responsible for the rest.
3. **A new observer gets its starting picture and its registration in one step.** The picture is called the baseline. If the view reads first and registers later, it never hears of a change in between. Where one step isn't possible, register first, then read. Rule 4 drops whatever is older.
4. **An update counts only if the registration is still current and the version is newer than the one on display.** This holds for the baseline too. A late baseline would replace a newer update. An update for a closed view could land in the view that was opened in its place.
5. **Each registration has a token of its own.** A name isn't enough. If a closed view signs off late, it would remove the view that now uses the same name.
6. **One failed observer doesn't stop the others.** Let each view turn its own failures into one named error. Catch that one, and report it separately. Any other error is a bug, and it ends the round. The change is already saved by then, so the caller must not treat it as failed. A failure doesn't say what the view has already done, so calling it again can repeat an effect. For a display, the next version repairs it.
7. **An observer doesn't write back while it is being told.** Refuse it, or let the request take its turn through the normal entry point. Otherwise the others hear of changes in a different order, and two reactions can set each other off without end.
8. **No one relies on the order of the observers.** Nobody promised it, and the next registration can change it.
9. **A notice carries only what its receiver may see.** Each subscription is another way out for data. Check the access again when a view reads more.

## Steps
1. **Plan:** list who listens, who opens and closes each one, and what one notice means. Take out everything that is owed, and plan a saved task for it.
2. **Plan:** choose push or pull. Write how a view recovers after a miss, and what happens when it fails.
3. **Build:** the summary with its version first, then watch, unwatch and publish, then the version check in the views.
4. **Build:** tie every registration to opening and closing a view. Never register in a redraw.
5. **Hand over:** tell the design engineer what a notice means, what a new view gets first, who may listen, and what happens after a failure.

## Tests that prove it
- A change at the moment of joining arrives with the baseline or as an update.
- The baseline is delayed until a newer update has been shown: the newer one stays.
- Close and reopen a view while an old update is on its way: the new view doesn't take it, and the old token doesn't remove the new view.
- A view does its work and then fails: the failure is reported, and the others still get the update.
- A view that is closed earlier in the same round isn't called. A view that joins during a round gets the new baseline, and hears of the next change.
- A view that writes back is refused.
- Look at what the screen shows. A count of callbacks proves only that they were called.

```python
def test_a_failed_view_and_a_late_baseline_do_no_harm() -> None:
    def broken(update: StockSummary) -> None:
        raise ViewError("no screen")

    board, panel = StockBoard(), StockPanel()
    broken_token, _ = board.watch(broken)
    panel_token, baseline = board.watch(panel.show)
    assert board.publish(7) == [broken_token]
    panel.show(baseline)  # late, so it must not win
    assert panel.shown == StockSummary(1, 7)
    board.unwatch(panel_token)
    assert board.publish(6) == [broken_token] and panel.shown.free == 7
```

## What a break looks like
- A registration inside a redraw, so that every redraw adds one more.
- A closed view that stays in memory, because its callback is still registered.
- A refund, or a message to a customer, inside a callback.
- An exception in a view that rolls the change back.
- Code that works only if one listener runs before another.

## When to push back
- The design asks for an observer, and there is one fixed view. Proof: the list of recipients, all with the lifetime of the caller. Offer a direct call, with a result of its own for a failed display.
- The design puts a required reaction behind a subscription. Proof: a test in which the program stops after the save, and the reaction never runs. Offer a task that is saved with the change.
- A listener needs every change, and the design sends only the latest state. Proof: two quick changes, of which it sees one. Ask for an ordered history.
- The listeners run in other processes. A local callback promises nothing there. Ask for a contract on order, repeats, failures and how long notices are kept.

## Watch for
- Slow listeners. Callbacks that run inside the call add their time to it. Handing them off for later needs rules for order, repeats, failed listeners and waiting updates. Neither way settles these for you. For a display, skip outdated versions if only the latest one counts.
- Removing it. When the views become one, replace the subscriptions with one call. First check that no hidden listener still depends on the notices. End the old registrations during the switch.

## Done when
- Every registration has an end, and closing a view reaches it.
- The change stands, whatever the views do.
- Nothing that is owed runs in a callback.
- Late, failed and reopened views each have a test through the real registration.

## Then open
- `cache/objects/mediator.md`: the reactions need an order.
- `cache/failure/transactional_outbox.md`: something is owed even after a crash.
- `cache/failure/publish_and_subscribe.md`: the listeners are other programs.
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: a direct call might be enough.
