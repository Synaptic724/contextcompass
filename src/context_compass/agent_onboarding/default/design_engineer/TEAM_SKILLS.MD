# TEAM_SKILLS.MD - design_engineer

Purpose
- Say what the design engineer reads at the start, and what it opens when it's needed, in a project with a team.
- This list takes the place of `SKILLS.MD`, next to it, while `team.enabled` is `true`.

Inheritance
- `INHERITS_SKILLS_FROM: agent_onboarding/default/general/SKILLS.MD`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. Of the skills that a team
  adds, that is about 40%. `skills.eager_percent` in the config sets how much. With a higher number,
  the next ones follow in the order of the on-demand team skills.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
  For a small fix, that is only the skill that the broken line comes from. A fix isn't small any
  more once a part promises something new, or others build on what you change.
- **The cache** is on-demand too, with one entry for each category. Open its `INDEX.md`, and then one
  skill, not all of them.
- **Self-directed** documents have no trigger. Open them whenever the work needs them, without asking.
- The role also inherits every baseline section of `general`.
- You MUST NOT claim that a file was read unless it was actually read. If you sliced a document, say
  which sections.

Rules
- With a team, this role keeps the documents about the code true. It doesn't design, and it writes no
  code. `team_design_engineer.md` says so in full.
- Documents grow with the project, so slice them through their indexes. Code is different: before
  you describe an implementation, read it in full.
- A document tells you which code to read. Only the code tells you what it does. Where they
  disagree, the code is right, and the document is what you put right.
- The forms for patches count with the parts that apply. Leave out a section in which nothing changes.

Required baseline skills
- `agent_onboarding/default/design_engineer/skills/team_design_engineer.md`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/engineer/skills/documentation_standards.md`
- `agent_onboarding/default/design_engineer/skills/working/take_a_hand_over.md`
- `agent_onboarding/default/design_engineer/skills/working/check_a_claim_against_the_code.md`
- `agent_onboarding/default/design_engineer/skills/subjects/describe_a_structure.md`

Baseline project documents (read every one that exists)
- `system_docs/src_architecture_index.md`
- `system_docs/src_components_index.md`
- `system_docs/tests_architecture_index.md`
- `system_docs/tests_components_index.md`
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_architecture_design_index.md`
- `system_docs/design/tests_components_design_index.md`

Self-directed system reading
Every system document that you don't read at the start, such as:
- `system_docs/src_architecture.md` - through its index, sliced
- `system_docs/src_components.md` - through its index, sliced
- `system_docs/src_graph.md` - through its index, sliced
- `system_docs/tests_architecture.md`
- `system_docs/tests_components.md`

On-demand skills (lazy readset index)
- `agent_onboarding/default/design_engineer/skills/src_architecture_instructions.md`
  - Covers: the exact build protocol for `system_docs/src_architecture.md`.
  - Trigger: you write `src_architecture.md` for the first time, or rebuild it. For a change of a
    few lines, the entries that stand there show the form.
- `agent_onboarding/default/design_engineer/skills/src_components_instructions.md`
  - Covers: the exact build protocol for `system_docs/src_components.md`.
  - Trigger: you write `src_components.md` for the first time, or rebuild it. For a change of a
    few lines, the entries that stand there show the form.
- `agent_onboarding/default/design_engineer/skills/tests_architecture_instructions.md`
  - Covers: the exact build protocol for `system_docs/tests_architecture.md`.
  - Trigger: you write `tests_architecture.md` for the first time, or rebuild it. For a change of a
    few lines, the entries that stand there show the form.
- `agent_onboarding/default/design_engineer/skills/tests_components_instructions.md`
  - Covers: the exact build protocol for `system_docs/tests_components.md`.
  - Trigger: you write `tests_components.md` for the first time, or rebuild it. For a change of a
    few lines, the entries that stand there show the form.
- `agent_onboarding/default/design_engineer/policies/system_document_quality_rubric.md`
  - Covers: scoring the four system documents on whether they say anything useful.
  - Trigger: a health check, or one of those four documents is new.
- `agent_onboarding/default/design_engineer/skills/architecture_patch_contracts.md`
  - Covers: the authoring contract for architecture patches.
  - Trigger: you author or review an architecture patch.
- `agent_onboarding/default/design_engineer/skills/component_patch_contracts.md`
  - Covers: the authoring contract for component patches.
  - Trigger: you author or review a component patch.
- `agent_onboarding/default/design_engineer/skills/code_description_patch_contracts.md`
  - Covers: the conditional authoring contract for code-description patches.
  - Trigger: you author or review a code-description patch.

On-demand team skills (lazy readset index)
- `agent_onboarding/default/general/skills/team/design_loop.md`
  - Covers: from what the owner wants to an agreed design and planned work.
  - Trigger: the owner wants something new, or another direction, and you hear about it or have a turn in
    it.
