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
  to open it. `reading.mode: full` never loads it.

Team baseline
- `team_onboarding/default/software_development/engineer/team_developer.md`
- `team_onboarding/default/software_development/general/team/team_rules.md`
- `team_onboarding/default/software_development/general/team/documents.md`
- `team_onboarding/default/software_development/engineer/working/plan_against_the_design.md`
- `team_onboarding/default/software_development/engineer/working/work_in_the_shared_folder.md`
- `team_onboarding/default/software_development/engineer/working/hand_over_a_change.md`
- `team_onboarding/default/software_development/engineer/working/push_back_on_a_design.md`
- `team_onboarding/default/software_development/engineer/subjects/business_rules_and_words.md`
- `team_onboarding/default/software_development/engineer/subjects/parts_and_boundaries.md`
- `team_onboarding/default/software_development/engineer/subjects/testing.md`

Baseline training on patterns and architecture
Know what there is, so that your plan can name what the code follows, or say why a function is enough. The
pages that compare the choices are in the cache, and open when a plan has to choose.
- `agent_onboarding/default/architect/skills/subjects/map_of_methods.md`
- `team_onboarding/default/software_development/engineer/subjects/patterns.md`
- `team_onboarding/default/software_development/engineer/subjects/who_owns_and_cleans_up.md`

