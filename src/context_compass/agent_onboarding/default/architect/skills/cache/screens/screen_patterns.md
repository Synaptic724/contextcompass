# Screen patterns (MVC, MVP, MVVM): design version

Purpose
- Decide for each screen how much structure it needs, and write down what its displays promise to the people who look at them.

Use it when
- You put the choice for a screen into the design. While it's open which structure fits, `cache/screens/which_one_fits_structuring_a_user_interface.md` comes first.
- Several displays show the same data, or somebody says "it has to update live".
- A plan or an owner names MVC, MVP, MVVM, a presenter or a ViewModel.
- Two layouts have to behave the same, such as a phone and a counter screen.
- One display is right while another one is wrong.

## Don't use it when

- There is one display, one way in, and little behavior. A handler that converts the input, asks the model and shows the outcome is enough. The model is the accepted data with its rules.
- Only the rules have to get out of the screen. That takes a function in the model, and no pattern.
- Two displays always change together. One function that redraws both is enough.
- A label or a color depends on a status. A table does that.
- More displays are only expected. Wait until they are there. The sign for desktop MVC is a second display that opens and closes on its own, or a third one that has to redraw after the same changes. The same goes for handling input: give it a role of its own when a third screen repeats it.
- Two things don't wait for a pattern, because they cost almost nothing. The rules go into the model. And the draft, which is what the user typed or chose but hasn't submitted, stays apart from the accepted data.

## Ask first

| Ask the owner | What the answer settles |
| --- | --- |
| "Walk me through it. Do people send it once, or do they keep changing things on the same screen?" | Once: a direct handler or web MVC. Keep changing: the screen has state of its own, and somebody has to own it |
| "Who else is looking at this at the same moment, and where?" | In the same program, desktop MVC can keep them current. On another device, the design needs a path to that device |
| "How old may what they see be?" | A limit for each display. "Right after a reload" is a good answer, and the cheapest one |
| "Somebody takes the last one while I'm filling in the form. What do I see?" | The refusal: the reason, my input still there, and what is open now |
| "I leave the screen with something half done and come back. Is it still there?" | Whether the draft has to outlive the screen, and so who keeps it |
| "I press the button and no answer comes. What may the screen tell me?" | How an unknown outcome is shown, and how it's settled later |
| "Who may see which of these fields?" | What has to be left out before the data reaches the view |
| "Does somebody use this without seeing the screen?" | Messages have to be announced, and somebody has to check that they are |

- If the owner names a pattern, ask what it's for: displays that follow changes, several layouts, or behavior that can be tested without the screen. That is what the design has to keep if the pattern turns out not to fit.
- Ask the developer what the UI toolkit does well: binding, cleanup when a screen closes, and reports when a binding fails. A binding is a declared link that keeps a control and a value in step. MVVM and the Supervising Controller depend on this answer.

## What it costs

| | To start | What grows with the screen | What goes wrong without an error |
| --- | --- | --- | --- |
| Direct handler | The least | Every new display has to be named in every handler that changes the data | A display that nobody refreshes. A late answer that brings back an old error |
| Web MVC | Usually free with a framework | Live pages need a second mechanism. Many open pages that keep asking can load the service | An open page keeps offering what is gone |
| Desktop MVC | A little: notices and registering | Little. A new display registers, and no handler changes. Other computers need their own path | A view that never registered, or never left |
| Passive View | An interface for the view | A method for every controlled widget, in every view and every test double (a stand-in for tests) | A real view that drops what it was told |
| Supervising Controller | Less than a Passive View when there are many plain fields | Values move between the view and the presenter as needs change | A missing link. A "simple" value that starts to decide something |
| MVVM | Cheap when the toolkit binds well, expensive when it doesn't | Little for new fields and layouts. More for cleanup and for finding bad bindings | A misspelled name, an old ViewModel, a missing notice |

- Compare them for the same behavior. A design looks cheap when its live updates were quietly left out.
- A live display costs more than its pattern. It needs a path for the update, a limit on its age, a way to recover, and a sign that updates have stopped.

## How it shapes the parts

