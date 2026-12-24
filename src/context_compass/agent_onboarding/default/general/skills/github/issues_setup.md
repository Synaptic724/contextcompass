# GitHub Issues setup

This skill sets up a repository for `work_tracking.backend: github_issues`,
refreshes the header issue and the boards after an upgrade, creates an agent
issue and moves a project off local boards. `github/issues_backend.md` defines
the records and write rules used here; follow it throughout.

## Labels

Create each missing label, one at a time: `cc-header`, `cc-board`, `cc-epic`,
`cc-story` and `cc-task`, and `cc-agent` when messages use the `mailbox`
transport. If GitHub refuses, raise it to your owner.

## Header issue

1. Look for an open issue labelled `cc-header`. If there is none, create one
   titled `Context Compass: how this repository works` from
   `templates/github_issues_header.md`. Replace `<VERSION>` with this install's
   Context Compass version and `<REPOSITORY>` with the configured repository, then
   add the `cc-header` label. Pin it if your access allows; pinning is optional.
2. If agents create headers at the same time, the lowest-numbered open
   `cc-header` issue is the header. Close each other one after posting
   `duplicate` with a link to the header.
3. After an upgrade, refresh it: claim the header issue, replace everything
   outside the owner-notes region with the new template, keep the owner-notes
   region exactly as it was, update the version line, run the body check and
   release.

## Boards

1. Look for open issues labelled `cc-board`. Create each missing one from its
   template and add the label: the issue titled `Attention Board` from
   `templates/github_issues_attention_board.md`, and the one titled `Plan Board`
   from `templates/github_issues_plan_board.md`. Pin both if your access allows.
2. If the project already has a board like these without the label, ask your owner
   which one to use before you create another.
3. If agents create the same board at the same time, the lowest-numbered one stays.
   Close the other after posting `duplicate` with a link to it.
4. After an upgrade, replace each board's text with the new template. Leave the
   comments alone.

## With a team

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
4. When a team is switched on in a project that is already running, each agent takes its
   own comment off the Plan Board, as soon as the project manager's stands there.
5. Look whether git leaves out a file in `special_instructions/`:
   `git status --short --ignored -- context_compass/special_instructions`. An agent in
   the cloud, in another clone or in a worktree never sees such a rule. Tell the owner.
   They decide whether it goes in, above all when the repository is public.

## Agent issue

Only with the `mailbox` transport, where it is your inbox. At your first check-in,
create `Agent: <AGENT_NAME>` with the `cc-agent` label if no issue carries your
name. Reopen a closed one rather than creating another. If two open agent issues
carry your name, use the lowest-numbered one and close the other after posting
`duplicate`.

```text
<!-- cc-agent: <AGENT_NAME> -->
# Agent: <AGENT_NAME>
Messages for this agent. The Attention Board shows what it is working on.

<!-- cc-promoted-through: none -->
```

## Projects set up before 2.24.1

Those versions marked active tickets with a `cc-active` label and gave every agent
its own issue. The label is no longer used, and only the `mailbox` transport still
needs an agent issue.

1. Create the `cc-board` label and both boards, and refresh the header issue.
2. Each agent posts its board comments from the tickets it holds.
3. Show the owner the result. On the owner's word, delete the `cc-active` label
   from the repository, which takes it off every ticket, and close the agent
   issues unless messages use the `mailbox` transport.

## Moving from local boards

Only when the owner asks, and only after the tickets are Issues
(`github/migration.md` covers local ticket files and plugin-mode Issues):

1. Choose a quiet point. Every agent consumes its messages, finishes or hands
   off its claimed work, and checks out of the local boards.
2. Create the labels, the header issue and both boards. Every ticket Issue
   carries `cc-epic`, `cc-story` or `cc-task`. Copy the board Notes regions that
   hold notes into the header's owner-notes region; skip empty regions and bare
   headings.
3. For each active row on `attention_board.md`, write the ticket's `## Route`
   section. Its `resume_hierarchy` lists Issue URLs, not file paths.
4. Copy each open artifact and context entry into its ticket's Artifact Links and
   Context Management sections, unless the section already lists it.
5. Show the owner the result. Set `work_tracking.backend: github_issues` only after
   the owner approves it. Then agents check in on the Attention Board, claim their
   tickets afresh and list them: started ones there, `ready` ones on the Plan
   Board. Each agent carries its own setup notes from `mailbox_board.md` into a
   ticket it holds.
6. Leave the local board files in place, and add one line to each board's Notes:
   the date, that it moved to GitHub Issues, and the header issue's link. In this
   mode nothing reads them.
