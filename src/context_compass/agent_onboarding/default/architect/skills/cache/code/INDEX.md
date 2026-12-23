# code: where a feature's code lives

For the architect. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/code/which_one_fits_vertical_slices_or_layers.md` (2,754 tokens)
  - Choose how the code inside one application is grouped: by request, by kind of work, or hardly at all.
  - Open it when: A part or a whole system needs a code structure, and the `code` setting is `open` or `choose`; or feature changes keep crossing the same shared packages; or the same fix has to be repeated in one feature after another; or somebody asks for slices or for layers, and nobody has named the changes that are coming.

## Then: how it's done

- `layered.md` (5,061 tokens): Layered architecture: design version
  - Say what each layer decides, which layer may use which, and which skips are allowed, so that every rule has one home that all callers reach.
  - Open it when: Several callers need the same rules, and the rules, the screens and the storage change for different reasons; or one storage format, one way of showing things or one business rule changes for many requests at once; or the design entry, the ticket or the `code` setting names layers; or an existing system has layers, and nobody can say which shortcuts are allowed.
- `vertical_slices.md` (5,565 tokens): Vertical slices: design version
  - Group the code by request, so that a feature change stays in one place, and the few rules that requests share have one home and one owner.
  - Open it when: Most of the changes that are coming are about one feature each, from its screen to its query; or the system answers many different requests, each with modest rules of its own; or one team makes a change from end to end; or the design entry, the ticket or the `code` setting names vertical slices; or in an existing system, every feature change crosses the same crowded packages.
