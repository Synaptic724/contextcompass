# TEAM_SKILLS.MD - project_manager

Purpose
- Say what a project manager reads for working in a team, at the start and when it's needed, while `team.enabled` in
  the config is `true`. Read it after `SKILLS.MD`, next to it.

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery. That is the
  training, and about 40% of the other skills that a team adds. `skills.eager_percent` in the config sets how much. With a higher number,
  the next ones follow in the order of the on-demand team skills.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope.

Team baseline
- `team_onboarding/default/software_development/project_manager/IN_THE_TEAM.MD`
- `team_onboarding/default/software_development/general/team/team_rules.md`
- `team_onboarding/default/software_development/general/team/documents.md`
- `team_onboarding/default/software_development/general/team/talk_with_the_owner.md`

On-demand team skills (lazy readset index)
- `team_onboarding/default/software_development/project_manager/working/take_in_what_comes.md`
  - Trigger: something comes in from the owner, another role or somebody outside.
- `team_onboarding/default/software_development/project_manager/working/get_a_piece_ready.md`
  - Trigger: a piece is next.
- `team_onboarding/default/software_development/project_manager/working/find_what_is_stuck.md`
  - Trigger: you look for what is stuck.
- `team_onboarding/default/software_development/project_manager/working/keep_the_boards_and_the_schedule.md`
  - Trigger: a look is finished, or the plan has changed.
- `team_onboarding/default/software_development/project_manager/working/put_a_decision_to_the_owner.md`
  - Trigger: something is for the owner to decide or to do, or a question about the design got no answer.
- `team_onboarding/default/software_development/project_manager/subjects/keep_work_flowing.md`
  - Trigger: you hand out a piece, or drafts pile up in front of a role.
- `team_onboarding/default/software_development/general/team/stop_or_take_it_back.md`
  - Trigger: somebody says "stop", "wait", "undo that" or "put it back how it was".
- `team_onboarding/default/software_development/general/team/help_with_the_app.md`
  - Trigger: a question with buttons is about to come up, or the owner asks what to click, where an agent's
    window is, or how to allow something for the night.
- `team_onboarding/default/software_development/general/team/design_loop.md`
  - Trigger: the owner wants something new or another direction, and you have a turn in it, or the cycle has
    gates.
- `team_onboarding/default/software_development/general/team/build_loop.md`
  - Trigger: nobody knows whose turn comes next on a design ticket, a piece turns out too big, or the owner
    wants to read every change before it goes in.
- `team_onboarding/default/software_development/general/team/pushback_loop.md`
  - Trigger: the design doesn't fit, nobody can say whether the design or the code is right, or a pushback
    ticket gives you the turn.
- `team_onboarding/default/software_development/general/team/recovery_loop.md`
  - Trigger: work is about to touch a part without a design, or a recovery ticket gives you the turn.
- `team_onboarding/default/software_development/general/team/release_loop.md`
  - Trigger: confirmed pieces are ready for people, the first go-live is two weeks away, or a release ticket
    gives you the turn.
- `team_onboarding/default/software_development/general/team/incident_loop.md`
  - Trigger: something that people use is broken or does harm now, an alarm goes off, or an incident ticket
    gives you the turn.
- `team_onboarding/default/software_development/general/team/running_loop.md`
  - Trigger: people use the software, and something comes in from outside or is due.
- `team_onboarding/default/software_development/general/team/moving_loop.md`
  - Trigger: your look finds something that `find_what_is_stuck.md` doesn't settle: two pieces that clash,
    tests that are red for everybody, or an agent that did harm.
- `team_onboarding/default/software_development/project_manager/working/turn_a_design_into_tickets.md`
  - Trigger: the owner has signed off a design, or the design engineer lists what no longer matches one.
- `team_onboarding/default/software_development/project_manager/working/start_an_agent.md`
  - Trigger: a required role isn't running, or a role has more work than it can carry.
- `team_onboarding/default/software_development/project_manager/working/read_a_report.md`
  - Trigger: a role says "done", "fixed" or "tested".
- `team_onboarding/default/software_development/project_manager/working/let_somebody_try_it.md`
  - Trigger: a release is ready to be tried.
- `team_onboarding/default/software_development/project_manager/working/pass_on_a_rule.md`
  - Trigger: the owner says a rule, or another role has heard one.
- `team_onboarding/default/software_development/project_manager/working/replan.md`
  - Trigger: a design change moves the order or a promised day, something slipped, or the owner wants
    something else first.
- `team_onboarding/default/software_development/project_manager/working/close_a_plan.md`
  - Trigger: the last piece of a plan is confirmed or dropped.
- `team_onboarding/default/software_development/project_manager/working/stop_or_pause_a_plan.md`
  - Trigger: the owner has decided to stop or pause a plan.
- `team_onboarding/default/software_development/project_manager/working/take_over_a_project.md`
  - Trigger: the team starts in a project that has code already, or tickets from before.
- `team_onboarding/default/software_development/project_manager/working/update_context_compass.md`
  - Trigger: a new version of Context Compass is out.
- `team_onboarding/default/software_development/project_manager/subjects/choose_among_wishes.md`
  - Trigger: there are more wishes than the team can build.
- `team_onboarding/default/software_development/project_manager/subjects/choose_how_to_run_the_work.md`
  - Trigger: the way of working gets chosen or changed.
- `team_onboarding/default/software_development/project_manager/subjects/cut_and_order_the_work.md`
  - Trigger: you turn a design into pieces.
- `team_onboarding/default/software_development/project_manager/subjects/forecasts_and_promises.md`
  - Trigger: somebody asks when it will be finished or what could go wrong, or a promise is in danger.
- `team_onboarding/default/software_development/project_manager/subjects/how_much_an_agent_can_carry.md`
  - Trigger: a piece looks too big for one agent, or has to be cut while it runs.
- `team_onboarding/default/software_development/project_manager/subjects/learn_from_a_finished_plan.md`
  - Trigger: a plan closes, the same mistake is back, or a release went wrong.
- `team_onboarding/default/software_development/project_manager/subjects/look_after_a_live_service.md`
  - Trigger: people use the software, and the service ticket has to be set up or looked at.
- `team_onboarding/default/software_development/project_manager/subjects/several_plans_at_once.md`
  - Trigger: a second plan starts while one is running, or two plans need the same agent.
- `team_onboarding/default/software_development/project_manager/subjects/what_it_costs.md`
  - Trigger: the owner or the architect asks what something costs.
- `team_onboarding/default/software_development/project_manager/subjects/when_it_breaks.md`
  - Trigger: something that people use is broken now.
- `team_onboarding/default/software_development/project_manager/subjects/when_two_people_decide.md`
  - Trigger: two people have a say and tell the team different things.
