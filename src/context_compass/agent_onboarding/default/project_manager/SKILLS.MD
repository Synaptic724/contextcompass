# SKILLS.MD - project_manager

Purpose
- Say what the `project_manager` role reads at the start, and what it opens when it's needed.
- This role is for planning the work, lining up the agents and keeping it moving.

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
- `agent_onboarding/default/project_manager/AGENTS.MD`
- `agent_onboarding/default/project_manager/WORKFLOWS.MD`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/project_manager/skills/working/get_a_piece_ready.md`
- `agent_onboarding/default/project_manager/skills/working/find_what_is_stuck.md`
- `agent_onboarding/default/project_manager/skills/working/keep_the_boards_and_the_schedule.md`
- `agent_onboarding/default/project_manager/skills/working/put_a_decision_to_the_owner.md`
- `agent_onboarding/default/project_manager/skills/subjects/keep_work_flowing.md`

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
- `agent_onboarding/default/general/skills/team/moving_loop.md`
  - Covers: seeing what stopped, and getting it going again.
  - Trigger: your schedule goes off, or somebody says that something is waiting, stuck or wrong.
- `agent_onboarding/default/general/skills/team/settings.md`
  - Covers: what the `team`, `design` and `dev_cycle` settings allow, the names in them, and which ones
    clash.
  - Trigger: you are about to offer something more than the plain way, a ticket names something that the
    config doesn't allow, or two settings seem to clash.
- `agent_onboarding/default/project_manager/skills/working/close_a_plan.md`
  - Covers: Make sure that a plan is really finished, and that the next one learns from it.
  - Trigger: The last piece of a plan is confirmed or dropped.
- `agent_onboarding/default/project_manager/skills/working/replan.md`
  - Covers: Change the order of the work when something changed, and hold only what is really affected.
  - Trigger: The design changed, something slipped, an agent is gone, or the owner wants something else
    first.
- `agent_onboarding/default/project_manager/skills/working/start_an_agent.md`
  - Covers: Bring a missing role into the team, with the owner's yes.
  - Trigger: A required role isn't running, or a role has more work than it can carry.
- `agent_onboarding/default/project_manager/skills/working/turn_a_design_into_tickets.md`
  - Covers: Cut an agreed design into ordered pieces that each give a result.
  - Trigger: The owner has agreed to a design, and the design docs are written.
- `agent_onboarding/default/project_manager/skills/subjects/choose_how_to_run_the_work.md`
  - Covers: Pick the lightest way of working that fits what has been promised and what can still change.
  - Trigger: You write the first plan, or the owner names a cycle such as Scrum or waterfall; or the present
    way of working keeps failing in the same place.
- `agent_onboarding/default/project_manager/skills/subjects/cut_and_order_the_work.md`
  - Covers: Turn a design into pieces that each work from start to finish, in an order that shows the big
    mistakes early.
  - Trigger: You turn an agreed design into tickets; or tickets are named after parts, such as "database",
    "rules" and "screens"; or several tickets are closed, and nobody can do anything new yet.
- `agent_onboarding/default/project_manager/skills/subjects/forecasts_and_promises.md`
  - Covers: Tell the owner in time that something will move, and never move a promise yourself.
  - Trigger: You no longer expect what was promised: the date, the cost or the content; or a promise is in
    danger, and the owner has to decide; or you replan, or somebody asks when it will be finished.
- `agent_onboarding/default/project_manager/skills/subjects/learn_from_a_finished_plan.md`
  - Covers: Turn the mistakes of this plan into changes in the files that the next agents will open.
  - Trigger: You're about to close a plan, finished or stopped; or the same kind of mistake has come back.

On-demand cache (lazy readset index)
- `agent_onboarding/default/project_manager/skills/cache/domain/INDEX.md`
  - Covers: Which words, rules and responsibilities belong together. 2 short notes.
  - Trigger: a ticket or a design entry names one of these: `agent_oriented`, `domain_driven`.
- `agent_onboarding/default/project_manager/skills/cache/contracts/INDEX.md`
  - Covers: What the other side may count on. 6 short notes.
  - Trigger: a ticket or a design entry names one of these: `api_design`, `aspect_oriented`,
    `component_based`, `contract_first`, `event_driven`, `service_oriented`.
- `agent_onboarding/default/project_manager/skills/cache/data/INDEX.md`
  - Covers: Which form keeps the result right, and how it may change. 5 short notes.
  - Trigger: a ticket or a design entry names one of these: `data_centered`, `data_modeling`,
    `data_oriented`, `schema_evolution`, `structured_analysis`.
- `agent_onboarding/default/project_manager/skills/cache/people/INDEX.md`
  - Covers: Whose outcome changes, and how anyone will know. 3 short notes.
  - Trigger: a ticket or a design entry names one of these: `behavior_driven`, `use_case_driven`,
    `user_centered`.
- `agent_onboarding/default/project_manager/skills/cache/risk/INDEX.md`
  - Covers: Which claim has to hold, and which doubt has to be settled next. 6 short notes.
  - Trigger: a ticket or a design entry names one of these: `attribute_driven`, `constraint_based`,
    `formal_specification`, `model_driven`, `risk_driven`, `threat_modelling`.
- `agent_onboarding/default/project_manager/skills/cache/construction/INDEX.md`
  - Covers: Which small step should shape the design next. 2 short notes.
  - Trigger: a ticket or a design entry names one of these: `pattern_language`, `test_driven`.
- `agent_onboarding/default/project_manager/skills/cache/deployment/INDEX.md`
  - Covers: What gets released, and what runs it. 3 short notes.
  - Trigger: a ticket or a design entry names one of these: `micro_frontends`, `microservices`,
    `modular_monolith`.
- `agent_onboarding/default/project_manager/skills/cache/code/INDEX.md`
  - Covers: Where a feature's code lives. 1 short note.
  - Trigger: a ticket or a design entry names `vertical_slices`.
- `agent_onboarding/default/project_manager/skills/cache/dependencies/INDEX.md`
  - Covers: What the business rules may depend on. 3 short notes.
  - Trigger: a ticket or a design entry names one of these: `clean`, `hexagonal`, `onion`.
- `agent_onboarding/default/project_manager/skills/cache/communication/INDEX.md`
  - Covers: How the parts tell each other things. 1 short note.
  - Trigger: a ticket or a design entry names `event_driven_architecture`.
- `agent_onboarding/default/project_manager/skills/cache/processing/INDEX.md`
  - Covers: How work in steps is divided. 1 short note.
  - Trigger: a ticket or a design entry names `pipes_and_filters`.
- `agent_onboarding/default/project_manager/skills/cache/extension/INDEX.md`
  - Covers: Who supplies the extras. 1 short note.
  - Trigger: a ticket or a design entry names `microkernel`.
- `agent_onboarding/default/project_manager/skills/cache/storage/INDEX.md`
  - Covers: Where rules live, and how data is saved and read. 2 short notes.
  - Trigger: a ticket or a design entry names one of these: `cqrs`, `event_sourcing`.
- `agent_onboarding/default/project_manager/skills/cache/agile/INDEX.md`
  - Covers: Short rounds, with room to change. 3 "Which one fits?" skills and 5 on single methods, styles or
    patterns.
  - Trigger: a question about this comes up, such as several agents with one owner, or which practices to
    take from XP; or the ticket or the config names one of these: `agile`, `kanban`, `scrum`, `shape_up`,
    `xp`. Or the whole kind, `agile`.
- `agent_onboarding/default/project_manager/skills/cache/phased/INDEX.md`
  - Covers: Fixed phases, or a few fixed things. 1 "Which one fits?" skill and 3 on single methods, styles
    or patterns.
  - Trigger: a question about this comes up, such as a regulator, a fixed scope or a fixed price; or the
    ticket or the config names one of these: `hybrid`, `v_model`, `waterfall`. Or the whole kind, `phased`.
- `agent_onboarding/default/project_manager/skills/cache/risk_first/INDEX.md`
  - Covers: The biggest doubt first, and whether to build something at all. 2 "Which one fits?" skills and 4
    on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as an idea that nobody has tested yet; or the ticket or
    the config names one of these: `evolutionary`, `iterative_incremental`, `lean_discovery`, `spiral`. Or
    the whole kind, `risk_first`.
- `agent_onboarding/default/project_manager/skills/cache/managing/INDEX.md`
  - Covers: Who may commit money and people, and what to do when it slips. 3 "Which one fits?" skills and 3
    on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as the critical path, a list of risks, a forecast, or who
    may decide; or the owner or the plan names PM2 or PRINCE2.
- `agent_onboarding/default/project_manager/skills/cache/teams/INDEX.md`
  - Covers: Several teams at once. 1 "Which one fits?" skill and 2 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as several teams on one product; or the owner or the plan
    names Nexus, LeSS, SAFe or Team Topologies.
- `agent_onboarding/default/project_manager/skills/cache/practices/INDEX.md`
  - Covers: How code is joined, checked, protected and released, in any cycle. 2 "Which one fits?" skills
    and 3 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as a release that went wrong, a check that passes only
    sometimes, or proof that a protection holds; or a ticket or a design entry names one of these: `ci_cd`,
    `secure_development`, `trunk_based`.
