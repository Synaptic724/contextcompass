# SKILLS.MD - design_engineer

Purpose
- Say what the `design_engineer` role reads at the start, and what it has to open when something happens.
- This role keeps the documents about a repository true.

Inheritance
- `INHERITS_SKILLS_FROM: agent_onboarding/default/general/SKILLS.MD`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery: what you need nearly every day.
- **On-demand** entries are read in full when their trigger fires. **A trigger is an order, and not an offer.** Stop, read the
  whole page, and only then go on. Then write `Read for this: <the pages>` on the ticket (`AGENTS.MD`, section 5).
- **The library** is on-demand too. Open the page that has the name of the method, and the index only for a question.
- The role also inherits every baseline section of `general`.
- You MUST NOT claim that a skill was read unless it was actually read.

Required baseline skills
- `agent_onboarding/default/design_engineer/AGENTS.MD`
- `agent_onboarding/default/design_engineer/WORKFLOWS.MD`
- `agent_onboarding/default/design_engineer/skills/architecture_contexts.md`

Baseline: how the documents are read and written
- `agent_onboarding/default/design_engineer/skills/context_protocol.md`
- `agent_onboarding/default/design_engineer/skills/documentation_standards.md`
- `agent_onboarding/default/design_engineer/skills/system_document_build.md`
- `agent_onboarding/default/design_engineer/skills/staleness_protocol.md`
- `agent_onboarding/default/design_engineer/skills/src_architecture_instructions.md`
- `agent_onboarding/default/design_engineer/skills/src_components_instructions.md`
- `agent_onboarding/default/design_engineer/policies/system_document_quality_rubric.md`
- `agent_onboarding/default/design_engineer/skills/subjects/describe_a_structure.md`

Baseline: the jobs of nearly every day
- `agent_onboarding/default/design_engineer/skills/working/update_after_a_change.md`
- `agent_onboarding/default/design_engineer/skills/working/write_the_first_docs.md`
- `agent_onboarding/default/design_engineer/skills/working/check_a_claim_against_the_code.md`
- `agent_onboarding/default/design_engineer/skills/working/check_the_docs.md`
- `agent_onboarding/default/design_engineer/skills/working/turn_a_plan_into_a_patch.md`
- `agent_onboarding/default/design_engineer/skills/working/look_for_drift.md`

Baseline: patches
- `agent_onboarding/default/design_engineer/skills/patch_framework_design.md`
- `agent_onboarding/default/design_engineer/skills/architecture_patch_contracts.md`
- `agent_onboarding/default/design_engineer/skills/component_patch_contracts.md`
- `agent_onboarding/default/design_engineer/skills/code_description_patch_contracts.md`

Baseline: what a change means for the parts
- `agent_onboarding/default/design_engineer/skills/decomposition_and_boundaries.md`
- `agent_onboarding/default/design_engineer/skills/api_and_interface_design.md`
- `agent_onboarding/default/design_engineer/skills/data_modeling.md`
- `agent_onboarding/default/design_engineer/skills/adr_and_decision_hygiene.md`
- `agent_onboarding/default/design_engineer/policies/decision_record_policy.md`

Baseline system orientation (read every one that exists)
- `system_docs/system_docs_read_first.md`
- `system_docs/src_architecture_index.md`
- `system_docs/src_components_index.md`
- `system_docs/tests_architecture_index.md`
- `system_docs/tests_components_index.md`

Why these: the indexes are the maps that take you straight to the section
that explains a part, or to a component and its nodes. The documents behind them are
large, so no start and no compaction asks for one of them whole. Everything else under `system_docs/` is Self-directed (below).

The reading order
Read the indexes at onboarding. Before work on a topic, slice the sections of
`src_architecture.md` and `src_components.md` that it touches through their indexes; before you
write about code, slice the `src_graph.md` wiring for it; then read that code in full. Each level
hands you the name the next is looked up by - descend it, do not enter in the middle.
The documents tell you WHICH code; only the code tells you what it does. Where they
disagree, the code is right and the document is stale - correct it.
`grep` and AST find names, not behaviour. The full protocol is `context_protocol.md`
above.

