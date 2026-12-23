# SKILLS.MD - architect

Purpose
- Say what the `architect` role reads at the start, and what it opens when it's needed.
- This role is for designing with the owner, and saying what a design means.

Inheritance
- `INHERITS_SKILLS_FROM: agent_onboarding/default/general/SKILLS.MD`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. That is about 40% of this
  role's own skills. `skills.eager_percent` in the config sets how much. With a higher number, the
  next ones follow in the order of the on-demand section.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
- **The cache** is on-demand too, with one entry for each category. Open its `INDEX.md`, and then one
  skill, not all of them. `reading.mode: full` never loads the cache.
- The role also inherits every baseline section of `general`.
- You MUST NOT claim that a skill was read unless it was actually read.

Required baseline skills
- `agent_onboarding/default/architect/AGENTS.MD`
- `agent_onboarding/default/architect/WORKFLOWS.MD`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/architect/skills/working/hold_the_design_conversation.md`
- `agent_onboarding/default/architect/skills/working/write_a_design_entry.md`
- `agent_onboarding/default/architect/skills/working/check_a_plan.md`
- `agent_onboarding/default/architect/skills/working/answer_a_pushback.md`
- `agent_onboarding/default/architect/skills/subjects/business_rules_and_words.md`
- `agent_onboarding/default/architect/skills/subjects/parts_and_boundaries.md`
- `agent_onboarding/default/architect/skills/subjects/rules_that_must_never_break.md`
- `agent_onboarding/default/architect/skills/subjects/what_happens_when_it_fails.md`
- `agent_onboarding/default/architect/skills/subjects/choose_an_approach.md`
- `agent_onboarding/default/architect/skills/subjects/choose_a_structure.md`

Baseline project documents (read every one that exists)
- `system_docs/design/hld.md`
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_architecture_design_index.md`
- `system_docs/design/tests_components_design_index.md`

On-demand skills (lazy readset index)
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
- `agent_onboarding/default/general/skills/team/settings.md`
  - Covers: what the `team`, `design` and `dev_cycle` settings allow, the names in them, and which ones
    clash.
  - Trigger: you are about to offer something more than the plain way, a ticket names something that the
    config doesn't allow, or two settings seem to clash.
- `agent_onboarding/default/architect/skills/working/look_for_an_earlier_design.md`
  - Covers: Find what was already decided, so that nobody designs or argues about it twice.
  - Trigger: A design or a recovery begins, before the first question to the owner.
- `agent_onboarding/default/architect/skills/working/recover_a_design.md`
  - Covers: Work out what existing code promises, and let the owner say which of it was meant.
  - Trigger: Work is about to touch a part that has no design, and `design.required_before_code` asks for
    one. Also when the owner wants one.
- `agent_onboarding/default/architect/skills/working/write_the_hld_or_an_sdd.md`
  - Covers: Write a design down so clearly that the owner could find a mistake in it.
  - Trigger: The purpose, the goals and the main parts are clear enough to write down.
- `agent_onboarding/default/architect/skills/subjects/changing_what_exists.md`
  - Covers: Take a running system to its new form in steps that each leave it working, and know until when
    you can go back.
  - Trigger: An existing system changes direction, or someone else relies on what changes; or a store, a
    supplier or a part gets replaced, or a part moves out to run on its own; or a stored field, message,
    file, link or public call changes its shape or its meaning; or the code already breaks the rules that
    the design is about to set.
- `agent_onboarding/default/architect/skills/subjects/contracts_between_parts.md`
  - Covers: Settle what two parts can count on from each other, also after a refusal, a repeat or silence.
  - Trigger: One part needs another part or system to decide, do or know something, and the two don't ship
    together; or you have to choose between a call, a saved job, an event and shared data; or the design
    says "notifies" or "syncs", but not what happens when no reply comes; or somebody wants to change an
    answer that others read, or replace the part that gives it.
- `agent_onboarding/default/architect/skills/subjects/data.md`
  - Covers: Decide what the software has to remember, what each thing is, and what must always be true of
    it, before anybody shapes a table.
  - Trigger: The design stores data that is large, long-lived, sensitive or audited, or that several
    programs use; or something has to be deleted one day, by law or because somebody asks; or several parts,
    reports or imports use the same facts, or one word such as "active" already means two things; or
    somebody will ask about the past: what was true then, what the software believed then, who changed it;
    or a known change would alter a key, a limit or a meaning, such as a second site.
