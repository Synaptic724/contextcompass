# Which one fits: How should one person organize delivery with several AI agents?

Purpose
- Helps you pick how one person decides, checks and finishes the work that several agents can draft.

Use it when
- One person has to check what several agents produce, and someone has to choose how that work is run
- Drafts come in faster than they get checked, corrected and released
- The same person also answers incidents and product questions
- `dev_cycle` is `open` or `choose`, and only one person can check

The options
- **One list, one open outcome** (the plain way): one ordered list. One or more agents help with the same result. A short check comes before the next start.
- **Flow with a limit** (Kanban): an item starts when there's room. The limit comes from the time that the person has for checking.
- **A fixed period with one goal** (borrowed from Scrum): a short period, one outcome, a written quality standard, a look at the result with users, and a look back at the work. One person isn't a Scrum Team, so don't call it Scrum.
- **A bet with a spending limit** (Shape Up, adapted): decide what the problem is worth, shape a small answer, and stop by default if it doesn't fit.

In all four, one item is one result that can be checked on its own. The draft, the agent's test report and a second opinion all belong to that one item. A draft is one more thing to check. It isn't a result.

For a team of agents with one owner, this skill comes before `cache/agile/which_one_fits_small_team_delivery.md`.

When `dev_cycle` is `locked`, use what it names. If it fits badly, say so once, with the reason from here. With `choose`, offer only the names in the setting, and the plain list beside them. `scrum` there means the borrowed form above. Say that once.

Ask first

| Question | If the answer is | It points to |
| --- | --- | --- |
| What can you check today as one complete change, and what has to be tested with it? | One change that's tied to others, and it fills the time | One open outcome. Agents take parts of it, and one person answers for joining them |
| | Two changes that have nothing to do with each other, and checking and correcting both fits the time | Flow with a small limit, as a trial |
| Where did the last few changes wait? | Drafts waited for the person | Fewer starts, smaller changes, or help with finishing. More agents make it worse |
| | Checked work waited for a user, a supplier or a release | Fix that wait. A higher limit does nothing for it |
| Can this person do every check that's needed? | Somebody else has to approve it | Book that person first, or pick a piece that doesn't need them. Release nothing before they decide |
| What has to be learned next? | Users have to try the pieces together, and they can do it soon | A fixed period with one goal |
| | Little. The job is understood, but it could eat any amount of time | A bet |
| What can be left out without breaking the result? | Some screens or comforts | A bet can keep its limit |
| | Only checks, or behavior that was agreed | No bet. Make the outcome smaller with the owner, pay for finding out first, or wait |
| What happens when something breaks in the middle of checking time? | It happens often, and the same person has to fix it | One open outcome or flow, with a written rule for pausing |
| | It's rare, or somebody covers | A period or a bet can work |
| What can the agents see, and what may they decide? | Made-up examples and reading are enough | Hand out drafts and checks with clear edges |
| | The test needs protected data, an outside approval or a look at the live system | That check stays with a person. Plan from when it can really happen |

Where each one works best
- **One list, one open outcome.** Few requests, clear behavior, quick checks. Also when the changes touch the same rule, and when you don't know yet how much checking an item takes. It stops working when the open item keeps waiting for an outside answer, while another one could be checked and finished.
- **Flow with a limit.** Separate requests keep coming, the checking effort varies, and interruptions are normal. It doesn't help when the items only mean something together, or when the real wait sits before the start or after the finish.
- **A fixed period with one goal.** Several changes have to work together, and a real user can try them at the end and change what comes next. Without that user, one person confirms their own guesses. With frequent incidents, the period breaks.
- **A bet with a spending limit.** The idea could grow forever, and a smaller safe answer is imaginable. It needs someone who understands the problem well enough to see where the risk is. It also needs time that's really protected, with checks and release inside it.

A second open item is fine when all of this holds:
1. The two can be checked on their own.
2. The checking for both fits the time there is, with corrections, retests and interruptions counted.
3. The second start shortens a wait that you can see.

