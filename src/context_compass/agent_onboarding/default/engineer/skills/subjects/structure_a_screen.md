# Structure a screen: coding version

Purpose
- Keep what somebody is typing, what has been saved and what each display shows apart, so that none of them overwrites another.

Use it when
- You're planning a screen with unsaved input, slow answers or several displays that stay open.
- An answer can arrive after the person has typed on, or has left.
- Fields depend on each other, or a check runs in the background.
- One display is right, and another one is wrong.

Don't use it when
- One form sends once and shows one answer. A handler that converts the input, calls the model and shows the result is enough. The model is the part that holds the accepted data and its rules, often on a server. Keep the draft apart from it here too.
- Two panels always change together. One function that redraws both is enough.
- The trouble is a business rule inside the screen. Move it into the model.

What it looks like in code

Fill in this table for your screen first. Each row has one owner:

| State | Owner | What it tells you |
| --- | --- | --- |
| Draft: what was typed, valid or not | The screen | Only what was typed |
| Converted value | The screen | That the text is a date, not that it's accepted |
| Answer about the draft, such as free times | The screen | True for those inputs, at that version of the data |
| Message | The screen | The result for the input that it was about |
| Request running | The screen | That we're waiting, not how it ends |
| Accepted data | The model | What was accepted, up to its last change |
| What's drawn | That display | What it drew, and when |

A late answer about the draft must not win:

```python
class SlotPicker:
    """The delivery day that somebody is typing, and the free times for it."""

    def __init__(self) -> None:
        self.day, self.asked = "", 0   # the draft, and a number for each question
        self.slots: list[str] = []     # the answer about the draft

    def day_typed(self, day: str) -> int:
        self.day, self.slots, self.asked = day, [], self.asked + 1
        return self.asked              # goes out with the request, comes back with the answer

    def answered(self, question: int, slots: list[str]) -> None:
        if question == self.asked:
            self.slots = slots
```

An accepted change must arrive, and leave the draft alone:

```python
class DeliveryScreen:
    """The accepted delivery day, beside a draft that may differ from it."""

    def __init__(self, accepted: str, version: int) -> None:
        self.accepted, self.version = accepted, version  # the version goes up with each change
        self.draft, self.checked_at = "", -1             # the version of its last check, -1 after each edit

    def accepted_changed(self, accepted: str, version: int) -> None:
        if version > self.version:                       # an older notice changes nothing
            self.accepted, self.version = accepted, version

    def needs_check(self) -> bool:
        return self.draft != "" and self.checked_at < self.version
```

Start with a plain handler. Take a pattern when the second live display or the third repetition is there, not when somebody expects it:

| What the screen has | Structure | Who redraws |
| --- | --- | --- |
| One form, one answer | Handler with a separate model | The handler |
| Several live displays in one program | MVC | Each display, when the model tells it. Another computer needs its own route: ask again at intervals, or a notice and a fresh read |
| Web pages, one submit at a time | Web MVC | The controller, once for each request. An open tab stays old until it reloads |
| Many decisions about errors, focus and order, in a toolkit that's hard to test | MVP, Passive View | The presenter, for everything |
| Mostly simple fields, and a few hard decisions | MVP, Supervising Controller | The display for simple fields, the presenter for the rest |
| Dependent fields or several layouts, in a toolkit that binds reliably | MVVM | Bindings |

Rules
1. **Keep the draft apart from the accepted value. A refusal keeps the draft.** A half-typed date isn't an order. If a refusal clears the field, people type everything again. A sign-in that has run out and a lost connection count as refusals. Afterward the draft is still there, and only for the person who typed it.
2. **The model decides at the write.** Somebody else can take the last item after the screen drew it as free. A grayed-out button protects nothing.
3. **Match every answer to the question it answers.** Keep one counter for each kind of question. Raise it, and clear the old answer, when any input of that question changes. Otherwise Tuesday's times show up under Wednesday. When several requests all count, such as moving two orders, match by an id for each request instead.
4. **An answer holds for its inputs, at one version of the data.** When the accepted data changes elsewhere, show the new value, keep the draft and check it again. Never apply the draft to the new value by yourself. The person chose it against the old one.
5. **Ignore late answers about a draft, never news about accepted data.** A save that worked goes to the accepted display, even when the person has typed on. It neither clears nor replaces the newer draft. If the counter swallows it, the screen shows an old order as the current one.
6. **Subscribe first, then read.** When a screen opens the other way around, a change between the two is lost. Redraw from the model on every notice, so that a double one does no harm.
7. **Drop every link when the screen closes:** subscriptions, bindings and callbacks. Toolkits can reuse controls, so an old one can write one customer's data into another customer's screen. Closing doesn't undo what was sent. A reopened screen shows what the model holds now.
8. **Give each displayed value one writer.** If a presenter and a binding set the same field, they race.
9. **Bind two-way only to a draft, and save through an explicit command.** With a save in a setter, "11:3" goes out as 11:03 before "11:30" is typed. A formatter that writes back can loop forever.
10. **Show an unknown outcome as unknown.** The change may have been saved. Find out from the model before you offer to send it again.

