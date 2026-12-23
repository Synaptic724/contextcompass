# describing: how to write a design down

For the design engineer. Open one of these, not all of them.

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

- `architecture_description.md` (3,064 tokens): Architecture description: docs version
  - Write down what the code does in the same terms as the design's views, so that the two can be laid side by side.
  - Open it when: The design is written as views that answer named concerns, and you update the context docs or compare them with it; or you write a patch for a change to a part, a call, a table, a way in or an outside system that a view names; or two documents disagree, or use two names for one thing; or someone asks whether the code still follows a view.
- `c4.md` (3,364 tokens): C4: docs version
  - Helps you keep the C4 diagrams in the documents true, with one name for each thing, and with plans apart from what exists.
  - Open it when: The design is drawn in C4, and a change adds, moves or removes a running part, a data store, an outside system or a dependency; or a patch has to say what a diagram will show afterward; or you compare the code with a context, container, component or deployment diagram; or one thing has two names, or nobody can tell whether a diagram shows now or later.
- `design_models_and_patches.md` (3,624 tokens): Design models and patches: docs version
  - Keep the context docs a true record of the code at one commit, and show where the code and the design have parted.
  - Open it when: The code and the design disagree, and you have to say what kind of disagreement it is; or you write a patch before a change, or update the context docs after one; or someone wants the design edited so that it matches the code; or a check reports a break, or has never reported one; or code has no design, and someone has to write down what it does.
- `structural_and_behavioral_views.md` (3,324 tokens): Structural and behavioral views: docs version
  - Helps you write down modules, running parts, placement and behavior in separate views that can be checked against the code.
  - Open it when: The design is described in views, and a change touches a module boundary, a connector, a running part, a node or a flow with a promise; or a patch has to say which views change, and which ones stay as they are; or you compare the code with the allowed uses, the connectors, the deployment or a sequence; or a document says "component" or "uses", and two readers take it differently.
