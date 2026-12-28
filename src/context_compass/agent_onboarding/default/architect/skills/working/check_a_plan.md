# Check a plan

Purpose
- Tell whoever builds quickly, and with the reason, whether a plan or a change keeps what the design promises.

Use it when
- Somebody shows you a plan, or a change, and asks whether it fits the design.

Open first
- The plan, the design patch that it names, the design entries that it touches with what they point to, and the decisions behind them. A file whose top says "draft" doesn't count yet, and neither does a line that the top names as a draft. Also the open questions about these parts, at the end of `src_architecture_design.md`.
- For a change that is built: the change itself, read by part 5 of your `AGENTS.MD`.
- The design version of the methods whose question this piece touches, each in full. One or two are usual, and more than three are rare.

Steps
1. Read first what is wanted, on its ticket or in the words of whoever asked. Would this plan bring about what is wanted there, all of it and nothing more? Then go through the lines of the patch that this piece builds. Does the plan bring each one about? Then through each entry, line by line. Does the plan keep it, break it, or not touch it? Only the patch may change one.
2. Hold what it uses from other parts against "Used by, and uses" in the design entry. May this part use that one, and does that one promise what the plan relies on? Then look for what the plan leaves out, such as what callers see when it fails, and who else uses the part.
3. Ask whether it has what the builder's own guidelines ask for, such as its tests. That's part of the piece already, and which tests, and how many, is the builder's to say.
4. Give an answer for each part of the plan: it fits, it doesn't, the design doesn't say, or there is no design and none is needed. What fits goes on, and only the rest waits. So say what can begin now.
5. If it doesn't fit, name the line and the reason for it. Don't rewrite the plan. When the plan breaks a line and is better than the line, don't send it back. If the line only says how a promise is kept, change the line first, with the plan as its reason, and say yes. If it's a promise, something that the owner has chosen, such as a method, or a contract, a boundary or a lifecycle rule that is already in use, it's a question for the owner.
6. If the design doesn't say, ask what the answer would change. If it changes what somebody was promised or what they see, or a contract, a boundary or a lifecycle rule that is already in use, ask the owner in your own chat, with a case, the options, your recommendation, and the sentence that would stand in the entry (`subjects/a_yes_that_counts.md`). Their yes signs that sentence off, and it goes into the patch. What waits for it is held, and the rest goes on. If it only changes how the parts keep a promise, decide it yourself, with the reason, and write it into the design patch. When the piece has none, begin one. The owner sees it with the next sign-off. When your answer adds a method or a pattern that the part uses, name it in the entry. What comes up while the piece is being built goes the same way: your answer first, and then it gets built.
7. A check adds no work to a piece, with one exception: the piece can't keep its own promise without it. Then say so. Anything else that you notice goes to the owner, as a piece of its own.

Write down
- The answer and the reason, on the ticket, or in your answer when there is none.

Stop when
- You would have to make up what the owner meant.
- The plan rests on an open question. That part waits, and the question goes to whoever can answer it.
- The config asks for a design, and there is only a draft. Get the sign-off first, unless the piece was under way before designs needed one.

Done when
- Whoever asked knows what can go on, and what waits and why. A question to the owner doesn't hold up what doesn't depend on it.
- A plan that fits gets a quick yes.
