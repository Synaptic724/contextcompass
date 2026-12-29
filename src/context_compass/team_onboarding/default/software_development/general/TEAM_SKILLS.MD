# TEAM_SKILLS.MD - general

Purpose
- Say what every role reads for working in a team, while `team.enabled` in the config is `true`. Read it after the `SKILLS.MD` files of your role.
- Then read the list in the folder of your role beside it. When there is none, such as for a role in `user_defined/`, take the one of the closest role that it's built on.
- With another `team.kind` in the config, the page of that team counts in place of `team_onboarding/default/software_development/TEAM.MD`.

On the team's pages, `pairs/`, `playbooks/`, `engineer/CAPTAIN.MD` and `WHO_IS_WHO.MD` are short for the ones in
`team_onboarding/default/software_development/`.

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery.
- **On-demand** entries are read in full when their trigger fires.

Team baseline
- `team_onboarding/default/general/TEAM.MD`
- `team_onboarding/default/software_development/TEAM.MD`
- `team_onboarding/default/software_development/WHO_IS_WHO.MD`
- `team_onboarding/default/software_development/PLAYBOOKS.MD`
- `team_onboarding/default/software_development/playbooks/watching_for_drift.md`

On-demand team skills (lazy readset index)
- `team_onboarding/default/software_development/playbooks/a_new_project.md`
  - Covers: getting to know a project together, and settling how you work.
  - Trigger: nothing is there yet, or only an idea, or a team starts in a project.
- `team_onboarding/default/software_development/playbooks/adding_a_feature.md`
  - Covers: ways to bring something new into what is there.
  - Trigger: a feature comes in, or you get a piece of one for the first time.
- `team_onboarding/default/software_development/playbooks/the_design_doesnt_fit.md`
  - Covers: what you can do when design and code say different things.
  - Trigger: you can't build what the design says, or somebody tells you that yours doesn't fit.
- `team_onboarding/default/software_development/playbooks/the_plan_changes.md`
  - Covers: how a change of mind gets through to everybody, and what happens to what is built already.
  - Trigger: the owner wants something otherwise while it's being built, or something more urgent comes in.
- `team_onboarding/default/software_development/playbooks/keeping_it_going.md`
  - Covers: how the roles share the work in maintenance.
  - Trigger: `phase` in `config/roles/general.yaml` says maintenance, or people use what you've built.
- `team_onboarding/default/software_development/playbooks/finding_defects.md`
  - Covers: noticing, sorting and repairing what is wrong.
  - Trigger: a defect comes in, or you look for some.
- `team_onboarding/default/software_development/playbooks/managing_the_environment.md`
  - Covers: releases, backups, libraries, access, and what it runs on.
  - Trigger: a version goes out, or something about what it runs on changes.
- `team_onboarding/default/software_development/playbooks/something_is_broken_now.md`
  - Covers: who does what while people are stuck.
  - Trigger: people can't do what they were promised, or wrong data or messages go out. Before anybody acts.
- `team_onboarding/default/software_development/playbooks/old_code.md`
  - Covers: code that nobody has a design or docs for.
  - Trigger: work is about to touch such a part.
- `team_onboarding/default/software_development/SET_UP_GITHUB.MD`
  - Covers: the labels and forms of a team's tickets.
  - Trigger: the team is switched on with `github_issues`, a new version of Context Compass is in, or a label is missing.
