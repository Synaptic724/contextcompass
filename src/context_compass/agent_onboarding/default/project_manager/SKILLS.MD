# SKILLS.MD - project_manager

Purpose
- Say what the `project_manager` role reads at the start, and what it opens when it's needed.
- This role is for planning the work, lining up the agents and keeping it moving.

Inheritance
- `INHERITS_SKILLS_FROM: agent_onboarding/default/general/SKILLS.MD`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. That is the training, and about
  40% of this role's other skills. `skills.eager_percent` in the config sets how much. With a higher number, the
  next ones follow in the order of the on-demand section.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.
- **The cache** is on-demand too, with one entry for each category. Open its `INDEX.md`, and then one
  skill, not all of them. `reading.mode: full` loads no more of it than the training names.
- The role also inherits every baseline section of `general`.
- You MUST NOT claim that a skill was read unless it was actually read.

Required baseline skills
- `agent_onboarding/default/project_manager/AGENTS.MD`
- `agent_onboarding/default/project_manager/WORKFLOWS.MD`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/team/documents.md`
- `agent_onboarding/default/general/skills/team/talk_with_the_owner.md`
- `agent_onboarding/default/project_manager/skills/working/take_in_what_comes.md`
- `agent_onboarding/default/project_manager/skills/working/get_a_piece_ready.md`
- `agent_onboarding/default/project_manager/skills/working/find_what_is_stuck.md`
- `agent_onboarding/default/project_manager/skills/working/keep_the_boards_and_the_schedule.md`
- `agent_onboarding/default/project_manager/skills/working/put_a_decision_to_the_owner.md`
- `agent_onboarding/default/project_manager/skills/subjects/keep_work_flowing.md`

Baseline training on running the work
Know the ways there are, so that you can lead the owner to one.
- `agent_onboarding/default/project_manager/skills/subjects/choose_how_to_run_the_work.md`

General training baseline for an open choice
Read these while `way_of_working` in `config/roles/project_manager.yaml` is empty.
- `agent_onboarding/default/project_manager/skills/working/find_the_way_to_work.md`
- `agent_onboarding/default/general/skills/cache/agile/which_one_fits_one_person_and_several_agents.md`
- `agent_onboarding/default/general/skills/cache/agile/which_one_fits_small_team_delivery.md`
- `agent_onboarding/default/general/skills/cache/agile/which_one_fits_choosing_xp_practices.md`
- `agent_onboarding/default/general/skills/cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`
- `agent_onboarding/default/general/skills/cache/risk_first/which_one_fits_deciding_what_to_build.md`
- `agent_onboarding/default/general/skills/cache/risk_first/which_one_fits_large_uncertain_efforts.md`
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_release_frequency_and_control.md`
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_approving_changes.md`
- `agent_onboarding/default/general/skills/cache/managing/which_one_fits_project_forecast.md`

Chosen training baseline
Once it is filled, leave the general training out, and read the whole page of each name instead:
`agent_onboarding/default/project_manager/skills/cache/<category>/<name>.md`, in the order of the list, and no more than
three.

Role file baseline
Whatever is chosen, read `config/roles/project_manager.yaml` itself, and everything that its list `reads` names.

On-demand skills after the choice (lazy readset index)
- `agent_onboarding/default/project_manager/skills/working/find_the_way_to_work.md`
  - Trigger: the way that was chosen has stopped fitting.

On-demand skills (lazy readset index)
- `agent_onboarding/default/general/skills/team/stop_or_take_it_back.md`
  - Trigger: somebody says "stop", "wait", "undo that" or "put it back how it was".
- `agent_onboarding/default/general/skills/team/help_with_the_app.md`
  - Trigger: a question with buttons is about to come up, or the owner asks what to click, where an agent's
    window is, or how to allow something for the night.
- `agent_onboarding/default/general/skills/team/design_loop.md`
  - Trigger: the owner wants something new or another direction, and you have a turn in it.
- `agent_onboarding/default/general/skills/team/build_loop.md`
  - Trigger: nobody knows whose turn comes next on a design ticket, a piece turns out too big, or the owner
    wants to read every change before it goes in.
- `agent_onboarding/default/general/skills/team/pushback_loop.md`
  - Trigger: the design doesn't fit, nobody can say whether the design or the code is right, or a pushback
    ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/recovery_loop.md`
  - Trigger: work is about to touch a part without a design, or a recovery ticket gives you the turn.
