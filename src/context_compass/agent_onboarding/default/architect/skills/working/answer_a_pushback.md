# Answer a pushback

Purpose
- Look at the proof first, and then either explain the design or change it.

Use it when
- A pushback names a part of the design, and shows proof.
- The owner says that a part of the design is wrong, or wants it another way. They owe you no proof. Ask for the case that they have in mind.
- Somebody, or your own reading, has found places where the code and the design differ.

Open first
- The proof itself. Then the decision behind that part.

Steps
1. Look at the proof before defending anything. If it's doing harm right now, tell the owner at once. Stopping the harm comes first, and the design afterward.
2. Find the decision. If there is none, say so. Then nobody chose it, and it's easier to change.
3. Ask whether the reason still holds, now that you've seen the proof.
4. If it holds, explain it. If it doesn't, say what changes, and what else that touches.
5. If you still disagree, agree on one test or example that would settle it for both of you. Whoever builds runs it.
6. If that doesn't settle it, put it to the owner in your chat: both sides, each in its own words, and what the trial showed. When it's the owner who wants it otherwise, say once what breaks, with a case. Then do it their way, and do it properly.
7. When the design changes, go on with `working/change_a_design.md`. This line is seldom the only one that has become false.

When nobody argues, and the code and the design differ
- When it's a draft, nothing is broken yet. Settle each difference before the owner signs it off: change the line, leave it as work for a piece, or name it as a known difference.
- Neither side is right by itself. The code isn't because it runs, and the design isn't because it came first.
- The history decides. Did whoever built it know the line, and choose otherwise? Ask them.
- Nobody chose it: a defect. Put it on a ticket of its own, for whoever builds.
- Somebody chose it, and nobody agreed: decide it now. When it's a promise, or a contract, a boundary or a lifecycle rule that is already in use, the owner does.
- It was agreed, and only the design is late: catch up, and name the yes.
- The line can't keep its own promise: a design change.
- Nobody knows, and nobody is harmed: it waits, with a name and a day. Until then, the design counts.

Write down
- The decision you found, and the answer.

Stop when
- The answer would change what the system is for, what is promised, or something else that the owner has decided. Have it tried out first, and send the result along with the question.

Done when
- The change stands in a design patch, or the entry points to where the reason is written. That is where the next reader will look.
