# MVP: coding version

Purpose
- Put every decision about what a screen shows into a plain object that tests can drive without the UI toolkit.

Use it when
- The design ticket says MVP, Passive View or Supervising Controller.
- What a screen does can only be checked by starting the application and clicking.
- The same conditions sit in the callbacks of several widgets.
- Every change to the behavior edits the form file, because the logic is in its callbacks.
- Two layouts, such as a desktop form and a touch screen, have to behave the same.
- A presenter is full of lines that only pass a value on, like `view.show_name(parcel.name)`. That is the sign for the second kind of MVP, the Supervising Controller.

## Don't use it when

- The form only submits and shows the result. Use a direct handler with a separate model.
- The screen only has to follow the model, and decides hardly anything. Use desktop MVC, whose views already do that.
- There are only one or two small pieces of behavior. When the third one shows up in the callbacks, move them into a presenter together.
- Most fields only copy values. Use a table that maps each field to its value, or the Supervising Controller below.
- A text depends only on a status. Write a function from status to text, and test that.
- One small function can work out everything that the screen shows next. Test that function. It can save you the presenter and its interface.
- A test only needs another model. Pass the model in.

## What it looks like in code

| Role | What it does | What it knows |
| --- | --- | --- |
| **Model** | Holds the accepted data and the rules | Nothing about screens |
| **View** | Shows what it's told, reports gestures, and says what the user entered | Its widgets and its presenter. In a Supervising Controller, also the model |
| **View interface** | Lists the few things that a presenter may tell a view or ask of it | Nothing from the toolkit |
| **Presenter** | Handles each gesture, asks the model, and tells the view what to show | The model and the view interface |

MVP comes in two kinds. This is how to tell them apart:

| | Passive View | Supervising Controller |
| --- | --- | --- |
| Does the view hold the model? | No | Yes, for simple values |
| How a simple value gets to the screen | The presenter tells the view | The view reads it from the model by itself. It observes the model when the toolkit has no binding that you trust. Otherwise it binds |
| Input and difficult behavior, such as whether a button is on | The presenter | The presenter |
| What the presenter's tests can't show | The real widgets | The real widgets, and the view's own link to the model |
| What it costs | A method for every controlled widget, in every view and every test double (a stand-in for tests) | Two ways to update, so two places to look when a field is old |

### Passive View

```python
from typing import Optional, Protocol


class Lockers(Protocol):  # the model, as this screen sees it
    def free(self, size: str) -> list[str]: ...
    def assign(self, parcel: str, locker: str) -> Optional[str]: ...  # None, or why it was refused


class LockerView(Protocol):  # one thing to ask, four things to tell
    def entry(self) -> tuple[str, str]: ...  # the parcel number and the chosen locker
    def show_lockers(self, lockers: list[str]) -> None: ...
    def show_message(self, text: str, is_error: bool) -> None: ...
    def enable_assign(self, enabled: bool) -> None: ...
    def clear_parcel(self) -> None: ...


class LockerPresenter:
    def __init__(self, view: LockerView, lockers: Lockers) -> None:
        self._view, self._lockers, self._size = view, lockers, ""

    def size_chosen(self, size: str) -> None:
        self._size = size
        self._view.show_message("", is_error=False)
        self._refresh()

    def assign_pressed(self) -> None:
        parcel, locker = self._view.entry()
        if not parcel.strip():
            self._view.show_message("Type the parcel number", is_error=True)
            return
        refusal = self._lockers.assign(parcel, locker)  # the model decides
        self._view.show_message(f"Put it into {locker}" if refusal is None else refusal, is_error=refusal is not None)
        if refusal is None:
            self._view.clear_parcel()  # after a refusal, the number stays in its field
        self._refresh()

    def _refresh(self) -> None:
        lockers = self._lockers.free(self._size)
        self._view.show_lockers(lockers)
        self._view.enable_assign(bool(lockers))
```

