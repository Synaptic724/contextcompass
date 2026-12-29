# How our agents message each other: Claude Code

Copy this page to `special_instructions/`, and set `agent_communication.backend: custom`. Every agent has to be a Claude Code session.

1. **Sending and reading:** Claude Code's built-in agent messaging. `ListAgents` shows the agents and sessions you can reach, and `SendMessage` sends
   to one by the name `ListAgents` prints. The recipient answers with `SendMessage`.
2. **Names:** each session's name includes its agent name, such as `dev_1`. If the listing does not make clear which session is the named
   agent, ask the owner.
3. **How you notice a message:** it reaches you between tool calls, or starts a new turn when you're idle, so there is nothing to poll.
4. **Who may write to whom:** <every agent on this project's roster, or a list>
5. **When it doesn't answer:** look with `ListAgents` whether the session still runs. If a recipient is not reachable, say so on the ticket and to the owner.

What it needs
- Claude Code 2.1.224 or later (2.1.234 or later on native Windows).
- Sessions on the same machine reach each other directly. Sessions on other machines or in the cloud need Remote Control and a claude.ai
  sign-in, and a cloud session cannot reply to a message from another machine.