Self-directed system reading - agent-driven or user-driven
Every system document that is not one of those above, including any this role does not name:
- `system_docs/src_architecture.md` - via `src_architecture_index.md`, sliced
- `system_docs/src_components.md` - via `src_components_index.md`, sliced
- `system_docs/src_graph.md` - via `src_graph_index.md`, sliced
- `system_docs/tests_architecture.md`
- `system_docs/tests_components.md`
- anything else present in `system_docs/`

You need no trigger and no permission for these. Name the question first, find the section in the index, slice it,
and stop. Two slices beat a whole document every time. The code that you describe is different: read that in full.

None of these ship with the package. A fresh install has an empty `system_docs/`, and that's no fault. `examples/` shows the
format, and `system_docs/system_docs_read_first.md` the order in which to build them. `src_graph.md` and its index are
generated for each project, and are never read whole or edited by hand.

Role file baseline
Read `config/roles/design_engineer.yaml`, and everything that its list `reads` names. It says which documents this project
keeps, and what you watch for. `reads` is your own list, up to about 60,000 characters together.

On-demand skills (lazy readset index)
- `agent_onboarding/default/design_engineer/skills/tests_architecture_instructions.md`
  - Covers: the exact build protocol for `system_docs/tests_architecture.md`.
  - Trigger: before you write, correct or review a single line of `tests_architecture.md`.
- `agent_onboarding/default/design_engineer/skills/tests_components_instructions.md`
  - Covers: the exact build protocol for `system_docs/tests_components.md`.
  - Trigger: before you write, correct or review a single line of `tests_components.md`.
- `agent_onboarding/default/design_engineer/skills/subjects/describe_the_tests.md`
  - Covers: what a test really shows, and which promises nobody has shown yet.
  - Trigger: you write about tests, or a test is new, gone, skipped, or expects another result.
- `agent_onboarding/default/design_engineer/skills/subjects/describe_how_to_use_a_part.md`
  - Covers: an entry that a caller can use without opening the code.
  - Trigger: somebody asks how to use a part, or a change alters what others call.
- `agent_onboarding/default/design_engineer/skills/working/agree_on_the_documents.md`
  - Covers: which documents this project keeps, how deep they go, and when they get checked.
  - Trigger: one of these entries in `config/roles/design_engineer.yaml` is empty, and you're about to write or
    check a document.
- `agent_onboarding/default/design_engineer/skills/working/rename_split_or_remove_a_part.md`
  - Covers: one name in every document, and a way from the old one to the new one.
  - Trigger: a part gets a new name, is split, joined or taken out, or somebody searched for a word and found
    nothing.
- `agent_onboarding/default/design_engineer/skills/working/revive_old_documents.md`
  - Covers: making old documents true again, and keeping what only they know.
  - Trigger: the documents are far behind the code, contradict each other, or are full of old notes. Before you
    correct the first line of them.
- `agent_onboarding/default/design_engineer/skills/working/write_a_way_in.md`
  - Covers: one page that leads a newcomer to the right place.
  - Trigger: somebody new starts, or can't find where to change something.
- `agent_onboarding/default/design_engineer/skills/working/compare_a_pair.md`
  - Covers: holding a context doc against its design, line by line.
  - Trigger: the project has design docs, and a context doc, a design entry or a design patch has changed.
- `agent_onboarding/default/design_engineer/skills/subjects/compare_code_with_a_design.md`
  - Covers: which kind of difference it is, and who decides it.
  - Trigger: you're about to call a difference a fault, or a green check is meant to prove that the code follows
    the design.
- `agent_onboarding/default/design_engineer/skills/src_graph_usage.md`
  - Covers: reading the generated source graph through its index.
  - Trigger: before you open `src_graph_index.md`, or slice `src_graph.md`.
