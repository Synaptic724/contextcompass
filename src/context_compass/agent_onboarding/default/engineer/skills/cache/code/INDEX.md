# code: where a feature's code lives

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/code/which_one_fits_vertical_slices_or_layers.md` (2,754 tokens)
  - Choose how the code inside one application is grouped: by request, by kind of work, or hardly at all.
  - Open it when: A part or a whole system needs a code structure, and the `code` setting is `open` or `choose`; or feature changes keep crossing the same shared packages; or the same fix has to be repeated in one feature after another; or somebody asks for slices or for layers, and nobody has named the changes that are coming.

## Then: how it's done

- `layered.md` (5,471 tokens): Layered architecture: coding version
  - Put each rule where every caller reaches it, and never build a path around a permission check, a log or a guard.
  - Open it when: The design entry or the ticket for this part names layers; or you add a route, a job, an import or an export to code that is grouped in layers; or you are about to read data directly, because the way through the layers seems pointless; or a rule, a storage format or an outcome turns up in the wrong layer.
- `vertical_slices.md` (5,689 tokens): Vertical slices: coding version
  - Build one request from its entry point to its query in one place, and change shared facts only through their guard.
  - Open it when: The design entry or the ticket for this part names vertical slices; or you add or change a request in code that is grouped by request; or you are about to call another slice, or to merge two pieces of code that look alike; or you move a request out of shared controllers, services and repositories.
