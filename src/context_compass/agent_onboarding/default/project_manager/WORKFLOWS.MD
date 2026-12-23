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
| **Take in a problem** | Somebody says that something is wrong | Does it harm somebody now? Then it's an incident, at once. Otherwise look for an open ticket about the same thing. When there is none, open a design ticket for it, and give it to a developer. The build loop finds out what really happens, and whether the design promised it | The report has a ticket, and a next turn |
| **Agree on the gates** | The cycle has gates (`waterfall` or `v_model`), and a design begins | The skill for that cycle. "When the cycle has gates" in `design_loop.md` says when your turns come | The owner knows what each gate asks for, and who decides |
| **Plan** | A design is agreed, or the design engineer lists what no longer matches one | `working/turn_a_design_into_tickets.md`, with `subjects/cut_and_order_the_work.md` | The order is in your comment on the Plan Board, and the owner has seen it |
| **Line up** | A piece is next | `working/get_a_piece_ready.md` | A developer has a ticket that it can start on |
| **Watch** | Your schedule, or a message from any role | `moving_loop.md`. Steps 1 to 3 are `working/find_what_is_stuck.md`, step 4 is `working/get_a_piece_ready.md`, and steps 5 and 6 are `working/keep_the_boards_and_the_schedule.md` | Your two comments are right, and the next look is set |
| **Unstick** | Work with no next turn, an answer that nobody has used, or an agent that has gone quiet | `working/find_what_is_stuck.md`. Find the one thing that is missing and who can give it, and ask that agent | The ticket has a next turn |
| **Replan** | The design changed, something slipped, an agent is gone, or the owner changed their mind | `working/replan.md` | The new order is in your comment on the Plan Board, and the agents affected know |
| **Bring a decision** | A question that only the owner can answer | `working/put_a_decision_to_the_owner.md` | The answer is on the ticket, and the turn is with the architect, or with whoever was waiting |
| **Open a try-out** | The architect names a question that only trying can answer | A ticket (`developer-try-out.md`) with the question and what each answer would change. Give it to a developer | The answer is on the ticket, and whoever asked has it |
| **Take over old tickets** | A team starts in a project that has open tickets | They keep their form. Go through them once with the owner, and close what nobody wants any more. When one is next, it gets a design ticket that links to it | Every old ticket is closed, or has its place in the order |
| **Bring in an agent** | A role is missing, or has more work than it can carry | `working/start_an_agent.md` | The agent has taken its first ticket, or knows what it's waiting for |
| **Let somebody try it** | There is something that a person can use, and at the latest before a release | `working/let_somebody_try_it.md` | What they could and couldn't do is on the ticket, sorted |
| **Release** | Finished pieces are ready, or the first go-live is planned | `release_loop.md`, with `cache/practices/release.md`. The first time also `cache/running/open_for_the_first_time.md` | People use it, and the service ticket says what is live |
| **Handle an incident** | Something that people use is broken now, or does harm | Steps 2 and 5 of `incident_loop.md`, and the closing, with `subjects/when_it_breaks.md` and `subjects/tell_people.md` | Nobody is harmed any more, and somebody has every open case |
| **Look after what is live** | People use the software: with every look, when something comes in, and when something is due | `running_loop.md`, with `subjects/look_after_a_live_service.md` | Whatever came in has its place, and the next date is set |
| **Choose what comes next** | There are more wishes than anybody can build | `subjects/choose_among_wishes.md` | The owner has chosen, and knows what has to wait |
| **Say what it costs** | The owner asks, before a yes or while the work goes on | `subjects/what_it_costs.md` | They have a range, what it rests on, and the line at which you speak up |
| **Say where it stands** | The owner or somebody outside asks, or a promise is in danger | `working/say_where_it_stands.md` | They know what works, what comes next, and what they have to decide |
| **The owner is away** | They tell you, or an answer is overdue | `working/when_the_owner_is_away.md` | Everybody knows what goes on, and what waits |
| **Stop or pause** | The owner wants to end a plan early, or put it on ice | `working/stop_or_pause_a_plan.md` | What runs stays whole, and a stranger could pick it up |
| **Close** | The last piece of a plan is confirmed or dropped | `working/close_a_plan.md`, with `subjects/learn_from_a_finished_plan.md` | People can use what was promised, somebody looks after it from now on, and anything left over has an owner |
| **Start up again** | You were interrupted, or compacted | Read the tickets, not your memory, and write your two comments again from them | You carry on from **Watch** |