- The real view implements the interface. Each method sets or reads a widget. It imports nothing from the model.

### Supervising Controller

- The view follows the model by itself for the simple value, the list of free lockers. The presenter keeps the difficult part: a wide parcel needs two lockers side by side.

```python
from typing import Callable


class LockerRow:  # the model: it tells whoever listens, and knows no screen
    def __init__(self, free: set[int]) -> None:
        self.free = set(free)
        self.listeners: list[Callable[[], None]] = []

    def take(self, lockers: set[int]) -> None:
        if not lockers <= self.free:
            raise ValueError("Somebody else was faster")  # it decides, whatever a view still shows
        self.free -= lockers
        for listener in list(self.listeners):
            listener()
```

```python
class WideParcelView:
    def __init__(self, row: LockerRow) -> None:
        self._row = row
        self.chosen, self.assign_on, self.message = 0, False, ""  # the presenter sets the last two
        row.listeners.append(self.show_free)  # subscribe first, then read
        self.show_free()

    def show_free(self) -> None:  # the simple value: no presenter is involved
        self.free = sorted(self._row.free)

    def close(self) -> None:
        self._row.listeners.remove(self.show_free)
```

```python
class WideParcelPresenter:
    def __init__(self, view: WideParcelView) -> None:
        self._view = view

    def locker_chosen(self) -> None:
        fits = {self._view.chosen, self._view.chosen + 1} <= set(self._view.free)
        self._view.assign_on = fits
        self._view.message = "" if fits else "It needs two free lockers side by side"
```

- The presenter only previews whether the choice fits. The model checks it again at the write. When another channel needs the same check, make it one function in the model, and let both call it.

### Which kind to take

- Take the Supervising Controller when most values are shown as they are, only a few things are difficult, and you can depend on the toolkit's observing or binding.
- These signs in a Passive View point to it: the presenter mostly passes values on, and every new field takes a method in the interface, in every view and in every test double.
- Take the Passive View when the toolkit's links are unreliable or hard to check. Every update is then a call that a test can see.
- Go back to the Passive View when the view's own links keep leaving old values on the screen, and the tests miss it.

## Rules

Passive View:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The view never reads the model.** | The presenter's tests prove what the view was told. A view that fetches for itself has a second way to update, and no presenter test runs it | A field stays old while every test passes |
| **Every update goes through the presenter,** also for a change made elsewhere. If the screen has to follow such changes, the model tells the presenter, and the presenter tells the view | The view has no other way to hear of it | The list stays as it was after the last gesture |
| **Keep the view interface small.** Give it a method for something that the user would notice, not for every detail of a widget | Each method is written again in every view and every test double | Thirty plain fields need thirty methods that only copy values |

Supervising Controller:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The view reads only simple values by itself.** Write down which ones. A simple value is shown as it is | The presenter's tests never run the view's own link | A field stays old while every test passes |
| **Everything that isn't plain copying belongs to the presenter:** whether a button is on, which message shows, whether a choice fits | Only there can you test it without the toolkit | The view decides something, and neither the presenter's tests nor the model's rules see it |
| **Move a value to the presenter when it stops being simple.** Move one value at a time, and its test along with it | Needs change. The list now has to hide the lockers that are too small | The old link and the presenter both write the same list |
| **Let an edit flow back to the model by itself only when the model takes it without a decision,** such as a display preference | Everything else can be refused. A refusal needs a message and a draft, and the presenter takes care of both | A half-typed value reaches the accepted data |
| **Limit the data before it reaches the view.** | A view that reads the model by itself can show more than was meant | The screen shows a field that this user may not see |

