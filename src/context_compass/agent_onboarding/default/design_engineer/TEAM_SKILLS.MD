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
- **The cache** is on-demand too, with one entry for each category. Its section, at the end, says how
  to open it. `reading.mode: full` never loads it.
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
  - Trigger: you write `src_architecture.md` for the first time, or rebuild it. For any
    other change, the entries that stand there show the form, also when one grows.
- `agent_onboarding/default/design_engineer/skills/src_components_instructions.md`
  - Covers: the exact build protocol for `system_docs/src_components.md`.
  - Trigger: you write `src_components.md` for the first time, or rebuild it. For any
    other change, the entries that stand there show the form, also when one grows.
- `agent_onboarding/default/design_engineer/skills/tests_architecture_instructions.md`
  - Covers: the exact build protocol for `system_docs/tests_architecture.md`.
  - Trigger: you write `tests_architecture.md` for the first time, or rebuild it. For any
    other change, the entries that stand there show the form, also when one grows.
- `agent_onboarding/default/design_engineer/skills/tests_components_instructions.md`
  - Covers: the exact build protocol for `system_docs/tests_components.md`.
  - Trigger: you write `tests_components.md` for the first time, or rebuild it. For any
    other change, the entries that stand there show the form, also when one grows.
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
- `agent_onboarding/default/general/skills/team/talk_with_the_owner.md`
  - Trigger: the owner writes in your chat, and it isn't the answer to a question of yours.
- `agent_onboarding/default/general/skills/team/stop_or_take_it_back.md`
  - Trigger: somebody says "stop", "wait", "undo that" or "put it back how it was".
- `agent_onboarding/default/general/skills/team/help_with_the_app.md`
  - Trigger: a question with buttons is about to come up, or the owner asks what to click, where an agent's
    window is, or how to allow something for the night.
- `agent_onboarding/default/general/skills/team/design_loop.md`
  - Trigger: the owner wants something new or another direction, and you have a turn in it.
- `agent_onboarding/default/general/skills/team/build_loop.md`
  - Trigger: you take your first turn on a design ticket in this session.