- `agent_onboarding/default/architect/skills/subjects/draw_the_views_that_matter.md`
  - Covers: Pick the few pictures and tables that would show a costly mistake, and leave out the rest.
  - Trigger: A sentence or a table can't answer a reader's question, or a picture raises more questions than
    it answers; or readers disagree about what's inside the system, what runs on its own, or where a change
    belongs; or a promise depends on the order of events, or on what fails together; or somebody has to
    check who may see which data.
- `agent_onboarding/default/architect/skills/subjects/find_out_what_people_need.md`
  - Covers: Learn what people are trying to get done and where it goes wrong today, before anybody talks
    about features.
  - Trigger: A design starts, and you're about to ask the owner which features to build; or you're about to
    write "users want", and nobody has seen it or said it; or people agree on a feature, but not on what it
    would improve; or something passes its checks, and people still can't get their work done with it.
- `agent_onboarding/default/architect/skills/subjects/goals_that_can_be_checked.md`
  - Covers: Turn words like "fast" and "reliable" into goals that can fail, that the owner agreed to, and
    that rule options out.
  - Trigger: You're working out how good is good enough, and you hear "fast", "reliable" or "secure"; or
    you're about to write a number that nobody has agreed to; or two goals pull against each other, such as
    logging every read and answering fast; or something must never go wrong; or an incident showed a case
    that no goal covered.
- `agent_onboarding/default/architect/skills/subjects/patterns.md`
  - Covers: Choose a pattern only for a promise the plain way can't keep, and say what it costs from then
    on.
  - Trigger: Something has a status, a history, readers with needs of their own or steps that can fail
    apart, and a field, a function or one save won't do; or the owner asks for "the history". Often a log is
    enough; or a plan names a pattern, and you have to see which promise it could break.
- `agent_onboarding/default/architect/skills/subjects/record_a_decision.md`
  - Covers: Keep the reasons that a later reader needs, so that nobody undoes a choice blindly, or follows
    one that has been replaced.
  - Trigger: Something was chosen, refused or put off, and others will build on it; or a new choice takes
    over from an old one, for everything or for some cases; or the code does something that a decision rules
    out; or the same question about a reason keeps coming back.
- `agent_onboarding/default/architect/skills/subjects/security.md`
  - Covers: Find what's exposed and who could be harmed, and write each protection as a promise that can be
    checked.
  - Trigger: Data or control passes to somebody else in a new way, such as a login or a payment provider; or
    a new system has a login, money or private data. Then open this early; or a change touches a role, an
    outside company, a private field, what data is used for, or what happens on a failure; or an action
    would be hard to undo if the wrong person did it.
- `agent_onboarding/default/architect/skills/subjects/test_a_design.md`
  - Covers: Find the goals that break when something fails, and the decisions that nobody made, while both
    are still cheap to fix.
  - Trigger: You're about to ask the owner to agree to a design, or to a change that's hard to undo; or one
    choice helps one goal and may hurt another; or nobody but you has checked your design.
- `agent_onboarding/default/architect/skills/subjects/testing.md`
  - Covers: Say for every promise how someone will see that it holds, and which wrong version the test would
    catch.
  - Trigger: You write a promise in the design and have to say how it will be proven; or you check the tests
    in a developer's plan; or two people who know the work give different answers to the same case, and both
    sound right; or a developer says that a promise can't be tested, or that the design can't tell two cases
    apart.
- `agent_onboarding/default/architect/skills/subjects/work_in_the_background.md`
  - Covers: Choose the smallest way to run work that waits, takes long or runs on a schedule, and always
    know what is still owed.
  - Trigger: Work waits, runs on a schedule or outlasts the caller, and something is still owed when it
    fails; or a job gets another step, calls an outside system, or has to go on from half a result; or a
    plan adds a queue, a worker, a workflow engine or overlapping calls; or after a failed run, nobody can
    say what is still owed.

