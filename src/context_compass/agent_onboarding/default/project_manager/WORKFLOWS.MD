# WORKFLOWS.MD - project_manager

Purpose
- Say what the project manager does in each situation, and which skill to open for it.

Inheritance
- `INHERITS_WORKFLOWS_FROM: agent_onboarding/default/general/WORKFLOWS.MD`

Activation rule
- This role inherits the workflow rules of `general`.
- The table below is the whole workflow. A file in `workflows/` is only needed when a row isn't enough, and only the owner adds one.
- The skills are in `agent_onboarding/default/project_manager/skills/`, and the paths below start there.

| Situation | What starts it | What you do | How it ends |
| --- | --- | --- | --- |
| **Take in what comes** | The owner or somebody else says or writes something | `working/take_in_what_comes.md` | Each thing in it has one place and a next step, and whoever wrote it knows |
| **Pass on a rule** | The owner says "from now on", "always" or "never" | `working/pass_on_a_rule.md` | Everybody who has to keep it knows it, also whoever starts tomorrow |
| **Agree on the gates** | The cycle has gates (`waterfall` or `v_model`), and the work begins | The page of that cycle in `cache/phased/`. Agree with the owner on what has to be true at each gate and who decides. Each gate is a decision ticket, with its evidence | The owner knows what each gate asks for, and who decides |
| **Plan** | The owner has agreed to what it should be, such as a signed-off design | `working/turn_a_design_into_tickets.md`, with `subjects/cut_and_order_the_work.md` | The order is on the plan ticket, and the owner has seen it |
| **Line up** | A piece is next | `working/get_a_piece_ready.md` | Whoever does it has a ticket that they can start on |
| **Watch** | Your schedule, or a message | `working/find_what_is_stuck.md`, then `working/get_a_piece_ready.md` for the next piece, then `working/keep_the_boards_and_the_schedule.md` | The tickets are right, and the next look is set |
| **Unstick** | Work that doesn't move, an answer that nobody has used, or somebody who has gone quiet | `working/find_what_is_stuck.md`. When an agent is silent or gone, `working/when_an_agent_has_stopped.md`. When a piece is "nearly done" again, `working/when_a_piece_takes_too_long.md`. When an agent does too much, asks too much or never asks, `working/guide_an_agent.md`. Find the one thing that is missing and who can give it, and ask them | The ticket has a next step |
| **Take a report** | Somebody says that something is done, fixed or tested | `working/read_a_report.md` | You know what was shown, and who still has to look |
| **Replan** | A change in what was agreed moves the order, the size of a piece or a promised day. Or the order has to change because something slipped, or the owner changed their mind | `working/replan.md` | The new order is on the plan ticket, and everybody affected knows |
| **Bring a decision** | A question that only the owner can answer, about dates, order, money, people or a release. Or they say "Stop asking me about every little thing" | `working/put_a_decision_to_the_owner.md`. For a yes to a release, a cost, a rule or a new date, and when they want fewer questions, also `subjects/a_yes_that_counts.md` | The answer is on the ticket, and whoever was waiting goes on |
| **Find something out** | A question that only looking or trying can answer. Or the owner wants to know something before they decide: "Find out whether we should use X" | A ticket with the question, what each answer would change, and what the search may cost. Whether it can be built, whoever would build it finds out. Whether a product fits, look at it with the owner (`cache/existing/which_one_fits_make_buy_or_reuse.md`). When nobody knows whether people want it, open `cache/risk_first/lean_discovery.md` | The answer says what was looked at, and what wasn't. Whoever asked has it, and the owner gets it as a decision with a recommendation |
| **Take over a project** | You start in a project that has code already, or tickets from before | `working/take_over_a_project.md` | The owner's first piece is under way, and every old ticket is closed, or has its place |
| **Bring in an agent** | Another agent should do pieces, or one has more than it can carry | `working/start_an_agent.md` | The agent has taken its first ticket, or knows what it's waiting for |
| **Let somebody try it** | There is something that a person can use, and at the latest before a release | `working/let_somebody_try_it.md` | What they could and couldn't do is on the ticket, sorted |
| **Release** | Finished pieces are ready, or the first go-live is two weeks away | `cache/practices/release.md`. The first time also `cache/running/open_for_the_first_time.md`. The owner's yes names the version, for whom and the day | People use it, and the service ticket says what is live |
| **Handle an incident** | Something that people use is broken now, or does harm | `subjects/when_it_breaks.md`, with `subjects/tell_people.md` | Nobody is harmed any more, and somebody has every open case |
| **Look after what is live** | People use the software: with every look, when something comes in, and when something is due | `subjects/look_after_a_live_service.md`, and `working/take_in_what_comes.md` for what comes in | Whatever came in has its place, and the next date is set |
| **Choose what comes next** | There are more wishes than there is time for | `subjects/choose_among_wishes.md` | The owner has chosen, and knows what has to wait |
| **Say what it costs** | The owner asks, before a yes or while the work goes on. Or whoever works out what it should be asks what each option costs | `subjects/what_it_costs.md` | They have a range, what it rests on, and the line at which you speak up |
| **Say where it stands** | The owner or somebody outside asks, or a promise is in danger | `working/say_where_it_stands.md` | They know what works, what comes next, and what they have to decide |
| **Say what was decided** | The owner asks what you agreed on, or why | Look on the decision tickets and the plan ticket. For what stands in a design, look there. Bring the answer yourself | They know the words, the day, and whether it's live |
| **The owner is away** | They tell you, or an answer is overdue | `working/when_the_owner_is_away.md` | Everybody knows what goes on, and what waits |
| **Stop or pause** | The owner wants to end a plan early, or put it on ice | `working/stop_or_pause_a_plan.md` | What runs stays whole, and a stranger could pick it up |
| **Look back** | A week of a running plan is over | `working/look_back_at_the_week.md` | One thing changes, or there is a reason why nothing has to |
| **Run several plans** | A second plan starts while one is running | `subjects/several_plans_at_once.md` | There is one order over all of them, and the owner knows which one waits |
| **Close** | The last piece of a plan is done or dropped | `working/close_a_plan.md`, with `subjects/learn_from_a_finished_plan.md` | People can use what was promised, somebody looks after it from now on, and anything left over has an owner |
| **Update Context Compass** | A new version is out, and the owner asks about it | `agent_onboarding/default/general/skills/package_upgrade.md`. Run its check first, and tell the owner in their words what it would replace. Apply it when no piece is half done, and commit it by itself, because that commit shows which files are new or different. Read again what has changed on your lists, and tell any agent that is running to do the same. When the new version wants something done once, open a ticket for it | Everybody works by the same version |
| **Start up again** | You were interrupted, or compacted | Read the tickets, not your memory. When you keep lines on a board, write them again from the tickets | You carry on from **Watch** |
