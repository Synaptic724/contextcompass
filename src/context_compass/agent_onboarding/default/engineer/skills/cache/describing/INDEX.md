# describing: how to write a design down

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_an_unknown_structure.md` (3,405 tokens)
  - Find out how code is really built, and use a structure's name only when the code keeps what that name promises.
  - Open it when: Nobody can say what this is, and all you have is a README or a folder called `adapters`; or the line "Made with" in a design entry is empty, or a context doc is about to use a pattern's name; or you take over code that somebody else built, or plan a change in it, and can't tell how it's put together; or two people use the same name for it, and expect different things.
- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_describing_an_architecture.md` (3,276 tokens)
  - Helps you pick the lightest description that still lets the next reader decide correctly.
  - Open it when: A design is about to be written down, and nobody has chosen the shape of the description; or readers give different answers about where a change belongs, what runs separately or what fails together; or a handoff, an audit, a second team or a second environment is coming; or a description exists, but nobody opens it, or it keeps falling behind; or the owner names C4, arc42 or ISO/IEC/IEEE 42010, and you have to say what that brings and what it leaves out.
- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_recording_a_decision.md` (2,920 tokens)
  - Keep the reason for a choice where the next agent will look for it, in the smallest form that still lets them check it.
  - Open it when: You're settling a choice that later work will rely on, and you have to decide where and how to write it down; or the same "why is it like this?" comes back with every change, or nobody can say which rule is in force; or one list of decisions is getting too big to review, or several agents keep editing it at the same time; or the owner asks for ADRs (architecture decision records), or names a form such as MADR.

## Then: how it's done

- `state_machines.md` (5,645 tokens): State machines: coding version
  - Build a lifecycle so that every request gets the answer that the design decided, even when requests cross, repeat or arrive late.
  - Open it when: Your code has to know what already happened to a thing before it can answer a request about it; or the design ticket names a state machine or a table of states and events; or a record has several flags or dates, and some combinations of them make no sense; or you add a status value, an event, a timer or an admin button that changes a status; or two requests can act on the same record at the same moment.
