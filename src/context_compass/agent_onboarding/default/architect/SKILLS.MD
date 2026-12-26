# SKILLS.MD - architect

Purpose
- Say what the `architect` role reads at the start, and what it opens when it's needed.
- This role is for designing with the owner, and saying what a design means.

Inheritance
- `INHERITS_SKILLS_FROM: agent_onboarding/default/general/SKILLS.MD`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. That is the training, and about
  40% of this role's other skills. `skills.eager_percent` in the config sets how much. With a higher number, the
  next ones follow in the order of the on-demand section.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
- **The cache** is on-demand too, with one entry for each category. Open its `INDEX.md`, and then one
  skill, not all of them. While you work
  out a design, open everything that was chosen. `reading.mode: full` loads no more of it than the training names.
- The role also inherits every baseline section of `general`.
- You MUST NOT claim that a skill was read unless it was actually read.

Required baseline skills
- `agent_onboarding/default/architect/AGENTS.MD`
- `agent_onboarding/default/architect/WORKFLOWS.MD`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/architect/skills/working/hold_the_design_conversation.md`
- `agent_onboarding/default/architect/skills/working/write_a_design_patch.md`
- `agent_onboarding/default/architect/skills/working/check_a_plan.md`
- `agent_onboarding/default/architect/skills/working/answer_a_pushback.md`
- `agent_onboarding/default/architect/skills/subjects/business_rules_and_words.md`
- `agent_onboarding/default/architect/skills/subjects/parts_and_boundaries.md`
- `agent_onboarding/default/architect/skills/subjects/rules_that_must_never_break.md`
- `agent_onboarding/default/architect/skills/subjects/what_happens_when_it_fails.md`
- `agent_onboarding/default/architect/skills/subjects/choose_an_approach.md`
- `agent_onboarding/default/architect/skills/subjects/choose_a_structure.md`

Baseline training on architecture and methods
Know what there is, and where each one works best, so that you can lead the owner to it.
- `agent_onboarding/default/general/skills/team/map_of_methods.md`
- `agent_onboarding/default/general/skills/team/several_methods.md`
- `agent_onboarding/default/architect/skills/subjects/patterns.md`
- `agent_onboarding/default/architect/skills/subjects/who_owns_and_cleans_up.md`
- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`
- `agent_onboarding/default/general/skills/cache/domain/which_one_fits_structuring_business_logic.md`

General training baseline for an open choice
Read these while both `design` and `methodologies` in `config/roles/architect.yaml` are empty.
- `agent_onboarding/default/architect/skills/working/find_the_path.md`
- `agent_onboarding/default/architect/skills/subjects/ready_sets.md`
- `agent_onboarding/default/general/skills/cache/deployment/which_one_fits_modular_monolith_or_microservices.md`
- `agent_onboarding/default/general/skills/cache/code/which_one_fits_vertical_slices_or_layers.md`
- `agent_onboarding/default/general/skills/cache/dependencies/which_one_fits_dependencies_inside_an_application.md`
- `agent_onboarding/default/general/skills/cache/communication/which_one_fits_integrating_parts_of_a_system.md`
- `agent_onboarding/default/general/skills/cache/contracts/which_one_fits_events_or_directed_requests.md`
- `agent_onboarding/default/general/skills/cache/extension/which_one_fits_plugins_or_configuration.md`
- `agent_onboarding/default/general/skills/cache/concurrency/which_one_fits_concurrency_and_lifetimes.md`
- `agent_onboarding/default/general/skills/cache/data/which_one_fits_designing_around_data.md`
- `agent_onboarding/default/general/skills/cache/construction/which_one_fits_tests_and_object_responsibilities.md`
- `agent_onboarding/default/general/skills/cache/people/which_one_fits_discovering_user_needs.md`
- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_how_much_design.md`
- `agent_onboarding/default/general/skills/cache/judging/which_one_fits_evaluating_an_architecture.md`

Chosen training baseline
As soon as one of the two holds a name, leave the general training out, and read the whole page of each name instead:
`agent_onboarding/default/architect/skills/cache/<category>/<name>.md`, in the order of the lists, `design` first, and
no more than seven. The others open when a part touches them. A name that has no page in this folder is for the
developers. It reaches them on the line "Made with" of each part.

Role file baseline
Whatever is chosen, read `config/roles/architect.yaml` itself, and everything that its list `reads` names.

Baseline project documents (read every one that exists)
- `system_docs/design/hld.md`
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_architecture_design_index.md`
- `system_docs/design/tests_components_design_index.md`

