# Scrum: docs version

Purpose
- Keep the docs true inside the Sprint, as part of "Done".

Use it when
- The project runs on Scrum, and an item in the Sprint changes what the docs say.
- Someone is about to call an item Done.

What to write down, and what shows that the code has left it
- **True docs are part of "Done", inside the Sprint.** An item whose docs are still wrong when the Sprint ends goes back to the Product Backlog. So plan the patch and the docs into the Sprint, next to building and testing.
- The Sprint Goal and the Definition of Done stand on the plan ticket, and each design ticket names that ticket.
- If an item changes a recorded decision, the design has to say so before the item is Done. If it doesn't, tell the architect.
- In the patch, write down the decision, its reason and the check that proves it. Without them, someone builds a way around the rule later, and nothing says that it is wrong.
- The code has left the design when:
  - a new route goes around the one place that keeps a rule
  - the code and the design disagree, and nobody can say which one is right
  - an item counts as Done, and the context docs don't say what its patch promised
