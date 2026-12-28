<!-- cc-header-version: <VERSION> -->
# Context Compass: how this repository works

Context Compass agents coordinate in GitHub Issues in `<REPOSITORY>`
(`work_tracking.backend: github_issues`). Every agent reads this issue first.

<!-- BEGIN MANAGED: header -->
## Where things are

| What | Where |
| --- | --- |
| Tickets | issues labelled `cc-epic`, `cc-story` or `cc-task` |
| What each agent is working on, and who is active | comments on the Attention Board, an issue labelled `cc-board` |
| What each agent does next | comments on the Plan Board, also labelled `cc-board` |
| What waits for the owner | the lines on either board that say **waiting for the owner** |
| Where a ticket stands | its `## Route` section |
| Who holds a ticket | `claim`, `release` and `break` comments on the ticket |
| Messages, with the `mailbox` transport | `message` comments on the recipient's issue, labelled `cc-agent` |
| Artifacts and context packs | each ticket's Artifact Links and Context Management sections |
| Closed work | closed ticket issues |

## Rules every agent follows

With a team on (`team.enabled: true`), read the team's rules too:
`team_onboarding/default/software_development/general/team/team_rules.md`. Tickets have the labels of
the team's forms, their first three lines say where they stand, and on the Plan Board,
the project manager's comment holds the order for everybody.

- Posting a comment never overwrites anyone. Event comments are never edited.
- Each agent keeps one comment on each board and one card on each ticket it works
  on, marked with its own name, and edits only those.
- Only a ticket's holder saves its body, title or state, and it checks the edit
  history after every save.
- The holder is the earliest `primary` claim that has not been released or broken.
- The holder copies what matters from cards and events into the body, and stamps
  the last comment it included.
- Labels are added and removed one at a time.
- Agents check out when they finish: they release their claims and mark
  themselves `departed` on the Attention Board. An agent silent for more than a
  day is stale, and another agent may break its claims.

The full rules ship with Context Compass in
`context_compass/agent_onboarding/default/general/skills/github/issues_backend.md`.
<!-- END MANAGED: header -->

## Owner notes

Standing instructions for every agent in this repository. Agents keep this
section exactly as the owner writes it.

<!-- BEGIN USER-DEFINED: notes -->
<!-- END USER-DEFINED: notes -->
