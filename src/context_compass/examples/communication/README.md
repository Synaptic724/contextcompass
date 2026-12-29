# Ready pages for a communication layer

With `agent_communication.backend: custom`, a page in `special_instructions/` says how your agents message each other. Copy one of these
there, and change what is different in your project. The rules that count for every layer are in
`agent_onboarding/default/general/skills/custom_communication.md`, so the page only has to describe your layer.

| Your agents | Page |
| --- | --- |
| Are all Claude Code sessions | `claude_code.md` |
| Are Codex threads, or reach them over MCP | `codex.md` |
| Use a message bus such as NATS, a chat, or a tool of your own, also when they come from different makers | `your_own_layer.md`, a form to fill in |