- `agent_onboarding/default/general/skills/team/build_loop.md`
  - Covers: from a ticket to working code and true docs, step by step.
  - Trigger: you take a turn on a design ticket for the first time in a session.
- `agent_onboarding/default/general/skills/team/pushback_loop.md`
  - Covers: settling it when the design and reality don't fit.
  - Trigger: you find that the design doesn't fit, or a pushback ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/recovery_loop.md`
  - Covers: giving a part that was built without a design one that the owner confirmed.
  - Trigger: a recovery ticket gives you the turn, or work is about to touch a part that has no design and
    needs one.
- `agent_onboarding/default/general/skills/team/release_loop.md`
  - Covers: getting finished pieces to the people who use them, and seeing that they work there.
  - Trigger: a release ticket gives you the turn, confirmed pieces are ready, or the first go-live is
    planned.
- `agent_onboarding/default/general/skills/team/several_methods.md`
  - Covers: which method counts for what when a part uses more than one, and how little of them you have to
    open.
  - Trigger: a ticket, a design entry or the config names more than one method, or two skills want different
    things.
- `agent_onboarding/default/design_engineer/skills/working/compare_a_pair.md`
  - Covers: Find where a design doc and its context doc differ, and what kind of difference it is.
  - Trigger: A context doc has been updated, or the design has changed what a part promises. When only a
    mark such as "not built yet" was taken off, there is nothing to compare.
- `agent_onboarding/default/design_engineer/skills/working/revive_old_documents.md`
  - Covers: Make old documents true again, and keep what only they know.
  - Trigger: The documents are far behind the code, or the wiki, the README, the tickets and the code each
    say something else.
- `agent_onboarding/default/design_engineer/skills/working/turn_a_plan_into_a_patch.md`
  - Covers: Show what the context docs will say after a change, before there is any code.
  - Trigger: The architect has said that the plan fits, or that no design is needed. Also when a pushback,
    or an answer from the owner, changes an open patch.
- `agent_onboarding/default/design_engineer/skills/working/write_a_way_in.md`
  - Covers: Give somebody new one page that leads from what they want to change to the place where it
    stands.
  - Trigger: Somebody new starts on Monday, or has read everything and still asks where to change the
    invoice.
- `agent_onboarding/default/design_engineer/skills/subjects/compare_code_with_a_design.md`
  - Covers: Find where the code has left the design, even where no import shows it, and say which kind of
    difference each one is.
  - Trigger: You compare a pair: a design entry, and what the context docs and the code say about the same
    part; or the import check is green, and somebody concludes that the code follows the design; or the code
    and the design disagree, and nobody has settled which one is right.
- `agent_onboarding/default/engineer/skills/working/push_back_on_a_design.md`
  - Covers: showing with proof that the code and the design differ.
  - Trigger: a comparison finds a real difference, and the design entry doesn't say so already.
- `agent_onboarding/default/engineer/skills/system_document_build.md`
  - Covers: the format of the system documents, and how their indexes are built.
  - Trigger: you create or update one of those documents or its index.
- `agent_onboarding/default/engineer/skills/src_graph_generation.md`
  - Covers: building and maintaining the source graph with the extraction tools.
  - Trigger: you are asked for the graph, or a change has landed that it has to show.
- `agent_onboarding/default/engineer/policies/ctx_autonomy_rubric.md`
  - Covers: ranking context quality across file, directory, component and architecture layers.
  - Trigger: a health check, or a document is new.
- `agent_onboarding/default/engineer/policies/ctx_autonomy_policy.md`
  - Covers: applying that ranking.
  - Trigger: the same as `ctx_autonomy_rubric.md`.
- `agent_onboarding/default/engineer/skills/staleness_protocol.md`
  - Covers: what to do with a document that no longer matches the code.
  - Trigger: a check shows that a document is stale.
- `agent_onboarding/default/engineer/skills/context_protocol.md`
  - Covers: finding a way from the system documents to the code worth opening.
  - Trigger: before you read or slice a system document or its index.
- `agent_onboarding/default/engineer/skills/src_graph_usage.md`
  - Covers: reading the source graph through its index.
  - Trigger: before you read `src_graph_index.md` or slice `src_graph.md`.

On-demand cache (lazy readset index)
- `agent_onboarding/default/design_engineer/skills/cache/domain/INDEX.md`
  - Covers: Which words, rules and responsibilities belong together. 4 short notes.
  - Trigger: a ticket or a design entry names one of these: `agent_oriented`, `domain_driven`,
    `object_oriented`, `responsibility_driven`.
- `agent_onboarding/default/design_engineer/skills/cache/contracts/INDEX.md`
  - Covers: What the other side may count on. 6 short notes.
  - Trigger: a patch changes what somebody else relies on; or a ticket or a design entry names one of these:
    `api_design`, `aspect_oriented`, `component_based`, `contract_first`, `event_driven`,
    `service_oriented`.
