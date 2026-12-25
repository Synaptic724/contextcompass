# TEAM_SKILLS.MD - engineer

Purpose
- Say what a developer reads for working in a team, at the start and when it's needed, while `team.enabled` in the
  config is `true`. Read it after `SKILLS.MD`, next to it.

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. That is the
  training, and about 40% of the other skills that a team adds. `skills.eager_percent` in the config sets how much. With a higher number,
  the next ones follow in the order of the on-demand team skills.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
  For a small fix, that is only the skill that the broken line comes from. A fix isn't small any
  more once a part promises something new, or others build on what you change.
- **The cache** is on-demand too, with one entry for each category. Its section, at the end, says how
  to open it. `reading.mode: full` loads no more of it than the training names.

Team baseline
- `agent_onboarding/default/engineer/skills/team_developer.md`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/engineer/skills/working/plan_against_the_design.md`
- `agent_onboarding/default/engineer/skills/working/work_in_the_shared_folder.md`
- `agent_onboarding/default/engineer/skills/working/hand_over_a_change.md`
- `agent_onboarding/default/engineer/skills/working/push_back_on_a_design.md`
- `agent_onboarding/default/engineer/skills/subjects/business_rules_and_words.md`
- `agent_onboarding/default/engineer/skills/subjects/parts_and_boundaries.md`
- `agent_onboarding/default/engineer/skills/subjects/testing.md`

Baseline training on patterns and architecture
Know what there is, so that your plan can name what the code follows, or say why a function is enough.
- `agent_onboarding/default/engineer/skills/subjects/patterns.md`
- `agent_onboarding/default/engineer/skills/cache/objects/INDEX.md`
- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`
- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_creating_objects.md`
- `agent_onboarding/default/general/skills/cache/objects/which_one_fits_adding_behavior_around_an_object.md`
- `agent_onboarding/default/engineer/skills/cache/objects/strategy.md`
- `agent_onboarding/default/engineer/skills/cache/objects/observer.md`
- `agent_onboarding/default/engineer/skills/cache/objects/factory_method.md`
- `agent_onboarding/default/engineer/skills/cache/objects/adapter.md`
- `agent_onboarding/default/engineer/skills/cache/objects/decorator.md`
- `agent_onboarding/default/engineer/skills/cache/objects/state.md`
- `agent_onboarding/default/general/skills/cache/code/which_one_fits_vertical_slices_or_layers.md`
- `agent_onboarding/default/general/skills/cache/dependencies/which_one_fits_dependencies_inside_an_application.md`
- `agent_onboarding/default/general/skills/cache/domain/which_one_fits_structuring_business_logic.md`
- `agent_onboarding/default/general/skills/cache/principles/which_one_fits_duplication_and_coupling.md`
- `agent_onboarding/default/general/skills/cache/contracts/which_one_fits_events_or_directed_requests.md`

Team baseline project documents (read every one that exists)
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_components_design_index.md`

On-demand team skills (lazy readset index)
- `agent_onboarding/default/general/skills/team/talk_with_the_owner.md`
  - Trigger: the owner writes in your chat, and it isn't the answer to a question of yours.
- `agent_onboarding/default/general/skills/team/stop_or_take_it_back.md`
  - Trigger: somebody says "stop", "wait", "undo that" or "put it back how it was".
- `agent_onboarding/default/general/skills/team/help_with_the_app.md`
  - Trigger: a question with buttons is about to come up, or the owner asks what to click, where an agent's
    window is, or how to allow something for the night.
- `agent_onboarding/default/general/skills/team/build_loop.md`
  - Trigger: you take your first turn on a design ticket in this session.
- `agent_onboarding/default/general/skills/team/pushback_loop.md`
  - Trigger: the design doesn't fit, nobody can say whether the design or the code is right, or a pushback
    ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/recovery_loop.md`
  - Trigger: work is about to touch a part without a design, or a recovery ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/release_loop.md`
  - Trigger: a release ticket gives you the turn, or the first go-live is near.
- `agent_onboarding/default/general/skills/team/incident_loop.md`
  - Trigger: something that people use is broken or does harm now, an alarm goes off, or an incident ticket
    gives you the turn.
- `agent_onboarding/default/general/skills/team/several_methods.md`
  - Trigger: a ticket names more than one method, or two skills want different things.
