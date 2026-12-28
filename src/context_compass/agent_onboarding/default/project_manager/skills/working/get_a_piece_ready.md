# Get a piece ready

Purpose
- Make sure that whoever does the piece can start without asking anything.

Use it when
- A piece is next, and somebody is free to do it, or soon will be.

Steps
1. Is it agreed what the piece changes? A draft doesn't count, and a piece that rests on an open question waits for the answer. Where `design.required_before_code` in the config asks for a design of this part, it takes one that the owner has signed off, unless the piece only repairs what was promised already. In a new software project, it also has to be settled what it's built with and where it runs.
2. Is there somebody to do it? When it takes another agent, open `working/start_an_agent.md`.
3. Is another open piece changing the same rule or the same files, or something that this piece counts on? When several pieces start together, first ask whoever does one which files each of them would touch. The ones that everything goes through are easily missed: routes, settings, the list of packages, a numbered change to the database. One piece adds those lines for all of them, before the others start. The same part alone is no clash.
4. Is everything it needs really finished?
5. Does everybody who has to check it have room (`subjects/keep_work_flowing.md`)? And when an agent does it, is one session enough (`subjects/how_much_an_agent_can_carry.md`)?
6. If all five are fine, write what is wanted in a sentence or two, with where it's agreed, and with the agreed cases if there are any. Write by when it's needed, and why. The promised days stand on the plan ticket. Don't say how to do it. When it changes what a language model answers, open `cache/language_models/test_a_models_answers.md` first.
7. Write on the ticket what was chosen for this part, such as a method or a pattern, and the plan's cycle, if it has one. Whoever does it goes by them.
8. Would a mistake be expensive or hard to take back: money, stored data, who may see what, or a rule that must never break? Then name somebody who didn't make it to look at it before it counts. The owner may want this for every piece, or for none. The plan ticket says so.
9. Give it to somebody by name. For an agent, one piece for each window. It doesn't have to be the one who did this part before. What only that one knows gets written down first. When the cycle is `scrum` or `kanban`, leave it ready instead, and let whoever is free take it.

When it's small
- The same checks count, a line each. It needs no plan ticket.
- Look for other small things that wait for the same part, on the list and on the open tickets. They go on this ticket too, each with a line and a check of its own. Each one by itself costs all the steps again.
- Leave out what changes a promise, touches money or rights, or can't be taken back together with the rest. And what misleads somebody today doesn't wait for company.

Write down
- What is wanted, on the piece's ticket. When somebody else holds the ticket, leave a comment.

Stop when
- One of the five checks fails. The piece goes on hold with the reason, and the next one gets its turn.
- It isn't agreed what the piece should do. For a fault whose cause nobody knows, finding the cause is a piece of its own, before the repair. Otherwise bring the question to the owner, or to whoever decides what it should be. Do that for the next two or three pieces at once, in order, so that the owner can settle them together.

Done when
- Whoever does it can start without asking anything.
