# MVC: coding version

Purpose
- Build web pages and desktop displays with thin controllers, where a refusal keeps the user's input and an old display can do no harm.

Use it when
- The design ticket says MVC, or the framework routes each request to a controller.
- One function holds a page's HTML, its query and its rule check, and every change edits it.
- Several actions repeat the same code for reading a request, showing an error and redirecting.
- The same rule is copied into the web handlers and into another channel.
- Several displays in one desktop program have to follow the same data. That is the other MVC. It has its own rules below.
- Every handler in a desktop program ends with the same redraw calls, and a new panel means editing them all.

## Don't use it when

On the web:
- There are one or two pages. Write one function for each page, which calls the model and renders.
- Pages differ only in a few labels. Use a table of labels, or keyword arguments to one view function.
- Open pages have to change by themselves. Web MVC doesn't do that. It takes a second mechanism, and the design has to ask for it.

On the desktop:
- One display shows the data, or no display stays open after the action. A direct handler with a separate model is enough.
- Two displays always change together. Write one function that redraws both, and call it at the end of every handler. When a third display has to redraw after the same changes, let the displays register instead.
- Only a label or a color depends on a status. Use one table from status to label, not a view class for each status.

Anywhere:
- A screen only needs a rule. Write a function in the model and call it from the handler.
- A test only needs another model. Pass the model in.

## What it looks like in code

- Two different designs are called MVC. The name of a framework doesn't tell you which one you have, or which role does what. Look at how a change gets to the display before you rely on a rule. If views register with the model, it's desktop MVC. If every request ends in a rendered response, it's web MVC.

| | Web MVC | Desktop MVC |
| --- | --- | --- |
| What starts it | A request. Routing maps its method and path to one controller action | A gesture. A controller turns it into a request to the model |
| How a change gets to the display | The controller hands data to a view. The view renders one response | The model notifies the registered views. Each view reads the model and redraws |
| What stays connected | Nothing. The page in the browser is a copy | Every view, from registering until leaving |
| What gets old | Every other open page | A view that never registered, and every other computer |

### Web MVC

- The **model** holds the accepted data and the rules, and knows nothing about HTTP. The **controller** reads one request, asks the model, and picks a view. The **view** renders from the data that it gets.

```python
import html
from typing import Optional


class Signups:
    """The model: the seats, the accepted sign-ups and the rule."""

    def __init__(self, seats: dict[str, int]) -> None:
        self._seats = dict(seats)
        self.accepted: dict[int, tuple[str, str]] = {}

    def open_workshops(self) -> list[str]:
        return [name for name, left in self._seats.items() if left > 0]

    def sign_up(self, person: str, workshop: str) -> Optional[int]:
        if self._seats.get(workshop, 0) < 1:
            return None  # refused: the last seat is gone
        self._seats[workshop] -= 1
        self.accepted[len(self.accepted) + 1] = (person, workshop)
        return len(self.accepted)


def form_view(workshops: list[str], person: str = "", chosen: str = "", message: str = "") -> str:
    status = f'<p role="status">{html.escape(message)}</p>' if message else ""
    options = "".join(f'<option{" selected" if w == chosen else ""}>{html.escape(w)}</option>' for w in workshops)
    return (f'{status}<form method="post"><input name="person" value="{html.escape(person)}">'
            f'<select name="workshop">{options}</select><button>Sign up</button></form>')


def sign_up_action(model: Signups, form: dict[str, str]) -> tuple[int, dict[str, str], str]:
    person, workshop = form.get("person", "").strip(), form.get("workshop", "")
    if not person:  # a check about the page, so it may live here
        return 422, {}, form_view(model.open_workshops(), person, workshop, "Enter your name")
    number = model.sign_up(person, workshop)
    if number is None:  # refused: keep the input, offer what is open now
        return 409, {}, form_view(model.open_workshops(), person, "", f"{workshop} is full. Choose another one.")
    return 303, {"Location": f"/signups/{number}"}, ""
```

- This model lives in memory. With a real store, the check and the change have to be one step that no other request can split.
- A missing field gets 422, and a refusal gets 409. The browser shows the page either way. Never put a failure inside a 200, because retries and alerts read only the status.

### Desktop MVC

- The **model** holds the accepted data and the rules. It knows that somebody listens, and nothing else about screens. A **view** registers with the model, reads what it shows, and draws again on every notice. A **controller** turns a gesture on its view into a request to the model, and shows the refusal if there is one. It redraws nothing.

```python
from typing import Callable


class ParcelBoard:  # the model
    def __init__(self, status: dict[str, str]) -> None:
        self.status = dict(status)
        self.listeners: list[Callable[[], None]] = []

    def load(self, parcel: str) -> None:
        if self.status[parcel] != "waiting":
            raise ValueError(f"{parcel} is already {self.status[parcel]}")  # refused, so nobody is told
        self.status[parcel] = "loaded"
        for redraw in list(self.listeners):  # a copy, because a view may leave meanwhile
            redraw()
```

