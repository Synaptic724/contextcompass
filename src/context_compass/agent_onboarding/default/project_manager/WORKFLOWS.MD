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
| **Take in what comes** | The owner, another role or somebody outside says or writes something | `working/take_in_what_comes.md` | Each thing in it has one place and a next turn, and whoever wrote it knows |
| **Pass on a rule** | The owner says "from now on", "always" or "never" | `working/pass_on_a_rule.md` | Every agent knows it, also the ones that start tomorrow |
| **Agree on the gates** | The cycle has gates (`waterfall` or `v_model`), and a design begins | The skill for that cycle. "When the cycle has gates" in `design_loop.md` says when your turns come | The owner knows what each gate asks for, and who decides |
| **Plan** | The owner has signed off a design, or the design engineer lists what no longer matches one | `working/turn_a_design_into_tickets.md`, with `subjects/cut_and_order_the_work.md` | The order is in your comment on the Plan Board, and the owner has seen it |
| **Line up** | A piece is next | `working/get_a_piece_ready.md` | A developer has a ticket that it can start on |
| **Watch** | Your schedule, or a message from any role | `working/find_what_is_stuck.md`, then `working/get_a_piece_ready.md` for the next piece, then `working/keep_the_boards_and_the_schedule.md`. Together they are `moving_loop.md`. Open that one only for a case that they don't settle | Your two comments are right, and the next look is set |
| **Unstick** | Work with no next turn, an answer that nobody has used, or an agent that has gone quiet | `working/find_what_is_stuck.md`. When an agent is silent or gone, `working/when_an_agent_has_stopped.md`. When a piece is "nearly done" again, `working/when_a_piece_takes_too_long.md`. When an agent does too much, asks too much or never asks, `working/guide_an_agent.md`. Find the one thing that is missing and who can give it, and ask that agent | The ticket has a next turn |
| **Take a report** | An agent says that something is done, fixed or tested | `working/read_a_report.md` | You know what was shown, and who still has to look |
| **Replan** | A change in the design moves the order, the size of a piece or a promised day. Or the order has to change because something slipped, or the owner changed their mind | `working/replan.md` | The new order is in your comment on the Plan Board, and the agents affected know |
| **Bring a decision** | A question that only the owner can answer, about dates, order, money, people or a release. What the design should say, the architect asks them in its own chat. Or they say "Stop asking me about every little thing" | `working/put_a_decision_to_the_owner.md`. For a yes to a release, a cost, a rule or a new date, and when they want fewer questions, also `subjects/a_yes_that_counts.md` | The answer is on the ticket, and the turn is with the architect, or with whoever was waiting |
| **Find something out** | The architect names a question that only trying can answer. Or the owner wants to know something before they decide: "Find out whether we should use X" | A ticket (`developer-try-out.md`) with the question, what each answer would change, and what the search may cost. Whether it can be built, a developer finds out. Whether a product fits, the architect does (`cache/existing/which_one_fits_make_buy_or_reuse.md`). When nobody knows whether people want it, open `cache/risk_first/lean_discovery.md` | The answer says what was looked at, and what wasn't. Whoever asked has it, and the owner gets it as a decision with a recommendation |
| **Take over a project** | The team starts in a project that has code already, or tickets from before | `working/take_over_a_project.md` | The owner's first piece is with a developer, and every old ticket is closed, or has its place |
| **Bring in an agent** | A role is missing, or has more work than it can carry | `working/start_an_agent.md` | The agent has taken its first ticket, or knows what it's waiting for |
| **Let somebody try it** | There is something that a person can use, and at the latest before a release | `working/let_somebody_try_it.md` | What they could and couldn't do is on the ticket, sorted |
| **Release** | Finished pieces are ready, or the first go-live is two weeks away | `release_loop.md`, with `cache/practices/release.md`. The first time also `cache/running/open_for_the_first_time.md` | People use it, and the service ticket says what is live |
| **Handle an incident** | Something that people use is broken now, or does harm | Steps 2 and 5 of `incident_loop.md`, and the closing, with `subjects/when_it_breaks.md` and `subjects/tell_people.md` | Nobody is harmed any more, and somebody has every open case |
| **Look after what is live** | People use the software: with every look, when something comes in, and when something is due | `running_loop.md`, with `subjects/look_after_a_live_service.md` | Whatever came in has its place, and the next date is set |
| **Choose what comes next** | There are more wishes than anybody can build | `subjects/choose_among_wishes.md` | The owner has chosen, and knows what has to wait |
| **Say what it costs** | The owner asks, before a yes or while the work goes on. Or the architect asks what each option of a design costs to build | `subjects/what_it_costs.md` | They have a range, what it rests on, and the line at which you speak up |
| **Say where it stands** | The owner or somebody outside asks, or a promise is in danger | `working/say_where_it_stands.md` | They know what works, what comes next, and what they have to decide |
| **Say what was decided** | The owner asks what you agreed on, or why | Look on the decision tickets and the plan ticket. For what stands in the design, ask the architect. Bring the answer yourself | They know the words, the day, and whether it's live |
| **The owner is away** | They tell you, or an answer is overdue | `working/when_the_owner_is_away.md` | Everybody knows what goes on, and what waits |
| **Stop or pause** | The owner wants to end a plan early, or put it on ice | `working/stop_or_pause_a_plan.md` | What runs stays whole, and a stranger could pick it up |
| **Look back** | A week of a running plan is over | `working/look_back_at_the_week.md` | One thing changes, or there is a reason why nothing has to |
| **Run several plans** | A second plan starts while one is running | `subjects/several_plans_at_once.md` | There is one order over all of them, and the owner knows which one waits |
| **Close** | The last piece of a plan is confirmed or dropped | `working/close_a_plan.md`, with `subjects/learn_from_a_finished_plan.md` | People can use what was promised, somebody looks after it from now on, and anything left over has an owner |
| **Update Context Compass** | A new version is out, and the owner asks about it | `agent_onboarding/default/general/skills/package_upgrade.md`. Run its check first, and tell the owner in their words what it would replace. Apply it when no ticket is in the middle of a turn, and commit it by itself, because that commit shows which files are new or different. Message each agent which of them it reads at its start. It reads those again before it goes on, together with every changed page that it has opened for its ticket. Until then, it works by the old rules. Nobody has to read the rest again. When the new version wants something done once, open a ticket for it. From before 3.2, that's a design change for the architect, to sort the design docs. Refresh the text of both boards, as `agent_onboarding/default/general/skills/github/issues_setup.md` says. Hold the project's own copies of the ticket forms against the new ones. Open tickets keep their form, and get a new part when somebody needs it | All agents work by the same version |
| **Start up again** | You were interrupted, or compacted | Read the tickets, not your memory, and write your two comments again from them | You carry on from **Watch** |
