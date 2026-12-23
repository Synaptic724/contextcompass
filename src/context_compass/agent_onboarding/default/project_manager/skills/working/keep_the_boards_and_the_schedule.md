# Keep the boards and the schedule

Purpose
- Let anybody see where things stand, and make sure that somebody looks again.

Use it when
- A look is finished, or the plan has changed.

Steps
1. You have one comment on each board. Everybody else has one on the Attention Board only. Write both again from the tickets, not from memory. Never change the text of a board, or somebody else's comment.
2. Begin each with your name line, with the time of this look: `**pm_1** | project_manager | active | last checked 2026-01-31 14:05`.
3. Give every line its ticket. A piece without a ticket of its own points to the plan ticket. Leave out what is closed, and what the owner has parked.
4. Set the next look. Soon when a date is close or something is stuck, later when everything is moving, in a week or on the next date when only a service ticket is open, and none when nothing is open.
5. Write in the schedule when to look, and at what: the open tickets, a piece that starts at a set time, a date that matters, something that is due on a service ticket, a docs health check, the day on which an agent's work ends, or the end of a long test run. Nothing about where the work stands.

What goes in which comment
- Plan Board: In what order are we doing things? What was promised for which day stands at the top, with the cycle and its limit if there is one. Then: Now, Next in line, Waiting for the owner. The last one is only for what stands on no agent's own line, such as your decision tickets.
- Attention Board: What needs someone right now? Ready to start, Stuck or quiet, Records that disagree. Who is working on what, and which of those tickets wait for the owner, stands in the others' own comments.
- Their layouts are `templates/boards/plan-board.md` and `templates/boards/attention-board.md`.

Write down
- Your two comments, and one entry in the schedule.

Stop when
- A ticket contradicts itself. That goes in your comment on the Attention Board, under "Records that disagree".

Done when
- Somebody who reads only the boards knows where things stand.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
