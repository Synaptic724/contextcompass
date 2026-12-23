# extension: who supplies the extras

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/extension/which_one_fits_plugins_or_configuration.md` (2,895 tokens)
  - Choose how people add or select a variation, and pay only for the independence that the product needs.
  - Open it when: A provider, a format or a feature has to vary, and nobody has decided between settings, adapters and plug-ins; or the project's `extension` setting is `open` or `choose`, and the part has something that varies; or someone asks for "extensible", "pluggable" or "let customers add their own"; or one part crashes or starves the rest, and someone proposes plug-ins as the cure; or a settings file is growing expressions, permissions or code from outside; or there is a plug-in system, but every plug-in ships with the application.

## Then: how it's done

- `microkernel.md` (6,026 tokens): Microkernel: coding version
  - Build a core that runs without its plug-ins, and plug-ins that can't break the core or each other.
  - Open it when: The design entry or the design ticket names an extension point (a place where the core accepts plug-ins), a registry or a plug-in; or you write a plug-in, change what plug-ins have to do, or take one out; or the code has two or three of these together: a registry, manifests, a plug-in API, hooks such as `activate`.
