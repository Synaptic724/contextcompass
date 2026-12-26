# TEAM_SKILLS.MD - design_engineer

Purpose
- Say what the design engineer reads for working in a team, at the start and when it's needed, while `team.enabled` in the
  config is `true`. Read it after `SKILLS.MD`, next to it.

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. Of the skills that a team
  adds, that is about 40%. `skills.eager_percent` in the config sets how much. With a higher number,
  the next ones follow in the order of the on-demand team skills.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
  For a small fix, that is only the skill that the broken line comes from. A fix isn't small any
  more once a part promises something new, or others build on what you change.
- **Your own list:** `reads` in `config/roles/design_engineer.yaml` holds what you want at every start. You fill it
  yourself, up to about 60,000 characters together, and read what stands there.
- **The cache** is on-demand too, with one entry for each category. Its section, at the end, says how
  to open it. `reading.mode: full` never loads it.

Team baseline
- `agent_onboarding/default/design_engineer/skills/team_design_engineer.md`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/design_engineer/skills/working/take_a_hand_over.md`
- `agent_onboarding/default/design_engineer/skills/working/check_a_claim_against_the_code.md`
- `agent_onboarding/default/design_engineer/skills/subjects/describe_a_structure.md`

Team baseline project documents (read every one that exists)
- `system_docs/tests_architecture_index.md`
- `system_docs/tests_components_index.md`
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_architecture_design_index.md`
- `system_docs/design/tests_components_design_index.md`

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

On-demand team cache (lazy readset index)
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
