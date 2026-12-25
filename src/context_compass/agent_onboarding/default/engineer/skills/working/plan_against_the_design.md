# Plan against the design

Purpose
- Plan a change so that the architect can check it without opening the code.

Use it when
- A design ticket with your name on it is ready.

Open first
- **What will be true:** the design patch that your ticket names, in `system_docs/patches/active/`. You build the lines that your piece has there, with their checks.
- **What has to stay true, your guardrails:** the entries in the design docs, what their line "Details" points to, as far as its top says that it's built, and the part's checks in `tests_components_design.md`. They say what counts today. What the patch doesn't change there, your change has to keep. The open questions about this part stand at the end of `src_architecture_design.md`. What holds there "until then" is only assumed. When your plan rests on it, say so.
- A patch counts once its top says "signed off", or that it needs no sign-off, except a line that it names as a draft. When something that you need doesn't count yet, tell the project manager. When the config asks for no design of this part, go on, by the context docs and the tests. When it does, wait for the sign-off, unless your piece was under way before designs needed one.
- **What you can build on:** the context docs of your own part, and of every part that yours will use. They say what is there now, and how to use it. When they don't say that, send the design engineer a docs request, and go by the code until it's answered.
- Then the code that you'll change, whole. For a part that you only use, its public way in is enough.
- The pages on your list whose trigger fits the ticket, and the coding version of the methods whose question this piece touches. Open them before you write part 2, because they say what belongs in it, such as the endings of a new call. One or two are usual, and more than three are rare. For a small fix, only the one that the broken line comes from.

Steps
1. Write what will be true and what has to stay true, in your own words. The first comes from the design patch, and the second from the design entry. Where there is none, it comes from the context docs and the tests.
2. Read the code you'll change, whole. When a file says that it's generated, plan the change in its source, and not in the file (`cache/risk/model_driven.md`).
3. Find who relies on what you change: callers, tests, other programs, build files, and guides that show it. They belong to your scope, however many files they are in. Search for its name, and for the text that it writes or prints. When a list gets one more value, search for a value that stands in it already. Every place that knows that one has to know the new one.
4. Say what will change, in which files, and which line of the design it serves. Name each part that yours will use, and what you rely on there. Name the pattern that the new code follows, and what varies there, or say that a function is enough. Say too what the context docs will have to say differently, or "nothing". Code that carries out a recorded decision names it in its docstring, by its number or its date, above all when it looks odd without it. Otherwise the next agent tidies it away. Before you plan a new helper, look for one that does it already, in this part and in the shared modules. Search for what it does, and not for the name that you would give it.
5. Say how we'll know that it works: a test that fails today. When nothing may change for anybody, as in a cleanup, it's the recorded cases that still end the same.
6. Look for open tickets that list the same files, and for those that change a part that yours uses. Read their patches. Until that ticket is finished, the docs describe the old behavior, and the patches say what will be true.
7. Write down what the design doesn't say. Plan the rest to the end, mark what waits for the answer, and leave the question to the architect. What nobody outside the part can notice isn't a gap. Decide it yourself.
8. Look at whether the code already keeps the design. A plain slip in the lines that you change anyway goes along: name it here, and in the hand-over. When the design is right and the code breaks it somewhere else, that's a defect: tell the project manager. Only when the design doesn't fit, or nobody can say which side is right, is it a pushback (`working/push_back_on_a_design.md`).

Write down
- Part 2 of the ticket. One line for each line of the design that you touch: what is true today, and what will be true. How the code does it stays out. A page is enough, also for a large piece.

Stop when
- You can't say what will change without trying it. Try it in a copy outside the project, throw that code away, and plan with what you learned.
- The change rests on something that the code or the design says differently. That part waits until it's settled.
- Another ticket has the same files. The project manager settles which one goes first.

Done when
- The architect can check it without opening the code.
