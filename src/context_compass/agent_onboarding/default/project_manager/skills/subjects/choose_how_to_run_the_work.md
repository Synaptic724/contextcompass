# Choose how to run the work: planning version

Purpose
- Pick the lightest way of working that fits what has been promised and what can still change.

Use it when
- You write the first plan, or the owner names a cycle such as Scrum or waterfall.
- The present way of working keeps failing in the same place.

Don't use it when
- The ordered list works, and nobody loses track or waits for long. Keep it.

Ask first

| Question | What the answer points to |
| --- | --- |
| What has been promised, to whom, and who can change it? | Functions, proof or a date that others count on: settle those first. A cycle only helps with the rest |
| What could we learn early that would still change an important choice? | Something real: short rounds, with somebody who tries each result. Nothing: fix more of the plan in advance |
| What can somebody do when the next piece is finished? | Each piece helps by itself: the list, or Kanban when many wait for one check. Only several together help: one shared goal |
| Who decides what comes next, who tries the results, and how often? | Both are there regularly: Scrum can work. Otherwise arrange that first, or decide piece by piece |
| When did urgent work last break the plan, and what did it push out? | Seldom: you can protect a goal or a budget. Often: start one piece at a time, with a written rule for emergencies |
| Can the owner really stop at an agreed limit? | Yes: a budget with a cutoff works. No: choose a smaller result, and look more often |
| Where did the last few pieces wait? | For a check: start fewer. For an outside answer or date: go and get it |

The rules that make it what it is
1. **Ask about promises before you name a cycle.** A cycle governs only what is still open. Reordering a list can't change what a contract fixes.
2. **Sort each decision by what it would cost to change later, and who would pay.** Don't sort by how important it feels. If others rely on it and undoing it is expensive, it's fixed. If it's cheap to change and what you learn can still improve it, it's open. If it's open until a date, write the date down.
3. **Start with the plain list.** One ordered list, one piece at a time, a clear finish, a short regular look at the result and a rule for emergencies. That is a complete way of working.
4. **Add a cycle only for a problem that you can name.** If two ways handle it, take the lighter one.
5. **No cycle supplies a missing person, answer, test system or approval.** Get the thing itself, plan around the wait, or ask the owner for a smaller promise.
6. **Keep the checks and the release decision the same in every cycle.** A cycle changes when you learn, not what has to be true.
7. **If the owner names a cycle, follow it.** Open its skill and keep its required parts. Give what you borrow or change its own name. If a condition is missing, such as somebody who can decide, say what that weakens. If the owner only says "agile", ask what they mean: early results, frequent looks, a named method or freedom to change the content.
8. **A limit on open work fits into every cycle.** The goal says what comes first. A free checker says when it may start.

Look at `dev_cycle` first. With `choose` or `locked`, skip this table, and go to the names in the setting. With `choose`, the plain list may always stand beside them. With `none`, stay with the plain list. With `open`, match what you found to the lightest way that handles it:

