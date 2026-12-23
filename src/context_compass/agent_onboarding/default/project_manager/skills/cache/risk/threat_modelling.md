# Threat modeling: planning version

Purpose
- Get open questions about security and privacy answered before work depends on them.

Use it when
- A piece adds a role, an outside service, a channel or a new place for sensitive data

What it changes in cutting, ordering and starting the work
- Questions that only a provider can answer come first. They can change the design.
- Meanwhile, the part that decides can be built with made-up data. Its channel stays off.
- A piece is ready when its ticket says who may do it, what is refused and what is recorded.
- A new role, field, provider or copy goes to the architect first. A fix that restores an agreed rule doesn't.
- Only the owner accepts a remaining risk. If an answer is missing at the deadline, hold that piece.