- `agent_onboarding/default/engineer/skills/working/let_somebody_try_it.md`
  - Trigger: people will see or use your piece and you're about to hand it over, or somebody is meant to try
    it.
- `agent_onboarding/default/engineer/skills/working/stop_or_pause_a_plan.md`
  - Trigger: the project manager stops or pauses a plan, and you have a piece of it.
- `agent_onboarding/default/engineer/skills/subjects/changing_what_exists.md`
  - Trigger: others rely on what changes, such as a file, a link, stored data or a public call. Or old code
    has few tests, or needs another shape first.
- `agent_onboarding/default/engineer/skills/subjects/contracts_between_parts.md`
  - Trigger: you're about to name or change a call that others build on, or either side of a message or a
    file between programs.
- `agent_onboarding/default/engineer/skills/subjects/data.md`
  - Trigger: a piece adds or changes stored data, or takes in a file or a message.
- `agent_onboarding/default/engineer/skills/subjects/errors_and_logs.md`
  - Trigger: you don't know what to catch, to say or to log. Or the log is full, and helps nobody.
- `agent_onboarding/default/engineer/skills/subjects/find_the_cause.md`
  - Trigger: something is wrong and nobody knows why, it happens only sometimes, or it's back.
- `agent_onboarding/default/engineer/skills/subjects/goals_that_can_be_checked.md`
  - Trigger: your piece has to keep a limit, a share or a "never", or you change a timeout, a retry count or
    a threshold.
- `agent_onboarding/default/engineer/skills/subjects/make_it_faster.md`
  - Trigger: somebody waits too long, or you're about to add a cache, an index or a bigger machine.
- `agent_onboarding/default/engineer/skills/subjects/read_a_change.md`
  - Trigger: you read another developer's change, or yours came back with a remark that you think is wrong.
- `agent_onboarding/default/engineer/skills/subjects/rules_that_must_never_break.md`
  - Trigger: something else can change the same data, a request can come twice, or you're about to write "if
    it's free, save it".
- `agent_onboarding/default/engineer/skills/subjects/security.md`
  - Trigger: a piece checks who may do what, or touches private data, money, or something from outside.
- `agent_onboarding/default/engineer/skills/subjects/structure_a_screen.md`
  - Trigger: a screen has unsaved input, slow answers or several displays, or fields that depend on each
    other.
- `agent_onboarding/default/engineer/skills/subjects/what_happens_when_it_fails.md`
  - Trigger: a piece calls something that can be slow, silent or down, you're about to send it again,
    messages can repeat, or saving has to start work in another system.
- `agent_onboarding/default/engineer/skills/subjects/when_it_breaks.md`
  - Trigger: people can't do what they were promised right now, or an incident ticket names you.
- `agent_onboarding/default/engineer/skills/subjects/work_in_the_background.md`
  - Trigger: a piece starts work that goes on by itself, a job has to survive a crash, or a job says "done"
    and items are missing.

On-demand team cache (lazy readset index)
When a ticket, a design entry, the config or the owner names a method, open its file in the cache, and not
the index. An index is for a question, and one skill from it is enough. An entry without a trigger opens
only by a name.
- `agent_onboarding/default/engineer/skills/cache/domain/INDEX.md`
  - Trigger: one word has two meanings, nobody knows where a rule belongs, or parties that decide for
    themselves take part.
  - Covers: 4 "Which one fits?", agent_oriented, domain_driven, object_oriented, responsibility_driven.
- `agent_onboarding/default/engineer/skills/cache/contracts/INDEX.md`
  - Trigger: another company's system that is new here or gets a new version, an OpenAPI file, long lists,
    old apps that still call, a package that others install, or the same step in many places.
  - Covers: 3 "Which one fits?", a_package_for_others, api_design, aspect_oriented, component_based,
    connect_to_another_system, contract_first, event_driven, service_oriented.
- `agent_onboarding/default/engineer/skills/cache/data/INDEX.md`
  - Trigger: a customer's file, an invoice or a receipt as a PDF, a box in place of a letter, odd letters in
    a name, zeros that Excel took away, an appointment next year, every Monday at nine, a second currency,
    an amount to divide, an odd cent, a new shape for data in use, a code that changed its meaning, two
    numbers that disagree, work without a connection, one report from several systems, or a person's data to
    pass on or delete.
  - Covers: 2 "Which one fits?", copies_that_meet_again, data_centered, data_modeling, data_oriented,
    deleting_personal_data, files_in_and_out, functional, invoices_as_pdf, money_and_currencies,
    numbers_that_disagree, schema_evolution, structured_analysis, times_and_time_zones.
