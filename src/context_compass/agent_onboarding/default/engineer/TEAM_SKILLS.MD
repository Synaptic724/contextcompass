# TEAM_SKILLS.MD - engineer

Purpose
- Say what a developer reads at the start, and what it opens when it's needed, in a project with a team.
- This list takes the place of `SKILLS.MD`, next to it, while `team.enabled` is `true`.

Inheritance
- `INHERITS_SKILLS_FROM: agent_onboarding/default/general/SKILLS.MD`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. Of the skills that a team
  adds, that is about 40%. `skills.eager_percent` in the config sets how much. With a higher number,
  the next ones follow in the order of the on-demand team skills.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
- **The cache** is on-demand too, with one entry for each category. Open its `INDEX.md`, and then one
  skill, not all of them.
- **Self-directed** documents have no trigger. Open them whenever the work needs them, without asking.
- The role also inherits every baseline section of `general`.
- You MUST NOT claim that a file was read unless it was actually read. If you sliced a document, say
  which sections.

Rules
- Documents grow with the project, so slice them through their indexes. Code is different: before
  you change an implementation, read it in full.
- A document tells you which code to read. Only the code tells you what it does. Where they
  disagree, the code is right: tell the design engineer.

Required baseline skills
- `agent_onboarding/default/engineer/AGENTS.MD`
- `agent_onboarding/default/engineer/WORKFLOWS.MD`
- `agent_onboarding/default/engineer/skills/engineer_execution.md`
- `agent_onboarding/default/engineer/skills/technical_expertise.md`
- `agent_onboarding/default/engineer/policies/engineer_quality_policy.md`
- `agent_onboarding/default/engineer/behavioral_guidelines/engineer_workflow.md`
- `agent_onboarding/default/engineer/behavioral_guidelines/task_execution_and_validation.md`
- `agent_onboarding/default/engineer/examples/eng_task_flow.md`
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

Baseline project documents (read every one that exists)
- `system_docs/system_docs_read_first.md`
- `system_docs/src_architecture_index.md`
- `system_docs/src_components_index.md`
- `system_docs/design/src_architecture_design_index.md`
- `system_docs/design/src_components_design_index.md`
- `system_docs/design/tests_components_design_index.md`

Self-directed system reading
Every system document that you don't read at the start, such as:
- `system_docs/src_architecture.md` - through its index, sliced
- `system_docs/src_components.md` - through its index, sliced
- `system_docs/src_graph.md` - through its index, sliced
- `system_docs/tests_architecture.md`
- `system_docs/tests_components.md`

On-demand skills (lazy readset index)
- `agent_onboarding/default/engineer/skills/context_protocol.md`
  - Covers: navigating the system documents to the code worth opening.
  - Trigger: before you read or slice `src_architecture.md`, `src_components.md`,
    `src_graph.md` or their indexes. At onboarding this fires whenever
    `system_docs/src_architecture.md` exists.
- `agent_onboarding/default/engineer/skills/src_graph_usage.md`
  - Covers: reading the generated source graph through its index.
  - Trigger: before you read `src_graph_index.md` or slice `src_graph.md`.
- `agent_onboarding/default/engineer/skills/patch_framework_gating.md`
  - Covers: the patch gates for system-impacting changes.
  - Trigger: the task changes architecture or component boundaries, lifecycle
    behavior, policy or gating behavior, or cross-component contracts, or it
    requires updating `src_architecture.md`, `src_components.md` or `src_graph.md`.