On-demand cache (lazy readset index)
- `agent_onboarding/default/architect/skills/cache/domain/INDEX.md`
  - Covers: Which words, rules and responsibilities belong together. 4 "Which one fits?" skills and 4 on
    single methods, styles or patterns.
  - Trigger: a question about this comes up, such as one word with two meanings, or where a rule belongs; or
    a ticket or a design entry names one of these: `agent_oriented`, `domain_driven`, `object_oriented`,
    `responsibility_driven`. Or the config does, and the conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/contracts/INDEX.md`
  - Covers: What the other side may count on. 3 "Which one fits?" skills and 6 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as an OpenAPI file, long lists, or old apps that still
    call; or a ticket or a design entry names one of these: `api_design`, `aspect_oriented`,
    `component_based`, `contract_first`, `event_driven`, `service_oriented`. Or the config does, and the
    conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/data/INDEX.md`
  - Covers: Which form keeps the result right, and how it may change. 1 "Which one fits?" skill and 6 on
    single methods, styles or patterns.
  - Trigger: a question about this comes up, such as rounding, currencies, or a new column in a table that
    is in use; or a ticket or a design entry names one of these: `data_centered`, `data_modeling`,
    `data_oriented`, `functional`, `schema_evolution`, `structured_analysis`. Or the config does, and the
    conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/people/INDEX.md`
  - Covers: Whose outcome changes, and how anyone will know. 1 "Which one fits?" skill and 3 on single
    methods, styles or patterns.
  - Trigger: a question about this comes up, such as what somebody really needs, or examples that both sides
    agree on; or a ticket or a design entry names one of these: `behavior_driven`, `use_case_driven`,
    `user_centered`. Or the config does, and the conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/risk/INDEX.md`
  - Covers: Which claim has to hold, and which doubt has to be settled next. 3 "Which one fits?" skills and
    6 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as STRIDE, an attack tree, an unknown that could rule the
    design out, or a file that says it's generated; or a ticket or a design entry names one of these:
    `attribute_driven`, `constraint_based`, `formal_specification`, `model_driven`, `risk_driven`,
    `threat_modelling`. Or the config does, and the conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/construction/INDEX.md`
  - Covers: Which small step should shape the design next. 1 "Which one fits?" skill and 2 on single
    methods, styles or patterns.
  - Trigger: a question about this comes up, such as writing the test before the code; or a ticket or a
    design entry names one of these: `pattern_language`, `test_driven`. Or the config does, and the
    conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/deployment/INDEX.md`
  - Covers: What gets released, and what runs it. 1 "Which one fits?" skill and 4 on single methods, styles
    or patterns.
  - Trigger: a question about this comes up, such as one program or several; or a ticket or a design entry
    names one of these: `micro_frontends`, `microservices`, `modular_monolith`, `serverless`. Or the config
    does, and the conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/code/INDEX.md`
  - Covers: Where a feature's code lives. 1 "Which one fits?" skill and 2 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as folders by feature or by layer; or a ticket or a design
    entry names one of these: `layered`, `vertical_slices`. Or the config does, and the conversation has
    reached that question.
- `agent_onboarding/default/architect/skills/cache/dependencies/INDEX.md`
  - Covers: What the business rules may depend on. 1 "Which one fits?" skill and 3 on single methods, styles
    or patterns.
  - Trigger: a question about this comes up, such as changing a supplier, a framework or a database later;
    or a ticket or a design entry names one of these: `clean`, `hexagonal`, `onion`. Or the config does, and
    the conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/communication/INDEX.md`
  - Covers: How the parts tell each other things. 1 "Which one fits?" skill and 1 on one method, style or
    pattern.
  - Trigger: a question about this comes up, such as a call or an event; or a ticket or a design entry names
    `event_driven_architecture`. Or the config does, and the conversation has reached that question.
- `agent_onboarding/default/architect/skills/cache/processing/INDEX.md`
  - Covers: How work in steps is divided. 1 "Which one fits?" skill and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as a nightly import, or a job in several steps; or a
    ticket or a design entry names `pipes_and_filters`. Or the config does, and the conversation has reached
    that question.
- `agent_onboarding/default/architect/skills/cache/extension/INDEX.md`
  - Covers: Who supplies the extras. 1 "Which one fits?" skill and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as plugins, or different settings for each customer; or a
    ticket or a design entry names `microkernel`. Or the config does, and the conversation has reached that
    question.
- `agent_onboarding/default/architect/skills/cache/judging/INDEX.md`
  - Covers: Whether a design is good enough, and whether the code still follows it. 2 "Which one fits?"
    skills and 4 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as a review of the design, or a check on imports; or a
    ticket or a design entry names one of these: `atam`, `conformance`, `evolutionary_architecture`,
    `quality_scenarios`.
- `agent_onboarding/default/architect/skills/cache/describing/INDEX.md`
  - Covers: How to write a design down. 2 "Which one fits?" skills and 6 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as C4, UML, an ADR, or a table of states; or a ticket or a
    design entry names one of these: `architecture_description`, `c4`, `decision_records`,
    `design_models_and_patches`, `state_machines`, `structural_and_behavioral_views`.
