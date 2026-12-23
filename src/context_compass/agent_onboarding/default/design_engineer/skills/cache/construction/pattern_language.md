# Pattern language: docs version

Purpose
- Keeps it visible which pattern a part carries, why it is there, and when the code or the facts have moved away from it.

Use it when
- You write a patch for a part whose design entry names a pattern language, or you update its context docs.
- You compare such a part with its design.

What to write down, and what shows that the code has left it
- **For each part:** the patterns that it carries, the problem that each one settles, and where in the code that happens. One part may carry several. Use the business's words for the part, and the pattern's name for the design choice.
- **The relationship, as a rule that can be checked.** For example: "Only this part writes refunds."
- **What settles each necessary link.** Such a link is a problem that the pattern itself creates.
- **In a patch:** the language's revision before and after, the pattern that the change touches, the patterns downstream that were reviewed, and any new link. The old revision stays with the records that were made under it.
- **Names.** A local pattern is marked as local. A published pattern keeps its published name.
- **In old code, write "looks like" and not "applies",** until you find the decision. The shape doesn't show the reason.
- **The code has left it when:**
  - A script or a job does the same thing on a route of its own.
  - A class has a pattern's name, and the design has no problem for it.
  - Nothing in the code settles a necessary link.
  - The reason for leaving a pattern out is no longer true, such as "it is all one program".
  - Code guesses, or makes up for an earlier choice. Then it may be the design that no longer fits. Tell the architect.
