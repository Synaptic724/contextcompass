# Which one fits: structuring a user interface with MVC, MVP or MVVM

Purpose
- Choose, screen by screen, the smallest structure that keeps every display right and never loses what the user typed.

Use it when
- A screen is being designed, and it isn't settled who handles the input, who keeps it until it's accepted, and who updates each display after a change.
- A second display of the same data opens and closes on its own.
- Answers arrive while the user keeps editing.
- The same screen has to work in two layouts.
- One display is right while another one is wrong.
- What a screen does can only be checked by starting the application and clicking.

The options
- **Direct handler with a separate model** (the plain way). One handler converts the input, asks the model, and shows the outcome. The model is the accepted data with its rules. The draft, which is what the user typed or chose but hasn't submitted, is kept apart from it.
- **Web MVC.** Each request is routed to a controller. The controller asks the model and picks a view for that one response. Nothing stays connected.
- **Desktop MVC.** A controller turns a gesture into a request to the model. The model notifies every registered view, and each view reads the model and redraws.
- **MVP with a Passive View.** A presenter handles every gesture and tells the view exactly what to show, through a small interface. The view doesn't know the model.
- **MVP with a Supervising Controller.** The view copies simple values from the model by itself. The presenter handles the input and the difficult part of the display.
- **MVVM.** The view binds its controls to the properties and commands of a ViewModel. A binding is a declared link that keeps a control and a property in step. A command is an action with a check of whether it can run now. The ViewModel holds the screen's state and never names the view.
- The same in all six: the model decides at the write. A pattern settles who passes the input on and who updates the display. It never makes up for a missing rule.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| How does a person work through the task? | They submit once, and get a new page or a clear refusal | Direct handler. Web MVC for several pages in a browser |
| | They change fields that depend on each other, on a screen that stays open | MVP or MVVM. The last two questions in this table decide which |
| Who has to see an accepted change, and how soon? | Only the screen that made it. Others can wait for a reload | Direct handler or web MVC. Every submission is still checked against the live model |
| | Several displays in one program, which open and close on their own | Desktop MVC. Each display gets its own way to update |
| | Displays on other devices | A path of its own to each device: it asks again at intervals, or it gets a notice and then reads what its user may see. None of the six does that by itself |
| What does most of the display do? | It copies values. A few decisions are special | Supervising Controller, if the copied values have a dependable way to update |
| | It makes many decisions about errors, order and focus | Passive View. MVVM fits too when those decisions read well as properties and commands |
| What does the UI toolkit do well, and what does the team know? | Reliable bindings, predictable cleanup, and clear reports when a binding fails | MVVM gets stronger for forms with a lot of interaction |
| | Simple listeners, or few people who know bindings | Direct handler or a presenter |

- Three more questions don't pick an option. They set what every option has to do. Ask them before anybody compares effort.

| Ask | What every option then has to do |
| --- | --- |
| An answer arrives after another edit, or after the screen was closed. Who should see it? | Drop a check of an older draft. Show a change that was really accepted, in every live display that may show it. Keep the newer draft |
| A request gets no answer. What does the screen say? | If the change may have happened, say that the outcome isn't known yet, and settle it through the original request or a fresh read. If it was surely refused, show the refusal with the draft that it belongs to |
| Who may see which field, and how do people notice a message that they can't see? | Limit the data before it reaches the view. Check what is really shown and announced, for each role |

Where each one works best

| Option | Works best when | It doesn't, or a smaller one does as well, when |
| --- | --- | --- |
| Direct handler | One form submits and shows the reply, and little happens while the request runs. Two panels that always open, close and refresh together still fit: one function redraws both | Several displays outlive the handler. It has to remember where else to refresh, and when to stop |
| Web MVC | People go through pages, or send one change at a time. Several pages share routing, layouts and a model | Open pages have to change by themselves. For a few pages, plain route functions and view functions do as well |
| Desktop MVC | Several displays of the same live data open and close on their own in one program, and changes come from more than one place. New displays keep forcing edits to handlers that have nothing to do with them | The displays are on different computers. With a fixed set of displays and one place that makes changes, one refresh function does as well |
| Passive View | The screen decides a lot about errors, selection, focus and pending actions, and checking that through the toolkit is costly. Or two layouts have to behave the same | Most fields only show a value. A small function that works out the next state of the display can do as well |
| Supervising Controller | Most values are shown as they are, a few interactions are difficult, and the toolkit keeps the easy fields current reliably | The toolkit's links are unreliable or hard to check. When the difficult part goes away or moves into the model, desktop MVC or plain handlers do as well |
| MVVM | Fields depend on each other, buttons turn on and off, or there are several layouts. The toolkit binds reliably, and the team can find a bad binding and drop an old one | The toolkit has no binding, so that the team would have to write and test it. For one compact form, a presenter does as well |

What each one costs

