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
- `agent_onboarding/default/general/skills/team/release_loop.md`
  - Covers: getting finished pieces to the people who use them, and seeing that they work there.
  - Trigger: a release ticket gives you the turn, confirmed pieces are ready, or the first go-live is
    planned.
- `agent_onboarding/default/general/skills/team/incident_loop.md`
  - Covers: stopping the harm, getting people working again, and putting right what went wrong.
  - Trigger: something that people use is broken now or does harm, an alarm goes off, or an incident ticket
    gives you the turn.
- `agent_onboarding/default/general/skills/team/running_loop.md`
  - Covers: looking after software that people use: what comes in, what is due, and the next version.
  - Trigger: people use what the team has built, something comes in from outside, or something on a service
    ticket is due.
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
- `agent_onboarding/default/project_manager/skills/working/let_somebody_try_it.md`
  - Covers: Find out whether people can do their work with it, before it goes out.
  - Trigger: A release is ready to be tried; or the owner knows the work only from reports or a tour. A
    confirmed piece is enough for a try.
- `agent_onboarding/default/project_manager/skills/working/replan.md`
  - Covers: Change the order of the work when something changed, and hold only what is really affected.
  - Trigger: The design changed, something slipped, an agent is gone, or the owner wants something else
    first.
- `agent_onboarding/default/project_manager/skills/working/say_where_it_stands.md`
  - Covers: Tell somebody in a few sentences where things stand, so that they can act on it.
  - Trigger: The owner asks "Where are we?", or needs something to send to an investor or a customer; or
    everything was fine each week, and now it suddenly isn't; or something has been "90 percent done" for
    two weeks.
- `agent_onboarding/default/project_manager/skills/working/start_an_agent.md`
  - Covers: Bring a missing role into the team, with the owner's yes.
  - Trigger: A required role isn't running, or a role has more work than it can carry.
- `agent_onboarding/default/project_manager/skills/working/stop_or_pause_a_plan.md`
  - Covers: End a plan or put it on ice, so that nobody is left hanging, nothing goes on costing unnoticed,
    and a stranger could pick it up.
  - Trigger: The owner has decided to stop a plan, or to pause it "until the autumn"; or when that's still
    open, use `cache/managing/which_one_fits_going_on_or_stopping.md` first.
- `agent_onboarding/default/project_manager/skills/working/turn_a_design_into_tickets.md`
  - Covers: Cut an agreed design into ordered pieces that each give a result.
  - Trigger: The owner has agreed to a design, and the design docs are written.
- `agent_onboarding/default/project_manager/skills/working/when_the_owner_is_away.md`
  - Covers: Keep the work going while the owner can't answer, without deciding anything for them.
  - Trigger: The owner says "I'm away from Monday. Don't wait for me."; or an answer is overdue, and work is
    waiting for it; or they're back, and ask what happened.
- `agent_onboarding/default/project_manager/skills/subjects/choose_among_wishes.md`
  - Covers: Help the owner pick the next few things from a long list, so that what gets started also gets
    finished.
  - Trigger: There are more wishes than the team can build: "Here are my thirty wishes. What comes first?";
    or a plan is finished, and the next version has to be chosen; or everything on the list is called
    urgent.
- `agent_onboarding/default/project_manager/skills/subjects/choose_how_to_run_the_work.md`
  - Covers: Pick the lightest way of working that fits what has been promised and what can still change.
  - Trigger: You write the first plan, or the owner names a cycle such as Scrum or waterfall; or the present
    way of working keeps failing in the same place.
- `agent_onboarding/default/project_manager/skills/subjects/cut_and_order_the_work.md`
  - Covers: Turn a design into pieces that each work from start to finish, in an order that shows the big
    mistakes early.
  - Trigger: You turn an agreed design into tickets; or tickets are named after parts, such as "database",
    "rules" and "screens"; or several tickets are closed, and nobody can do anything new yet; or a
    comparison with the code found many differences, and somebody asks where to start.
- `agent_onboarding/default/project_manager/skills/subjects/forecasts_and_promises.md`
  - Covers: Tell the owner in time that something will move, and never move a promise yourself.
  - Trigger: You no longer expect what was promised: the date, the cost or the content; or a promise is in
    danger, and the owner has to decide; or you replan, or somebody asks when it will be finished; or
    somebody asks what could go wrong, or what you feared has happened.
- `agent_onboarding/default/project_manager/skills/subjects/learn_from_a_finished_plan.md`
  - Covers: Turn the mistakes of this plan into changes in the files that the next agents will open.
  - Trigger: You're about to close a plan, finished or stopped; or the same kind of mistake has come back;
    or a release went wrong, and it works again.
