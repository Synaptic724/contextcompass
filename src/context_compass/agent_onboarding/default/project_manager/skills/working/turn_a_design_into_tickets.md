# Turn a design into tickets

Purpose
- Cut an agreed design into ordered pieces that each give a result.

Use it when
- The owner has agreed to a design, and the design docs are written.

Open first
- The design docs, section 2 of the HLD for dates, limits and money, and the design engineer's list of what doesn't match yet.

Steps
1. Check which cycle this plan uses, and that the settings fit together (the list below). If two settings clash, ask the owner first.
2. List everything marked "not built yet", also under "Main parts" and "What holds everywhere". Add the known differences that the owner wants fixed, and the risks in the HLD that the owner wants closed, each with the date or the gate that it has to be closed for.
3. Ask the owner how big a piece should be, if they haven't said: small ones that are each checked alone, or one big change that is tested once.
4. Cut it into pieces that each give a result somebody can use or check, also when that touches more than one part.
5. Work out what each piece needs first. Pieces can run side by side when they change different rules and different files, and don't wait for each other.
6. Write down what was promised: what, to whom, by when, what you expect today, how late is fine, and who may change it. Write down who puts it live, and when.
7. Before the first pieces start, ask the owner two questions, and write the answers on the plan ticket. Who puts it live, and under which rules? The rules belong in `special_instructions/live_system.md`. When that file isn't there yet, draft it, and let the owner agree to it. And what is the number today that this plan should change? Have it counted now, and write down how. Once people use the new version, nobody can count how it was before.
8. Show the owner the order.
9. Put every piece on the plan ticket and in your comment on the Plan Board, and open tickets for the first few only. The rest will change. Until a piece has a ticket of its own, it points to the plan ticket.
10. Ideas from the design session that the owner didn't agree to go on the plan ticket, under "Not in this plan". That ticket stays open, and the design session closes.

Settings that clash
- `scrum`, `xp`, `shape_up` or `evolutionary` with `required_before_code: whole`. The design would be fixed before anybody has seen a result.
- `waterfall` or `v_model` with anything but `whole`. Their phases rest on an agreed design.
- `shape_up`, `hybrid` or `spiral` with `none`. Each of them needs some design before the work is agreed.
Say which two clash and what would go wrong, and ask the owner. Don't choose by yourself.

Write down
- The plan ticket, and your comment on the Plan Board.

Stop when
- Something isn't covered by the design. That goes to the architect.

Done when
- Everything on the list of step 2 is in a piece, or was left out on purpose.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