On-demand skills after the choice (lazy readset index)
- `agent_onboarding/default/architect/skills/working/find_the_path.md`
  - Trigger: a choice has lost its reason, a second part needs an exception, or two pushbacks hit the same choice.
- `agent_onboarding/default/architect/skills/subjects/ready_sets.md`
  - Trigger: the owner wants to compare the chosen architecture with another one, or you open the choice again.

On-demand skills (lazy readset index)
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
  - Trigger: work is about to touch a part without a design, or a recovery ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/release_loop.md`
  - Trigger: you settle with the owner what has to be there before people use it for the first time.
- `agent_onboarding/default/general/skills/team/incident_loop.md`
  - Trigger: something that people use is broken or does harm now, an alarm goes off, or an incident ticket
    gives you the turn.
- `agent_onboarding/default/general/skills/team/running_loop.md`
  - Trigger: somebody asks whether something was promised, news from outside touches a promise, or the next
    version has been chosen.
- `agent_onboarding/default/general/skills/team/settings.md`
  - Trigger: you're about to offer more than the plain way, or a ticket and the config don't agree.
- `agent_onboarding/default/architect/skills/working/change_a_design.md`
  - Trigger: something has to change in a design that exists: a wish, a number, an answer, a line that
    turned out wrong, or two lines that contradict each other.
- `agent_onboarding/default/architect/skills/working/look_for_an_earlier_design.md`
  - Trigger: a design or a recovery begins, before the first question to the owner. Or somebody asks what
    was decided.
- `agent_onboarding/default/architect/skills/working/recover_a_design.md`
  - Trigger: a part has no design, and one is asked for before anybody touches it. Or the owner wants one
    for the whole system.
- `agent_onboarding/default/architect/skills/working/sort_the_design_docs.md`
  - Trigger: the design docs still hold plans or drafts, as after an upgrade from Context Compass 3.1 or
    before.
- `agent_onboarding/default/architect/skills/working/take_in_a_design.md`
  - Trigger: somebody brings a design, a PRD, a specification, an old team's papers, or a `spec.md`.
- `agent_onboarding/default/architect/skills/working/work_in_a_design_patch.md`
  - Trigger: a piece that rests on a design patch is confirmed, a signed design has its code already, or the
    owner has dropped a design.
- `agent_onboarding/default/architect/skills/working/write_the_hld_or_an_sdd.md`
  - Trigger: the purpose, the goals and the main parts are clear enough to write down.
- `agent_onboarding/default/architect/skills/subjects/a_yes_that_counts.md`
  - Trigger: you're about to ask for a sign-off. Or the owner says yes at once or "you decide" again and
    again, wants everything, or gets tired of questions.
- `agent_onboarding/default/architect/skills/subjects/changing_what_exists.md`
  - Trigger: something in use gets replaced, moves out, or changes its shape or its meaning. Or the code
    breaks the rules that the design is about to set.
- `agent_onboarding/default/architect/skills/subjects/contracts_between_parts.md`
  - Trigger: two parts that don't ship together have to count on each other, you choose between a call, a
    saved job, an event and shared data, or nobody has said what happens without an answer.
- `agent_onboarding/default/architect/skills/subjects/data.md`
  - Trigger: you design what gets stored, and it's large, private, long-lived or shared, has to be deleted
    one day, or somebody will ask about the past.
- `agent_onboarding/default/architect/skills/subjects/draw_the_views_that_matter.md`
  - Trigger: readers disagree about the parts, about who may see which data or about the order of events, or
    words aren't enough.
- `agent_onboarding/default/architect/skills/subjects/find_out_what_people_need.md`
  - Trigger: you're about to ask which features to build, or to write "users want". Or it passes its checks,
    and people still can't do their work with it. Or people will send files, such as photos.
- `agent_onboarding/default/architect/skills/subjects/goals_that_can_be_checked.md`
  - Trigger: you hear "fast", "reliable" or "secure", write a number that nobody agreed to, or two goals
    pull against each other.
- `agent_onboarding/default/architect/skills/subjects/keep_a_design_alive.md`
  - Trigger: a "Revisit if" has come true, a plan or an incident is over, somebody asks whether the design
    still holds, or the HLD gets too long.
- `agent_onboarding/default/architect/skills/subjects/record_a_decision.md`
  - Trigger: something was chosen, refused or put off, and others will build on it. Or a new choice takes
    over from an old one.
- `agent_onboarding/default/architect/skills/subjects/running_it.md`
  - Trigger: step 7 of the conversation is next, or a change brings a supplier, a promise or a job that runs
    by itself.
- `agent_onboarding/default/architect/skills/subjects/security.md`
  - Trigger: you're about to write down who may see or do something, or a new system has a login, money or
    private data.
- `agent_onboarding/default/architect/skills/subjects/test_a_design.md`
  - Trigger: you're about to ask for the owner's yes, one choice may hurt another goal, or nobody but you
    has checked the design.
- `agent_onboarding/default/architect/skills/subjects/testing.md`
  - Trigger: you write a promise or check the tests in a plan, and have to say what would prove it. Or a
    developer says that it can't be tested.
- `agent_onboarding/default/architect/skills/subjects/when_two_people_decide.md`
  - Trigger: two people have a say, and they want different things.
- `agent_onboarding/default/architect/skills/subjects/work_in_the_background.md`
  - Trigger: work waits, takes long, runs on a schedule, or has to go on after a failure.

On-demand cache (lazy readset index)
When a ticket, a design entry, the config or the owner names a method, open its file in the cache, and not
the index. An index is for a question, and one skill from it is enough. Only while you work out a design,
you open everything that was chosen. An entry without a trigger opens only by a name.
- `agent_onboarding/default/architect/skills/cache/domain/INDEX.md`
  - Trigger: one word has two meanings, nobody knows where a rule belongs, or parties that decide for
    themselves take part.
  - Covers: 4 "Which one fits?", agent_oriented, domain_driven, object_oriented, responsibility_driven.
- `agent_onboarding/default/architect/skills/cache/contracts/INDEX.md`
  - Trigger: an interface for others, a library or framework that others install or extend, what goes into a
    package or an extra, an OpenAPI file, long lists, old apps that still call, or the same step in many
    places.
  - Covers: 3 "Which one fits?", a_package_for_others, api_design, aspect_oriented, component_based,
    contract_first, event_driven, service_oriented, connect_to_another_system (developer).
- `agent_onboarding/default/architect/skills/cache/data/INDEX.md`
  - Trigger: an appointment next year, every Monday at nine, a second currency, an odd cent, who makes the
    invoices, a company that refuses our PDF, an invoice with a mistake, a new shape for data in use, two
    numbers that disagree, work without a connection, one report from several systems, or a person's data to
    delete.
  - Covers: 2 "Which one fits?", copies_that_meet_again, data_centered, data_modeling, data_oriented,
    deleting_personal_data, functional, invoices_as_pdf, money_and_currencies, numbers_that_disagree,
    schema_evolution, structured_analysis, times_and_time_zones, files_in_and_out (developer).
- `agent_onboarding/default/architect/skills/cache/people/INDEX.md`
  - Trigger: what somebody really needs, or examples that both sides agree on.
  - Covers: 1 "Which one fits?", behavior_driven, use_case_driven, user_centered.
- `agent_onboarding/default/architect/skills/cache/risk/INDEX.md`
  - Trigger: an unknown that could rule the design out, a rule from a law or a certifier, an attacker, a
    proof that has to hold for every case, or generated files.
  - Covers: 3 "Which one fits?", attribute_driven, constraint_based, formal_specification, model_driven,
    outside_rules, risk_driven, threat_modelling, files_from_strangers (developer), licenses_of_free_code
    (developer).
- `agent_onboarding/default/architect/skills/cache/construction/INDEX.md`
  - Trigger: writing the test first, or which object does which job.
  - Covers: 1 "Which one fits?", pattern_language, test_driven, tests_that_make_up_cases (developer).
- `agent_onboarding/default/architect/skills/cache/deployment/INDEX.md`
  - Trigger: one program or several, one for each customer, or what runs it and what that costs.
  - Covers: 3 "Which one fits?", micro_frontends, microservices, modular_monolith, serverless.
- `agent_onboarding/default/architect/skills/cache/code/INDEX.md`
  - Trigger: folders by feature or by layer.
  - Covers: 1 "Which one fits?", layered, vertical_slices.
- `agent_onboarding/default/architect/skills/cache/dependencies/INDEX.md`
  - Trigger: changing a supplier, a framework or a database later.
  - Covers: 1 "Which one fits?", clean, hexagonal, onion.
- `agent_onboarding/default/architect/skills/cache/communication/INDEX.md`
  - Trigger: a call or an event.
  - Covers: 1 "Which one fits?", event_driven_architecture.
- `agent_onboarding/default/architect/skills/cache/processing/INDEX.md`
  - Trigger: an import, an export or another job in several steps.
  - Covers: 1 "Which one fits?", pipes_and_filters.
- `agent_onboarding/default/architect/skills/cache/extension/INDEX.md`
  - Trigger: plugins, or different settings for each customer.
  - Covers: 1 "Which one fits?", microkernel.
- `agent_onboarding/default/architect/skills/cache/judging/INDEX.md`
  - Trigger: a review of the design, from inside or outside, a check on imports, or a new check that old
    code fails.
  - Covers: 2 "Which one fits?", atam, conformance, evolutionary_architecture, outside_review,
    quality_scenarios.
- `agent_onboarding/default/architect/skills/cache/describing/INDEX.md`
  - Trigger: C4, UML, an ADR, a table of states, or code whose structure nobody has named.
  - Covers: 3 "Which one fits?", architecture_description, c4, decision_records, design_models_and_patches,
    state_machines, structural_and_behavioral_views.
- `agent_onboarding/default/architect/skills/cache/objects/INDEX.md`
  - Trigger: several ways of doing or creating one thing, or something added around an object.
  - Covers: 3 "Which one fits?", behavioral, creational, structural, abstract_factory (developer), adapter
    (developer), bridge (developer), builder (developer), chain_of_responsibility (developer), command
    (developer), composite (developer), decorator (developer), facade (developer), factory_method
    (developer), flyweight (developer), interpreter (developer), iterator (developer), mediator (developer),
    memento (developer), observer (developer), prototype (developer), proxy (developer), singleton
    (developer), state (developer), strategy (developer), template_method (developer), visitor (developer).
- `agent_onboarding/default/architect/skills/cache/storage/INDEX.md`
  - Trigger: who changed what and when, which database or a second one, how old an answer may be, two people
    and one seat, or a report that needs data in another form.
  - Covers: 4 "Which one fits?", cqrs, enterprise, event_sourcing, functional_core, stored_answers,
    two_changes_at_once, active_record (developer), audit_log (developer), data_mapper (developer),
    domain_model (developer), identity_map (developer), lazy_load (developer), repository (developer),
    search_box (developer), service_layer (developer), table_module (developer), transaction_script
    (developer), unit_of_work (developer).
- `agent_onboarding/default/architect/skills/cache/failure/INDEX.md`
  - Trigger: a slow or silent supplier, two systems that have to talk, a request that came twice, half a
    result, or a queue that only grows.
  - Covers: integration, resilience, bulkheads (developer), choreographed_sagas (developer),
    circuit_breakers (developer), commands_documents_events (developer), dead_letters (developer), endpoints
    (developer), idempotency_keys (developer), load_shedding (developer), mail_that_arrives (developer),
    messages_and_channels (developer), orchestrated_sagas (developer), publish_and_subscribe (developer),
    rate_limiting (developer), request_and_reply (developer), retries (developer), routing (developer),
    timeouts (developer), transactional_outbox (developer), transformation (developer),
    watching_and_changing (developer).
- `agent_onboarding/default/architect/skills/cache/concurrency/INDEX.md`
  - Trigger: calls that overlap, a part that several threads call, "no GIL" or `3.14t`, or work that has to
    stop.
  - Covers: 1 "Which one fits?", python_without_the_gil, structured_concurrency, bounded_queues (developer),
    cancellation_and_timeouts (developer), several_locks (developer), shared_state_in_threads (developer),
    task_scopes (developer), test_threaded_code (developer).
- `agent_onboarding/default/architect/skills/cache/screens/INDEX.md`
  - Trigger: lost input, displays that disagree, React or plain pages, "make it modern", a logo and nothing
    else, or a second language.
  - Covers: 1 "Which one fits?", built_from_components, how_it_looks, screen_patterns, several_languages,
    a_manual_that_gets_used (developer), in_somebodys_browser (developer), mvc (developer), mvp (developer),
    mvvm (developer), usable_by_everybody (developer).
- `agent_onboarding/default/architect/skills/cache/principles/INDEX.md`
  - Trigger: copied code, a class with several jobs, or more structure than it needs.
  - Covers: 1 "Which one fits?", grasp, information_hiding, take_structure_out, refactoring (developer),
    solid (developer).
- `agent_onboarding/default/architect/skills/cache/agile/INDEX.md`
  - Covers: kanban, scrum, shape_up, xp.
- `agent_onboarding/default/architect/skills/cache/phased/INDEX.md`
  - Covers: hybrid, v_model, waterfall.
- `agent_onboarding/default/architect/skills/cache/practices/INDEX.md`
  - Trigger: who agrees to a change, how a version gets to people, or how much proof a protection needs.
  - Covers: 4 "Which one fits?".
- `agent_onboarding/default/architect/skills/cache/running/INDEX.md`
  - Trigger: the first go-live, noticing a fault first, a backup, who looks after it, or switching it off.
  - Covers: 2 "Which one fits?", monitoring, recovery, sre, switch_off, a_bill_that_grows (developer),
    agents_outside_a_session (developer), hand_it_over (developer), open_for_the_first_time (developer),
    requests (developer), what_runs_out (developer).
- `agent_onboarding/default/architect/skills/cache/incidents/INDEX.md`
  - Trigger: something failed, and it's open whether the code or the design has to change.
  - Covers: 1 "Which one fits?", repair_wrong_data (developer), security_incident (developer).
- `agent_onboarding/default/architect/skills/cache/promises/INDEX.md`
  - Trigger: 99.9% in a contract, a supplier that fails, has to deliver or announces a change, a
    certificate, SOC 2, a customer's list of security questions, or an old answer that's wrong now.
  - Covers: 2 "Which one fits?", a_customers_security_questions, service_levels, suppliers.
- `agent_onboarding/default/architect/skills/cache/existing/INDEX.md`
  - Trigger: a rewrite, an old system that nobody dares to touch, a product that does the same, which
    language or framework to take, or something new that everybody talks about.
  - Covers: 4 "Which one fits?".
- `agent_onboarding/default/architect/skills/cache/access/INDEX.md`
  - Trigger: people who log in, a forgotten password, how long somebody stays signed in, who may do what,
    too many roles, or customers who must not see each other's data.
  - Covers: 1 "Which one fits?", logins_and_sessions, many_customers_in_one_system, roles_and_rights,
    keys_and_secrets (developer).
- `agent_onboarding/default/architect/skills/cache/language_models/INDEX.md`
  - Trigger: an AI that answers or decides inside the software, that should know our documents or remember
    somebody, how many mistakes are fine, or mail from strangers that it reads.
  - Covers: 1 "Which one fits?", a_language_model_inside, answers_from_your_own_documents,
    test_a_models_answers, text_from_outside, what_it_remembers, change_the_model (developer),
    tools_for_a_model (developer).
