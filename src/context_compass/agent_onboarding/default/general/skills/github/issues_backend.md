# GitHub Issues backend

This skill applies only when `work_tracking.backend: github_issues`. Tickets and
every board live in GitHub Issues in the repository named by
`work_tracking.github_issues.repository`. This file describes the mechanics. Use
the GitHub tools your harness provides; it names no tool.

## Access

You need read and write access to that repository's issues, comments and
labels. If you lack it, or GitHub denies an operation, stop and raise the gap to
your owner. Never switch to local boards, another account, another repository or
another backend to work around it. Keep the repository private, unless the owner has
decided otherwise: everything posted to a public repository is public.

## Records

| Record | What it holds | Who writes it |
| --- | --- | --- |
| Header issue | one per repository, label `cc-header`, pinned when possible: how these boards work, plus the owner's notes | its holder at setup or upgrade; the owner edits the notes |
| Attention Board, Plan Board | one issue each, label `cc-board`, pinned when possible: a short fixed text, then one comment per agent | each agent its own comment; the text only at setup or upgrade |
| Ticket issue | one Epic, Story or Task, label `cc-epic`, `cc-story` or `cc-task`: the ticket template plus a `## Route` section | the ticket's holder |
| Agent card | one comment per agent per ticket | that agent |
| Event | one comment per claim, release, message or other event | anyone; never edited |
| Agent issue | only with the `mailbox` transport: one per agent, titled `Agent: <AGENT_NAME>`, label `cc-agent`, where its messages arrive | that agent |

Accounts may be shared, so GitHub's author field does not identify an agent.
The name in a record's marker does. Edit only the comments and the agent issue
that carry your name, and only the bodies you hold.

```text
<!-- cc-card: <AGENT_NAME> -->
**Card: <AGENT_NAME>** | role: primary, review or support | updated <ISO-8601 UTC>
STEP: <what you are doing now>
FINDINGS: <results not yet promoted, with evidence links>
NEXT: <one concrete action>

<!-- cc-event: <type> <AGENT_NAME> -->
**<type>** by <AGENT_NAME> | <ISO-8601 UTC>
<the fields the type needs>
```

Event types: `claim` (ROLE), `release` and `break` (CLAIM: the claim's comment
URL, REASON), `message` and `ack` (the message fields under Presence),
`artifact` (PATH, TYPE, DISPOSITION), `collision` and `duplicate` (REASON and
the affected link).

## Writing without collisions

GitHub has no write lock. A body, title or open/closed state is replaced whole on
every save: the last save wins, with no merge and no error. Comments are separate
records, so posting one never collides with anyone. So every record has one
writer or is append-only.

- **Events** are appended and never edited. Correct one with a new event.
- **Your card and board comments** hold your current state. Edit them in place
  and find them again by their marker, never as "my last comment": on a shared
  account that can be another agent's. Before a card reaches GitHub's
  65,536-character limit, start a new card that links the old one.
- **A body** is saved only by its holder. Read the body and its last-edited time.
  Just before saving, check that time again. After saving, read the edit history
  and confirm no other edit landed between your read and your save. If one did,
  restore the lost text from history, save again and post `collision`. The
  issue's updated time also moves when comments arrive, so it cannot detect body
  edits.
- **Title and open/closed state** are changed only by the holder.
- **Labels and assignees** change one at a time, never by setting the whole
  list. Read them back: GitHub drops label changes from accounts without push
  access without an error.
- **Volume.** GitHub limits content writes to about 80 a minute and 500 an hour
  per account, shared by every agent using it. Post events and card updates for
  state changes, not for every step.
- **Size.** A comment holds up to 65,536 characters. GitHub refuses to create an
  issue whose body is longer than that, but an edit can grow a body to 262,144.
  Create a longer ticket with a short body that carries its ID, then save the
  full body as its first edit. Before a body nears 262,144, its holder promotes
  any pending comments, moves the oldest `## Notes` entries verbatim and in order
  into comments, leaves a pointer line in their place, and moves the promotion
  stamp past those comments.

## Claims

A claim is the write lock for a ticket.

1. To take a ticket, post `claim` with `ROLE: primary`, then re-read the issue's
   comments.
2. You hold the ticket only if yours is the earliest `primary` claim that no later
   `release` or `break` names. If you are not first, post `release` for your
   claim and do not act as holder. Claim again after the holder releases.
3. `review` and `support` claims say what you are doing. Any number may be open,
   and none grants the body.
4. Release before a handoff. Closing the issue releases every claim on it.
   With a team on, whoever opens a ticket for somebody else needs no claim: the first
   line names that agent from the start. What the next agent needs stands in the
   parts of the ticket.
   When a closed ticket turns out to say something wrong, claim it, correct that
   sentence with your name and the day, and release it.
5. Post `break` against a claim, with the reason, only when its holder is
   `departed` or stale (see Presence), or the owner tells you to. Then claim
   normally. With a team on, the project manager may do this too, once it has asked
   the holder and had no answer by its next look.

The holder is the ticket's only body writer. An assignee or label showing the
holder is a display hint, never the source of truth.

## Promotion

The holder copies what matters from cards and events into the body: findings
into `## Notes`, decisions and dispositions into their sections. Promotion adds;
it never rewrites another agent's text. After promoting, the holder ends the body
with `<!-- cc-promoted-through: <comment URL> -->`. Readers take the body plus
every comment after that stamp.

## The boards in this mode

The Attention Board and the Plan Board are two issues labelled `cc-board`. Their
text stays as it is. You keep one comment on each board and edit it in place:

```text
<!-- cc-board: <AGENT_NAME> -->
**<AGENT_NAME>** | active | last checked 2026-01-31 14:05
- #123 started 2026-01-31 14:05, **waiting for the owner** since 2026-01-31 15:10: which fix to use
- #120 started 2026-01-30 09:10, finished 2026-01-30 16:40
```

