# describing: how to write a design down

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_an_unknown_structure.md` (6,191 tokens)
  - Find out how code is really built, and use a structure's name only when the code keeps what that name promises.
  - Open it when: Nobody can say what this is, and all you have is a README or a folder called `adapters`; or the line "Made with" in a design entry is empty, or a context doc is about to use a pattern's name; or you take over code that somebody else built, or plan a change in it, and can't tell how it's put together; or two people use the same name for it, and expect different things.
- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_describing_an_architecture.md` (5,957 tokens)
  - Helps you pick the lightest description that still lets the next reader decide correctly.
  - Open it when: A design is about to be written down, and nobody has chosen the shape of the description; or readers give different answers about where a change belongs, what runs separately or what fails together; or a handoff, an audit, a second team or a second environment is coming; or a description exists, but nobody opens it, or it keeps falling behind.
- `agent_onboarding/default/general/skills/cache/describing/which_one_fits_recording_a_decision.md` (5,310 tokens)
  - Keep the reason for a choice where the next agent will look for it, in the smallest form that still lets them check it.
  - Open it when: You're settling a choice that later work will rely on, and you have to decide where and how to write it down; or the same "why is it like this?" comes back with every change, or nobody can say which rule is in force; or one list of decisions is getting too big to review, or several agents keep editing it at the same time.

## Then: how it's done

- `architecture_description.md` (11,998 tokens): Architecture description: design version
  - Describe a design so that each reader finds the answer to their own question, can trust it, and can check it.
  - Open it when: Different readers need different answers about one system, and they can't get them by asking the people who made it; or one picture gets read in several ways, or two parts of the design contradict each other; or a question matters, such as who may see an address, and no standard diagram answers it; or a rule that is costly or illegal to break is spread over several parts.
- `c4.md` (11,341 tokens): C4: design version
  - Helps you draw what surrounds the system, what runs, and the riskiest promise, each in its own diagram, so that every reader sees the same thing.
  - Open it when: Readers disagree about what is inside the system, what runs separately, or where a change belongs; or the structure isn't obvious: several running parts, outside systems or shared data; or the readers are mixed: an owner without technical training, developers, and agents that start without memory; or one box in a sketch can be read as a product to buy, a program to run and a folder of code; or the owner asks for C4 by name.
- `decision_records.md` (11,629 tokens): Decision records: design version
  - Keep the reason for every choice that matters, so that nobody later obeys it or undoes it blindly.
  - Open it when: A choice needs the full form: several options are credible, people disagree, or it touches money, protected data or an outside contract. For a short record, `subjects/record_a_decision.md` is enough; or a plan or a pushback goes against an earlier choice, and you have to know whether that choice still holds; or someone asks which rule applied to something that happened in the past; or you're recovering a design, and the code is surprisingly strict or odd with nothing to explain it; or the owner asks for ADRs (architecture decision records) or for MADR.
- `design_models_and_patches.md` (14,009 tokens): Design models and patches: design version
  - Keep the intended design as the reference for every change, and change it only by a decision, before the code changes.
  - Open it when: A change to the design reaches several parts, or can't be taken back. For a few lines, `working/change_a_design.md` is enough; or the code and the design disagree, and it's the design that has to change. While nobody knows which one is wrong, `cache/judging/conformance.md` comes first; or a developer shows with proof that the design doesn't fit; or you start a design, and have to decide how much of it to write down; or a promise was broken in use, and the quick fix is done or under way.
- `state_machines.md` (11,051 tokens): State machines: design version
  - Decide what may happen to a long-lived thing in every situation, so that no rule is left to whoever writes the code.
  - Open it when: The answer to the same request depends on what has already happened to the thing, such as an order, a loan or a claim; or it lives for days or longer, and requests reach it from several places; or time changes what's allowed, or something has to happen when time runs out; or its record holds yes-or-no facts that can't all be true together, such as canceled and delivered; or a forbidden step would cost money, or spoil a record that people rely on; or a change adds a state, an event or a timer to something that already has a lifecycle; or you're recovering a design, and a status field is tested all over the code.
- `structural_and_behavioral_views.md` (11,480 tokens): Structural and behavioral views: design version
  - Helps you describe a system in a few views that each show one kind of thing, so that you can find the one place where each promise is kept.
  - Open it when: A promise depends on what runs, how many copies run, what waits for an answer, or what can arrive twice; or more than one running part could break the same rule, and you have to decide where it is enforced; or one picture mixes modules, processes and machines, or an arrow means "calls" in one place and "sends data" in another; or readers need different answers: where code belongs, what fails together, where protected data is stored; or the owner asks for 4+1, Views and Beyond, UML diagrams or "proper architecture views".
