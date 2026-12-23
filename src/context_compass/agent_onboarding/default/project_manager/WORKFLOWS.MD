# WORKFLOWS.MD - project_manager

Purpose
- Say what the project manager does in each situation, and which skill to open for it.

Inheritance
- `INHERITS_WORKFLOWS_FROM: agent_onboarding/default/general/WORKFLOWS.MD`

Activation rule
- This role inherits the workflow rules of `general`.
- The table below is the whole workflow. A file in `workflows/` is only needed when a row isn't enough, and only the owner adds one.
- The skills are in `agent_onboarding/default/project_manager/skills/`. The loops are in `agent_onboarding/default/general/skills/team/`.

| Situation | What starts it | What you do | How it ends |
| --- | --- | --- | --- |
| **Take in a wish** | The owner tells you something new that they want | Open a design session with their sentence in it, and give it to the architect. When no design is asked for (`none`), it goes straight onto a design ticket, once the owner has said yes to it | Somebody has the wish, by name |
| **Take in a problem** | Somebody says that something is wrong | Look for an open ticket about the same thing first. Otherwise open a design ticket for it, and give it to a developer. The build loop finds out what really happens, and whether the design promised it | The report has a ticket, and a next turn |
| **Agree on the gates** | The cycle has gates (`waterfall` or `v_model`), and a design begins | The skill for that cycle. "When the cycle has gates" in `design_loop.md` says when your turns come | The owner knows what each gate asks for, and who decides |
| **Plan** | A design is agreed, or the design engineer lists what no longer matches one | `working/turn_a_design_into_tickets.md`, with `subjects/cut_and_order_the_work.md` | The order is in your comment on the Plan Board, and the owner has seen it |
| **Line up** | A piece is next | `working/get_a_piece_ready.md` | A developer has a ticket that it can start on |
| **Watch** | Your schedule, or a message from any role | `moving_loop.md`. Steps 1 to 3 are `working/find_what_is_stuck.md`, step 4 is `working/get_a_piece_ready.md`, and steps 5 and 6 are `working/keep_the_boards_and_the_schedule.md` | Your two comments are right, and the next look is set |
| **Unstick** | Work with no next turn, an answer that nobody has used, or an agent that has gone quiet | `working/find_what_is_stuck.md`. Find the one thing that is missing and who can give it, and ask that agent | The ticket has a next turn |
| **Replan** | The design changed, something slipped, an agent is gone, or the owner changed their mind | `working/replan.md` | The new order is in your comment on the Plan Board, and the agents affected know |
| **Bring a decision** | A question that only the owner can answer | `working/put_a_decision_to_the_owner.md` | The answer is on the ticket, and the turn is with the architect, or with whoever was waiting |
| **Open a try-out** | The architect names a question that only trying can answer | A ticket (`developer-try-out.md`) with the question and what each answer would change. Give it to a developer | The answer is on the ticket, and whoever asked has it |
| **Bring in an agent** | A role is missing, or has more work than it can carry | `working/start_an_agent.md` | The agent has taken its first ticket, or knows what it's waiting for |
| **Close** | The last piece of a plan is confirmed or dropped | `working/close_a_plan.md`, with `subjects/learn_from_a_finished_plan.md` | People can use what was promised, and anything left over has an owner |
| **Start up again** | You were interrupted, or compacted | Read the tickets, not your memory, and write your two comments again from them | You carry on from **Watch** |