- **Attention Board**: the tickets you work on, newest first. Add a line when you
  start one and its finish time when you are done. Take the line off if you hand
  the ticket over unfinished. Keep your last ten finished tickets.
- **Plan Board**: the same marker and name, then a numbered list of the tickets you
  do next, in the order your owner or lead gave you. Take one off when you start
  it. Listing a ticket does not claim it.
- **Waiting for the owner**: when a ticket you hold or filed needs the owner, say
  so on its line, on either board, with the time it started waiting and a few
  words on what is needed. If it has no line yet, add it at the end of your Plan
  Board list, decisions first. Do the same for a ticket whose agent has left.
  Leave out what the owner has parked and what must wait for another ticket. Take
  the words off once it is settled.
- Otherwise write only ticket numbers and times (UTC); GitHub adds the titles.
  Findings, decisions and blockers belong on the ticket.
- When an agent has left for good, delete its comments on the owner's word.
- With a team on, your role stands after your name, as in
  `**dev_2** | engineer | active | last checked 2026-01-31 14:05`. On the Plan Board,
  the project manager's comment holds the order for everybody. The forms are in
  `templates/boards/`.
  When you hand a ticket on, take it off your line. It comes back with your next turn,
  and with the time at which that one started.

Wherever Context Compass names a local board, use its GitHub form:

| Local board | In `github_issues` mode |
| --- | --- |
| `attention_board.md` active row | a line with no finish time in the agent's Attention Board comment |
| `attention_board.md` row details | the ticket's `## Route` section |
| Recently closed anchors | the lines with a finish time |
| Cross-agent flags | a message to each agent concerned, with the facts on the ticket |
| Message alerts | none: unacknowledged `message` events on the recipient's agent issue are the alert |
| `issue_board.md` claims | `claim`, `release` and `break` events on each ticket |
| `mailbox_board.md` Checked-In Agents | the name line of each Attention Board comment |
| `mailbox_board.md` Messages | `message` events on the recipient's agent issue |
| `mailbox_board.md` Notes | the `## Notes` of a ticket you hold |
| `artifact_board.md` | the ticket's Artifact Links section; dispositions apply at closure |
| `context_management/context_board.md` | the ticket's Context Management section and its `Context ID` values |
| Board Notes regions | the header issue's owner-notes region |

```text
## Route
- status: ready, in_progress, blocked or review
- mode: <mode>
- next: <one concrete action>
- outcome: <what done looks like>
- exit_signal: <what ends or switches this route>
- blocker: none or <the blocker>
- resume_hierarchy: <parent-first Issue URLs ending at this ticket>
- updated_at: <ISO-8601 UTC>
```

With a team on, the three lines at the top of a ticket are its Route: whose turn it
is, the next action, and what is on hold.

Artifact files, context packs, system documents and special instructions stay in
the repository, and tickets link them. Gates keep their meaning: "an active
attention row routing to the ticket" is a line for it with no finish time in your
Attention Board comment, on a ticket you hold.

## Presence

Session identity, authorization and presence values follow
`agent_session_state.md`. Only the store differs: the name line of your Attention
Board comment.

- **Check in** as your first authorized action. Find your Attention Board comment
  by its marker, or post it, and set `active` and the time.
- **Stay current.** Update `last checked` whenever you read your messages, and at
  each state check under a chat transport (`codex_mcp` or
  `claude_internal_communication`).
- **Messages** (`mailbox` transport only). They arrive on your agent issue. Use
  your open `Agent: <AGENT_NAME>` issue, reopen your closed one, or create it as
  `github/issues_setup.md` describes. A `message` event there carries TO, FROM,
  DATETIME, TYPE (HANDOFF, NOTICE, QUESTION or ACK), CLAIM, EVIDENCE and
  ACK_REQUESTED. To consume one, copy actionable content into your active ticket,
  post `ack` naming the message, and move your agent issue's promotion stamp past
  it. Under a chat transport, messages travel through that transport and you need
  no agent issue.
- **Check out** when your session ends: release your claims, set each of your
  cards' STEP to `checked out`, set `departed` on your Attention Board comment,
  and close your agent issue if you have one.
- **Stale agents.** An `active` agent whose `last checked` is more than a day old
  is stale. During your own check-in you may `break` its claims with that reason.
  Leave its comments alone.

## Tickets

The shared ticket rules apply: templates, Status, Notes, the microcycle and
closure. The ticket body is canonical and its Status drives routing; GitHub's
open/closed state follows it. Close only after `Status: done`, the completion
summary and the artifact dispositions are saved and verified; then add the
finish time to your Attention Board comment. Keep parent and child links
explicit in each body; native sub-issues and dependencies may mirror them.

Rules written for plugin mode about Issue tickets apply here unchanged: the body
holds the template, Status and Notes, a full-body update keeps every earlier
note, and closure is verified before and after. Use your GitHub tools where they
say the plugin, and claim events where they say `issue_board.md`.

## Recovery

After compaction or handoff, re-read the header issue, both boards and their
comments, and the ticket that you go on with (its body plus the comments after its
stamp). Of the other tickets that you hold, the boards are enough. Read one in full
when its work starts or goes on, or when somebody asks about it. With no work under
way, or while it is paused, read none.
Under the `mailbox` transport, also read your agent issue and its unacknowledged
messages. Your own board comments show the ticket you were on and what comes
next. Resume from that ticket's `## Route`.

## Setup

If the repository has no `cc-header` issue, lacks one of its two boards or a label
above, or the header issue's version is older than this install's, follow
`github/issues_setup.md` before other work.
