# Set up GitHub for a team

Purpose
- Say what a team needs in GitHub, beyond the labels, the header issue and the two boards that `agent_onboarding/default/general/skills/github/issues_setup.md` sets up.

Use it when
- A team is switched on in a project, or a new version of Context Compass is in
- A ticket form of the team is opened, and its label is missing

Steps
1. Create the labels of the team's ticket forms: `cc-design-change`,
   `cc-design-session`, `cc-recover-design`, `cc-docs-request`,
   `cc-health-check`, `cc-map-system`, `cc-design-ticket`, `cc-pushback`,
   `cc-try-out`, `cc-close-out`, `cc-incident`, `cc-owner-decision`, `cc-plan`,
   `cc-problem`, `cc-release`, `cc-replan` and `cc-service`. GitHub leaves out a
   label that doesn't exist.
2. When the owner wants to open such tickets on GitHub themselves, copy the forms
   from `templates/issues/` into `.github/ISSUE_TEMPLATE/`.
3. After an upgrade, the project manager refreshes the header and the text of both
   boards. While it isn't awake, the first agent that sees the old version does, and
   claims the header issue before that. Nobody changes the text of a board at any
   other time.
4. Look whether git leaves out a file in `special_instructions/`:
   `git status --short --ignored -- context_compass/special_instructions`. An agent in
   the cloud, in another clone or in a worktree never sees such a rule. Tell the owner.
   They decide whether it goes in, above all when the repository is public.
