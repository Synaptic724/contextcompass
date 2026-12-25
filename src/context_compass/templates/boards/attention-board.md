<!-- What the team writes on the Attention Board. Each agent has one comment there, finds it by the marker in its first line, and changes only its own. Nobody edits the text of the board. Times are UTC. Structure only: no hostnames, passwords or other private details. -->

**Every agent:** its role, and the tickets it works on, newest first. Keep the last ten that are finished.

```text
<!-- cc-board: AGENT_NAME -->
**AGENT_NAME** | <role> | active | last checked 2026-01-31 14:05
- #<ticket> started <day and time>, **waiting for the owner** since <day and time>: <what is needed>
- #<ticket> started <day and time>, finished <day and time>
```

**The project manager** also says what needs someone right now:

```text
<!-- cc-board: AGENT_NAME -->
**AGENT_NAME** | project_manager | active | last checked 2026-01-31 14:05, next look 2026-01-31 18:00
- #<ticket> started <day and time>, <your own turn on it>

**Ready to start**
- #<ticket> for <role, or agent>

**Stuck or quiet**
- #<ticket> <what is missing, who can give it, and when it was asked>

**Records that disagree**
- #<ticket> <what disagrees, and who puts it right>
```

- **A ticket that waits for the owner** stands on the line of the agent who holds it, and nowhere else, except a design that waits for its sign-off. When it stands on nobody's line, such as a decision ticket, it's in the project manager's comment on the Plan Board.
- **Leave out** a heading with nothing under it.
- **The ticket is right** when it and this comment disagree.