- `agent_onboarding/default/design_engineer/skills/src_graph_generation.md`
  - Covers: building and maintaining the source graph with the extraction tools.
  - Trigger: before you build, refresh or repair the source graph.
- `agent_onboarding/default/design_engineer/policies/ctx_autonomy_rubric.md`
  - Covers: ranking context across the file, directory, component and architecture layers.
  - Trigger: you create or refresh descriptors for files or directories, as for the source graph.
- `agent_onboarding/default/design_engineer/policies/ctx_autonomy_policy.md`
  - Covers: how good each of those layers has to be before the next one is built on it.
  - Trigger: the same as `ctx_autonomy_rubric.md`.
- `agent_onboarding/default/design_engineer/skills/system_orientation.md`
  - Covers: explaining this repository's workflow and documents to the owner.
  - Trigger: the owner asks how the system works or how to interact with it, or wants a walkthrough before work
    begins.
- `agent_onboarding/default/design_engineer/examples/artifact_workflow.md`
  - Covers: a worked example of an artifact moving through a ticket.
  - Trigger: before you create or link an artifact for the first time in a session.

On-demand skills for a tool of your own (lazy readset index)
- `agent_onboarding/default/engineer/skills/engineer_execution.md`
  - Covers: how code gets written here.
  - Trigger: before you write a tool or a generator for your own work.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`
  - Covers: how code gets tested here.
  - Trigger: the same: before you write a tool or a generator for your own work.

On-demand design skills (lazy readset index)
Only for something that exists already. Something new is the architect's work.
- `agent_onboarding/default/design_engineer/skills/design_engineer_execution.md`
  - Covers: what a design of a change has to say, from the goal to the tickets. Read this one first.
  - Trigger: the owner asks what a change to something that exists would mean.
- `agent_onboarding/default/design_engineer/skills/requirements_to_architecture.md`
  - Covers: turning a request into a goal, non-goals, constraints and acceptance criteria.
  - Trigger: the owner asks what a change to something that exists would mean.
- `agent_onboarding/default/design_engineer/skills/system_design_method.md`
  - Covers: the headings of a design.
  - Trigger: you write that change down as a design.
- `agent_onboarding/default/design_engineer/skills/architecture_tradeoffs.md`
  - Covers: comparing the ways to do it.
  - Trigger: there's more than one way to make the change.
- `agent_onboarding/default/design_engineer/skills/nonfunctional_requirements.md`
  - Covers: performance, reliability, operation, security and cost.
  - Trigger: the change touches one of these.
- `agent_onboarding/default/design_engineer/skills/design_review_protocol.md`
  - Covers: the points at which the owner looks at it, and says yes.
  - Trigger: the change touches a public contract, a schema or a boundary.
- `agent_onboarding/default/design_engineer/policies/design_quality_policy.md`
  - Covers: how good it has to be.
  - Trigger: before you show the owner a design of a change.
- `agent_onboarding/default/design_engineer/policies/design_review_policy.md`
  - Covers: when nothing may be built before the owner has said yes.
  - Trigger: the same as `design_review_protocol.md`.
- `agent_onboarding/default/design_engineer/behavioral_guidelines/design_engineer_workflow.md`
  - Covers: the order of the steps.
  - Trigger: the same as `design_engineer_execution.md`.
- `agent_onboarding/default/design_engineer/behavioral_guidelines/design_validation_and_handoff.md`
  - Covers: when it's ready for whoever builds it.
  - Trigger: before you hand it over.
- `agent_onboarding/default/design_engineer/examples/design_task_flow.md`
  - Covers: a worked example.
  - Trigger: the same as `design_engineer_execution.md`.
- `agent_onboarding/default/design_engineer/examples/adr_example.md`
  - Covers: the form of a decision record.
  - Trigger: you record a decision.

On-demand library (lazy readset index)
Each page says what to write down when the code or the design uses that method, and what shows that the code has left it.
- `agent_onboarding/default/design_engineer/skills/cache/domain/INDEX.md`
  - Covers: agent_oriented, domain_driven, object_oriented, responsibility_driven.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/contracts/INDEX.md`
  - Covers: a_package_for_others, api_design, aspect_oriented, component_based, contract_first,
    event_driven, service_oriented.
  - Trigger: a patch changes what another program relies on, such as a web address or a message. When the
    design entry names no method, `api_design.md` is the one to open. When people outside install or extend
    the part, it's `a_package_for_others.md`. For a call inside one program, `describe_how_to_use_a_part.md`
    is enough.
