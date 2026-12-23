# screens: how a screen is kept apart from its data

For the architect. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/screens/which_one_fits_structuring_a_user_interface.md` (3,248 tokens)
  - Choose, screen by screen, the smallest structure that keeps every display right and never loses what the user typed.
  - Open it when: A screen is being designed, and it isn't settled who handles the input, who keeps it until it's accepted, and who updates each display after a change; or a second display of the same data opens and closes on its own; or answers arrive while the user keeps editing; or the same screen has to work in two layouts; or one display is right while another one is wrong; or what a screen does can only be checked by starting the application and clicking.

## Then: how it's done

- `screen_patterns.md` (5,343 tokens): Screen patterns (MVC, MVP, MVVM): design version
  - Decide for each screen how much structure it needs, and write down what its displays promise to the people who look at them.
  - Open it when: A screen does more than submit once and show the answer; or several displays show the same data, or somebody says "it has to update live"; or a plan or an owner names MVC, MVP, MVVM, a presenter or a ViewModel; or two layouts have to behave the same, such as a phone and a counter screen; or one display is right while another one is wrong.

## What only the developer has

`mvc`, `mvp`, `mvvm`, `usable_by_everybody`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
