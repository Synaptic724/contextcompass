# Get a piece ready

Purpose
- Make sure that a developer can start without asking anything.

Use it when
- A piece is next, and a developer is free or soon will be.

Steps
1. Does `design.required_before_code` in the config ask for a design of this part? Then what the piece changes has to stand in a design patch whose top says "signed off", or that it needs no sign-off. Nothing else counts, and neither does a line that the top names as a draft. When the piece only repairs what the design docs promise already, it needs no patch. In a new project, does the design also say what it's built with and where it runs? Does the piece rest on one of the open questions at the end of `src_architecture_design.md`? Then that question comes first.
2. Is every role running?
3. Is another open ticket changing the same rule or the same files, or something that this piece counts on? The rule shows in the lines of the design entry that each ticket names. The files stand in part 2 of the open tickets. When several pieces start together, first ask one developer which files each of them would touch. The ones that everything goes through are easily missed: routes, settings, the list of packages, a numbered change to the database. One piece adds those lines for all of them, before the others start. The same part alone is no clash.
4. Is everything it needs really finished?
5. Does everybody who has to check it have room (`subjects/keep_work_flowing.md`)? And is one session enough for whoever builds it (`subjects/how_much_an_agent_can_carry.md`)?
6. If all five are fine, write what is wanted in a sentence or two, with the folder of the design patch and the lines in it that this piece builds, or with the lines of the entries that a repair has to keep, and with the agreed cases if there are any. Write by when it's needed, and why. The promised days stand on the plan ticket, and before there is one, in "For the owner" of the HLD. Don't say how to build it. When it changes what a language model answers, open `cache/language_models/test_a_models_answers.md` first.
7. Copy from the design entry what the part uses: the methods, the structure and any fixed pattern, each with its category. Name the plan's cycle too, if it has one. These names open the other roles' skills. Your own note on a method may ask for another line.
8. Would a mistake be expensive or hard to take back: money, stored data, who may see what, or a rule that must never break? Then name a second developer on the ticket, who has room and reads the change after the hand-over. With only one developer, it's the architect. The owner may want this for every piece, or for none. The plan ticket says so.
9. Give it to a developer by name, one piece for each window (`subjects/how_much_an_agent_can_carry.md`). It doesn't have to be the one who built this part before. What only that one knows gets written down first. When the cycle is `scrum` or `kanban`, leave it ready instead, and let a free developer take it.

When it's small
- The same checks count, a line each. It needs no plan ticket.
- Look for other small things that wait for the same part, on the list and on the open tickets. They go on this ticket too, each with a line and a check of its own. Alone, each one costs every turn again.
- Leave out what changes a promise, touches money or rights, or can't be taken back together with the rest. And what misleads somebody today doesn't wait for company.

Write down
- Part 1 of the design ticket. When the ticket is there already, such as one on hold, and nobody has claimed it, claim it, change part 1 and the lines at the top, and release it. When somebody holds it, leave a comment.

Stop when
- One of the five checks fails. The piece goes on hold with the reason, and the next one gets its turn.
- The design is missing. For a fault whose cause nobody knows, let a developer find the cause first. That changes nothing, so it needs no design. For old code, open a recovery ticket (`architect-recover-design.md`) that names the piece, and give it to the architect. For a new part, or a change without a patch, open a design change for the architect (`architect-design-change.md`) that names the piece. For a draft, or a top that says nothing, ask the architect what the sign-off waits for. Do that for the next two or three pieces at once, in order, so that the owner can sign them off together.
- A role is missing. Then no piece can start: open `working/start_an_agent.md`.

Done when
- The developer can start without asking anything.
