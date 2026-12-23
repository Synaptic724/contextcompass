# screens: how a screen is kept apart from its data

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/screens/which_one_fits_structuring_a_user_interface.md` (5,980 tokens)
  - Choose, screen by screen, the smallest structure that keeps every display right and never loses what the user typed.
  - Open it when: A screen is being designed, and it isn't settled who handles the input, who keeps it until it's accepted, and who updates each display after a change; or a second display of the same data opens and closes on its own; or answers arrive while the user keeps editing; or the same screen has to work in two layouts; or one display is right while another one is wrong; or what a screen does can only be checked by starting the application and clicking.

## Then: how it's done

- `a_manual_that_gets_used.md` (3,900 tokens): A manual that gets used: coding version
  - Write the page that somebody opens in the middle of their work, so that they get one thing done with it.
  - Open it when: "The people in the shop need a manual. Can you write it?"; or somebody wants a help page in the program, or a sheet next to the till; or there is a help page, and nobody opens it; or your change makes a printed page wrong.
- `built_from_components.md` (6,663 tokens): Screens built from components: coding version
  - Build a screen in React, Vue, Svelte, Angular or the like so that each value has one home, nothing runs twice, and nobody gets somebody else's data.
  - Open it when: You build or change a screen that is made of components; or what somebody typed in one row stands in another row after the list has changed; or it runs twice, or the same request goes out again and again; or it's right after a reload, and wrong after clicking around; or the page flickers at the start, or the console reports a "hydration mismatch"; or the form is empty after an error, or it works in development and not when it's built.
- `how_it_looks.md` (4,285 tokens): How a screen looks: coding version
  - Make every screen look as if one person had made all of it, also when nobody on the team is a designer.
  - Open it when: You're about to write a color, a distance or a text size as a number; or somebody says "it looks cheap", "every page looks different" or "can you make it nicer?"; or it looks good with three tidy orders, and nobody has seen it empty, full, slow or broken; or it has to work on a phone, or in a dark look.
- `in_somebodys_browser.md` (4,175 tokens): In somebody's browser: coding version
  - Make a page work in browsers, on devices and on lines that you don't have, and hear of it when it doesn't.
  - Open it when: "The button does nothing on the iPad at the desk", and in your browser it works; or "On the train, the page stays white."; or "I answered a message on my phone. When I came back, the form was empty."; or you're about to use something new in a browser, or to set which browsers the build is for.
- `mvc.md` (8,646 tokens): MVC: coding version
  - Build web pages and desktop displays with thin controllers, where a refusal keeps the user's input and an old display can do no harm.
  - Open it when: The design ticket says MVC, or the framework routes each request to a controller; or one function holds a page's HTML, its query and its rule check, and every change edits it; or several actions repeat the same code for reading a request, showing an error and redirecting; or the same rule is copied into the web handlers and into another channel; or several displays in one desktop program have to follow the same data. That is the other MVC. It has its own rules below; or every handler in a desktop program ends with the same redraw calls, and a new panel means editing them all.
- `mvp.md` (8,829 tokens): MVP: coding version
  - Put every decision about what a screen shows into a plain object that tests can drive without the UI toolkit.
  - Open it when: The design ticket says MVP, Passive View or Supervising Controller; or what a screen does can only be checked by starting the application and clicking; or the same conditions sit in the callbacks of several widgets; or every change to the behavior edits the form file, because the logic is in its callbacks; or two layouts, such as a desktop form and a touch screen, have to behave the same; or a presenter is full of lines that only pass a value on, like `view.show_name(parcel.name)`. That is the sign for the second kind of MVP, the Supervising Controller.
- `mvvm.md` (6,938 tokens): MVVM: coding version
  - Hold a screen's state and actions in a ViewModel that the view binds to, and catch the binding mistakes that raise no error.
  - Open it when: The design ticket says MVVM, and the UI toolkit supplies data binding that you can depend on; or the screen changes while the user works. Lists depend on earlier choices, buttons turn on and off, and every attempt leaves a message; or a third screen repeats handlers that copy values into controls; or a new field means an edit in the layout, in the handler that fills it and in the handler that reads it; or several layouts share one behavior.
- `several_languages.md` (5,028 tokens): Several languages: coding version
  - Write, choose and show text so that it's right in each language, also in those that nobody on the team can read.
  - Open it when: "Can we have it in Spanish, too?"; or the screen says "1 items", or your code puts a sentence together from pieces; or a button is cut off in German, or an Arabic page hangs to the wrong side; or a list of names has everything with an accent at the end; or somebody gets a mail in the wrong language, or sees `cart.empty` where a text should be.
- `usable_by_everybody.md` (1,501 tokens): Usable by everybody: coding version
  - Build a screen that also works for somebody who has no mouse, or can't see it.
  - Open it when: You build or change a screen that people use, even a plain page with one form; or somebody says "I can't use it without a mouse", or asks whether everybody can use it; or a list reloads, or an item disappears, while somebody is choosing from it.