- **The model is the same part, whatever the screens use.** Its operations accept, or refuse with a reason. It never holds a draft, a message or a selection.
- **Each screen owns its own state:** the draft, the selection, the messages, and whether a request is running.
- **A third kind of state sits between them.** Data that several displays on one device share, and that outlives each of them, is a local model. It's a copy of what the server accepted, or a proposal that the server hasn't accepted yet. It belongs to the client, not to a screen. The server's model still decides at the write.
- **Some patterns change a promise. Others stay inside the screen.**

| Pattern | What the model owes | What a display can promise | Does it change a promise? |
| --- | --- | --- | --- |
| Direct handler | Operations that accept, or refuse with a reason | It shows the outcome of its own action | No |
| Web MVC | The same | It was right when it was sent. It doesn't change by itself | Yes. Everybody who looks at an open page has to live with that |
| Desktop MVC | Also a notice for every accepted change, and a state that can be read at any time | It follows every accepted change in the same program | Yes. The model owes the notice, and the display owes its registration |
| Passive View | The same as for a direct handler | It shows what the presenter last told it | Only when it has to follow changes made elsewhere. Then the model owes the presenter a notice |
| Supervising Controller | Also a notice, and values that may be shown as they are | Its simple values follow the model. The rest is what the presenter last told it | Yes. The view now depends on those values |
| MVVM | The same as for a direct handler | It shows what the ViewModel last published | Only when it has to follow changes made elsewhere. Then the model owes the ViewModel a notice |

- A notice or an answer that crosses a network needs the model's version, in every pattern. Otherwise an old one that arrives late replaces a newer one.
- When a pattern changes no promise, let the developer propose another one in the plan. Still write the name into the design entry, because that is what opens the pattern's skill for the developer.

### Direct handler with a separate model
- **What it is:** the plain way. One handler for each gesture converts the input, asks the model, and updates its own display.
- **It fits when** one form submits and shows the reply, and little happens while the request runs.
- **In the design:** say that no other display is updated.
- **Ask of the plan:** Which displays show this data, and what refreshes each of them?

### Web MVC
- **What it is:** each request is routed to a controller, which asks the model and picks a view for that one response.
- **It fits when** people go through pages, or send one change at a time.
- **In the design:** every open page is a copy. Say what an old page gets when it submits: a refusal that the operation names, the input kept, and the current choices. If pages have to be live, choose one way on purpose. The page asks again at intervals. Or the server sends a notice and the page reads again. Or the page keeps its own screen state, and the notices update that.
- **Ask of the plan:** What happens when two tabs submit the same choice? What does reloading the confirmation do? What comes back after a refusal, and is it escaped, so that it's shown as text and never runs in the browser?

### Desktop MVC
- **What it is:** a controller turns a gesture into a request. The model notifies the registered views, and each view reads the model and redraws.
- **It fits when** several displays of the same data open and close on their own in one program, changes come from more than one place, and new displays keep coming.
- **In the design:** the notice is a promise of the model. It stays inside one program. Every other computer needs a path from the server to its own copy of the data. Every action goes to the server's model. When two desks act on the same thing, the first one that it accepts wins, and the second one gets a refusal.
- **Ask of the plan:** How does a view register, how does it leave, and what does it show at the moment it opens? How does a change from another computer get here?

### MVP with a Passive View
- **What it is:** a presenter handles every gesture and tells the view exactly what to show, through a small interface. The view doesn't know the model.
- **It fits when** the screen decides a lot about errors, selection, focus and pending actions, and testing that through the toolkit is costly. It also fits when two layouts have to behave the same.
- **In the design:** leave the interface to the plan. Write the behavior down, such as "after a refusal, the input stays and the list is fresh".
- **Ask of the plan:** What tells the presenter about a change made elsewhere? Which check looks at the real view? How many methods of the interface only copy a value?

### MVP with a Supervising Controller
- **What it is:** the view copies simple values from the model by itself. The presenter handles the input and the difficult part.
- **It fits when** most values are shown as they are, a few interactions are difficult, and the toolkit keeps simple fields current reliably. If it doesn't, stay with a Passive View. If nothing is difficult, desktop MVC is enough, because its views already follow the model.
- **In the design:** say which values are simple, and that they hold nothing this user may not see. When such a value starts to decide something, such as when saving is allowed, it moves to the presenter.
- **Ask of the plan:** Which values come straight from the model? Which test changes the model and looks at the view? Does another channel need the difficult part too? Then it belongs in the model.