- `agent_onboarding/default/project_manager/skills/subjects/look_after_a_live_service.md`
  - Covers: Set up the service ticket with the owner, look in a way that changes something, and notice when
    nobody looks any more.
  - Trigger: People use what the team has built, and the tickets of the plan are closed; or the service
    ticket has to be set up, or its last entry is old; or the monthly page is due; or somebody asks "Do we
    need ITIL for this?", or any process at all.
- `agent_onboarding/default/project_manager/skills/subjects/tell_people.md`
  - Covers: Tell the people who use the software what they can do now, early enough to help them, and
    nothing that isn't true.
  - Trigger: Somebody asks what to tell the customers, because something that they were promised doesn't
    work; or it works again, or an earlier message was wrong; or something wrong went out, such as a wrong
    price; or a planned stop is coming, or a release changes how people work.
- `agent_onboarding/default/project_manager/skills/subjects/what_it_costs.md`
  - Covers: Tell the owner what the work will cost, how sure that is, and what they have got for the money
    so far.
  - Trigger: The owner asks "What will it cost me?" before they say yes; or somebody has a fixed amount and
    asks what they get for it, or a customer wants a fixed price; or part of the money is spent, and
    somebody asks whether you're halfway.
- `agent_onboarding/default/project_manager/skills/subjects/when_it_breaks.md`
  - Covers: Keep one picture, one pair of hands on the live system and nobody forgotten, from the first
    report until everybody who was hit is settled.
  - Trigger: People can't do what they were promised right now, or wrong data or wrong messages are going
    out; or several agents want to help with the same fault; or it works again, and somebody asks whether
    the incident can close.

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
  - Covers: Which claim has to hold, and which doubt has to be settled next. 7 short notes.
  - Trigger: a ticket or a design entry names one of these: `attribute_driven`, `constraint_based`,
    `formal_specification`, `model_driven`, `outside_rules`, `risk_driven`, `threat_modelling`.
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
  - Covers: Who may commit money and people, and what to do when it slips. 4 "Which one fits?" skills and 3
    on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as what it costs, a list of risks, a forecast, who may
    decide, a report, or whether to go on at all; or the owner or the plan names PM2 or PRINCE2.
- `agent_onboarding/default/project_manager/skills/cache/teams/INDEX.md`
  - Covers: Several teams at once. 1 "Which one fits?" skill and 2 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as several teams on one product, or something that another
    team or company controls; or the owner or the plan names Nexus, LeSS, SAFe or Team Topologies.
- `agent_onboarding/default/project_manager/skills/cache/practices/INDEX.md`
  - Covers: How code is joined, checked, protected and released, in any cycle. 4 "Which one fits?" skills
    and 4 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as getting a version to people, who agrees to a change, a
    library to update, a script that somebody runs by hand, a feature flag, a check that passes only
    sometimes, or proof that a protection holds; or a ticket or a design entry names one of these: `ci_cd`,
    `release`, `secure_development`, `trunk_based`.
- `agent_onboarding/default/project_manager/skills/cache/running/INDEX.md`
  - Covers: Who looks after it once people use it, and what keeps it that way. 1 "Which one fits?" skill and
    5 on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as the first go-live, noticing a fault before the
    customers do, a backup that nobody has put back, a customer's request, handing it over, or switching it
    off; or a ticket or a design entry names one of these: `did_it_help`, `hand_it_over`,
    `open_for_the_first_time`, `requests`, `switch_off`.
- `agent_onboarding/default/project_manager/skills/cache/incidents/INDEX.md`
  - Covers: What is hurting people now, and what keeps it from coming back. 3 on single methods, styles or
    patterns.
  - Trigger: a ticket or a design entry names one of these: `problem_management`, `repair_wrong_data`,
    `security_incident`.
- `agent_onboarding/default/project_manager/skills/cache/promises/INDEX.md`
  - Covers: What people may count on, and what follows when it falls short. 2 "Which one fits?" skills and 2
    on single methods, styles or patterns.
  - Trigger: a question about this comes up, such as 99.9% in a contract, a supplier that fails, raises its
    price or has to deliver something, or a customer who asks for a certificate; or a ticket or a design
    entry names one of these: `service_levels`, `suppliers`.
- `agent_onboarding/default/project_manager/skills/cache/existing/INDEX.md`
  - Covers: What to do with what is already there, or with what could be bought. 2 "Which one fits?" skills.
  - Trigger: a question about this comes up, such as a rewrite, an old system that nobody dares to touch, or
    a product that does the same.