Team baseline project documents (read every one that exists)
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_components_design_index.md`

On-demand team skills (lazy readset index)
- `team_onboarding/default/software_development/general/team/talk_with_the_owner.md`
  - Trigger: the owner writes in your chat, and it isn't the answer to a question of yours.
- `team_onboarding/default/software_development/general/team/stop_or_take_it_back.md`
  - Trigger: somebody says "stop", "wait", "undo that" or "put it back how it was".
- `team_onboarding/default/software_development/general/team/help_with_the_app.md`
  - Trigger: a question with buttons is about to come up, or the owner asks what to click, where an agent's
    window is, or how to allow something for the night.
- `team_onboarding/default/software_development/general/team/build_loop.md`
  - Trigger: you take your first turn on a design ticket in this session.
- `team_onboarding/default/software_development/general/team/pushback_loop.md`
  - Trigger: the design doesn't fit, nobody can say whether the design or the code is right, or a pushback
    ticket gives you the turn.
- `team_onboarding/default/software_development/general/team/recovery_loop.md`
  - Trigger: work is about to touch a part without a design, or a recovery ticket gives you the turn.
- `team_onboarding/default/software_development/general/team/release_loop.md`
  - Trigger: a release ticket gives you the turn, or the first go-live is near.
- `team_onboarding/default/software_development/general/team/incident_loop.md`
  - Trigger: something that people use is broken or does harm now, an alarm goes off, or an incident ticket
    gives you the turn.
- `agent_onboarding/default/architect/skills/subjects/several_methods.md`
  - Trigger: a ticket names more than one method, or two skills want different things.
- `team_onboarding/default/software_development/architect/subjects/several_methods.md`
  - Trigger: the same. It says which page each role opens.
- `team_onboarding/default/software_development/engineer/working/let_somebody_try_it.md`
  - Trigger: people will see or use your piece and you're about to hand it over, or somebody is meant to try
    it.
- `team_onboarding/default/software_development/engineer/working/stop_or_pause_a_plan.md`
  - Trigger: the project manager stops or pauses a plan, and you have a piece of it.
- `team_onboarding/default/software_development/engineer/subjects/changing_what_exists.md`
  - Trigger: others rely on what changes, such as a file, a link, stored data or a public call. Or old code
    has few tests, or needs another shape first.
- `team_onboarding/default/software_development/engineer/subjects/contracts_between_parts.md`
  - Trigger: you're about to name or change a call that others build on, or either side of a message or a
    file between programs.
- `team_onboarding/default/software_development/engineer/subjects/data.md`
  - Trigger: a piece adds or changes stored data, or takes in a file or a message.
- `team_onboarding/default/software_development/engineer/subjects/errors_and_logs.md`
  - Trigger: you don't know what to catch, to say or to log. Or the log is full, and helps nobody.
- `team_onboarding/default/software_development/engineer/subjects/find_the_cause.md`
  - Trigger: something is wrong and nobody knows why, it happens only sometimes, or it's back.
- `team_onboarding/default/software_development/engineer/subjects/goals_that_can_be_checked.md`
  - Trigger: your piece has to keep a limit, a share or a "never", or you change a timeout, a retry count or
    a threshold.
- `team_onboarding/default/software_development/engineer/subjects/make_it_faster.md`
  - Trigger: somebody waits too long, or you're about to add a cache, an index or a bigger machine.
- `team_onboarding/default/software_development/engineer/subjects/read_a_change.md`
  - Trigger: you read another developer's change, or yours came back with a remark that you think is wrong.
- `team_onboarding/default/software_development/engineer/subjects/rules_that_must_never_break.md`
  - Trigger: something else can change the same data, a request can come twice, or you're about to write "if
    it's free, save it".
- `team_onboarding/default/software_development/engineer/subjects/security.md`
  - Trigger: a piece checks who may do what, or touches private data, money, or something from outside.
- `team_onboarding/default/software_development/engineer/subjects/structure_a_screen.md`
  - Trigger: a screen has unsaved input, slow answers or several displays, or fields that depend on each
    other.
- `team_onboarding/default/software_development/engineer/subjects/what_happens_when_it_fails.md`
  - Trigger: a piece calls something that can be slow, silent or down, you're about to send it again,
    messages can repeat, or saving has to start work in another system.
- `team_onboarding/default/software_development/engineer/subjects/when_it_breaks.md`
  - Trigger: people can't do what they were promised right now, or an incident ticket names you.
- `team_onboarding/default/software_development/engineer/subjects/work_in_the_background.md`
  - Trigger: a piece starts work that goes on by itself, a job has to survive a crash, or a job says "done"
    and items are missing.

On-demand team cache (lazy readset index)
When a ticket, a design entry, the config or the owner names a method, open its file in the cache, and not
the index. An index is for a question, and one skill from it is enough. An entry without a trigger opens
only by a name.
- `team_onboarding/default/software_development/engineer/cache/domain/INDEX.md`
  - Trigger: one word has two meanings, nobody knows where a rule belongs, or parties that decide for
    themselves take part.
  - Covers: 4 "Which one fits?", agent_oriented, domain_driven, object_oriented, responsibility_driven.
- `team_onboarding/default/software_development/engineer/cache/contracts/INDEX.md`
  - Trigger: another company's system that is new here or gets a new version, an OpenAPI file, long lists,
    old apps that still call, a package that others install, or the same step in many places.
  - Covers: 3 "Which one fits?", a_package_for_others, api_design, aspect_oriented, component_based,
    connect_to_another_system, contract_first, event_driven, service_oriented.
- `team_onboarding/default/software_development/engineer/cache/data/INDEX.md`
  - Trigger: a customer's file, an invoice or a receipt as a PDF, a box in place of a letter, odd letters in
    a name, zeros that Excel took away, an appointment next year, every Monday at nine, a second currency,
    an amount to divide, an odd cent, a new shape for data in use, a code that changed its meaning, two
    numbers that disagree, work without a connection, one report from several systems, or a person's data to
    pass on or delete.
  - Covers: 2 "Which one fits?", copies_that_meet_again, data_centered, data_modeling, data_oriented,
    deleting_personal_data, files_in_and_out, functional, invoices_as_pdf, money_and_currencies,
    numbers_that_disagree, schema_evolution, structured_analysis, times_and_time_zones.
- `team_onboarding/default/software_development/engineer/cache/people/INDEX.md`
  - Trigger: what somebody really needs, or examples that both sides agree on.
  - Covers: 1 "Which one fits?", behavior_driven, use_case_driven, user_centered.
- `team_onboarding/default/software_development/engineer/cache/risk/INDEX.md`
  - Trigger: a photo or a file that people upload, a package without a license, code, a font or a picture
    from a page, an unknown that could rule the design out, an attacker, a proof that has to hold for every
    case, or generated files.
  - Covers: 3 "Which one fits?", attribute_driven, constraint_based, files_from_strangers,
    formal_specification, licenses_of_free_code, model_driven, risk_driven, threat_modelling.
- `team_onboarding/default/software_development/engineer/cache/construction/INDEX.md`
  - Trigger: writing the test first, a rule that holds for every input, a faster version that has to do the
    same, or an interface held against its description.
  - Covers: 1 "Which one fits?", pattern_language, test_driven, tests_that_make_up_cases.
- `team_onboarding/default/software_development/engineer/cache/deployment/INDEX.md`
  - Trigger: one program or several, one for each customer, or what runs it and what that costs.
  - Covers: 3 "Which one fits?", micro_frontends, microservices, modular_monolith, serverless.
- `team_onboarding/default/software_development/engineer/cache/code/INDEX.md`
  - Trigger: folders by feature or by layer.
  - Covers: 1 "Which one fits?", layered, vertical_slices.
- `team_onboarding/default/software_development/engineer/cache/dependencies/INDEX.md`
  - Trigger: changing a supplier, a framework or a database later.
  - Covers: 1 "Which one fits?", clean, hexagonal, onion.
- `team_onboarding/default/software_development/engineer/cache/communication/INDEX.md`
  - Trigger: a call or an event.
  - Covers: 1 "Which one fits?", event_driven_architecture.
- `team_onboarding/default/software_development/engineer/cache/processing/INDEX.md`
  - Trigger: an import, an export or another job in several steps.
  - Covers: 1 "Which one fits?", pipes_and_filters.
- `team_onboarding/default/software_development/engineer/cache/extension/INDEX.md`
  - Trigger: plugins, or different settings for each customer.
  - Covers: 1 "Which one fits?", microkernel.
- `team_onboarding/default/software_development/engineer/cache/judging/INDEX.md`
  - Trigger: a review of the design, from inside or outside, a check on imports, or a new check that old
    code fails.
  - Covers: 2 "Which one fits?", conformance, evolutionary_architecture.
- `team_onboarding/default/software_development/engineer/cache/describing/INDEX.md`
  - Trigger: C4, UML, an ADR, a table of states, or code whose structure nobody has named.
  - Covers: 3 "Which one fits?", state_machines.
- `team_onboarding/default/software_development/engineer/cache/objects/INDEX.md`
  - Trigger: several ways of doing or creating one thing, or something added around an object.
  - Covers: 3 "Which one fits?", abstract_factory, adapter, bridge, builder, chain_of_responsibility,
    command, composite, decorator, facade, factory_method, flyweight, interpreter, iterator, mediator,
    memento, observer, prototype, proxy, singleton, state, strategy, template_method, visitor.
- `team_onboarding/default/software_development/engineer/cache/storage/INDEX.md`
  - Trigger: who changed what and when, which database, a cache, an old price that still shows, a deadlock,
    "database is locked", a box to search in, or a report that needs data in another form.
  - Covers: 4 "Which one fits?", active_record, audit_log, cqrs, data_mapper, domain_model, event_sourcing,
    functional_core, identity_map, lazy_load, repository, search_box, service_layer, stored_answers,
    table_module, transaction_script, two_changes_at_once, unit_of_work.
- `team_onboarding/default/software_development/engineer/cache/failure/INDEX.md`
  - Trigger: a slow or silent supplier, a webhook, a mail to send, mail in the spam folder or that comes
    back, a request that came twice, half a result, or a queue that only grows.
  - Covers: bulkheads, choreographed_sagas, circuit_breakers, commands_documents_events, dead_letters,
    endpoints, idempotency_keys, load_shedding, mail_that_arrives, messages_and_channels,
    orchestrated_sagas, publish_and_subscribe, rate_limiting, request_and_reply, retries, routing, timeouts,
    transactional_outbox, transformation, watching_and_changing.
- `team_onboarding/default/software_development/engineer/cache/concurrency/INDEX.md`
  - Trigger: calls that overlap, threads that share a value, a step with two locks, a hang between threads,
    testing threads, "no GIL" or `3.14t`, or work that has to stop.
  - Covers: 1 "Which one fits?", bounded_queues, cancellation_and_timeouts, python_without_the_gil,
    several_locks, shared_state_in_threads, task_scopes, test_threaded_code.
- `team_onboarding/default/software_development/engineer/cache/screens/INDEX.md`
  - Trigger: lost input, displays that disagree, React, Vue, Svelte or Angular, something that runs twice, a
    color or a distance, dark mode, "1 items", a translation, an old browser or a weak line, a page that
    works without a mouse, or a manual, a help page or a sheet next to the till.
  - Covers: 1 "Which one fits?", a_manual_that_gets_used, built_from_components, how_it_looks,
    in_somebodys_browser, mvc, mvp, mvvm, several_languages, usable_by_everybody.
- `team_onboarding/default/software_development/engineer/cache/principles/INDEX.md`
  - Trigger: copied code, a class with several jobs, or more structure than it needs.
  - Covers: 1 "Which one fits?", grasp, information_hiding, refactoring, solid.
- `team_onboarding/default/software_development/engineer/cache/agile/INDEX.md`
  - Covers: kanban, scrum, shape_up, xp.
- `team_onboarding/default/software_development/engineer/cache/phased/INDEX.md`
  - Covers: hybrid, v_model, waterfall.
- `team_onboarding/default/software_development/engineer/cache/practices/INDEX.md`
  - Trigger: a broken build, "it builds on my machine only", a Dockerfile, files that are gone since a
    restart, a flag, work that lands in steps, a refused push, a hook that stops you, a pull request, two
    agents' changes mixed, getting a version to people, who agrees to it, a library to update, a script run
    by hand, somewhere to try things, live data for a test, or two agents in one database.
  - Covers: 5 "Which one fits?", a_place_to_try_it, ci_cd, git_in_one_folder, release, scripts_run_by_hand,
    secure_development, the_same_everywhere, trunk_based, update_a_library.
- `team_onboarding/default/software_development/engineer/cache/running/INDEX.md`
  - Trigger: the first go-live, a customer's request, handing it over, a backup, an alarm, a certificate or
    a token with a last day, a version without support, calls that cost money, an agent at night, or
    something that has to go.
  - Covers: a_bill_that_grows, agents_outside_a_session, hand_it_over, monitoring, open_for_the_first_time,
    recovery, requests, sre, switch_off, what_runs_out.
- `team_onboarding/default/software_development/engineer/cache/incidents/INDEX.md`
  - Trigger: wrong data to put right, somebody who got in, could get in or saw what they shouldn't, a fault
    that keeps coming back, or whether the code or the design has to change.
  - Covers: 1 "Which one fits?", repair_wrong_data, security_incident.
- `team_onboarding/default/software_development/engineer/cache/promises/INDEX.md`
  - Trigger: a customer asks what is protected, and you have to show it.
  - Covers: a_customers_security_questions.
- `team_onboarding/default/software_development/engineer/cache/existing/INDEX.md`
  - Trigger: a rewrite, an old system that nobody dares to touch, a product that does the same, which
    language or framework to take, or something new that everybody talks about.
  - Covers: 3 "Which one fits?".
- `team_onboarding/default/software_development/engineer/cache/access/INDEX.md`
  - Trigger: a login, a session, "Sign in with Google", a key that the program needs or that may have
    leaked, an admin check, a list that shows too much, or one customer who sees another's data.
  - Covers: 1 "Which one fits?", keys_and_secrets, logins_and_sessions, many_customers_in_one_system,
    roles_and_rights.
- `team_onboarding/default/software_development/engineer/cache/language_models/INDEX.md`
  - Trigger: a call to an AI model, an answer that's cut short or wrong, a new prompt, a function that it
    may call, MCP, our own documents, a prompt that's too long, text from strangers, or a model that gets
    retired.
  - Covers: 1 "Which one fits?", a_language_model_inside, answers_from_your_own_documents, change_the_model,
    test_a_models_answers, text_from_outside, tools_for_a_model, what_it_remembers.
- `team_onboarding/default/software_development/engineer/cache/slow_or_stuck/INDEX.md`
  - Trigger: a slow query, an index that isn't used, a program that hangs, memory that grows, or nobody
    knows where the time goes.
  - Covers: a_process_that_hangs, memory_that_grows, slow_queries, where_the_time_goes.
