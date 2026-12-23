# Hybrid delivery: docs version

Purpose
- Show what is built, what users can see, and what is fixed.

Use it when
- Some parts are finished, and wait for a gate before users see them.
- The config or the ticket names hybrid delivery.

What to write down, and what shows that the code has left it
- Say what is built but still switched off. Name the switch, its gate and who decides. Otherwise readers take it for live, or for missing.
- Keep two states for each part: done, and released to users.
- For each gate, write down which version it looked at, and which tests prove which criterion.
- When something in the docs becomes fixed, name the decision that fixed it. The project manager keeps the list of fixed things and the log of changes to them. Don't start a second one.
- The code has left it when:
  - a switch belongs to no gate, or is still there after its gate
  - users can see something whose gate hasn't passed
  - something fixed has changed, and no decision is logged
  - a project branch lives on without being merged