For example, a shop owner has 75 minutes for checking and keeps 15 for interruptions, so 60 count. The new refund message takes 35 to check, and 15 to correct and retest. A new text in the size chart takes 10 and 5. Together that's 65, so the text waits outside, even while a supplier blocks the refund message. With a block of 90 minutes, 75 count. Both fit, and the limit can go to two, with one check at a time. If that longer block falls through, nothing new starts until the count fits again.

What each one costs

| | One open outcome | Flow with a limit | Fixed period, one goal | Bet with a spending limit |
| --- | --- | --- | --- | --- |
| Upkeep | Almost none | Rules, a board, and the discipline to keep both true | Planning, a look with users and a look back in every period | Shaping before anything is built |
| Waiting | One blocked item holds up everything behind it | A blocked item still uses a place | Small repairs wait, or they break the goal. Checked work may go out before the end | Small separate changes wait for the end of the bet |
| The design over time | A long run of small fixes can leave a shared problem alone | Linked changes collide when they come in as separate items | The date invites rough edges | The cutoff invites a special case that costs more later |
| Checks | Easy to do well. It's still one person checking their own decisions | Check again after each correction, and after other work joins | Keep time for joining, and for a check from end to end. A date doesn't turn a failed test into a pass | Put the riskiest path first. Cut comforts, never checks |
| After an interruption | Simple: one version, one next check. Check again what the repair touched | Each item keeps its first start and its stage | Plan again toward the same goal, and say what won't fit | Work out again what fits. If the main question is still open at the cutoff, stop and keep what you learned |
| What it tells you about value | Each small result can be tried. The whole may need its own look | Its numbers describe the work, not the users. Ask them separately | Built in, if a real user comes | As good as the problem statement behind it |

In all four, the person's checking time is the ceiling. More agents don't raise it. None of the four checks speed, load or security for you, so put those checks on the item that needs them.

What combines, and what clashes
- **A period or a bet, with a limit inside it,** works. The goal says which result comes first, and the checking time says whether another one can start. Starting every planned item on the first day cancels the limit.
- **A bet with a short look by users** works, when briefing, corrections, joining and release are priced into it. Moving the end date because drafts are still open clashes with it. More time is a new decision.
- **One agent drafts, and another looks for cases that break it.** That works while the second one only reads. Two agents that edit the same behavior clash. Give that behavior one owner, or agree on the interface first.
- **Two agents that agree** prove little, because they can share the same wrong example. Check against an expected result that came from neither of them, on the current version.
- **A person's check of their own work** never replaces an independent approval where one is required. An agent's check doesn't either.

What would change the answer
- **From one open outcome to flow:** separate work keeps waiting while checking time goes unused. Raise the limit by the smallest step. Go back when checks get older and corrections grow, while no more checked work reaches users.
- **From flow to a goal:** small checked changes finish, and users still can't do the whole job. Go back when interruptions keep breaking the goal.
- **To a bet:** the work keeps growing past what the problem is worth, and a smaller answer exists. End it or reshape it when the checks, a supplier or a safe release don't fit the budget.
- **To none of these:** the slowest step is a decision, an approval or the release date. Change that agreement.

Judge a switch by similar work: the time from request to result, the checking time with corrections, what's still unfinished on the same day, and what users can really do. Drafts, agent runs and merged changes don't count. Neither does the feeling of being faster, because it can be wrong.

Then open
- One list, one open outcome (project manager): `subjects/cut_and_order_the_work.md` to cut and order it, and `subjects/keep_work_flowing.md` when something is stuck
- Flow with a limit: `cache/agile/kanban.md`
- A fixed period with one goal: `cache/agile/scrum.md`
- A bet with a spending limit: `cache/agile/shape_up.md`
- Several people can check: `cache/agile/which_one_fits_small_team_delivery.md`
- The delay comes from unclear examples, late mistakes or joining the code: `cache/agile/which_one_fits_choosing_xp_practices.md`
- Scope, date or approval is fixed from outside: `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`
- Checked work waits for its release: `cache/practices/which_one_fits_release_frequency_and_control.md`
