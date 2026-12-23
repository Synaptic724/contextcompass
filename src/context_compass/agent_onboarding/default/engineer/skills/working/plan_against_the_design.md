# Plan against the design

Purpose
- Plan a change so that the architect can check it without opening the code.

Use it when
- A design ticket with your name on it is ready.

Open first
- **Your guardrails:** the design entries on the ticket, what their line "Details" points to, and the part's entry in `tests_components_design.md`. They say what must stay true.
- **What you can build on:** the context docs of your own part, and of every part that yours will use. They say what is there now, and how to use it. When they don't say that, send the design engineer a docs request, and go by the code until it's answered.
- Then the code that you'll change, whole. For a part that you only use, its public way in is enough.
- The coding version of the methods whose question this piece touches. One or two are usual, and three is the most. For a small fix, only the one that the broken line comes from.

Steps
1. Write what has to stay true, in your own words. It comes from the design entry. Where there is none, it comes from the context docs and the tests.
2. Read the code you'll change, whole. When a file says that it's generated, plan the change in its source, and not in the file (`cache/risk/model_driven.md`).
3. Say what will change, in which files, and which line of the design it serves. Name each part that yours will use, and what you rely on there. Say too what the context docs will have to say differently, or "nothing". Code that carries out a recorded decision names the decision's number in its docstring, above all when it looks odd without it. Otherwise the next agent tidies it away.
4. Say how we'll know that it works: a test that fails today.
5. Look for open tickets that list the same files, and for those that change a part that yours uses. Read their patch. Until that ticket is finished, the context docs describe the old behavior, and the patch says what will be true.
6. Write down what the design doesn't say. Plan the rest to the end, mark what waits for the answer, and leave the question to the architect.
7. Look at whether the code already keeps the design. A plain slip in the lines that you change anyway goes along: name it here, and in the hand-over. Anything else is a pushback (`working/push_back_on_a_design.md`).

Write down
- Part 2 of the ticket.

Stop when
- The change rests on something that the code or the design says differently. That part waits for the pushback.
- Another ticket has the same files. The project manager settles which one goes first.

Done when
- The architect can check it without opening the code.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