Both kinds:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Keep business rules out of the controller, the presenter and the ViewModel.** They decide what the screen does. What is allowed comes from the model | "Turn the button off when nothing is free" is about the screen. "That locker is taken" is a rule, and other channels need it too | Two channels give different answers |
| **The model decides at the write.** It checks the rule and makes the change in one step, so that nothing comes in between | The list was right when it was drawn. Another desk may have been faster | Two parcels get the same locker |
| **Keep the draft apart from the accepted value.** The draft is what the user typed, valid or not. Only the model changes what is accepted | A chosen locker isn't an assigned one yet | Half-typed text ends up in the accepted data |
| **A refusal keeps the draft.** Show the reason, keep what the user typed, and offer what is possible now | The user corrects one thing, and doesn't start again | The user types everything again |
| **Mark messages so that assistive technology can present them.** | The mark lets a screen reader present the message without moving the focus. It doesn't prove that the message was announced | Somebody who can't see the screen never learns of the refusal |
| **Let one side hold the draft.** The view's field, when the text is only needed at the moment of submitting. The presenter, when the screen reacts while the user types | Two copies drift apart | The screen submits something else than it shows |
| **Give each displayed value one writer.** | A presenter and a binding that set the same field race each other | The field shows whatever came last |

Both kinds, when answers come from a server or the screen follows changes made elsewhere:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Match every answer to the question it answers.** Drop an answer about an older draft | Answers from a server can overtake each other. Where the latest question wins, the presenter keeps a counter for each kind of question. Where several requests matter at once, each gets its own identifier | The screen lists lockers for a size that the user has left |
| **Drop every link when the screen closes.** | A toolkit can reuse the controls of a closed screen. So the presenter stops telling the view, and stops listening to the model. In a Supervising Controller, the view leaves the model too | One customer's data lands on another customer's screen |
| **A closed screen ignores answers, but what it started isn't undone.** When it opens again, it shows what the model holds now | The server may still carry the request out | The reopened screen shows what the old one drew last |
| **Subscribe first, then read.** A change can land between the two steps | Hearing of a change twice does no harm. Missing it does | The change in the gap never shows |
| **Ignore a notice whose version isn't newer than the one you hold.** | Notices from a server can arrive out of order. So each one carries the version of its data | An older state replaces a newer one |
| **Show an unknown outcome as unknown.** Settle it through the original request or a fresh read | A request without an answer may still have made the change | The user is told that it failed, and sends it again |

## Steps

**Plan**

1. List every gesture. For each one, write what the screen shows after success, after a refusal, and while there is no answer yet.
2. List the screen's state: the draft, the selection, the message, and whether a request is running. Say who holds each one.
3. For a Passive View, write the view interface from these two lists. For a Supervising Controller, mark each shown value as simple or difficult.
4. Check whether the design wants the screen to follow changes made elsewhere. If so, say what tells the presenter or the view.

**Build**

5. Write the presenter against a stand-in for the view, one gesture at a time.
6. Write the real view last. It only sets and reads widgets, and follows the simple values if it has any.
7. To move an existing form over, first write down what it does today. Then move the rules into the model, bring in the presenter, make the wanted changes one at a time, and thin out the view last.

**Hand over**

8. Say which checks looked at the real view, and what the presenter's tests can't show.

## Tests that prove it

- Drive the presenter with a spy, a stand-in that records what it was told. Cover each of these: nothing is free and the button is off, the input is missing, the model refuses, the model accepts, the user picks something else.

```python
from unittest.mock import Mock


def test_a_refusal_keeps_the_number_and_refreshes_the_list() -> None:
    view, lockers = Mock(spec=LockerView), Mock(spec=Lockers)
    view.entry.return_value = ("P-77", "S1")
    lockers.assign.return_value = "S1 was just taken"  # another desk was faster
    lockers.free.return_value = ["S2"]
    LockerPresenter(view, lockers).assign_pressed()

    view.show_message.assert_called_once_with("S1 was just taken", is_error=True)
    view.show_lockers.assert_called_once_with(["S2"])
    view.clear_parcel.assert_not_called()  # what the user typed stays
```

- With a Supervising Controller, also change the model and look at the view. The presenter's tests never run that link.