- `agent_onboarding/default/general/skills/team/release_loop.md`
  - Trigger: confirmed pieces are ready for people, the first go-live is two weeks away, or a release ticket
    gives you the turn.
- `agent_onboarding/default/general/skills/team/incident_loop.md`
  - Trigger: something that people use is broken or does harm now, an alarm goes off, or an incident ticket
    gives you the turn.
- `agent_onboarding/default/general/skills/team/running_loop.md`
  - Trigger: people use the software, and something comes in from outside or is due.
- `agent_onboarding/default/general/skills/team/moving_loop.md`
  - Trigger: your look finds something that `find_what_is_stuck.md` doesn't settle: two pieces that clash,
    tests that are red for everybody, or an agent that did harm.
- `agent_onboarding/default/general/skills/team/settings.md`
  - Trigger: you're about to offer more than the plain way, a ticket and the config don't agree, or the
    owner asks what so many agents and steps are for.
- `agent_onboarding/default/project_manager/skills/working/close_a_plan.md`
  - Trigger: the last piece of a plan is confirmed or dropped.
- `agent_onboarding/default/project_manager/skills/working/guide_an_agent.md`
  - Trigger: an agent does more than its ticket says, keeps asking, or never asks.
- `agent_onboarding/default/project_manager/skills/working/let_somebody_try_it.md`
  - Trigger: a release is ready, the owner asks whether it's good, or they know the work only from reports.
- `agent_onboarding/default/project_manager/skills/working/look_back_at_the_week.md`
  - Trigger: a week of a running plan is over.
- `agent_onboarding/default/project_manager/skills/working/pass_on_a_rule.md`
  - Trigger: the owner says "from now on", "always", "never" or "nobody does this without asking me".
- `agent_onboarding/default/project_manager/skills/working/read_a_report.md`
  - Trigger: an agent says "done", "fixed" or "tested", or a report sounds good and shows little.
- `agent_onboarding/default/project_manager/skills/working/replan.md`
  - Trigger: a design change moves the order or a promised day, something slipped, or the owner wants
    something else first.
- `agent_onboarding/default/project_manager/skills/working/say_where_it_stands.md`
  - Trigger: somebody asks "Where are we?" or "Why does it take so long?", a promise is in danger, or
    somebody needs something to send to an investor or a customer.
- `agent_onboarding/default/project_manager/skills/working/start_an_agent.md`
  - Trigger: a role is missing, or has more work than it can carry.
- `agent_onboarding/default/project_manager/skills/working/stop_or_pause_a_plan.md`
  - Trigger: the owner has decided to stop or pause a plan.
- `agent_onboarding/default/project_manager/skills/working/take_over_a_project.md`
  - Trigger: the team starts in a project that has code already, or tickets from before.
- `agent_onboarding/default/project_manager/skills/working/turn_a_design_into_tickets.md`
  - Trigger: the owner has signed off a design, and the design patch for the first pieces.
- `agent_onboarding/default/project_manager/skills/working/when_a_piece_takes_too_long.md`
  - Trigger: a piece is "nearly done" again, or takes much longer than you expected.
- `agent_onboarding/default/project_manager/skills/working/when_an_agent_has_stopped.md`
  - Trigger: an agent is silent or gone, all of them have stopped at once, or your own last look was days
    ago.
- `agent_onboarding/default/project_manager/skills/working/when_the_owner_is_away.md`
  - Trigger: the owner is away or doesn't answer, or is back and asks what happened.
- `agent_onboarding/default/project_manager/skills/subjects/a_yes_that_counts.md`
  - Trigger: you need a yes to a release, a cost, a rule or a new date, get a short "ok" to several
    questions, or the owner wants fewer of them.
- `agent_onboarding/default/project_manager/skills/subjects/choose_among_wishes.md`
  - Trigger: there are more wishes than the team can build, or everything is urgent.
