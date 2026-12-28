# MVVM: coding version

Purpose
- Hold a screen's state and actions in a ViewModel that the view binds to, and catch the binding mistakes that raise no error.

Use it when
- The design ticket says MVVM, and the UI toolkit supplies data binding that you can depend on.
- The screen changes while the user works. Lists depend on earlier choices, buttons turn on and off, and every attempt leaves a message.
- A third screen repeats handlers that copy values into controls.
- A new field means an edit in the layout, in the handler that fills it and in the handler that reads it.
- Several layouts share one behavior.

## Don't use it when

- The toolkit has no binding. Use a Passive View, where every update is a plain call. A binding engine of your own has to be written, tested and maintained.
- The screen shows a result and has one button. Use a direct handler with a separate model.
- Only a label depends on a status. Write a function or a table from status to text.
- A test only needs another model. Pass the model in.

## What it looks like in code

| Role | What it does | What it knows |
| --- | --- | --- |
| **Model** | Holds the accepted data and the rules | Nothing about screens |
| **ViewModel** | Holds the screen's state as properties and its actions as commands. Sends a notice when a property changes | The model, never the view |
| **View** | Has the controls, and declares which control shows which property | Its ViewModel |
| **Binding** | Keeps a control and a property in step. One-way: the property goes into the control. Two-way: the user's edits also go back. A converter can change how the value looks on its way | Both ends |
| **Command** | An action that the view can start, with a check of whether it can run now | The ViewModel |

```python
from datetime import date
from typing import Optional


def to_day(text: str) -> Optional[date]:
    """Conversion: is this a date at all? Whether the day is free is the model's question."""
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        return None
```

```python
from datetime import date
from typing import Callable, Protocol


class Deliveries(Protocol):  # the model, as this screen sees it
    def free_windows(self, day: date) -> list[str]: ...
    def move(self, parcel: str, day: date, window: str) -> bool: ...


class MoveDeliveryViewModel:
    def __init__(self, deliveries: Deliveries, parcel: str, changed: Callable[[], None]) -> None:
        self._deliveries, self._parcel, self._changed = deliveries, parcel, changed
        self.day_text, self.chosen, self.message = "", "", ""  # the first two are the draft
        self.windows: list[str] = []

    def edit_day(self, text: str) -> None:
        if text != self.day_text:  # some fields echo what the program puts into them
            self._load(text, "")

    def choose(self, window: str) -> None:
        if window != self.chosen:
            self.chosen = window
            self._changed()

    def can_move(self) -> bool:  # turns the button on and off, and decides nothing else
        return self.chosen in self.windows

    def move(self) -> None:  # the command, and the only way to a save
        day, window = to_day(self.day_text), self.chosen
        if day is None or not self.can_move():
            return
        moved = self._deliveries.move(self._parcel, day, window)  # the model decides
        self._load(self.day_text, f"Moved to {day}, {window}" if moved else f"{window} was just taken")

    def _load(self, text: str, message: str) -> None:
        day = to_day(text)
        self.day_text, self.chosen = text, ""
        self.windows = [] if day is None else self._deliveries.free_windows(day)
        self.message = "Type a date like 2027-03-10" if day is None else message
        self._changed()  # one notice, after all the values fit together
```

- `changed` stands in for the toolkit's notice. The bound controls read their values again when it comes. If your toolkit sends one notice for each property, put the values that belong together into one immutable value.
- The model in this sample answers at once. When it answers later, the reply to `move` may only bring the message. By then the user can have a newer draft, and `_load` would wipe it out.
- The accepted delivery isn't in this sample. It's a property of its own, bound one-way, and only the model's notice changes it.
- A toolkit may use the name ViewModel for something else. Check in its documentation who updates the view, and when links are dropped. For React, Vue, Svelte, Angular and the like, begin with `cache/screens/built_from_components.md`.

## Rules