| Option | What you build and maintain | What its own tests can't show | How it goes wrong without an error | First release |
| --- | --- | --- | --- | --- |
| Direct handler | Very little. Each further display is added by hand to every handler that changes the data | What the screen does, without starting the toolkit | A display that nobody refreshes. A late answer that brings back an old error | Fastest for one short flow |
| Web MVC | Routing and forms, mostly supplied by a framework. Live pages need a second mechanism | How the browser showed the page and announced a message | An open page keeps offering what is gone | Fast when routing and templates exist |
| Desktop MVC | Notices, registering, and leaving when a view closes. A separate path for other computers | That every real display is registered | A view that never registered, or never left | Some setup for the first display. The next ones are local changes |
| Passive View | A method for each controlled widget, in the interface, in every view and in every test double (a stand-in for the view in tests) | That the real view shows and announces what it's told | The view drops a message while every presenter test passes | More work at first. The behavior can be checked before the layout exists |
| Supervising Controller | Less code for plain fields, but two ways to update | The view's own link to the model | A missing link leaves a field old. A "simple" value starts to decide something | Pays off when plain fields are the majority and the toolkit handles them |
| MVVM | Properties, commands and bindings. Cheap with the toolkit, expensive without. The hardest to debug | The bindings | A misspelled name, an old ViewModel, a missing notice | Fast in a familiar toolkit. Elsewhere, learning and debugging can delay it |

When speed or privacy decides:

| Option | Work while it runs | Where private data can get out |
| --- | --- | --- |
| Direct handler | It redraws what it chooses. Repeated full redraws add work | A quick query from the screen goes around the model's checks |
| Web MVC | One rendering and one round trip for each request | An open page keeps what it showed |
| Desktop MVC | Every notice makes the views read again. Broad notices repeat work | A view stays registered after it closed, or after its user changed |
| Passive View | It updates only what changed. Many small calls can break one update into pieces | The presenter decides every field. But a late reply can land on a view that now belongs to somebody else |
| Supervising Controller | Cheap for simple values. One change can arrive both ways by mistake | The copied values can hold more fields than were meant |
| MVVM | Every binding and converter adds a little. Publishing values together limits it | A control is still bound to the ViewModel of an earlier customer |

- Compare them for the same behavior: the same accepted data, the same freshness, and the same limits on who sees what. An option looks cheap when its live updates were quietly left out.
- None of them makes a system scale. Count the open displays and how often they refresh. Many open pages that keep asking can load the service.
- Before you choose, walk each candidate through the same four stories. The user changes the draft before the first answer is back. A change is accepted while the user already edits the next one. The screen closes, or opens for somebody else, before the answer comes. A second display misses the update. The plain handler can pass all four. A richer pattern earns its cost when it makes them easier to write and to keep.

What combines, and what clashes
- Choose for each screen, not for the whole application. Screens with different patterns work together when they share one model. A change made on one screen then reaches the others through the model. Each extra pattern costs reviewers time.
- Web MVC on the server goes with MVVM in the browser or in a phone app. The ViewModel keeps the draft and sorts out late answers. The rules stay in the server's model. The client may run the same rule as a preview, if the screen says that it's a preview.
- A desktop list can follow its model while a form beside it uses a presenter.
- **Two writers for one control clash.** A presenter and a binding that set the same field race each other. Give each displayed value one writer.
- **Two-way binding to an accepted value clashes with a deliberate save.** Typing becomes saving. Bind two-way only to a draft, and save through an explicit command. The accepted value is shown one way. The exception is a value that the model takes without any decision, such as a display preference.

What would change the answer
- **Toward a presenter or a ViewModel:** several displays have to update while edits and requests are still running. Or a draft has to survive navigation and a late answer.
- **Toward desktop MVC:** a third display has to redraw after the same changes, or a second one starts to open and close on its own.
- **Back to one refresh function:** the second display goes away, or the ones that are left always refresh together.
- **From a Passive View to a Supervising Controller:** every plain field takes three edits, in the interface, in the view and in the test double. Or the presenter mostly passes values on.
- **From a Supervising Controller to desktop MVC:** the difficult part has moved into the model, and only plain copying is left.
- **From bindings to a Passive View:** the bindings keep causing defects in behavior that matters, or nobody can clean them up reliably.
- **From MVP to MVVM:** the properties are stable, there are several layouts, and the toolkit would take over the code that updates them.
- **Toward less:** the owner accepts that a second page is only right after a reload. Then don't push updates to it. If a list has to follow changes while it's open, set how old it may get, and show when updates may have stopped.
- **These don't change it:** a more complicated business rule makes the separate model more important, not a richer screen. The number of screens says little. Look at what a new field or a new layout does to the code, and at how a closed or old display gets its updates.

Then open
- Any of them, as the architect: `cache/screens/screen_patterns.md`, to put the choice into the design.
- Direct handler, as the developer: `subjects/structure_a_screen.md`.
- Web MVC or desktop MVC, as the developer: `cache/screens/mvc.md`. For the notices of desktop MVC, also `cache/objects/observer.md`.
- Passive View or Supervising Controller, as the developer: `cache/screens/mvp.md`.
- MVVM, as the developer: `cache/screens/mvvm.md`.
- Whichever it is, when somebody names React, Vue, Svelte, Angular or the like: `cache/screens/built_from_components.md`, for the architect and for the developer.