```python
class LoadingList:  # one of several views
    def __init__(self, board: ParcelBoard) -> None:
        self._board = board
        self.lines: list[str] = []
        board.listeners.append(self.redraw)  # subscribe first, then read
        self.redraw()

    def redraw(self) -> None:
        self.lines = [f"{parcel}: {status}" for parcel, status in self._board.status.items()]

    def close(self) -> None:
        self._board.listeners.remove(self.redraw)
```

- On several computers, each program has a local model, which is its copy of the server's data. Its views follow that copy. Every action goes to the server's model. The change then reaches each copy by a notice from the server, or because the copy asks again at intervals.

## Rules

Both kinds:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The model decides at the write.** It checks the rule and makes the change in one step, so that nothing comes in between | Every display can be old. A page is a copy, and so is the data on another desk's computer. The first change that the model accepts wins, whatever the other screen showed | An old tab takes a seat that is gone. Or two requests both pass the check |
| **Keep business rules out of the controller, the presenter and the ViewModel.** They decide what the screen does. What is allowed comes from the model | Other channels need the same rule, and would get a copy. Checks about the page may stay in the controller, such as a required field or text that isn't a date | The web and the counter give different answers |
| **A refusal keeps the draft.** Show the reason, keep what the user typed, and offer what is possible now | On the web, the server keeps nothing between requests. The draft comes in with the request, and has to go back in the response. On the desktop, the controller or the view keeps it | The user types everything again |
| **Keep the draft apart from the accepted value.** The draft is what the user typed, valid or not. Only the model changes what is accepted | The model has no place for "10:1" | Half-typed text ends up in the accepted data |
| **Give each displayed value one writer.** | The view draws, and the controller doesn't. Two writers race, and the last one wins | The display shows whatever came last |
| **Mark messages so that assistive technology can present them.** | In HTML, `role="status"` lets a screen reader present the message without moving the focus. The mark doesn't prove that it was announced or understood | Somebody who can't see the screen never learns of the refusal |
| **Limit the data before it reaches the view.** | On the web, nothing stays connected. So check on every request what this user may see, and what they may do. On the desktop, a view only registers for what its user may see | A screen shows a field, or takes a change, that isn't meant for this user |
| **Show an unknown outcome as unknown.** Settle it through the original request or a fresh read | A request without an answer may still have made the change | The user is told that it failed, and sends it again |

Web MVC:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Redirect after a write that worked.** | A reload then repeats a read, not the write | Reloading the confirmation sends the form again |
| **Escape everything that a view echoes,** messages too | A refused form carries the user's own input back into the page | A name typed as `<script>` runs in the browser |

- If the design asks for open web pages that follow changes, build one of these on purpose. The page asks again at intervals. Or the server sends a notice and the page reads again. Or the page keeps its own screen state, and the notices update that.

Desktop MVC:

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The code that changes the model names no view.** | The model only knows that somebody listens. So a new display needs no change in any handler | Every new display edits every handler, and one gets forgotten |
| **Subscribe first, then read.** A change can land between the two steps | A view that redraws from the model on every notice isn't harmed by hearing something twice | The change in the gap is missed, and the display stays old |
| **Drop every link when the screen closes.** | The model keeps notifying a view that has gone | Wasted work. Or old data gets written into a control that now shows something else |
| **Let the notice say that something changed, and let the view read the model.** | What the view shows then always fits the model. Put the data into the notice only when reading it again costs too much. Then the view has to cope with notices in an unexpected order | An old notice overwrites a newer value |
| **Publish values that belong together as one value, with one notice.** | Every notice causes a redraw. So finish the whole change before you send it | For a moment, the display shows a new time with the old length |
| **Give every other computer its own path from the server.** | Notices stay inside one program | The other desks stay old, and nothing reports it |
| **Ignore a notice whose version isn't newer than the one you hold.** | Notices from a server can arrive out of order. So each one carries the version of its data | An older state replaces a newer one |

## Steps

**Plan**

1. Find out which MVC this is, and what the framework calls each role.
2. For web MVC, list the actions. For each one, write what it reads, what it asks of the model, and what it answers to bad input, to a refusal and to success. For desktop MVC, list the displays, when each one opens and closes, and which changes it has to show.
3. Say which displays can be old while they are open, and what an action from an old one gets.

**Build**

4. Put the rule into the model, and test it without HTTP and without a window.
5. Write each view as a function of the data that it gets. On the desktop, it reads that data from the model.
6. Write one action for each request or gesture. Do the refusal before the success.
7. Leave a second copy of page code alone. Extract it when a third page repeats the same form reading and error display. A business rule doesn't wait for that. It belongs in the model from the first day.

**Hand over**

8. Say which actions write, which displays can be old, and what was checked in a real browser or a real window.

## Tests that prove it

| What has to be true | Test |
| --- | --- |
| The rule holds | Call the model alone |
| Bad input costs the user nothing | Send an empty name. The form comes back with the choice still selected and a marked message |
| A refusal changes nothing and keeps the input | Take the last seat first, then submit. The accepted records are the same as before |
| Success can be reloaded | The answer is a redirect, and the page behind it shows the accepted record |
| An old tab does no harm, and input comes back as text | The first test below |
| The message is shown and announced | A real browser. Request tests can't show what the browser did with the response |
| Desktop: open views follow, and a closed one is left alone | The second test below |
| Desktop: an old notice does nothing | Deliver two notices from the server in the wrong order |