Always:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The ViewModel never names a control.** It sets properties, and the bindings decide where they show | It can be tested without the toolkit, and serve a second layout | The behavior is tied to one layout again |
| **Keep the draft apart from the accepted value.** The draft is what the user typed, valid or not. Only the model changes what is accepted | A mistyped date is a normal draft. It was never a delivery date | A half-typed value is shown or saved as if it had been accepted |
| **Bind two-way only to a draft, and save through an explicit command.** | A setter or a formatter also runs when the program sets the value, so it must never save. And half-typed text can already be a valid value | Typing 11:30 saves 11:03 on the way. Or the formatted value comes back as a new edit, without end |
| **The model decides at the write.** It checks the rule and makes the change in one step, so that nothing comes in between | The command's own check only turns a button on and off. It can't know what somebody else did a moment ago | Two customers get the last window |
| **Keep business rules out of the controller, the presenter and the ViewModel.** They decide what the screen does. What is allowed comes from the model | Other channels need the same rule. The screen may run it as a preview, if it says that it's a preview. A converter only changes how a value looks | Two channels give different answers |
| **A refusal keeps the draft.** Show the reason, keep what the user typed, and offer what is possible now | The user corrects one thing, and doesn't start again | The user types everything again |
| **Publish values that belong together as one value, with one notice.** | A control changes when it hears of a change, and only then. So no change goes without a notice | For a moment, a new time stands beside the old length. Or an old value stays until something else redraws |
| **Drop every link when the screen closes.** | A binding is a subscription. So is the button's link to its command, and the ViewModel's own link to the model. Each one removes only itself, because other bindings may share the control | A press on the closed screen still acts. A reused control shows another customer's data |
| **Give each displayed value one writer.** | A binding and a handler that set the same control race each other | The control shows whatever came last |
| **Mark messages so that assistive technology can present them.** | The mark lets a screen reader present the message without moving the focus. It doesn't prove that the message was announced | Somebody who can't see the screen never learns of the refusal |
| **Limit the data before it reaches the view.** | When people differ in what they may see, a binding to a whole record shows too much | The screen shows a field that this user may not see |

When answers come from a server, or others can change the data while the screen is open:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Match every answer to the question it answers.** Drop an answer about an older draft | Answers from a server can overtake each other | The field says Wednesday, and the list shows Tuesday's windows |
| **Let an accepted change reach the display through the model's notice.** Keep a newer draft, and mark its check as out of date | The user made that draft against the old state. The reply to a command brings a message, and touches neither the newer draft nor the accepted value | The reply to an older request wipes out the newer draft. Or a change made elsewhere never shows |
| **A closed screen ignores answers, but what it started isn't undone.** When it opens again, it shows what the model holds now | The server may still carry the request out | The reopened screen shows what the old one drew last |
| **Subscribe first, then read.** A change can land between the two steps | Hearing of a change twice does no harm. Missing it does | The change in the gap never shows |
| **Show an unknown outcome as unknown.** Settle it through the original request or a fresh read | A request without an answer may still have made the change | The user is told that it failed, and sends it again |

Matching answers takes three decisions:
- Where the latest question wins, keep one counter for each kind of question. Move it on, and clear the old answer, whenever any input of that question changes. The free windows may depend on the size and the address too, not only on the day.
- Where several requests matter at once, such as two parcels being moved, give each request its own identifier.
- An answer holds for the model's version that it was worked out from. Ignore a notice whose version isn't newer than the one you hold.

```python
class LatestOnly:  # one of these for each kind of question
    def __init__(self) -> None:
        self._asked, self._closed = 0, False

    def ask(self) -> int:  # call it before each request, and clear the old answer
        self._asked += 1
        return self._asked

    def accepts(self, ticket: int) -> bool:
        return ticket == self._asked and not self._closed

    def close(self) -> None:
        self._closed = True
```

## Steps

**Plan**

1. List the screen's state. Mark each piece as a draft, an accepted value, a list, a message or a running request. Only a draft gets a two-way binding.
2. For each question that the screen asks in the background, list every input that it depends on.
3. Find out how the toolkit behaves. Does it raise its change event when the program sets a value? Does it report a binding to a name that doesn't exist? How does a closing screen drop its links?

**Build**

4. Write the ViewModel and its tests without the toolkit.
5. Bind one control at a time, and look at each one in the real toolkit.
6. Write the closing right after the opening.

