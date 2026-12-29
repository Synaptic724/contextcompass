# Agent communication backend

Read `agent_communication.backend` from `config/context_compass_config.yaml` after
project instructions and before reading messaging baseline skills. The selected
transport applies to every role inheriting `general`, including recovery
after compaction or handoff. Resolve exactly one transport before agent-to-agent
communication work.

| YAML value | message transport | required general readset |
| --- | --- | --- |
| `custom` | a communication layer of the project's own: a message bus such as NATS, the messaging of an app for agents, a chat, or a tool of the user's. **Requires special instructions** that describe it | shared + custom message baseline, and the page in `special_instructions/` |
| `mailbox` | addressed entries in `mailbox_board.md` plus `attention_board.md` alerts; in `github_issues` mode, `message` events on the recipient's agent issue. Nobody gets woken up | shared + mailbox message baseline (with local boards) |

An absent `agent_communication` block or absent `backend` key means `mailbox`.
A blank value, unknown value, or contradictory configuration blocks
communication work. Do not choose a transport from installed tools, available
plugins, or folder contents.

## When several agents work together, the user chooses the layer

`mailbox` works everywhere without any setup, and suits agents that take turns. As soon as agents have to
reach each other while they work, ask the user to choose a communication layer: "How should your agents reach
each other? It can be anything that you have, such as NATS or the messaging in your app." Say what
each one means for them: does it wake an agent up, and does it reach all of them? With their answer:

1. Write the page together. `examples/communication/` has some that are nearly ready, and a form for any other layer.
2. Put it into `special_instructions/`, where every agent reads it at its start.
3. Set `agent_communication.backend: custom` with their yes, and tell the agents that are running.

## Independence from ticket backend

`agent_communication.backend` and `work_tracking.backend` are independent
selectors. Every combination is supported. Ticket selection never implies
a transport, and transport selection never implies a ticket backend. Resolve
both before work. Missing communication selection defaults to `mailbox`;
missing ticket selection defaults to `local` per `work_tracking_backend.md`.

## Shared state in every mode

Every transport uses the same shared agent-session state store defined in
`agent_session_state.md`. Registration and setup outcomes remain in existing
`mailbox_board.md` sections. No migration or deletion
occurs when switching transports. In `custom` mode read those state sections narrowly and never
read mailbox message instructions, `## Messages`, or `attention_board.md`
message alerts for communication.

In `github_issues` mode the store is each agent's comment on the Attention Board
issue, and `mailbox` messages are events on the recipient's agent issue, as
`github/issues_backend.md` describes. That mode reads no local mailbox file and
not the local mailbox protocol.

## No fallback

If the selected transport, required tools, or contact authority fails, stop
and report the failed operation. Do not switch transports silently, do not
use harness-native tracking as a substitute, and do not use CLI authentication
as a substitute for the selected path. Selecting `custom` does not grant
contact authority or permission to create agents.

## Older configuration

Older installs without this block continue on `mailbox` with unchanged semantics.
Up to 3.4, two layers had a value of their own. They go on working, and count as `custom`:

| Older value | Read this page as if it stood in `special_instructions/` |
| --- | --- |
| `claude_internal_communication` | `examples/communication/claude_code.md` |
| `codex_mcp` | `examples/communication/codex.md` |

When you meet one, tell the user, and offer to copy the page into `special_instructions/` and to write `custom`.