### MVVM
- **What it is:** the view binds its controls to the properties and commands of a ViewModel. A command is an action with a check of whether it can run now. The ViewModel holds the screen's state and never names the view.
- **It fits when** fields depend on each other, buttons turn on and off, or there are several layouts, and the toolkit binds reliably.
- **In the design:** say which value is the draft, which one is the accepted value, and what the user does to save. If the toolkit has no binding, name a Passive View instead. The promises stay the same.
- **Ask of the plan:** Does every two-way binding go to a draft? Which command saves? What drops the links when the screen closes? Which check runs the bindings in the real toolkit?

## Rules

| Rule | Why | When it applies |
| --- | --- | --- |
| **The model decides at the write.** It checks the rule and makes the change in one step, so that nothing comes in between | Every display can be old | Always. A check on the screen only helps the user |
| **Keep business rules out of the controller, the presenter and the ViewModel.** They decide what the screen does. What is allowed comes from the model | Another channel needs the same rule, and would get a copy | Always. A screen may run the rule as a preview, if it says that it's a preview |
| **Keep the draft apart from the accepted value.** The draft is what the user typed, valid or not. Only the model changes what is accepted | Half-typed text isn't accepted data | Always |
| **A refusal keeps the draft.** Show the reason, keep what the user typed, and offer what is possible now | The user corrects one thing, and doesn't start again | Always |
| **Give each displayed value one writer.** | Two writers race, and the last one wins | Always. A presenter and a binding on one control are two writers |
| **Limit the data before it reaches the view.** | A view can show whatever it's given | When people differ in what they may see |
| **Mark messages so that assistive technology can present them.** | Somebody who can't see the screen has to learn of a refusal too | Always. The mark doesn't prove that the message was announced |
| **Bind two-way only to a draft, and save through an explicit command.** | Otherwise typing becomes saving | When a toolkit binds controls to values. With a Supervising Controller, one kind of value may flow back by itself: one that the model takes without a decision, such as a display preference |
| **Publish values that belong together as one value, with one notice.** | Two notices show a new time beside the old length for a moment | When a notice is about more than one value |
| **Show an unknown outcome as unknown.** Settle it through the original request or a fresh read | A request without an answer may still have made the change | When a request can time out |
| **Match every answer to the question it answers.** Drop an answer about an older draft | Answers can overtake each other | When a screen asks in the background. Where several requests matter at once, each gets its own identifier |
| **Let an accepted change reach the display through the model's notice.** Keep a newer draft, and mark its check as out of date | The user made that draft against the old state | When the data can change while a draft is open |
| **A closed screen ignores answers, but what it started isn't undone.** When it opens again, it shows what the model holds now | The server may still carry the request out | When a screen can close while a request runs |
| **Subscribe first, then read.** A change can land between the two steps | The change in the gap would never show | For every display that stays connected |
| **Ignore a notice whose version isn't newer than the one you hold.** | Notices from a server can arrive out of order | When a notice crosses a network. So the model puts its version on each one |
| **Drop every link when the screen closes.** | A reused control can show one customer's data to another | For every display that stays connected |

## Steps

1. List each screen's state: what it is, what it means, who owns it, and what it can be trusted to say. A date that could be read says only that the text is a date. It doesn't say that the model accepts it.
2. Trace an accepted change, a refusal and a late answer, step by step. Write down which step updates which display. A display that no step reaches is the gap.
3. Give every display a limit on its age, or write "right after a reload".
4. Start from the direct handler. Name the gap that it leaves. Choose the smallest pattern that closes it.
5. Check the toolkit with the developer before you name MVVM or a Supervising Controller.
6. Put the choice to the owner as what people will see and what it costs, with the plain way beside it. "The second screen follows by itself", or "it's right after a reload".
7. Write the choice, the promises and the reason to look again into the design entry.

## What to write in the design

- **In the HLD, once for all screens:** the rules above that apply, and one line for each screen with its pattern and the reason.
- **In each screen's design entry,** without files or classes:
  - The pattern, and the gap that the plain way would have left.
  - For each display: what it shows, how old that may be, how it learns of a change, and how a person can tell that updates have stopped.
  - What happens to the draft after a refusal, after a change made elsewhere, and when the person leaves the screen.
  - What the screen says when the outcome isn't known.
  - Who may see which fields.
  - How a message reaches somebody who can't see the screen. For web pages, WCAG 2.2 has a criterion for this: 4.1.3, Status Messages.
  - What would make you look at the choice again.
