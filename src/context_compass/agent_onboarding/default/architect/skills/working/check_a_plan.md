# Check a plan

Purpose
- Tell a developer quickly, and with the reason, whether the plan keeps what the design promises.

Use it when
- A developer's plan is on the ticket.

Open first
- The plan, the design entries it touches with what they point to, and the decisions behind them.
- The design version of the methods whose question this piece touches. One or two are usual, and three is the most. "Rules" and "What to look for in a plan" are enough.

Steps
1. Go through each entry line by line. Does the plan keep it, break it, or not touch it?
2. Hold the line "What it uses from other parts" against "Used by, and uses" in the design entry. May this part use that one, and does that one promise what the plan relies on? Then look for what the plan leaves out, such as what callers see when it fails, and who else uses the part.
3. Give an answer for each part of the plan: it fits, it doesn't, the design doesn't say, or there is no design and none is needed. What fits goes on. Only the rest waits.
4. If it doesn't fit, name the line and the reason for it. Don't rewrite the plan.
5. If the design doesn't say, ask what the answer would change. If it changes what somebody was promised or what they see, write the question with its options, and send it to the project manager, who puts it on a decision ticket. What waits for the answer goes on the line "On hold", and the rest goes on. If it only changes how the parts keep a promise, decide it yourself, with the reason, and write it into the entry.
6. When the plan says that the context docs stay as they are, write "none needed" in part 4 of the ticket, and give the turn back to the developer.

Write down
- The answer and the reason, in part 3 of the ticket.

Stop when
- You would have to make up what the owner meant.

Done when
- Whoever is next knows what to do: the design engineer when it fits, the developer when it doesn't or when no patch is needed. A plan that fits gets a quick yes.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