- `agent_onboarding/default/general/skills/team/pushback_loop.md`
  - Trigger: the design doesn't fit, nobody can say whether the design or the code is right, or a pushback
    ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/recovery_loop.md`
  - Trigger: a recovery ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/release_loop.md`
  - Trigger: a release ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/several_methods.md`
  - Trigger: a ticket names more than one method, or two skills want different things.
- `agent_onboarding/default/design_engineer/skills/working/check_the_docs.md`
  - Trigger: a health check is due.
- `agent_onboarding/default/design_engineer/skills/working/compare_a_pair.md`
  - Trigger: a context doc was updated, or there is a new or changed design patch.
- `agent_onboarding/default/design_engineer/skills/working/rename_split_or_remove_a_part.md`
  - Trigger: a part gets a new name, is split or joined, or goes, or somebody searched for a word and found
    nothing.
- `agent_onboarding/default/design_engineer/skills/working/revive_old_documents.md`
  - Trigger: the documents are far behind the code, contradict each other, or are full of old notes.
- `agent_onboarding/default/design_engineer/skills/working/turn_a_plan_into_a_patch.md`
  - Trigger: the architect has said that a plan fits, or an open docs patch has to change.
- `agent_onboarding/default/design_engineer/skills/working/write_a_way_in.md`
  - Trigger: somebody new starts, or can't find where to change something.
- `agent_onboarding/default/design_engineer/skills/working/write_the_first_docs.md`
  - Trigger: a system or a part has no docs yet.
- `agent_onboarding/default/design_engineer/skills/subjects/compare_code_with_a_design.md`
  - Trigger: you have to say what kind of difference it is, or a green check is meant to prove that code and
    design match.
- `agent_onboarding/default/design_engineer/skills/subjects/describe_how_to_use_a_part.md`
  - Trigger: somebody asks how to use a part, or a change alters what others call.
- `agent_onboarding/default/design_engineer/skills/subjects/describe_the_tests.md`
  - Trigger: you write about the tests, or a test is gone, skipped, or expects another result.
- `agent_onboarding/default/engineer/skills/working/push_back_on_a_design.md`
  - Trigger: a comparison shows that the design doesn't fit, or nobody can say which side is right.
- `agent_onboarding/default/engineer/skills/system_document_build.md`
  - Trigger: you create one of the four documents, or its index doesn't pass its check.
- `agent_onboarding/default/engineer/skills/src_graph_generation.md`
  - Trigger: somebody asks for the graph, or a change has to show in it.
- `agent_onboarding/default/engineer/policies/ctx_autonomy_rubric.md`
  - Trigger: you write or rate the graph's own lines, such as `role` and `responsibilities`.
- `agent_onboarding/default/engineer/policies/ctx_autonomy_policy.md`
  - Trigger: the same.
- `agent_onboarding/default/engineer/skills/staleness_protocol.md`
  - Trigger: a check shows that a document is stale.
- `agent_onboarding/default/engineer/skills/src_graph_usage.md`
  - Trigger: before you read `src_graph_index.md` or slice `src_graph.md`.

On-demand cache (lazy readset index)
When a ticket, a design entry, the config or the owner names a method, open its file in the cache, and not
the index. An index is for a question, and one skill from it is enough. An entry without a trigger opens
only by a name.
- `agent_onboarding/default/design_engineer/skills/cache/domain/INDEX.md`
  - Covers: agent_oriented, domain_driven, object_oriented, responsibility_driven.
- `agent_onboarding/default/design_engineer/skills/cache/contracts/INDEX.md`
  - Trigger: a patch changes what another program relies on, such as a web address or a message. When the
    design entry names no method, `api_design.md` is the one to open. When people outside install or extend
    the part, it's `a_package_for_others.md`. For a call inside one program, `describe_how_to_use_a_part.md`
    is enough.
  - Covers: a_package_for_others, api_design, aspect_oriented, component_based, contract_first,
    event_driven, service_oriented.
- `agent_onboarding/default/design_engineer/skills/cache/data/INDEX.md`
  - Trigger: a patch touches stored data.
  - Covers: copies_that_meet_again, data_centered, data_modeling, data_oriented, deleting_personal_data,
    functional, schema_evolution, structured_analysis.
- `agent_onboarding/default/design_engineer/skills/cache/people/INDEX.md`
  - Covers: behavior_driven, use_case_driven, user_centered.
- `agent_onboarding/default/design_engineer/skills/cache/risk/INDEX.md`
  - Trigger: a document has to show a check, a protection or generated files.
  - Covers: attribute_driven, constraint_based, formal_specification, model_driven, outside_rules,
    risk_driven, threat_modelling.
- `agent_onboarding/default/design_engineer/skills/cache/construction/INDEX.md`
  - Covers: pattern_language, test_driven.
- `agent_onboarding/default/design_engineer/skills/cache/deployment/INDEX.md`
  - Trigger: a part moves out, or is released alone.
  - Covers: micro_frontends, microservices, modular_monolith, serverless.
- `agent_onboarding/default/design_engineer/skills/cache/code/INDEX.md`
  - Covers: layered, vertical_slices.
- `agent_onboarding/default/design_engineer/skills/cache/dependencies/INDEX.md`
  - Covers: clean, hexagonal, onion.
- `agent_onboarding/default/design_engineer/skills/cache/communication/INDEX.md`
  - Covers: event_driven_architecture.
- `agent_onboarding/default/design_engineer/skills/cache/processing/INDEX.md`
  - Covers: pipes_and_filters.
- `agent_onboarding/default/design_engineer/skills/cache/extension/INDEX.md`
  - Covers: microkernel.
- `agent_onboarding/default/design_engineer/skills/cache/judging/INDEX.md`
  - Trigger: somebody asks whether the code follows the design, or a check on imports is new or red.
  - Covers: 1 "Which one fits?", conformance.
- `agent_onboarding/default/design_engineer/skills/cache/describing/INDEX.md`
  - Trigger: a patch that touches several parts, C4, UML, a status that is new or means something else now,
    or code whose structure nobody has named.
  - Covers: 2 "Which one fits?", architecture_description, c4, design_models_and_patches, state_machines,
    structural_and_behavioral_views.
- `agent_onboarding/default/design_engineer/skills/cache/storage/INDEX.md`
  - Trigger: a cache, or an answer that's older than promised.
  - Covers: cqrs, event_sourcing, functional_core, stored_answers.
- `agent_onboarding/default/design_engineer/skills/cache/failure/INDEX.md`
  - Trigger: a ticket names a pattern from `failure`, such as `idempotency_keys`, or a loop works through
    waiting rows.
  - Covers: failure_patterns.
- `agent_onboarding/default/design_engineer/skills/cache/concurrency/INDEX.md`
  - Trigger: a lock, a thread pool, or another build of Python.
  - Covers: python_without_the_gil.
- `agent_onboarding/default/design_engineer/skills/cache/agile/INDEX.md`
  - Covers: kanban, scrum, shape_up, xp.
- `agent_onboarding/default/design_engineer/skills/cache/phased/INDEX.md`
  - Covers: hybrid, v_model, waterfall.
- `agent_onboarding/default/design_engineer/skills/cache/running/INDEX.md`
  - Trigger: somebody else runs it from now on, "Running It" gets an alarm or a known fault, or a change
    touches the count behind a target.
  - Covers: hand_it_over, sre.
- `agent_onboarding/default/design_engineer/skills/cache/access/INDEX.md`
  - Trigger: a new right or role, staff who act for a customer, or data of several customers in one system.
  - Covers: many_customers_in_one_system, roles_and_rights.
- `agent_onboarding/default/design_engineer/skills/cache/language_models/INDEX.md`
  - Trigger: an AI model does part of the work.
  - Covers: a_language_model_inside.
