# Mediator: coding version

Purpose
- Give the reactions between parts one home, without turning that home into the place for every rule.

Use it when
- Several parts that are reused separately react to each other, and the rules for those reactions keep changing.
- The same rule, such as "clear the old choice before the new list appears", sits in two or three controls.
- A control reads its neighbors to work around the order in which they update.

## Don't use it when
- One handler already gets every edit and updates the screen in one place. It is the mediator, with less wiring.
- Two controls have one fixed, one-way relation. Let one call the other.
- Each screen needs its own sequence. Write one handler for each screen. A shared mediator would need a branch for every one of them.

## What it looks like in code
- The parts are the **colleagues**. They report what the user did, and they draw what they are told. They don't know each other.
- The **mediator** hears of the edits and tells the parts what to do, in order. A small function is enough if nothing has to be remembered between two edits.
- The application stays outside the group. It decides whether the action goes through.

On a shop's checkout, another country means other delivery options. They arrive a moment later.

```python
from collections.abc import Callable
from typing import Optional


class Picker:
    """A colleague. choose() is an edit by the user. show() clears the choice, and reports nothing."""

    def __init__(self) -> None:
        self.options: tuple[str, ...] = ()
        self.value: Optional[str] = None
        self.on_edit: Callable[[], None] = lambda: None

    def choose(self, value: str) -> None:
        self.value = value
        self.on_edit()

    def show(self, options: tuple[str, ...]) -> None:
        self.options, self.value = options, None


class CheckoutForm:
    """The mediator. ask() requests the delivery options for a country."""

    def __init__(self, country: Picker, delivery: Picker, ask: Callable[[str, int], None]) -> None:
        self._country, self._delivery, self._ask = country, delivery, ask
        self._generation = 0
        country.on_edit = self._country_edited

    def _country_edited(self) -> None:
        self._generation += 1
        self._delivery.show(())
        if self._country.value is not None:
            self._ask(self._country.value, self._generation)

    def options_arrived(self, generation: int, options: tuple[str, ...]) -> None:
        if generation == self._generation:
            self._delivery.show(options)

    def can_submit(self) -> bool:
        return self._delivery.value is not None
```

The sample has only two controls, to keep it short. In real code, a pair like this needs no mediator.

## Rules
1. **The mediator decides how the parts react to each other. The application decides whether the action is allowed.** Someone else can take the last item after the screen was drawn. An enabled button is permission to try, and nothing more. A business rule in the mediator is missing from every other way in.
2. **A redraw isn't an edit.** Give drawing its own silent operation, or mark where a message came from. Otherwise a redraw calls the handler while it is still running. That is called reentry, and it can start a loop. Ignore only the echo of a redraw. A real edit right after it still counts.
3. **A late reply counts only if it belongs to the current selection.** Give each request a generation, a number that goes up with every edit that matters. Without it, a slow reply for the old choice replaces the new list.
4. **Set the pending state before the call that could answer at once.** Raise the number and clear the old choice first. Otherwise an immediate reply is handled first, and the code after the call wipes it out.
5. **One mediator serves one interaction.** If it also formats messages, decides who is allowed and writes to the store, it has several reasons to change. Each change then touches every screen that uses it.
6. **Say whether a change clears the choices that depend on it, even if the old value is on the new list.** The owner decides that. A value that is carried over silently looks like a choice that someone made.

## Steps
1. **Plan:** list the parts, what each one reports, who decides the order, and what stays with the application.
2. **Plan:** follow one edit and one late reply through the design. Show why one handler isn't enough.
3. **Build:** the parts first, each with an edit operation and a silent draw operation. Then the mediator. Then connect both directions.
4. **Build:** send the final action through the same application operation that every other channel uses. Show its refusal, and refresh the list.
5. **Hand over:** tell the design engineer which parts are in the group, what they report, who owns the order, and which operation of the application is called.

## Tests that prove it
- An edit clears the dependent choice and blocks the final action before the new list is there.
- Two quick edits with replies in reverse order: only the newest list shows.
- A reply that comes back inside the call that asked for it.
- A redraw reports no edit, and a real edit after a redraw is handled.
- Another caller takes the item between display and submit: the request still goes out, the refusal shows, and the list refreshes.
- The assembled screen, not only the mediator with stand-ins.

```python
def test_a_late_reply_never_replaces_the_new_list() -> None:
    country, delivery = Picker(), Picker()
    asked: list[int] = []
    form = CheckoutForm(country, delivery, lambda name, generation: asked.append(generation))
    country.choose("Norway")
    country.choose("Spain")
    form.options_arrived(asked[1], ("van",))
    form.options_arrived(asked[0], ("boat",))
    assert delivery.options == ("van",) and not form.can_submit()
    delivery.choose("van")
    assert form.can_submit()
```

## What a break looks like
- A control that imports or calls its neighbor.
- A flag that ignores all events around a redraw, and swallows a real edit with them.
- A mediator that writes to the store.
- Code that treats an enabled button as a granted request, and shows no refusal.
- A branch for each screen inside a shared mediator.

## When to push back
- The design asks for a mediator, and one handler already sees every input. Proof: that handler, with the full sequence in it. Offer to keep it, with the same tests for clearing, late replies and refusals.
- The screens need different sequences. Proof: the branches that the shared mediator would need, one for each screen. Offer one handler for each.
- The design puts a business rule into the mediator. Proof: another channel that would skip it. Offer to move the rule to the application operation.
- The design doesn't say whether a dependent choice is cleared. Ask.

## Watch for
- Observer and Mediator are easy to mix up. An observer hears of a change. A mediator decides which reactions follow, and in which order. It may hear of the edits through an observer.
- Removing it. When the parts merge into one form, move the edit callbacks and the draw calls together. Otherwise the old mediator still acts on events that the form already handles.

## Done when
- No part knows another part.
- Late, immediate and reversed replies each have a test.
- The final action goes through the same operation as every other channel, and its refusal shows on the screen.
- The mediator holds no business rule and no access to the store.

## Then open
- `cache/objects/observer.md`: independent views only need to hear of a change.
- `subjects/structure_a_screen.md`: the whole screen needs a structure, not just these controls.
- `cache/concurrency/cancellation_and_timeouts.md`: an outdated request should also stop.
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: it isn't clear that it beats one handler.