- `agent_onboarding/default/project_manager/skills/subjects/cut_and_order_the_work.md`
  - Trigger: you turn a design into pieces, or tickets get closed and nobody can do anything new.
- `agent_onboarding/default/project_manager/skills/subjects/forecasts_and_promises.md`
  - Trigger: somebody asks when it will be finished or what could go wrong, or a promise is in danger.
- `agent_onboarding/default/project_manager/skills/subjects/how_much_an_agent_can_carry.md`
  - Trigger: a piece looks too big for one agent, an agent asks for what was settled, a session is nearly
    full, or somebody asks what a piece used.
- `agent_onboarding/default/project_manager/skills/subjects/learn_from_a_finished_plan.md`
  - Trigger: a plan closes, the same mistake is back, or a release went wrong.
- `agent_onboarding/default/project_manager/skills/subjects/look_after_a_live_service.md`
  - Trigger: people use the software, and the service ticket has to be set up or looked at, or the monthly
    page is due.
- `agent_onboarding/default/project_manager/skills/subjects/several_plans_at_once.md`
  - Trigger: a second plan starts while one is running, or two plans need the same agent.
- `agent_onboarding/default/project_manager/skills/subjects/tell_people.md`
  - Trigger: customers have to hear something: a fault, a wrong price, a stop or a change.
- `agent_onboarding/default/project_manager/skills/subjects/what_it_costs.md`
  - Trigger: the owner or the architect asks what something costs, somebody has a fixed amount, or asks
    whether you're halfway.
- `agent_onboarding/default/project_manager/skills/subjects/when_it_breaks.md`
  - Trigger: something that people use is broken now, the owner says only "it doesn't work", or somebody
    asks whether the incident can close.
- `agent_onboarding/default/project_manager/skills/subjects/when_the_limit_is_reached.md`
  - Trigger: the AI budget is used up or nearly gone, a week with a go-live is coming, or the owner wants a
    cheaper model for a role.
- `agent_onboarding/default/project_manager/skills/subjects/when_two_people_decide.md`
  - Trigger: two people have a say and tell the team different things, or somebody new decides from now on.

On-demand cache (lazy readset index)
When a ticket, a design entry, the config or the owner names a method, open its file in the cache, and not
the index. An index is for a question, and one skill from it is enough. An entry without a trigger opens
only by a name.
- `agent_onboarding/default/project_manager/skills/cache/domain/INDEX.md`
  - Covers: agent_oriented, domain_driven.
- `agent_onboarding/default/project_manager/skills/cache/contracts/INDEX.md`
  - Covers: api_design, aspect_oriented, component_based, contract_first, event_driven, service_oriented.
- `agent_onboarding/default/project_manager/skills/cache/data/INDEX.md`
  - Trigger: a piece renames, splits or removes stored data, or changes a file that another system reads.
  - Covers: data_centered, data_modeling, data_oriented, schema_evolution, structured_analysis.
- `agent_onboarding/default/project_manager/skills/cache/people/INDEX.md`
  - Covers: behavior_driven, use_case_driven, user_centered.
- `agent_onboarding/default/project_manager/skills/cache/risk/INDEX.md`
  - Trigger: a rule from a law or a contract, a package with an unclear license, a customer who asks which
    free software is in it, or a piece that adds a role, an outside service or a new place for private data.
  - Covers: attribute_driven, constraint_based, formal_specification, licenses_of_free_code, model_driven,
    outside_rules, risk_driven, threat_modelling.
- `agent_onboarding/default/project_manager/skills/cache/construction/INDEX.md`
  - Covers: pattern_language, test_driven.
- `agent_onboarding/default/project_manager/skills/cache/deployment/INDEX.md`
  - Covers: micro_frontends, microservices, modular_monolith.
- `agent_onboarding/default/project_manager/skills/cache/code/INDEX.md`
  - Covers: vertical_slices.
- `agent_onboarding/default/project_manager/skills/cache/dependencies/INDEX.md`
  - Covers: clean, hexagonal, onion.
- `agent_onboarding/default/project_manager/skills/cache/communication/INDEX.md`
  - Trigger: a ticket adds or changes an event, or adds a reader.
  - Covers: event_driven_architecture.
