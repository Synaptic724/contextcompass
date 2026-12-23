# screens: how a screen is kept apart from its data

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/screens/which_one_fits_structuring_a_user_interface.md` (5,980 tokens)
  - Choose, screen by screen, the smallest structure that keeps every display right and never loses what the user typed.
  - Open it when: A screen is being designed, and it isn't settled who handles the input, who keeps it until it's accepted, and who updates each display after a change; or a second display of the same data opens and closes on its own; or answers arrive while the user keeps editing; or the same screen has to work in two layouts; or one display is right while another one is wrong; or what a screen does can only be checked by starting the application and clicking.

## Then: how it's done

- `built_from_components.md` (2,138 tokens): Screens built from components: design version
  - Settle where each page is put together, how much runs in the browser, and which data a screen may keep.
  - Open it when: An owner or a plan names React, Vue, Svelte, Angular or "a single-page app"; or nobody has said whether pages come from the server, from the build or from the browser; or people have to find the pages with a search engine, or use them on a slow phone.
- `how_it_looks.md` (1,793 tokens): How a screen looks: design version
  - Agree with the owner on one look before the first screen is built, in words and examples that somebody can check a finished screen against.
  - Open it when: The owner says "make it modern", "like Apple" or "I'll know it when I see it"; or there is a logo, and nothing else; or people outside the house will see the screens, and nobody on the team is a designer.
- `screen_patterns.md` (9,841 tokens): Screen patterns (MVC, MVP, MVVM): design version
  - Decide for each screen how much structure it needs, and write down what its displays promise to the people who look at them.
  - Open it when: You put the choice for a screen into the design. While it's open which structure fits, `cache/screens/which_one_fits_structuring_a_user_interface.md` comes first; or several displays show the same data, or somebody says "it has to update live"; or two layouts have to behave the same, such as a phone and a counter screen; or one display is right while another one is wrong.
- `several_languages.md` (2,137 tokens): Several languages: design version
  - Settle what has to be right in every language before the first text is written, so that the second language isn't a rebuild.
  - Open it when: Somebody says "later maybe in French, too", or the people who will use it don't all read the same language; or the software goes to another country; or the owner wants a model to translate it.

## What only the developer has

`a_manual_that_gets_used`, `in_somebodys_browser`, `mvc`, `mvp`, `mvvm`, `usable_by_everybody`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
