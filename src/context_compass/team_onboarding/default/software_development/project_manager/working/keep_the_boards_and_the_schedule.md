# Keep the boards and the schedule: in a team

Purpose
- Keep the two boards right, so that the whole team plans by the same order.

Use it when
- A look is finished, or the plan has changed.

Steps
1. You have one comment on each board. Everybody else has one on the Attention Board only. Write both again from the tickets, not from memory. Nobody edits the text of a board, or somebody else's comment. The one exception is yours: after an upgrade of Context Compass, you refresh the text of both boards. Yours on the Plan Board holds the order for the whole team. Yours on the Attention Board says what is ready, what is stuck, and what doesn't fit together. The others' comments show you who is running, on what, and what waits for the owner.
2. Begin each with your name line, with the time of this look: `**pm_1** | project_manager | active | last checked 2026-01-31 14:05`. On the Attention Board, the next look follows: `, next look 2026-01-31 18:00`. When that time is old, everyone can see that you aren't running.
3. A piece without a ticket of its own points to the plan ticket.
5. Put a docs health check in the schedule too, before a release and before a large change. You may ask for one by yourself.

What goes in which comment
- Plan Board: In what order are we doing things? What was promised for which day stands at the top, with the cycle and its limit if there is one. Then: Now, Next in line, Waiting for the owner. The last one is only for what stands on no agent's own line, such as your decision tickets. One exception: every design that waits for its sign-off stands there, with its patch folder, also while the architect asks. So nobody needs a list of drafts.
- Attention Board: What needs someone right now? Ready to start, Stuck or quiet, Records that disagree. Who is working on what, and which of those tickets wait for the owner, stands in the others' own comments.
- Their layouts are `templates/boards/plan-board.md` and `templates/boards/attention-board.md`.

After you were interrupted or compacted
- Read the tickets, not your memory, and write your two comments again from them.

Stop when
- A ticket contradicts itself. That goes in your comment on the Attention Board, under "Records that disagree".

Done when
- Somebody who reads only the boards knows where things stand.

Watch for
- **An old comment on a board.** The others plan by the order that yours shows.
