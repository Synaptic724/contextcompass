# Check a plan

Purpose
- Tell a developer quickly, and with the reason, whether the plan keeps what the design promises.

Use it when
- A developer's plan is on the ticket.

Open first
- The plan, the design patch that the ticket names, the design entries that it touches with what they point to, and the decisions behind them. A file whose top says "draft" doesn't count yet, and neither does a line that the top names as a draft. Also the open questions about these parts, at the end of `src_architecture_design.md`.
- The design version of the methods whose question this piece touches. One or two are usual, and more than three are rare. "Rules" and "What to look for in a plan" are enough.

Steps
1. Read part 1 of the ticket first. Would this plan bring about what is wanted there, all of it and nothing more? Then go through the lines of the patch that this piece builds. Does the plan bring each one about? Then through each entry, line by line. Does the plan keep it, break it, or not touch it? Only the patch may change one.
2. Hold the line "What it uses from other parts" against "Used by, and uses" in the design entry. May this part use that one, and does that one promise what the plan relies on? Then look for what the plan leaves out, such as what callers see when it fails, and who else uses the part.
3. Give an answer for each part of the plan: it fits, it doesn't, the design doesn't say, or there is no design and none is needed. What fits goes on, and only the rest waits. So say in part 3 what the next agent can begin with. When the rest isn't settled before the build begins, ask the project manager for a ticket of its own for it. Then this one can go through to the end.
4. If it doesn't fit, name the line and the reason for it. Don't rewrite the plan. When the plan breaks a line and is better than the line, don't send it back. If the line only says how a promise is kept, change the line first, with the plan as its reason, and say yes. If it's a promise, or something that the owner has chosen, such as a method, it's a question for the owner.
5. If the design doesn't say, ask what the answer would change. If it changes what somebody was promised or what they see, ask the owner in your own chat, with a case, the options, your recommendation, and the sentence that would stand in the entry (`subjects/a_yes_that_counts.md`). Their yes signs that sentence off, and it goes into the patch. The question and the answer stand on this ticket. What waits for it goes on the line "On hold", the project manager hears about it, and the rest goes on. If it only changes how the parts keep a promise, decide it yourself, with the reason, and write it into the design patch. When the piece has none, begin one in this ticket's folder. The owner sees it with the next sign-off. What your decision adds to the plan, you write into part 3, and the developer doesn't come back for it. When it adds a method or a pattern that the part uses, add that to the line "The part uses" in part 1, because the turn is yours. What comes in new while the piece is being built goes the same way: your answer first, then the docs patch, when the context docs will have to say something else. Only then does the developer build it. When the code does it already, and only a test is new, no docs patch is needed.
6. A check adds no work to a piece, with one exception: the piece can't keep its own promise without it. Then say so. Anything else that you notice goes to the project manager, as a piece of its own.
7. When the plan says that the context docs stay as they are, write "none needed" in part 4 of the ticket, and give the turn back to the developer.

Write down
- The answer and the reason, in part 3 of the ticket.

Stop when
- You would have to make up what the owner meant.
- The plan rests on an open question. That part waits, and the question goes to whoever can answer it.
- The config asks for a design, and there is only a draft. Get the sign-off first, unless the piece was under way before designs needed one.

Done when
- Whoever is next knows what to do. When it fits, or enough of it to begin: the design engineer, for a docs patch of that part. When nothing can begin, or no docs patch is needed: the developer. A question to the owner doesn't hold up what doesn't depend on it.
- A plan that fits gets a quick yes.