Steps
1. **Plan.** Fill in the table of state.
2. Trace one input from the keyboard to every display. Trace it again when it's refused, when it's answered late, when somebody else's change overtakes it, and when the screen closes halfway.
3. Take the smallest structure that covers the traces. Say how current each display has to be, and what brings it up to date.
4. **Build.** Start with the model, the draft and the handler. Add the guards, and the pattern last.
5. **Hand over.** Say which displays wait for a reload, and what you didn't check, such as real phones (`cache/screens/in_somebodys_browser.md`).

Tests that prove it

| Claim | Test | What it doesn't show |
| --- | --- | --- |
| A refusal changes nothing | Refuse, and look at the draft and the accepted data | What's drawn |
| A late answer is ignored | Use a stand-in server that answers in the order you choose. Ask twice, and release the second answer first. Without the guard, the test has to fail | Real timing |
| A save that worked arrives, and the newer draft stays | Save, type on, release the answer, and look at both values | What's drawn |
| A change from elsewhere asks for a new check | Change the model while a draft is open | What's drawn |
| Nothing is lost on opening | Change the model between the subscription and the read | Real timing |
| A closed screen stays quiet | Close it, release the answer, and count the subscribers | Controls that the toolkit reuses |
| The person sees it | Give the real view every kind of message. Look for each one in the output, marked as a status message | Whether a screen reader says it |

A test of a presenter or a ViewModel proves what it told the view. The real view can drop every error while all those tests pass.

What a break looks like
- The screen shows the times for another day than the one in the field: an answer that nobody matched.
- One display is old and the model is right: it never subscribed, or a value changed without a notice.
- Another customer's data shows up: a subscription or a binding outlived its screen.
- Saves go out while somebody types: there's a save in a setter, or a field is bound to the accepted value.
- For a moment, a new time stands beside the old length: two notices for values that belong together. Publish them as one.
- The model has a field like `error_text`: the screen's state is in it.

To find the cause, ask the model first, and follow the path from there.

When to push back
- The design trusts the screen to keep a rule. Show two people who both get through.
- It wants live updates, and doesn't say how old the data may be. When a reload is soon enough, live updates only add a second mechanism.
- It names a pattern for a form with one answer. Show the handler that passes the same tests.
- It doesn't say what happens to a draft when the data changes or the screen closes, or what people see after a timeout. Ask. Don't choose it quietly.

Watch for
- A presenter that only passes the model's values on. Take the pattern out, and keep the separate model, the draft and the check at the write.
- A ViewModel that holds a button. It must not know the view.
- A binding to a whole record, when this person may see only part of it.
- A web page that shows a refused draft again without escaping it.

Done when
- Each piece of state and each field on the screen has one owner.
- A refusal, a late answer, a change from elsewhere and a close each have a test, and the late one fails without its guard.
- Somebody has seen the errors on the real screen.

Then open
- `cache/screens/which_one_fits_structuring_a_user_interface.md` when two structures seem to fit.
- `cache/screens/mvc.md`, `cache/screens/mvp.md` or `cache/screens/mvvm.md` for the one you chose.
- `cache/screens/built_from_components.md` when it's built in React, Vue, Svelte, Angular or the like.
- `cache/screens/how_it_looks.md` before you write a color or a distance.
- `cache/objects/observer.md` when you write the notices yourself.
- `cache/data/copies_that_meet_again.md` when the screen has to save without a connection.
- `cache/concurrency/cancellation_and_timeouts.md` when requests have to stop with the screen.