- `agent_onboarding/default/engineer/skills/cache/people/INDEX.md`
  - Trigger: what somebody really needs, or examples that both sides agree on.
  - Covers: 1 "Which one fits?", behavior_driven, use_case_driven, user_centered.
- `agent_onboarding/default/engineer/skills/cache/risk/INDEX.md`
  - Trigger: a photo or a file that people upload, a package without a license, code, a font or a picture
    from a page, an unknown that could rule the design out, an attacker, a proof that has to hold for every
    case, or generated files.
  - Covers: 3 "Which one fits?", attribute_driven, constraint_based, files_from_strangers,
    formal_specification, licenses_of_free_code, model_driven, risk_driven, threat_modelling.
- `agent_onboarding/default/engineer/skills/cache/construction/INDEX.md`
  - Trigger: writing the test first, a rule that holds for every input, a faster version that has to do the
    same, or an interface held against its description.
  - Covers: 1 "Which one fits?", pattern_language, test_driven, tests_that_make_up_cases.
- `agent_onboarding/default/engineer/skills/cache/deployment/INDEX.md`
  - Trigger: one program or several, one for each customer, or what runs it and what that costs.
  - Covers: 3 "Which one fits?", micro_frontends, microservices, modular_monolith, serverless.
- `agent_onboarding/default/engineer/skills/cache/code/INDEX.md`
  - Trigger: folders by feature or by layer.
  - Covers: 1 "Which one fits?", layered, vertical_slices.
- `agent_onboarding/default/engineer/skills/cache/dependencies/INDEX.md`
  - Trigger: changing a supplier, a framework or a database later.
  - Covers: 1 "Which one fits?", clean, hexagonal, onion.
- `agent_onboarding/default/engineer/skills/cache/communication/INDEX.md`
  - Trigger: a call or an event.
  - Covers: 1 "Which one fits?", event_driven_architecture.
- `agent_onboarding/default/engineer/skills/cache/processing/INDEX.md`
  - Trigger: an import, an export or another job in several steps.
  - Covers: 1 "Which one fits?", pipes_and_filters.
- `agent_onboarding/default/engineer/skills/cache/extension/INDEX.md`
  - Trigger: plugins, or different settings for each customer.
  - Covers: 1 "Which one fits?", microkernel.
- `agent_onboarding/default/engineer/skills/cache/judging/INDEX.md`
  - Trigger: a review of the design, from inside or outside, a check on imports, or a new check that old
    code fails.
  - Covers: 2 "Which one fits?", conformance, evolutionary_architecture.
- `agent_onboarding/default/engineer/skills/cache/describing/INDEX.md`
  - Trigger: C4, UML, an ADR, a table of states, or code whose structure nobody has named.
  - Covers: 3 "Which one fits?", state_machines.
- `agent_onboarding/default/engineer/skills/cache/storage/INDEX.md`
  - Trigger: who changed what and when, which database, a cache, an old price that still shows, a deadlock,
    "database is locked", a box to search in, or a report that needs data in another form.
  - Covers: 4 "Which one fits?", active_record, audit_log, cqrs, data_mapper, domain_model, event_sourcing,
    functional_core, identity_map, lazy_load, repository, search_box, service_layer, stored_answers,
    table_module, transaction_script, two_changes_at_once, unit_of_work.
- `agent_onboarding/default/engineer/skills/cache/failure/INDEX.md`
  - Trigger: a slow or silent supplier, a webhook, a mail to send, mail in the spam folder or that comes
    back, a request that came twice, half a result, or a queue that only grows.
  - Covers: bulkheads, choreographed_sagas, circuit_breakers, commands_documents_events, dead_letters,
    endpoints, idempotency_keys, load_shedding, mail_that_arrives, messages_and_channels,
    orchestrated_sagas, publish_and_subscribe, rate_limiting, request_and_reply, retries, routing, timeouts,
    transactional_outbox, transformation, watching_and_changing.
- `agent_onboarding/default/engineer/skills/cache/concurrency/INDEX.md`
  - Trigger: calls that overlap, threads that share a value, a step with two locks, a hang between threads,
    testing threads, "no GIL" or `3.14t`, or work that has to stop.
  - Covers: 1 "Which one fits?", bounded_queues, cancellation_and_timeouts, python_without_the_gil,
    several_locks, shared_state_in_threads, task_scopes, test_threaded_code.
