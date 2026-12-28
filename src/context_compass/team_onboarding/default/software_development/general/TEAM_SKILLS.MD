# TEAM_SKILLS.MD - general

Purpose
- Say what every role reads for working in a team, while `team.enabled` in the config is `true`.
- Read it after the `SKILLS.MD` files of your role, and then the one in `team_onboarding/default/software_development/<your role>/`. When there is none, such as for a role in `user_defined/`, take the one of the closest role that it is built on.
- Then look for a file with the name of your role in `config/roles/`, or of the closest role that it is built on. Read it, and what it names, by the rules on the list of your role. The files of the other roles aren't for you.

Rules for everybody in a team
- **When you open a page in a role's folder, Claude Code shows you the `AGENTS.MD` of that folder, too.** It's meant for whoever has that role.
- **The box with which the app ends a turn is a message to the owner.** Use it. The state of the work still stands on the ticket.
- **An UNKNOWN is settled by whoever may look.** The project manager doesn't read code, and the architect only while `design.architect_reads_code` in the config isn't `false`. For whoever may not look, a developer's answer on the ticket, with its evidence, meets the gate in `unknowns_gate_reference.md`.
- **After a compaction, open again what you work with.** Every trigger counts anew, too. When only the computer was restarted, and your conversation is still there, look at what has changed on your tickets and in the folder.
- **After an upgrade of Context Compass,** read again what has changed on your lists, and each changed page that you've opened for your ticket, before you go on. The commit of the upgrade shows which files those are. Until then, you work by the old rules.

Team baseline
- `team_onboarding/default/software_development/general/team/team_rules.md`
- `team_onboarding/default/software_development/general/team/tickets_and_boards.md`

On-demand team skills (lazy readset index)
- `team_onboarding/default/software_development/general/team/set_up_github.md`
  - Covers: the labels and forms of a team's tickets, and who refreshes the boards.
  - Trigger: the team is switched on, a new version of Context Compass is in, or a label of a team's ticket is missing.