**Hand over**

7. List the bindings with their directions, and say what was checked in the real toolkit.

## Tests that prove it

| What has to be true | Where to test it |
| --- | --- |
| A mistyped date leaves a message and an empty list | The ViewModel alone |
| The command is off until something is chosen, and a refusal keeps the draft | The ViewModel alone, as below |
| A late answer changes nothing | Ask twice, and answer in the opposite order |
| Typing saves nothing | Type a value one character at a time, and count the saves |
| A change made elsewhere shows up, and the draft stays | Change the model while a draft is open |
| Each control has the right property and direction | The real toolkit. Set the property and look at the control. Edit the control and look at the draft |
| A closed screen is dead | The real toolkit. Close it, change the ViewModel, press the button. Nothing moves |

```python
from unittest.mock import Mock


def test_a_command_that_was_on_can_still_be_refused() -> None:
    deliveries = Mock(spec=Deliveries)
    deliveries.free_windows.return_value = ["09-12", "13-17"]
    deliveries.move.return_value = False  # somebody else was faster
    view_model = MoveDeliveryViewModel(deliveries, "P-77", changed=Mock())
    view_model.edit_day("2027-03-10")
    view_model.choose("09-12")
    assert view_model.can_move()
    view_model.move()
    assert view_model.message == "09-12 was just taken"
    assert view_model.day_text == "2027-03-10"  # the draft stays
```

- The ViewModel's tests never run the bindings. A wrong binding passes all of them.

## What a break looks like

| What you see | What has happened |
| --- | --- |
| A half-typed value is shown as the accepted one | The display is bound to the draft |
| An old value, until something else redraws | A property changed without a notice |
| Nothing, or a default value | A misspelled name in a binding. Many toolkits report no error |
| Another customer's record | The control is still bound to the ViewModel of an earlier screen |
| The list belongs to another day than the one in the field | A late answer got through |
| Saves that nobody asked for | A save in a setter or a formatter |
| Every property returns a field of the model unchanged | The ViewModel is only a copy. Bind to the model's values, or use a direct handler |

- When the model is right and a display is wrong, check in this order: was a notice sent, which ViewModel is the control bound to, which property, which direction, and which version did it draw.
- When a wrong value was saved, look at what the screen really sent and how it was converted. No binding repairs that.

## When to push back

- The design names MVVM, and the toolkit has no binding that you can depend on. List what you would have to write and test for this screen: notices, two-way edits, commands and cleanup. Propose a Passive View with the same outcomes.
- The design wants to save while the user types. Type "11:30" slowly, and show what gets saved. Propose a draft and a Save command.
- The design relies on a button being off to protect a rule. Get the button on, take the last window from another place, and press. Ask for the rule in the model.
- The design wants the screen to follow changes made elsewhere, but the model sends no notice, or one without a version. Deliver two notices in the wrong order, and show the result.

## Watch for

- **A binding engine of your own.** It needs its own tests. When a toolkit with binding replaces it, keep the ViewModel's tests and run them against the new one first.
- **A list whose rows have their own state,** such as a button in every row. Give each row a small ViewModel.
- **A screen that has shrunk** to a display with one action. Take the ViewModel out. Keep the separate model, the draft and the check at the write.

## Done when

- The ViewModel's tests run without the toolkit.
- Every two-way binding goes to a draft, and only a command saves.
- Every binding was checked once in the real toolkit, in its direction.
- Closing drops every link, and a test shows it.
- When answers come in the wrong order, the newer one stays on the screen.
- Somebody has checked by keyboard or touch, on the real screen, that messages are shown and announced.

## Then open

- `cache/screens/mvp.md` when the toolkit can't bind reliably.
- `cache/screens/mvc.md` for the server's side of a web page.
- `cache/objects/command.md` when an action has to wait, run in a batch or be undone. For an action that a button and a menu share, a plain function is enough.
- `cache/objects/observer.md` when you write the notices yourself.
- `cache/concurrency/cancellation_and_timeouts.md` when a request should be stopped, and not only ignored.