- `agent_onboarding/default/engineer/skills/patch_artifact_consumption.md`
  - Covers: consuming architecture, component and code-description patches during
    implementation.
  - Trigger: `patch_framework_gating.md` applies to the task, or the task points at
    a patch under `system_docs/patches/active/`.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`
  - Covers: test-value ranking, unit-first rules, when integration tests are required,
    the coverage policy, and fixing base code found while testing.
  - Trigger: before you write, change or review tests, or report test or coverage
    results.
- `agent_onboarding/default/engineer/skills/system_orientation.md`
  - Covers: explaining this repository's workflow and documents to the user.
  - Trigger: the user asks how the system works or how to interact with it, or
    wants a walkthrough before work begins.
- `agent_onboarding/default/engineer/examples/artifact_workflow.md`
  - Covers: a worked example of scratch capture and an artifact moving through a
    ticket.
  - Trigger: before you create or link an artifact for the first time in a session.
- `agent_onboarding/default/engineer/skills/package_maintenance.md`
  - Covers: cleaning an install back to shipping state, upgrading one, and
    preparing the package for distribution.
  - Trigger: you are preparing the package for distribution, one project's content
    has ended up inside another install, or a newer Context Compass version needs
    rolling into a repository.

On-demand team skills (lazy readset index)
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
- `agent_onboarding/default/engineer/skills/subjects/changing_what_exists.md`
  - Covers: Change code and data that are already in use without breaking what someone relies on.
  - Trigger: You're planning a piece, and the code has to be reshaped before the new behavior fits; or
    something changes that others use: a link, message, file, stored field or public call; or you have to
    change old code that has few tests or none; or a test turns red while you're "only tidying up".
- `agent_onboarding/default/engineer/skills/subjects/contracts_between_parts.md`
  - Covers: Build either side of a call, a message or a file so that the other side can rely on it, also
    when something repeats, gets lost or changes.
  - Trigger: You build either side of a call, a message or a file between two programs; or you rename,
    remove or reuse a field, a value or a status that something else reads; or you write a retry, or handle
    a time-out; or you put another supplier behind an interface that is in use.
- `agent_onboarding/default/engineer/skills/subjects/data.md`
  - Covers: Store data so that wrong data is refused, and change its form while the software runs.
  - Trigger: A piece adds or changes stored data; or you are about to rename, drop, split or retype a
    column, make one required, or give old rows a new value; or a file or message from outside ends up in
    the database; or you are about to store a value that exists elsewhere or can be computed.
- `agent_onboarding/default/engineer/skills/subjects/goals_that_can_be_checked.md`
  - Covers: Turn a goal's measure into a test or an alarm that can really fail, and report honestly what it
    shows.
  - Trigger: The design names a goal that your piece has to keep: a time limit, a share of good cases, or a
    "never"; or you're about to write "the goal is met"; or you change a timeout, a retry count, a limit or
    the threshold of an alarm; or you put a new step or an outside call on a path that has a time limit; or
    a check is red, and changing its number looks easier than fixing the code.
- `agent_onboarding/default/engineer/skills/subjects/patterns.md`
  - Covers: Add a pattern only for what really varies, build it so that its promise holds, and tell one
    decision from two that look alike.
  - Trigger: Your plan adds an interface, a base class, a factory or a wrapper; or you're about to copy a
    rule, or to merge two pieces of code that look alike; or the design names a pattern, and a function
    might do.
- `agent_onboarding/default/engineer/skills/subjects/rules_that_must_never_break.md`
  - Covers: Keep a rule true when two writers, a repeat or a crash hit the same data.
  - Trigger: Your code changes data that something else can change too; or you're about to write "if it's
    free, save it"; or a caller may send the same request twice, or a reply may get lost; or you save a
    change and have to tell someone about it.
- `agent_onboarding/default/engineer/skills/subjects/security.md`
  - Covers: Build every permission and protection where nobody can go around it, and prove it with tests.
  - Trigger: You build something that checks who may do what, or you add a package, a service or a message
    from outside; or your change adds a route, a field, a log or a setting that touches private data or
    money.
- `agent_onboarding/default/engineer/skills/subjects/structure_a_screen.md`
  - Covers: Keep what somebody is typing, what has been saved and what each display shows apart, so that
    none of them overwrites another.
  - Trigger: You're planning a screen with unsaved input, slow answers or several displays that stay open;
    or an answer can arrive after the person has typed on, or has left; or fields depend on each other, or a
    check runs in the background; or one display is right, and another one is wrong.
- `agent_onboarding/default/engineer/skills/subjects/what_happens_when_it_fails.md`
  - Covers: Build calls and message handlers so that a slow, lost, repeated or late answer never does the
    work twice, loses it, or reports something untrue.
  - Trigger: Your code calls something that can be slow, silent or down; or a call timed out, and you're
    about to send it again; or messages or callbacks come in that can be repeated, late or out of order; or
    saving a change has to start work in another system.
- `agent_onboarding/default/engineer/skills/subjects/work_in_the_background.md`
  - Covers: Build work that goes on by itself so that something waits for it, its errors get heard, and no
    item is lost or done twice.
  - Trigger: You plan a piece that starts work that goes on by itself; or calls overlap, or a fast step
    feeds a slow one; or a job has to get through a crash, an outage or a repeat; or a job says "done", and
    items are missing, doubled or late.

On-demand cache (lazy readset index)
- `agent_onboarding/default/engineer/skills/cache/domain/INDEX.md`
  - Covers: Which words, rules and responsibilities belong together. 4 "Which one fits?" skills and 4 on
    single methods, styles or patterns.
  - Trigger: a question about this comes up, such as one word with two meanings, or where a rule belongs; or
    a ticket or a design entry names one of these: `agent_oriented`, `domain_driven`, `object_oriented`,
    `responsibility_driven`.
- `agent_onboarding/default/engineer/skills/cache/contracts/INDEX.md`
  - Covers: What the other side may count on. 3 "Which one fits?" skills and 6 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as an OpenAPI file, long lists, or old apps that still
    call; or a ticket or a design entry names one of these: `api_design`, `aspect_oriented`,
    `component_based`, `contract_first`, `event_driven`, `service_oriented`.
- `agent_onboarding/default/engineer/skills/cache/data/INDEX.md`
  - Covers: Which form keeps the result right, and how it may change. 1 "Which one fits?" skill and 6 on
    single methods, styles or patterns.
  - Trigger: a question about this comes up, such as rounding, currencies, or a new column in a table that
    is in use; or a ticket or a design entry names one of these: `data_centered`, `data_modeling`,
    `data_oriented`, `functional`, `schema_evolution`, `structured_analysis`.
- `agent_onboarding/default/engineer/skills/cache/people/INDEX.md`
  - Covers: Whose outcome changes, and how anyone will know. 1 "Which one fits?" skill and 3 on single
    methods, styles or patterns.
  - Trigger: a question about this comes up, such as what somebody really needs, or examples that both sides
    agree on; or a ticket or a design entry names one of these: `behavior_driven`, `use_case_driven`,
    `user_centered`.
- `agent_onboarding/default/engineer/skills/cache/risk/INDEX.md`
  - Covers: Which claim has to hold, and which doubt has to be settled next. 3 "Which one fits?" skills and
    6 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as STRIDE, an attack tree, an unknown that could rule the
    design out, or a file that says it's generated; or a ticket or a design entry names one of these:
    `attribute_driven`, `constraint_based`, `formal_specification`, `model_driven`, `risk_driven`,
    `threat_modelling`.
- `agent_onboarding/default/engineer/skills/cache/construction/INDEX.md`
  - Covers: Which small step should shape the design next. 1 "Which one fits?" skill and 2 on single
    methods, styles or patterns.
  - Trigger: a question about this comes up, such as writing the test before the code; or a ticket or a
    design entry names one of these: `pattern_language`, `test_driven`.
- `agent_onboarding/default/engineer/skills/cache/deployment/INDEX.md`
  - Covers: What gets released, and what runs it. 1 "Which one fits?" skill and 4 on single methods, styles
    or patterns.
  - Trigger: a question about this comes up, such as one program or several; or a ticket or a design entry
    names one of these: `micro_frontends`, `microservices`, `modular_monolith`, `serverless`.
- `agent_onboarding/default/engineer/skills/cache/code/INDEX.md`
  - Covers: Where a feature's code lives. 1 "Which one fits?" skill and 2 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as folders by feature or by layer; or a ticket or a design
    entry names one of these: `layered`, `vertical_slices`.
- `agent_onboarding/default/engineer/skills/cache/dependencies/INDEX.md`
  - Covers: What the business rules may depend on. 1 "Which one fits?" skill and 3 on single methods, styles
    or patterns.
  - Trigger: a question about this comes up, such as changing a supplier, a framework or a database later;
    or a ticket or a design entry names one of these: `clean`, `hexagonal`, `onion`.
- `agent_onboarding/default/engineer/skills/cache/communication/INDEX.md`
  - Covers: How the parts tell each other things. 1 "Which one fits?" skill and 1 on one method, style or
    pattern.
  - Trigger: a question about this comes up, such as a call or an event; or a ticket or a design entry names
    `event_driven_architecture`.
- `agent_onboarding/default/engineer/skills/cache/processing/INDEX.md`
  - Covers: How work in steps is divided. 1 "Which one fits?" skill and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as a nightly import, or a job in several steps; or a
    ticket or a design entry names `pipes_and_filters`.
- `agent_onboarding/default/engineer/skills/cache/extension/INDEX.md`
  - Covers: Who supplies the extras. 1 "Which one fits?" skill and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as plugins, or different settings for each customer; or a
    ticket or a design entry names `microkernel`.
- `agent_onboarding/default/engineer/skills/cache/judging/INDEX.md`
  - Covers: Whether a design is good enough, and whether the code still follows it. 2 "Which one fits?"
    skills and 2 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as a review of the design, or a check on imports; or a
    ticket or a design entry names one of these: `conformance`, `evolutionary_architecture`.
- `agent_onboarding/default/engineer/skills/cache/describing/INDEX.md`
  - Covers: How to write a design down. 2 "Which one fits?" skills and 1 on one method, style or pattern.
  - Trigger: a question about this comes up, such as C4, UML, an ADR, or a table of states; or a ticket or a
    design entry names `state_machines`.
- `agent_onboarding/default/engineer/skills/cache/objects/INDEX.md`
  - Covers: How objects are created, joined and varied. 3 "Which one fits?" skills and 23 on single methods,
    styles or patterns.
  - Trigger: a question about this comes up, such as several ways of doing one thing; or a ticket or a
    design entry names one of these: `abstract_factory`, `adapter`, `bridge`, `builder`,
    `chain_of_responsibility`, `command`, `composite`, `decorator`, `facade`, `factory_method`, `flyweight`,
    `interpreter`, `iterator`, `mediator`, `memento`, `observer`, `prototype`, `proxy`, `singleton`,
    `state`, `strategy`, `template_method`, `visitor`.
- `agent_onboarding/default/engineer/skills/cache/storage/INDEX.md`
  - Covers: Where rules live, and how data is saved and read. 3 "Which one fits?" skills and 14 on single
    methods, styles or patterns.
  - Trigger: a question about this comes up, such as who changed what and when, or a report that needs data
    in another form; or a ticket or a design entry names one of these: `active_record`, `audit_log`, `cqrs`,
    `data_mapper`, `domain_model`, `event_sourcing`, `functional_core`, `identity_map`, `lazy_load`,
    `repository`, `service_layer`, `table_module`, `transaction_script`, `unit_of_work`.
- `agent_onboarding/default/engineer/skills/cache/failure/INDEX.md`
  - Covers: What happens when something is slow, silent or down. 19 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as a supplier that is slow or silent, a request that came
    twice, or half a result; or a ticket or a design entry names one of these: `bulkheads`,
    `choreographed_sagas`, `circuit_breakers`, `commands_documents_events`, `dead_letters`, `endpoints`,
    `idempotency_keys`, `load_shedding`, `messages_and_channels`, `orchestrated_sagas`,
    `publish_and_subscribe`, `rate_limiting`, `request_and_reply`, `retries`, `routing`, `timeouts`,
    `transactional_outbox`, `transformation`, `watching_and_changing`.
- `agent_onboarding/default/engineer/skills/cache/concurrency/INDEX.md`
  - Covers: Work that runs side by side. 1 "Which one fits?" skill and 3 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as calls that overlap, or work that has to stop; or a
    ticket or a design entry names one of these: `bounded_queues`, `cancellation_and_timeouts`,
    `task_scopes`.
- `agent_onboarding/default/engineer/skills/cache/screens/INDEX.md`
  - Covers: How a screen is kept apart from its data. 1 "Which one fits?" skill and 3 on single methods,
    styles or patterns.
  - Trigger: a question about this comes up, such as typed input that must not get lost, or two displays
    that disagree; or a ticket or a design entry names one of these: `mvc`, `mvp`, `mvvm`.
- `agent_onboarding/default/engineer/skills/cache/principles/INDEX.md`
  - Covers: Which part does which job, what a part hides, duplication, and cleaning up. 1 "Which one fits?"
    skill and 4 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as copied code, or a class that does several jobs; or a
    ticket or a design entry names one of these: `grasp`, `information_hiding`, `refactoring`, `solid`.
- `agent_onboarding/default/engineer/skills/cache/agile/INDEX.md`
  - Covers: Short rounds, with room to change. 4 short notes.
  - Trigger: the ticket or the config names one of these: `kanban`, `scrum`, `shape_up`, `xp`. Or the whole
    kind, `agile`.
- `agent_onboarding/default/engineer/skills/cache/phased/INDEX.md`
  - Covers: Fixed phases, or a few fixed things. 3 short notes.
  - Trigger: the ticket or the config names one of these: `hybrid`, `v_model`, `waterfall`. Or the whole
    kind, `phased`.
- `agent_onboarding/default/engineer/skills/cache/practices/INDEX.md`
  - Covers: How code is joined, checked, protected and released, in any cycle. 3 "Which one fits?" skills
    and 3 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as a release that went wrong, a check that passes only
    sometimes, or proof that a protection holds; or a ticket or a design entry names one of these: `ci_cd`,
    `secure_development`, `trunk_based`.