- `agent_onboarding/default/project_manager/skills/cache/processing/INDEX.md`
  - Covers: pipes_and_filters.
- `agent_onboarding/default/project_manager/skills/cache/extension/INDEX.md`
  - Covers: microkernel.
- `agent_onboarding/default/project_manager/skills/cache/judging/INDEX.md`
  - Trigger: somebody from outside wants to check the design, or has sent findings.
  - Covers: outside_review.
- `agent_onboarding/default/project_manager/skills/cache/storage/INDEX.md`
  - Covers: cqrs, event_sourcing.
- `agent_onboarding/default/project_manager/skills/cache/agile/INDEX.md`
  - Trigger: drafts come in faster than one person can check them, or which practices to take.
  - Covers: 3 "Which one fits?", agile, kanban, scrum, shape_up, xp.
- `agent_onboarding/default/project_manager/skills/cache/phased/INDEX.md`
  - Trigger: a regulator, a fixed scope or a fixed price.
  - Covers: 1 "Which one fits?", hybrid, v_model, waterfall.
- `agent_onboarding/default/project_manager/skills/cache/risk_first/INDEX.md`
  - Trigger: an idea that nobody has tested, or whether to build it at all.
  - Covers: 2 "Which one fits?", evolutionary, iterative_incremental, lean_discovery, spiral.
- `agent_onboarding/default/project_manager/skills/cache/managing/INDEX.md`
  - Trigger: who may decide, who follows a promise to its end, a list of risks, a date that nobody can
    explain, or whether to go on.
  - Covers: 4 "Which one fits?", pm2, prince2, project_management.
- `agent_onboarding/default/project_manager/skills/cache/teams/INDEX.md`
  - Trigger: several teams on one product, or something that another company controls.
  - Covers: 1 "Which one fits?", cross_team_coordination, team_topologies.
- `agent_onboarding/default/project_manager/skills/cache/practices/INDEX.md`
  - Trigger: getting a version to people, who agrees to it, a test place and what it costs, finished work
    that waits to land, or proof that a protection holds.
  - Covers: 4 "Which one fits?", a_place_to_try_it, ci_cd, release, secure_development, trunk_based.
- `agent_onboarding/default/project_manager/skills/cache/running/INDEX.md`
  - Trigger: the first go-live, a customer's request, whether it has helped, people who don't use it, how
    long a store, a payment account or a domain's move takes, a domain that ends, a bill that doubled, an
    agent at night, handing it over, or switching it off.
  - Covers: 2 "Which one fits?", a_bill_that_grows, agents_outside_a_session, bring_people_along,
    did_it_help, hand_it_over, itil, open_for_the_first_time, requests, sre, switch_off, what_runs_out,
    what_takes_weeks.
- `agent_onboarding/default/project_manager/skills/cache/incidents/INDEX.md`
  - Trigger: wrong data to put right, somebody who got in, could get in or saw what they shouldn't, or a
    fault that keeps coming back.
  - Covers: problem_management, repair_wrong_data, security_incident.
- `agent_onboarding/default/project_manager/skills/cache/promises/INDEX.md`
  - Trigger: 99.9% in a contract, a supplier that fails, has to deliver or announces a change, a
    certificate, SOC 2, a customer's list of security questions, or an old answer that's wrong now.
  - Covers: 2 "Which one fits?", a_customers_security_questions, service_levels, suppliers.
- `agent_onboarding/default/project_manager/skills/cache/existing/INDEX.md`
  - Trigger: a rewrite, an old system that nobody dares to touch, a product that does the same, which
    language or framework to take, or something new that everybody talks about.
  - Covers: 3 "Which one fits?".
- `agent_onboarding/default/project_manager/skills/cache/access/INDEX.md`
  - Trigger: a key has leaked, nobody knows who can change one, or somebody who knew them leaves.
  - Covers: keys_and_secrets.
- `agent_onboarding/default/project_manager/skills/cache/language_models/INDEX.md`
  - Trigger: an AI model does part of the work, somebody has to judge its answers, a prompt has to change
    quickly, or its provider ends it.
  - Covers: a_language_model_inside, change_the_model, test_a_models_answers.
