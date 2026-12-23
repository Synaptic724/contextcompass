# communication: how the parts tell each other things

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/communication/which_one_fits_integrating_parts_of_a_system.md` (3,522 tokens)
  - Choose the connection for each job between two parts: a direct call, a request to a remote part, an event, or a shared database.
  - Open it when: One part needs a decision, data or a reaction from another part, and the design doesn't say how it gets it; or an operation gets another call every time somebody wants to react to it; or a part that is slow or down takes other parts with it; or several parts use the same tables, and a change for one of them breaks another; or `communication` is `open` or `choose`. With `choose`, offer only what is on the list.

## Then: how it's done

- `event_driven_architecture.md` (6,418 tokens): Event-driven architecture: coding version
  - Publish and handle events so that a crash, a repeat, a delay, the wrong order or an old version can't lose or double an effect.
  - Open it when: The design ticket says that the part uses `communication/event_driven_architecture`, or you are about to publish or handle an event; or you change what an event carries or what it means; or something didn't happen, happened twice, or happened for a thing that was canceled; or an outside service calls you when something happened on its side (a webhook). It repeats, comes out of order and changes its shape like any other event.
