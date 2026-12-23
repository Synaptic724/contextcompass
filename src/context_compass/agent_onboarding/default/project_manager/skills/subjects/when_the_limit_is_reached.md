# When the limit is reached: planning version

Purpose
- See it coming when the AI budget runs out, and leave nothing half done on the day when every agent stops.

Use it when
- "It says I've used up my limit until Thursday. And now?"
- It's Wednesday, and most of this week's AI budget is gone.
- A go-live comes next week, and nobody has looked how much AI budget is left for it.
- "Use the cheap model for the docs, and the big one for the architect."

Don't use it when
- The message says "not your usage limit". Then the maker's server is busy, and a few minutes help.
- One agent is silent, and the others work: `working/when_an_agent_has_stopped.md`.

On that day, no agent can answer. So write the next two parts beforehand on the owner's page for when it breaks and no agent is running (`team/release_loop.md`).

Which limit is it

| The message names | When it's back | What goes on by itself |
| --- | --- | --- |
| Five hours, or "session limit" | Five hours after the first message of that stretch | Open windows, soon after that, but not with Remote Control on, or when the computer was asleep at that hour. In the desktop app, only with the box for it ticked. Closed ones and those in the background never |
| The week | On the account's own day and hour, the same each week | In a terminal usually nothing, because a window waits by itself for a day at most. In the desktop app, a ticked box may wait longer, so look at it |
| One model | At the time that it names | The same: open windows, up to a day. But another model works at once |
| A spend limit | When somebody raises it, or the plan's own limit is back | Don't count on anything |

All agents share one limit with the owner's own chats, their phone, and every run that a clock starts. How much is left stands under "Settings", "Usage". In the terminal, the owner types `/usage`. In the desktop app, one of your tools may read it.

The owner's ways out
- First: is a release or a change to stored data half done? Then extra use for that one agent, or going back by their page, comes before anything else. Extra use counts for the whole account, so they close the other windows first.
- Wait. Or take a free reset, if "Usage" offers one.
- Another model, when only one is used up.
- Extra use (usage credits), paid for each token. While it's on, no window stops at a limit any more, and each one costs money, until the monthly limit or the bought credits are used up. So they set that limit first, because without one it's unlimited. They leave buying more by itself (auto-reload) off, and switch extra use off afterward. It costs roughly the amount that `/usage` works out for a session. So the last pieces show about what the next one would cost.
- A bigger plan. It counts at once.

They choose, switch it on and pay themselves. In a company's account, an administrator may have to agree.

How to run it with this team
- **The week before a go-live**
  1. Look up the account's day and hour. Put the go-live soon after it, and not on the last day before.
  2. Hold what is left against what the release needs, as measured on earlier pieces. Set a part aside for taking the release back, and for an incident.
  3. Until then, leave out what can wait: health checks, tidying up, runs by a clock.
  4. Settle it with the owner now: if it runs out on that day, may it be extra use, and up to how much?
- **Most of it is gone**
  1. Start nothing new, and no new agent.
  2. Finish the piece that is closest to its check.
  3. Bring every other one to a point from which somebody else can go on, with the line "Next" on its ticket.
  4. Begin no release and no change to stored data that you couldn't also take back with what is left.
  5. Tell the owner what gets finished, what waits until when, and which promise moves.
- **It's back.** One after the other, in the order of step 5 in `working/when_an_agent_has_stopped.md`. After five hours, the open windows all go on by themselves. So each agent looks at its ticket and its files first, because somebody may have changed them.

Which model for which work
- **Smaller:** what can be described exactly, such as a change that the plan names step by step, a list, or a look on a schedule.
- **Larger:** what is open, such as a design, a cause that nobody knows, or a field that's new to everybody. A smaller one needs more tries there, and can cost more in the end.
- **The architect and the context docs are the last places to save.** Everybody builds on them, and a wrong line looks like a right one.
- **Effort is the second dial:** how much an agent reads and checks before it answers. It skipped a file or a test: more effort. It had everything, and is still wrong: the larger model. See first whether the ticket was clear.
- **Try it on one ordinary piece of that role.** Compare it with the one before: how often it came back, and what it took in all until it was right. Look again after a week.
- **The owner sets it** in that role's window: under the message box in the app, or with `/model` in the terminal. There, `s` changes this window only, and Enter every new one too. In the app, a new window starts with the last choice as well. Change it between two pieces, because the next step reads the whole conversation again. Helpers run on the model of the agent that starts them, unless their definition names another.
- Which role uses which model, and since when, stands on the plan ticket.

Watch for
- "On Thursday, they go on by themselves."
- A check that gets left out to save.
- A new architect on the small model, because somebody chose it yesterday in another window.

Done when
- The owner's page says what they do when all agents stop at once.
- Nothing is half done on the live system, and every open ticket has its "Next".

Then open
- `subjects/how_much_an_agent_can_carry.md` to measure what a piece takes.
- `subjects/what_it_costs.md` when extra use becomes part of the plan.
- `working/replan.md` when a promise moves.
