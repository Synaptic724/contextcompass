<!-- What the project manager writes in its comment on the Plan Board. With the team on, this comment holds the order for everybody, so nobody else needs one there. Nobody edits the text of the board. Times are UTC. Structure only: no hostnames, passwords or other private details. -->

```text
<!-- cc-board: AGENT_NAME -->
**AGENT_NAME** | project_manager | active | last checked 2026-01-31 14:05

**Promised**
- <what, to whom, and for which day>. Today it looks like <day>. #<plan ticket>

**Cycle:** <its name>, <its limit>, <how many are open>

**Now**
- #<ticket> <agent>, <stage>, started <day>

**Next in line**
1. #<ticket> waits for <nothing, or what>
2. <a piece without a ticket of its own>, #<plan ticket>

**Waiting for the owner**
- #<ticket> since <day and time>: <the question, or what they have to do or get, in a few words, and until when it helps>
- #<ticket> since <day and time>: sign off `<patch folder>`, <which files>. <what waits for it>
```

- **Waiting for the owner:** only what stands on no agent's line on the Attention Board. Those are mostly decision tickets, and the tickets of an agent that has left. A design that waits for its sign-off always stands here, with its folder, also while the architect asks.
- **Leave out** what is closed, and what the owner has parked. Leave out the line on the cycle when there is none.
- **The ticket is right** when it and this comment disagree.