- `agent_onboarding/default/design_engineer/skills/cache/data/INDEX.md`
  - Covers: Which form keeps the result right, and how it may change. 7 short notes.
  - Trigger: a patch touches stored data; or a ticket or a design entry names one of these: `data_centered`,
    `data_modeling`, `data_oriented`, `deleting_personal_data`, `functional`, `schema_evolution`,
    `structured_analysis`.
- `agent_onboarding/default/design_engineer/skills/cache/people/INDEX.md`
  - Covers: Whose outcome changes, and how anyone will know. 3 short notes.
  - Trigger: a ticket or a design entry names one of these: `behavior_driven`, `use_case_driven`,
    `user_centered`.
- `agent_onboarding/default/design_engineer/skills/cache/risk/INDEX.md`
  - Covers: Which claim has to hold, and which doubt has to be settled next. 7 short notes.
  - Trigger: a document has to show a check, a protection or generated files; or a ticket or a design entry
    names one of these: `attribute_driven`, `constraint_based`, `formal_specification`, `model_driven`,
    `outside_rules`, `risk_driven`, `threat_modelling`.
- `agent_onboarding/default/design_engineer/skills/cache/construction/INDEX.md`
  - Covers: Which small step should shape the design next. 2 short notes.
  - Trigger: a ticket or a design entry names one of these: `pattern_language`, `test_driven`.
- `agent_onboarding/default/design_engineer/skills/cache/deployment/INDEX.md`
  - Covers: What gets released, and what runs it. 4 short notes.
  - Trigger: a part moves out, or is released alone; or a ticket or a design entry names one of these:
    `micro_frontends`, `microservices`, `modular_monolith`, `serverless`.
- `agent_onboarding/default/design_engineer/skills/cache/code/INDEX.md`
  - Covers: Where a feature's code lives. 2 short notes.
  - Trigger: a ticket or a design entry names one of these: `layered`, `vertical_slices`.
- `agent_onboarding/default/design_engineer/skills/cache/dependencies/INDEX.md`
  - Covers: What the business rules may depend on. 3 short notes.
  - Trigger: a ticket or a design entry names one of these: `clean`, `hexagonal`, `onion`.
- `agent_onboarding/default/design_engineer/skills/cache/communication/INDEX.md`
  - Covers: How the parts tell each other things. 1 short note.
  - Trigger: a ticket or a design entry names `event_driven_architecture`.
- `agent_onboarding/default/design_engineer/skills/cache/processing/INDEX.md`
  - Covers: How work in steps is divided. 1 short note.
  - Trigger: a ticket or a design entry names `pipes_and_filters`.
- `agent_onboarding/default/design_engineer/skills/cache/extension/INDEX.md`
  - Covers: Who supplies the extras. 1 short note.
  - Trigger: a ticket or a design entry names `microkernel`.
- `agent_onboarding/default/design_engineer/skills/cache/judging/INDEX.md`
  - Covers: Whether a design is good enough, and whether the code still follows it. 2 "Which one fits?"
    skills and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as a review of the design, or a check on imports; or a
    ticket or a design entry names `conformance`.
- `agent_onboarding/default/design_engineer/skills/cache/describing/INDEX.md`
  - Covers: How to write a design down. 3 "Which one fits?" skills and 4 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as C4, UML, an ADR, a table of states, or code whose
    structure nobody has named; or a ticket or a design entry names one of these:
    `architecture_description`, `c4`, `design_models_and_patches`, `structural_and_behavioral_views`.
- `agent_onboarding/default/design_engineer/skills/cache/storage/INDEX.md`
  - Covers: Where rules live, and how data is saved and read. 3 short notes.
  - Trigger: a ticket or a design entry names one of these: `cqrs`, `event_sourcing`, `functional_core`.
- `agent_onboarding/default/design_engineer/skills/cache/agile/INDEX.md`
  - Covers: Short rounds, with room to change. 4 short notes.
  - Trigger: the ticket or the config names one of these: `kanban`, `scrum`, `shape_up`, `xp`. Or the whole
    kind, `agile`.
- `agent_onboarding/default/design_engineer/skills/cache/phased/INDEX.md`
  - Covers: Fixed phases, or a few fixed things. 3 short notes.
  - Trigger: the ticket or the config names one of these: `hybrid`, `v_model`, `waterfall`. Or the whole
    kind, `phased`.
- `agent_onboarding/default/design_engineer/skills/cache/running/INDEX.md`
  - Covers: Who looks after it once people use it, and what keeps it that way. 1 short note.
  - Trigger: somebody else runs it from now on; or a ticket or a design entry names `hand_it_over`.
