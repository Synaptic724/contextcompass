# Check a plan: in a team

Purpose
- Say what a team adds to checking a plan: the ticket, and whose turn comes next.

Use it when
- You check a developer's plan on a design ticket. The craft is in `agent_onboarding/default/architect/skills/working/check_a_plan.md`.

Open first
- The design ticket. Part 1 says what is wanted. The line "What it uses from other parts" of the plan says what the developer relies on.

Steps
1. Write your answer in part 3 of the ticket, for each part of the plan, and say there what the next agent can begin with. When the rest isn't settled before the build begins, ask the project manager for a ticket of its own for it. Then this one can go through to the end.
2. A question to the owner stands on this ticket, with its answer. What waits for it goes on the line "On hold", and the project manager hears about it.
3. What your own decision adds to the plan, you write into part 3, and the developer doesn't come back for it. When the piece has no design patch yet, begin one in this ticket's folder. When your answer adds a method or a pattern that the part uses, add it to the line "The part uses" in part 1, because the turn is yours.
4. What comes in new while the piece is being built goes the same way: your answer first, then the docs patch, when the context docs will have to say something else. Only then does the developer build it. When the code does it already, and only a test is new, no docs patch is needed.
5. Anything else that you notice goes to the project manager, as a piece of its own.
6. When the plan says that the context docs stay as they are, write "none needed" in part 4 of the ticket, and give the turn back to the developer.

Done when
- Whoever is next knows what to do. When it fits, or enough of it to begin: the design engineer, for a docs patch of that part. When nothing can begin, or no docs patch is needed: the developer.
