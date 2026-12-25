# describing: how to write a design down

For the design engineer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_an_unknown_structure.md` (6,191 tokens)
  - Find out how code is really built, and use a structure's name only when the code keeps what that name promises.
  - Open it when: Nobody can say what this is, and all you have is a README or a folder called `adapters`; or the line "Made with" in a design entry is empty, or a context doc is about to use a pattern's name; or you take over code that somebody else built, or plan a change in it, and can't tell how it's put together; or two people use the same name for it, and expect different things.
- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_describing_an_architecture.md` (5,957 tokens)
  - Helps you pick the lightest description that still lets the next reader decide correctly.
  - Open it when: A design is about to be written down, and nobody has chosen the shape of the description; or readers give different answers about where a change belongs, what runs separately or what fails together; or a handoff, an audit, a second team or a second environment is coming; or a description exists, but nobody opens it, or it keeps falling behind.

## Then: how it's done

- `architecture_description.md` (5,669 tokens): Architecture description: docs version
  - Write down what the code does in the same terms as the design's views, so that the two can be laid side by side.
  - Open it when: The design is written as views that answer named concerns, and you update the context docs or compare them with it; or you write a patch for a change to a part, a call, a table, a way in or an outside system that a view names; or two documents disagree, or use two names for one thing; or someone asks whether the code still follows a view.
- `c4.md` (6,189 tokens): C4: docs version
  - Helps you keep the C4 diagrams in the documents true, with one name for each thing, and with plans apart from what exists.
  - Open it when: The design is drawn in C4, and a change adds, moves or removes a running part, a data store, an outside system or a dependency; or a patch has to say what a diagram will show afterward; or you compare the code with a context, container, component or deployment diagram; or one thing has two names, or nobody can tell whether a diagram shows now or later.
- `design_models_and_patches.md` (6,829 tokens): Design models and patches: docs version
  - Keep the context docs a true record of the code at one commit, and show where the code and the design have parted.
  - Open it when: You write a patch that touches several parts, or aren't sure what belongs in the design, what in the context docs and what in the patch. For a small patch, `working/turn_a_plan_into_a_patch.md` is enough. For one difference, `subjects/compare_code_with_a_design.md` is; or someone wants the design edited so that it matches the code; or a check reports a break, or has never reported one; or code has no design, and someone has to write down what it does.
- `state_machines.md` (1,089 tokens): State machines: docs version
  - Write down what each status means, what can happen in it and who changes it, so that readers can trust the name.
  - Open it when: Records have a status, or flags and dates such as `cancelled_at` that say where they stand; or a change adds a status or an event, or gives an old status a new meaning.
- `structural_and_behavioral_views.md` (6,116 tokens): Structural and behavioral views: docs version
  - Helps you write down modules, running parts, placement and behavior in separate views that can be checked against the code.
  - Open it when: The design is described in views, and a change touches a module boundary, a connector, a running part, a node or a flow with a promise; or a patch has to say which views change, and which ones stay as they are; or you compare the code with the allowed uses, the connectors, the deployment or a sequence; or a document says "component" or "uses", and two readers take it differently.