- `agent_onboarding/default/engineer/skills/cache/screens/INDEX.md`
  - Trigger: lost input, displays that disagree, React, Vue, Svelte or Angular, something that runs twice, a
    color or a distance, dark mode, "1 items", a translation, an old browser or a weak line, a page that
    works without a mouse, or a manual, a help page or a sheet next to the till.
  - Covers: 1 "Which one fits?", a_manual_that_gets_used, built_from_components, how_it_looks,
    in_somebodys_browser, mvc, mvp, mvvm, several_languages, usable_by_everybody.
- `agent_onboarding/default/engineer/skills/cache/principles/INDEX.md`
  - Trigger: copied code, a class with several jobs, or more structure than it needs.
  - Covers: 1 "Which one fits?", grasp, information_hiding, refactoring, solid.
- `agent_onboarding/default/engineer/skills/cache/agile/INDEX.md`
  - Covers: kanban, scrum, shape_up, xp.
- `agent_onboarding/default/engineer/skills/cache/phased/INDEX.md`
  - Covers: hybrid, v_model, waterfall.
- `agent_onboarding/default/engineer/skills/cache/practices/INDEX.md`
  - Trigger: a broken build, "it builds on my machine only", a Dockerfile, files that are gone since a
    restart, a flag, work that lands in steps, a refused push, a hook that stops you, a pull request, two
    agents' changes mixed, getting a version to people, who agrees to it, a library to update, a script run
    by hand, somewhere to try things, live data for a test, or two agents in one database.
  - Covers: 5 "Which one fits?", a_place_to_try_it, ci_cd, git_in_one_folder, release, scripts_run_by_hand,
    secure_development, the_same_everywhere, trunk_based, update_a_library.
- `agent_onboarding/default/engineer/skills/cache/running/INDEX.md`
  - Trigger: the first go-live, a customer's request, handing it over, a backup, an alarm, a certificate or
    a token with a last day, a version without support, calls that cost money, an agent at night, or
    something that has to go.
  - Covers: a_bill_that_grows, agents_outside_a_session, hand_it_over, monitoring, open_for_the_first_time,
    recovery, requests, sre, switch_off, what_runs_out.
- `agent_onboarding/default/engineer/skills/cache/incidents/INDEX.md`
  - Trigger: wrong data to put right, somebody who got in, could get in or saw what they shouldn't, a fault
    that keeps coming back, or whether the code or the design has to change.
  - Covers: 1 "Which one fits?", repair_wrong_data, security_incident.
- `agent_onboarding/default/engineer/skills/cache/promises/INDEX.md`
  - Trigger: a customer asks what is protected, and you have to show it.
  - Covers: a_customers_security_questions.
- `agent_onboarding/default/engineer/skills/cache/existing/INDEX.md`
  - Trigger: a rewrite, an old system that nobody dares to touch, a product that does the same, which
    language or framework to take, or something new that everybody talks about.
  - Covers: 3 "Which one fits?".
- `agent_onboarding/default/engineer/skills/cache/access/INDEX.md`
  - Trigger: a login, a session, "Sign in with Google", a key that the program needs or that may have
    leaked, an admin check, a list that shows too much, or one customer who sees another's data.
  - Covers: 1 "Which one fits?", keys_and_secrets, logins_and_sessions, many_customers_in_one_system,
    roles_and_rights.
- `agent_onboarding/default/engineer/skills/cache/language_models/INDEX.md`
  - Trigger: a call to an AI model, an answer that's cut short or wrong, a new prompt, a function that it
    may call, MCP, our own documents, a prompt that's too long, text from strangers, or a model that gets
    retired.
  - Covers: 1 "Which one fits?", a_language_model_inside, answers_from_your_own_documents, change_the_model,
    test_a_models_answers, text_from_outside, tools_for_a_model, what_it_remembers.
- `agent_onboarding/default/engineer/skills/cache/slow_or_stuck/INDEX.md`
  - Trigger: a slow query, an index that isn't used, a program that hangs, memory that grows, or nobody
    knows where the time goes.
  - Covers: a_process_that_hangs, memory_that_grows, slow_queries, where_the_time_goes.
