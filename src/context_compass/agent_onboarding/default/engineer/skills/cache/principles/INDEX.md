# principles: which part does which job, what a part hides, duplication, and cleaning up

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/principles/which_one_fits_duplication_and_coupling.md` (3,285 tokens)
  - Decide whether similar code becomes one shared operation, shares only a small common part, or stays separate.
  - Open it when: Two or more places hold similar code, and someone wants to merge them; or a shared helper keeps growing flags, options or exceptions for its callers; or a correction was made in one place and forgotten in another; or a plan moves common code into a shared package or a shared service.

## Then: how it's done

- `grasp.md` (6,209 tokens): GRASP: coding version
  - Put each rule in the one place that has its facts, so that the next change is one edit and no copy is forgotten.
  - Open it when: You are about to write a business rule, and the easiest place is the file that you already have open; or the design entry or the design ticket names GRASP; or the same condition already exists somewhere else; or you add a second channel, a new kind of something, or a call to an outside provider; or a business rule can only be tested with a database, a network client or a web framework running; or you want to add a layer, an interface or a "service", and you don't know whether it earns its place.
- `information_hiding.md` (6,348 tokens): Information hiding: coding version
  - Write parts that can change inside without breaking the code that uses them.
  - Open it when: You are about to return, send or save something that shows how a part works inside; or the design entry or the design ticket names information hiding; or you write or change an interface that other code calls; or the same sum, format or constant shows up in a second place; or you call a database or an outside provider; or you want to build an identifier, a link or a file name out of parts that mean something; or a small change keeps forcing edits in the same other files.
- `refactoring.md` (6,391 tokens): Refactoring: coding version
  - Change the structure of code in small, safe steps, without changing what it does.
  - Open it when: A change is coming, and the shape of the code makes it hard; or you have to change code that you can't follow; or the same rule stands in two places, or one new case means edits in several; or a feature works, and its code could be clearer for the next reader; or a ticket says "clean up", "tidy", "simplify" or "restructure".
- `solid.md` (7,161 tokens): SOLID: coding version
  - Build code in which the next change touches one place, and breaks nothing that belongs to someone else.
  - Open it when: One request means edits in many places, or it breaks something that belongs to other people; or the same `if` on a type code is in several functions; or you add a second implementation of an interface, or a test double; or code with business rules imports a provider's library, or reads its status codes; or a caller gets an object with far more operations or data than it uses; or the design entry or the design ticket names SOLID.
