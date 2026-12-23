# Get a piece ready

Purpose
- Make sure that a developer can start without asking anything.

Use it when
- A piece is next, and a developer is free or soon will be.

Steps
1. Does the part have the design that `design.required_before_code` in the config asks for? In a new project, does the design also say what it's built with and where it runs?
2. Is every role running?
3. Is another open ticket changing the same rule or the same files? You see it from the lines of the design entry that each ticket names. The same part alone is no clash.
4. Is everything it needs really finished?
5. Does everybody who has to check it have room (`subjects/keep_work_flowing.md`)?
6. If all five are fine, write what is wanted in a sentence or two, with links to the lines of the design entries that it changes, and to the agreed cases if there are any. Write by when it's needed, and why. Don't say how to build it.
7. Copy from the design entry what the part uses: the methods, the structure and any fixed pattern, each with its category. Name the plan's cycle too, if it has one. These names open the other roles' skills. Your own note on a method may ask for another line.
8. Would a mistake be expensive or hard to take back: money, stored data, who may see what, or a rule that must never break? Then name a second developer on the ticket, who has room and reads the change after the hand-over. With only one developer, it's the architect. The owner may want this for every piece, or for none. The plan ticket says so.
9. Give it to a developer by name. When the cycle is `scrum` or `kanban`, leave it ready instead, and let a free developer take it.

Write down
- Part 1 of the design ticket.

Stop when
- One of the five checks fails. The piece goes on hold with the reason, and the next one gets its turn.
- The design is missing. For old code, open a recovery ticket (`architect-recover-design.md`) that names the piece, and give it to the architect. For a new part, ask the architect for its entry. When no part has a design yet, do that for the next two or three pieces at once, in order.
- A role is missing. Then no piece can start: open `working/start_an_agent.md`.

Done when
- The developer can start without asking anything.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
