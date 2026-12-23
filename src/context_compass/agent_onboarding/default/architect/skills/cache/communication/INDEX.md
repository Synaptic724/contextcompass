# communication: how the parts tell each other things

For the architect. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/communication/which_one_fits_integrating_parts_of_a_system.md` (3,522 tokens)
  - Choose the connection for each job between two parts: a direct call, a request to a remote part, an event, or a shared database.
  - Open it when: One part needs a decision, data or a reaction from another part, and the design doesn't say how it gets it; or an operation gets another call every time somebody wants to react to it; or a part that is slow or down takes other parts with it; or several parts use the same tables, and a change for one of them breaks another; or `communication` is `open` or `choose`. With `choose`, offer only what is on the list.

## Then: how it's done

- `event_driven_architecture.md` (6,271 tokens): Event-driven architecture: design version
  - Decide for each connection whether a reaction follows an event or a call, and design the events so that nothing gets lost, doubled or forgotten.
  - Open it when: Several parts react to the same decision, and the list of reactions grows; or a reaction fails after the decision was saved. Then the caller either reports a failure for something that worked, or hides the error; or parts react to the same facts, but have to change, fail and catch up separately; or the owner, the setting or a design entry names event-driven; or you find events in the code, and no design says who reacts to them.