```python
def test_an_old_tab_cannot_take_a_seat_that_is_gone() -> None:
    model = Signups({"Pottery": 1, "Chess": 5})
    old_tab = form_view(model.open_workshops())
    assert sign_up_action(model, {"person": "Ana", "workshop": "Pottery"})[0] == 303
    assert "<option>Pottery</option>" in old_tab  # nobody told the other tab

    status, _, page = sign_up_action(model, {"person": "<b>Bo</b>", "workshop": "Pottery"})

    assert status == 409 and "Pottery is full" in page
    assert "&lt;b&gt;Bo&lt;/b&gt;" in page and "<b>" not in page
    assert "<option>Pottery</option>" not in page and "<option>Chess</option>" in page
    assert len(model.accepted) == 1
```

```python
def test_open_views_follow_and_a_closed_one_is_left_alone() -> None:
    board = ParcelBoard({"P-1": "waiting", "P-2": "waiting"})
    first, second = LoadingList(board), LoadingList(board)
    board.load("P-1")  # what a controller does. It names no view
    assert first.lines == second.lines == ["P-1: loaded", "P-2: waiting"]

    second.close()
    board.load("P-2")
    assert first.lines[1] == "P-2: loaded"
    assert second.lines[1] == "P-2: waiting"  # nothing arrives, and nothing fails
```

## What a break looks like

| What you see | What has happened |
| --- | --- |
| The same `if kind == ...` in several actions, or a new business rule that edits a controller | A rule has leaked out of the model |
| The form comes back empty after a refusal | The draft wasn't rendered back |
| Reloading the confirmation makes a second record | The write answered with a page, not with a redirect |
| Two people hold the last seat | The check is on the page, or the check and the change are two steps |
| Code or a test expects another open page to change | Nobody built a path to that page |
| A wrong value is saved, such as a misread time | Look at what the page really sent and how it was converted. No pattern repairs that |
| Desktop: one panel is old, the model is right, and there is no error | The view never registered, or it ignored a notice that was meant for it. Check the model's version, then the registration, then which state the view read |
| Desktop: this desk is right, and the next one is old | The change has no path to the other computer, or it didn't get there |
| Desktop: a new panel means edits in every handler | The handlers still name the displays |
| Desktop: the same `if status == ...` in several redraw functions | Each view should own how it shows the model. Labels and colors belong in one table |

## When to push back

- The design promises that open pages stay current, and names only web MVC. Open two tabs, make a change in one, and show the other. Ask for a weaker promise, or for one of the update paths with a limit on how old a page may get.
- The design asks for live pages, and people handle one item at a time. Show what an old page gets: a refusal with a clear message, the input kept, and the current choices. Ask whether that is enough.
- The design puts a rule on the page or in a controller. Name the other channel that needs the same rule.
- The design asks for a layer that only forwards. Show that every method returns the model's value unchanged. Propose one function for each page.
- The design asks for desktop MVC, and there is one display, or all of them always change together. Show the one function that does the same.
- The design says that every desk is current, and names no path from the server. Make a change at one desk, and show the other. Ask for the path, and for a limit on how old a desk may get.

## Watch for

- **Layers on top of the framework that add nothing:** a controller layer that translates nothing, a view class that renders one fixed text, a page model that copies the real model field by field. Take them out. Keep the rules in the model and the HTML in the views.
- **Personal data in a page that stays open.** The server forgets the request. The browser doesn't. Leave out what the page doesn't need.
- **Too many broad notices in desktop MVC.** Every one of them makes every view read and redraw again. Let the notice name what changed, and let a view ignore the rest.
- **A controller that keeps the draft for several views.** That works for one small form. It gets awkward when several views show the same draft.
- **Registration that has lost its reason.** One display is left, or every view redraws on every change anyway. Let the last view redraw after each handler, then take out its registration, then the list of listeners. The model stays separate.

## Done when

- Every action has a test for bad input, for a refusal and for success.
- The test with the old tab passes.
- No business rule is left in a controller or a view.
- What the user typed comes back after a refusal, as text.
- Somebody has checked in a real browser that messages are shown and announced.
- For desktop MVC, every view registers when it opens and leaves when it closes, and a test shows both.
- With several computers, a change at one desk reaches the others within the limit that the design gives.

## Then open

- `cache/screens/mvvm.md` when a page has to react to each choice without a reload, so that it keeps its own screen state and gets late answers.
- `cache/screens/built_from_components.md` when that page is built in React, Vue, Svelte, Angular or the like.
- `cache/screens/mvp.md` when a desktop screen gets decisions of its own that are worth testing.
- `cache/objects/observer.md` for the notices of desktop MVC.
- `subjects/structure_a_screen.md` when a direct handler may be enough, or when an answer can come after another edit or after the screen has closed.
- `subjects/rules_that_must_never_break.md` when the check and the change have to become one step.
- `subjects/what_happens_when_it_fails.md` when a request can end without an answer.