- `agent_onboarding/default/architect/skills/cache/objects/INDEX.md`
  - Covers: How objects are created, joined and varied. 3 "Which one fits?" skills and 3 on single methods,
    styles or patterns.
  - Trigger: a question about this comes up, such as several ways of doing one thing; or a ticket or a
    design entry names one of these: `behavioral`, `creational`, `structural`; or the owner or a plan names
    one that only the developer has: `abstract_factory`, `adapter`, `bridge`, `builder`,
    `chain_of_responsibility`, `command`, `composite`, `decorator`, `facade`, `factory_method`, `flyweight`,
    `interpreter`, `iterator`, `mediator`, `memento`, `observer`, `prototype`, `proxy`, `singleton`,
    `state`, `strategy`, `template_method`, `visitor`.
- `agent_onboarding/default/architect/skills/cache/storage/INDEX.md`
  - Covers: Where rules live, and how data is saved and read. 3 "Which one fits?" skills and 4 on single
    methods, styles or patterns.
  - Trigger: a question about this comes up, such as who changed what and when, or a report that needs data
    in another form; or a ticket or a design entry names one of these: `cqrs`, `enterprise`,
    `event_sourcing`, `functional_core`; or the owner or a plan names one that only the developer has:
    `active_record`, `audit_log`, `data_mapper`, `domain_model`, `identity_map`, `lazy_load`, `repository`,
    `service_layer`, `table_module`, `transaction_script`, `unit_of_work`.
- `agent_onboarding/default/architect/skills/cache/failure/INDEX.md`
  - Covers: What happens when something is slow, silent or down. 2 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as a supplier that is slow or silent, a request that came
    twice, or half a result; or a ticket or a design entry names one of these: `integration`, `resilience`;
    or the owner or a plan names one that only the developer has: `bulkheads`, `choreographed_sagas`,
    `circuit_breakers`, `commands_documents_events`, `dead_letters`, `endpoints`, `idempotency_keys`,
    `load_shedding`, `messages_and_channels`, `orchestrated_sagas`, `publish_and_subscribe`,
    `rate_limiting`, `request_and_reply`, `retries`, `routing`, `timeouts`, `transactional_outbox`,
    `transformation`, `watching_and_changing`.
- `agent_onboarding/default/architect/skills/cache/concurrency/INDEX.md`
  - Covers: Work that runs side by side. 1 "Which one fits?" skill and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as calls that overlap, or work that has to stop; or a
    ticket or a design entry names `structured_concurrency`; or the owner or a plan names one that only the
    developer has: `bounded_queues`, `cancellation_and_timeouts`, `task_scopes`.
- `agent_onboarding/default/architect/skills/cache/screens/INDEX.md`
  - Covers: How a screen is kept apart from its data. 1 "Which one fits?" skill and 1 on one method, style
    or pattern.
  - Trigger: a question about this comes up, such as typed input that must not get lost, or two displays
    that disagree; or a ticket or a design entry names `screen_patterns`; or the owner or a plan names one
    that only the developer has: `mvc`, `mvp`, `mvvm`.
- `agent_onboarding/default/architect/skills/cache/principles/INDEX.md`
  - Covers: Which part does which job, what a part hides, duplication, and cleaning up. 1 "Which one fits?"
    skill and 2 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as copied code, or a class that does several jobs; or a
    ticket or a design entry names one of these: `grasp`, `information_hiding`; or the owner or a plan names
    one that only the developer has: `refactoring`, `solid`.
- `agent_onboarding/default/architect/skills/cache/agile/INDEX.md`
  - Covers: Short rounds, with room to change. 4 short notes.
  - Trigger: the ticket or the config names one of these: `kanban`, `scrum`, `shape_up`, `xp`. Or the whole
    kind, `agile`.
- `agent_onboarding/default/architect/skills/cache/phased/INDEX.md`
  - Covers: Fixed phases, or a few fixed things. 3 short notes.
  - Trigger: the ticket or the config names one of these: `hybrid`, `v_model`, `waterfall`. Or the whole
    kind, `phased`.
- `agent_onboarding/default/architect/skills/cache/practices/INDEX.md`
  - Covers: How code is joined, checked, protected and released, in any cycle. 2 "Which one fits?" skills.
  - Trigger: a question about this comes up, such as a release that went wrong, a check that passes only
    sometimes, or proof that a protection holds.
