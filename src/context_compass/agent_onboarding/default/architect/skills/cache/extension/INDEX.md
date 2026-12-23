# extension: who supplies the extras

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/extension/which_one_fits_plugins_or_configuration.md` (5,305 tokens)
  - Choose how people add or select a variation, and pay only for the independence that the product needs.
  - Open it when: A provider, a format or a feature has to vary, and nobody has decided between settings, adapters and plug-ins; or the project's `extension` setting is `open` or `choose`, and the part has something that varies; or someone asks for "extensible", "pluggable" or "let customers add their own"; or one part crashes or starves the rest, and someone proposes plug-ins as the cure; or a settings file is growing expressions, permissions or code from outside; or there is a plug-in system, but every plug-in ships with the application.

## Then: how it's done

- `microkernel.md` (11,959 tokens): Microkernel: design version
  - Decide what the core does on its own, what may plug into it, and what every plug-in has to promise.
  - Open it when: People outside the core team will write optional features, or release them on their own schedule; or each user, customer or site needs a different set of optional features; or the optional features change much more often than the core, and the core's rules are settled; or the project's settings, a design entry or a design ticket names a microkernel or plug-ins; or existing code shows two or three of these together: a registry, manifests, a plug-in API, lifecycle hooks such as `activate`. One alone isn't enough to tell.
