# Agent session state

Shared registration and setup-outcome duties that hold in
both communication modes. The store remains existing `mailbox_board.md`
sections. No columns are renamed and no state is migrated or deleted by
selecting a transport. This document extracts the shared duties; it does not
replace the board schema.

## Store

Use `mailbox_board.md` inside its USER-DEFINED region:

- `## Checked-In Agents` roster rows for session presence.
- `## Notes` associated with the session key for harness setup outcomes per
  `harness_custom_instructions.md`.

In `github_issues` mode the store is your comment on the Attention Board issue
instead: its name line holds your presence and last check, as
`github/issues_backend.md` describes, and a setup outcome goes into the
`## Notes` of a ticket you hold. The duties below are unchanged, except that an
old last check is itself the stale mark; read "row" as that line.

## Session identity

Prefer an exposed native session ID for the session key. If none is
available, establish the key from the runtime owner and the first check-in
UTC timestamp. Keep it for this session, even when the certified name
changes, and preserve it across recovery. Do not emit the session key as a
response suffix or generate a new session key for each response.

Column order and message schema elsewhere on the board are unchanged. Boards
hold references and responsibility; detailed history lives in tickets.

## Roster row form

- Add or update your row in `## Checked-In Agents` exactly as:
  `| <agent_name> | <owner> | <checked_in_at> | <last_checked> | active |`
- `checked_in_at` is set when you first check in for the session.
- `last_checked` updates every time you read the message section in mailbox
  mode; that refresh behavior is retained. In `codex_mcp` or
  `claude_internal_communication` mode update it on each narrow state
  check-in pass.
- When your session ends deliberately, set presence to `departed`. Stale
  marking applies only to `active` rows older than one day and may be set by
  any agent during its own check-in.

## Authorization

Reading state rows is allowed during onboarding and re-onboarding. Writing
rows waits for effective onboarding authorization as defined by `AGENTS.MD`
and the Project Instructions Bootstrap, with a known owner-provided or
project-instructed agent name. Names must never be guessed.
There is no pre-authorization write exception with or without a waiver.

First authorized actions, in order, include writing the check-in row,
then consuming only the sections allowed by the selected transport.

## Narrow reads in chat transports

In `codex_mcp` or `claude_internal_communication` mode, read only `## Checked-In Agents`
and relevant session `## Notes` above. Never read
mailbox message instructions, `## Messages`, or `attention_board.md`
message alerts for communication. Existing user-region names and table columns
stay unchanged.

## Concurrency

Re-read before editing shared state. Maintain only your own check-in row
and your own setup outcome. Never delete or edit rows owned by other agents,
except stale-marking an old `active` presence row during your own check-in.
On a write conflict, re-read and retry against current content without
overwriting the concurrent change of another agent.

Timestamps are ISO-8601 UTC. When a session ends deliberately, set presence
to `departed`. Keep the stable session key when the certified name changes
during re-onboarding.

## References

Communication protocol references are conditional, not extra shared reads.
Read only the protocol selected by `agent_communication.backend`.

- `AGENTS.MD`
- `agent_onboarding/default/general/skills/agent_communication_backend.md`
- `agent_onboarding/default/general/skills/harness_custom_instructions.md`
- `agent_onboarding/default/general/skills/mailbox_protocol.md`
- `agent_onboarding/default/general/skills/codex_mcp.md`
- `agent_onboarding/default/general/skills/claude_internal_communication.md`
- `mailbox_board.md`