- **In the model's design entry:** the operation with its refusals. If any display is live, also the notice and its version.

## What to look for in a plan

- The rule and the change happen in the model, in one step.
- The plan says who keeps the draft, and what a refusal does to it.
- Every display that the design calls live has a path, and the plan names it.
- The plan says what happens to an answer that comes after a newer edit, or after the screen has closed.
- At least one check looks at the real view. Tests of a presenter or a ViewModel prove what the view was told, not what the user saw.
- The structure is smaller than the behavior it serves. Question a presenter or a ViewModel that only passes values through.
- When a developer shows that the pattern doesn't fit, keep the promises and change the pattern. When a promise has to change, such as from live to "right after a reload", ask the owner.
- The guards are where this pattern puts them:

| Guard | Web MVC | Desktop MVC | Passive View | Supervising Controller | MVVM |
| --- | --- | --- | --- | --- | --- |
| Matches answers to questions | The page's own code, if it asks in the background | Controller | Presenter | Presenter | ViewModel |
| Keeps the draft | The request, and the form that comes back | Controller or view | View or presenter | View or presenter | ViewModel |
| Subscribes, then reads | Nothing to do on the server | View | Presenter | View | ViewModel |
| Drops links on closing | Nothing to do on the server | The views leave the model | The presenter stops telling and listening | The view and the presenter leave the model | The view drops its bindings, the ViewModel its link to the model |
| Refuses an old choice | Model | Model | Model | Model | Model |

## Watch for

- **Names that promise too much.** A framework called MVC may notify nobody. A class called ViewModel may not behave like one. Ask what updates the display.
- **A rule change that edits a controller, a presenter or a ViewModel.** The rule has leaked out of the model.
- **A new pattern for every screen.** Different patterns work together when the screens share one model. But each extra one costs reviewers time.
- **A pattern only for the sake of tests, on a simple screen.** It spreads the logic out and gives users nothing.
- **Live updates that nobody asked for.** When people handle one item at a time, a refusal at the write with a clear message can be enough.
- **A screenshot as proof.** It shows what one display drew. It doesn't show that the model accepted it. Ask the model, and trace the path.
- **A pattern that has lost its reason.** One display is left, the middle only passes values through, or the interface and its test doubles are bigger than the behavior. Take it out in steps. Keep the separate model, the draft and the check at the write.

## Example

A parcel depot has three screens:

| Screen | Choice | Why |
| --- | --- | --- |
| The address form | Direct handler | One display and little behavior |
| The customer's page for a new delivery day | Web MVC | One change at a time. An old page is refused at the write |
| The dispatch board: the parcel list, and a panel for each driver | Desktop MVC | Panels open and close on their own. With one refresh function, every handler would have to know which ones are open |

The design entry for the dispatch board says:
- Every open display shows a change from this computer at once, and a change from another computer within 10 seconds. After 30 seconds without contact, it says that it may be out of date.
- It needs a notice with a version from the parcel part, for every accepted change, and the current state at any time.
- A half-made reassignment stays when the parcel changes elsewhere. The panel shows the new state and asks for a new check.
- A closed panel receives nothing. No panel gets fields that its user may not see.
- Look again when only one display is left.

## Done when

- Every screen has a pattern or the plain way, with the reason.
- Every display has a limit on its age, or "right after a reload".
- What the displays need from the model is in the model's design entry.
- The refusal, the late answer, the closed screen and the unknown outcome each have a sentence, or can't happen on this screen.
- The owner has agreed to what people will see, not only to the name of a pattern.

## Then open

- `cache/screens/which_one_fits_structuring_a_user_interface.md` while the choice is still open.
- `cache/screens/built_from_components.md` when nobody has said whether pages come from the server, from the build or from the browser, or when somebody names a framework.
- `cache/objects/behavioral.md` when you design the notices themselves, or an action that has to wait or be undone.
- `subjects/contracts_between_parts.md` for the notice and its version as a promise of the model.
- `subjects/what_happens_when_it_fails.md` when a request can end without an answer.
- `cache/storage/cqrs.md` when a list comes from a read model of its own. It can lag behind the change that the user just made.
- `cache/dependencies/hexagonal.md` when several channels drive one application. A screen is then one of its adapters.