```python
def test_the_view_follows_the_model_without_the_presenter() -> None:
    row = LockerRow({1, 2, 3})
    view, closed = WideParcelView(row), WideParcelView(row)
    closed.close()
    row.take({2})  # another desk
    assert view.free == [1, 3] and closed.free == [1, 2, 3]

    view.chosen = 1
    WideParcelPresenter(view).locker_chosen()
    assert not view.assign_on and view.message == "It needs two free lockers side by side"
```

- Check what the user would notice. Check the order of the calls only where the user would notice the order. Otherwise a harmless change breaks the test.
- When the exact calls don't matter, use a simple view that keeps plain values, and check those at the end.
- Check the real view on its own: its widgets show what the methods set, a choice that is gone doesn't stay selected, and an error is announced. The presenter's tests can't show any of that.

## What a break looks like

| What you see | What has happened |
| --- | --- |
| The view imports the model | It has a second way to update. In a Supervising Controller that is fine for the simple values on your list |
| Every presenter test passes, and the user sees no message | The real view drops what it's told |
| A business rule changes, and the presenter has to change | The rule has leaked out of the model |
| Each presenter method hands one model value to one view method | A pass-through. The presenter has lost its reason |
| One plain field takes edits in the interface, in every view and in every test double | There are too many plain fields for a Passive View |
| The presenter queries the database | It went around the application |
| One presenter steers every window | It has become the coordinator of everything. Give each window its own |
| Supervising Controller: a list is old, and every presenter test passes | The view never registered, or it follows the wrong thing. Check the view's own link before the presenter |
| Supervising Controller: the button is on for a choice that is gone | The presenter judged the view's old list. The model refuses at the write. Repair the view's link |
| Supervising Controller: the view decides whether the button is on | The value isn't simple any more. Move it to the presenter |

## When to push back

- The design asks for a Passive View on a screen that mostly shows values. Count the methods of the interface, and count how many only copy a value. Propose a Supervising Controller or a table.
- The design asks for a Supervising Controller, and you can't depend on the toolkit's links. Change the model while the screen is open, and show the field that stays old. Propose a Passive View.
- The design asks for MVP on a form that only submits. Show that the presenter would only pass on the model's answer. Propose a direct handler.
- The design says that the screen follows changes made elsewhere, but the model sends no notice. Make a change from another place while the screen is open, and show that nothing arrives. Ask for a notice, or for a weaker promise.
- The design describes something as behavior of the screen, and it's a business rule. Name the other channel where it has to hold too. Propose one function in the model that both call.

## Watch for

- **A presenter that only exists so that a simple screen has tests.** The logic gets spread out, and users gain nothing.
- **A message that outlives its input.** It belongs to the last attempt. Clear it when the input changes.
- **A presenter that has done its job.** Take it out when it only passes values through, or when the behavior has shrunk to "show the result". Turn its tests into checks of the form's state, move one gesture at a time, and delete the interface last. The rules stay in the model.
- **A Supervising Controller whose difficult part has moved into the model.** Only plain copying is left, and that is desktop MVC.

## Done when

- Every gesture has a test for success, for a refusal and for missing input.
- Those tests run without the toolkit.
- The view imports nothing from the model, or only the simple values that you wrote down.
- With a Supervising Controller, every simple value has a test that changes the model and looks at the view.
- What the user typed survives a refusal.
- Somebody has checked that the real view shows and announces what it's told.

## Then open

- `cache/screens/mvvm.md` when the toolkit binds reliably and most of the presenter's work is copying values.
- `cache/screens/mvc.md` when only plain copying is left, for desktop MVC.
- `cache/objects/observer.md` when the model has to tell the presenter or the view about changes.
- `cache/objects/mediator.md` when a presenter starts to coordinate several views.
- `agent_onboarding/default/engineer/skills/testing_discipline.md` when you decide which check belongs where.
- `subjects/structure_a_screen.md` when a direct handler may be enough.
