# Replan

Purpose
- Change the order of the work when something changed, and hold only what is really affected.

Use it when
- The design changed so that the order, the size of a piece or a promised day changes with it. When the architect has only written an answer into a design patch, a line on the waiting ticket is enough. New pieces that leave the order, the sizes and the promised days as they are go on the plan ticket, with the reason in a comment.
- The order has to change because something slipped, or the owner wants something else first.

Steps
1. Message whoever is building on the old version right now: stop here, and keep what you have. Then write down what changed. When it's a goal, or something that no line of the design is about, open a design session for it, and give it to the architect. What comes out of it gets a plan of its own, so that this one can still be finished.
2. Go through the pieces and ask of each one: would its result still be right?
3. Hold only the pieces where the answer is no. Their first line names the developer who gets them next, so that nobody has to wait for you when the reason is gone. Where somebody has the turn, say it in a comment, and they put it on the ticket.
4. Work out the new order, and what you expect now (`subjects/forecasts_and_promises.md`). If it delays something that the owner has promised, or was promised, that's a decision for the owner (`working/put_a_decision_to_the_owner.md`). Until they answer, the old promise stands.
5. A piece that the owner drops is closed, with the reason at its top. Before that, see that it leaves no wrong documents behind. The developer says what is already in the code, and whether it stays. The design engineer marks the docs patch "dropped", with the reason, and the architect does the same with the lines of the design patch, and takes them out of the HLD. A folder goes to `completed/` when nothing else in it waits. The design docs never had them.
6. Tell every agent it touches what to do now.

Write down
- The replan ticket, the plan ticket, and your comment on the Plan Board.

Stop when
- The order depends on something only the owner can say.

Done when
- Nobody is working on something that will be thrown away.