| What you found | Way to run it | What it costs | It stops fitting when |
| --- | --- | --- | --- |
| Few pieces overlap, the work is familiar and feedback is quick | The plain list | Little. One blocked piece can hold up the rest | Ready pieces keep waiting for the same check, or started work gets lost |
| One doubt in a plan that is otherwise clear | The list, plus one investigation with a question and a spending limit | The time for one answer | The answer would change what several teams or suppliers do |
| Pieces arrive at odd times and wait for the same check | Kanban: start a piece when there is room to check it | Rules and numbers that somebody keeps current | Each piece finishes, and people still can't do the whole job |
| Several changes only make sense together, and somebody can decide and look regularly | Scrum: one Sprint Goal for a fixed period of up to a month | The owner's time, at fixed moments | Urgent work keeps breaking the goal, or nothing usable fits in a Sprint |
| Needs, rules and design keep changing together, and mistakes turn up late | XP: the owner picks stories every week, and each change is tested and joined while it's cheap to fix | The owner's time every week, and tests that stay quick | Only one thing keeps going wrong. One of its practices is enough |
| A wish could eat endless effort, and a smaller answer would do | Shape Up: a budget of time, and a stop when it's spent | Shaping the idea first, and cover for emergencies | Every cutoff gets extended |
| Functions, interfaces and date are settled, and others plan around them | Waterfall, with the riskiest assumption tested before you commit | A formal route for each change | The essentials keep changing |
| Somebody independent has to trace each need to its proof, on several levels | V-model: a matching test for each level of the design. It works inside short rounds too | Keeping every link current | One list of checks answers the same questions |
| Only the release needs an approval | Short rounds with a gate, which is a decision on named evidence | Repeated checks, and proof kept from each round | The proof can only come from one final trial |
| A date, contract or budget is fixed, and real choices are still open | Hybrid: a fixed outer plan, with short rounds inside | Two plans that have to agree | Only the release is fixed: a gate is enough. No choice is open: it's waterfall |
| A wrong supplier, data model or switchover could sink everything, and proof could still change the choice | Spiral: each round pays for the risk that threatens the next commitment | Skilled judgment of risks, and somebody who can say stop | The big risks are settled, or the decision is already made |
| You know who should benefit, but not which change helps | Evolutionary delivery: a small step, measured in real use | A fair measurement in every round | You can't see the effect before the next decision |

How to run it with this team
- **Plan.** Take what the design already lists as fixed. Beside each, write why, who can change it and how. If you can't name who, find out before you treat it as fixed. If nobody knows, write "owner unknown", and don't invent one. Then list what is open, and who decides it. Example: a school has told parents when online sign-up opens, so the date is fixed. How a parent picks a class is open.
- **Write down the choice.** Name the way of working, the finding that chose it and the fact that would change it. An agent that takes over has only the plan to go on.
- **Get ready.** An open question that could break something fixed goes first.
- **Look.** Agents need no meeting for each decision, but the decisions stay. A Sprint still ends with one result that the owner tries. A bet still asks what this is worth, and where to stop.
- **Replan.** A change to something open goes to whoever orders the work. A change to something fixed goes to the name beside it.
- **Close.** Hold the last few pieces against the last column of the table.

What changes for the other roles
- Architect: keeps the list of what is fixed, together with the owner. You plan from it.
- Developer: decides how a piece gets built, in every cycle.

Watch for
- You proposed Scrum, and nobody asked what was promised.
- Sprints in the middle, with joining, testing and the first real user at the end. This is known as water-Scrum-fall. The big surprise still comes last.
- The looks happen on time, and no decision ever changes because of them.
- Every small choice goes back for the same approval. Then the plan is fixed in practice, whatever you call it.
- An emergency lane without a limit. It breaks a Sprint Goal, a bet and a limit on open work alike.
- You blame the cycle, and what was missing was a skill, a decision or a test system.

Done when
- The plan lists what is fixed, with a name and a route for changing it.
- It names the way of working, what chose it and what would change it.
- The owner agreed. If the owner named the cycle, they know which of its conditions are missing.

Then open
- `subjects/cut_and_order_the_work.md` next, to make the pieces.
- `cache/agile/which_one_fits_small_team_delivery.md` when several people share the work, to weigh the list, Scrum, Kanban and Shape Up.
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` when content, date or approval is fixed.
- `cache/risk_first/which_one_fits_large_uncertain_efforts.md` when one wrong choice could sink everything.
- `cache/risk_first/which_one_fits_deciding_what_to_build.md` when it isn't clear that the thing is worth building.
- `cache/agile/which_one_fits_one_person_and_several_agents.md` when one person checks several agents.
- `cache/managing/which_one_fits_project_governance.md` when it's unclear who may commit to the next step.
- The cycle you chose: `cache/agile/agile.md`, `cache/agile/scrum.md`, `cache/agile/xp.md`, `cache/agile/kanban.md`, `cache/agile/shape_up.md`, `cache/phased/waterfall.md`, `cache/phased/v_model.md`, `cache/phased/hybrid.md`, `cache/risk_first/spiral.md` or `cache/risk_first/evolutionary.md`. For short rounds with a gate, `cache/risk_first/iterative_incremental.md`.
