# Get a piece ready: in a team

Purpose
- Say what the checks are in a team, and what goes on the design ticket.

Use it when
- A piece is next. Read it with `agent_onboarding/default/project_manager/skills/working/get_a_piece_ready.md`.

Steps
1. Does `design.required_before_code` in the config ask for a design of this part? Then what the piece changes has to stand in a design patch whose top says "signed off", or that it needs no sign-off. Nothing else counts, and neither does a line that the top names as a draft. When the piece only repairs what the design docs promise already, it needs no patch. In a new project, does the design also say what it's built with and where it runs? Does the piece rest on one of the open questions at the end of `src_architecture_design.md`? Then that question comes first.
2. Is every role running?
3. The rule shows in the lines of the design entry that each ticket names. The files stand in part 2 of the open tickets. When several pieces start together, first ask one developer which files each of them would touch.
6. Write what is wanted with the folder of the design patch and the lines in it that this piece builds, or with the lines of the entries that a repair has to keep. Before there is a plan ticket, the promised days stand in "For the owner" of the HLD.
7. Copy from the design entry what the part uses: the methods, the structure and any fixed pattern, each with its category. These names open the other roles' skills. Your own note on a method may ask for another line.
8. For a mistake that would be expensive, name a second developer on the ticket, who has room and reads the change after the hand-over. With only one developer, it's the architect.
9. Give it to a developer by name, one piece for each window.

Write down
- Part 1 of the design ticket. When the ticket is there already, such as one on hold, and nobody has claimed it, claim it, change part 1 and the lines at the top, and release it. When somebody holds it, leave a comment.

Stop when
- The design is missing. For a fault whose cause nobody knows, let a developer find the cause first. That changes nothing, so it needs no design. For old code, open a recovery ticket (`architect-recover-design.md`) that names the piece, and give it to the architect. For a new part, or a change without a patch, open a design change for the architect (`architect-design-change.md`) that names the piece. For a draft, or a top that says nothing, ask the architect what the sign-off waits for. Do that for the next two or three pieces at once, in order, so that the owner can sign them off together.
- A role is missing. Then no piece can start: open `agent_onboarding/default/project_manager/skills/working/start_an_agent.md`.