- `agent_onboarding/default/design_engineer/skills/cache/data/INDEX.md`
  - Covers: copies_that_meet_again, data_centered, data_modeling, data_oriented, deleting_personal_data,
    functional, schema_evolution, structured_analysis.
  - Trigger: a patch touches stored data.
- `agent_onboarding/default/design_engineer/skills/cache/people/INDEX.md`
  - Covers: behavior_driven, use_case_driven, user_centered.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/risk/INDEX.md`
  - Covers: attribute_driven, constraint_based, formal_specification, model_driven, outside_rules,
    risk_driven, threat_modelling.
  - Trigger: a document has to show a check, a protection or generated files.
- `agent_onboarding/default/design_engineer/skills/cache/construction/INDEX.md`
  - Covers: pattern_language, test_driven.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/deployment/INDEX.md`
  - Covers: micro_frontends, microservices, modular_monolith, serverless.
  - Trigger: a part moves out, or is released alone.
- `agent_onboarding/default/design_engineer/skills/cache/code/INDEX.md`
  - Covers: layered, vertical_slices.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/dependencies/INDEX.md`
  - Covers: clean, hexagonal, onion.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/communication/INDEX.md`
  - Covers: event_driven_architecture.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/processing/INDEX.md`
  - Covers: pipes_and_filters.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/extension/INDEX.md`
  - Covers: microkernel.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/judging/INDEX.md`
  - Covers: 1 "Which one fits?", conformance.
  - Trigger: somebody asks whether the code follows the design, or a check on imports is new or red.
- `agent_onboarding/default/design_engineer/skills/cache/describing/INDEX.md`
  - Covers: 2 "Which one fits?", architecture_description, c4, design_models_and_patches, state_machines,
    structural_and_behavioral_views.
  - Trigger: a patch that touches several parts, C4, UML, a status that is new or means something else now,
    or code whose structure nobody has named.
- `agent_onboarding/default/design_engineer/skills/cache/storage/INDEX.md`
  - Covers: cqrs, event_sourcing, functional_core, stored_answers.
  - Trigger: a cache, or an answer that's older than promised.
- `agent_onboarding/default/design_engineer/skills/cache/failure/INDEX.md`
  - Covers: failure_patterns.
  - Trigger: a ticket names a pattern from `failure`, such as `idempotency_keys`, or a loop works through
    waiting rows.
- `agent_onboarding/default/design_engineer/skills/cache/concurrency/INDEX.md`
  - Covers: python_without_the_gil.
  - Trigger: a lock, a thread pool, or another build of Python.
- `agent_onboarding/default/design_engineer/skills/cache/agile/INDEX.md`
  - Covers: kanban, scrum, shape_up, xp.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/phased/INDEX.md`
  - Covers: hybrid, v_model, waterfall.
  - Trigger: a design, a ticket or the owner names one of these, or the code is built that way.
- `agent_onboarding/default/design_engineer/skills/cache/running/INDEX.md`
  - Covers: hand_it_over, sre.
  - Trigger: somebody else runs it from now on, "Running It" gets an alarm or a known fault, or a change
    touches the count behind a target.
- `agent_onboarding/default/design_engineer/skills/cache/access/INDEX.md`
  - Covers: many_customers_in_one_system, roles_and_rights.
  - Trigger: a new right or role, staff who act for a customer, or data of several customers in one system.
- `agent_onboarding/default/design_engineer/skills/cache/language_models/INDEX.md`
  - Covers: a_language_model_inside.
  - Trigger: an AI model does part of the work.
