# Kanban: planning version

Purpose
- Helps you bring started work to a real finish, by starting only what the team can also check.

Use it when
- Separate requests keep arriving, and finished drafts wait for someone to check them
- `dev_cycle` names Kanban, or the owner asks for it by name
- Nobody can say what is open, how long it has been open, or why it stopped
- Urgent work keeps pushing planned work aside
- Another cycle leads, and you need a limit on open work inside it

## Don't use it when

- **Little work arrives, and it gets checked at once.** One ordered list, one open item and a short regular review are enough. Add a limit when interruptions, handoffs or parallel work hide what is under way. If the owner named Kanban, run all of it, even on a tiny board.
- **The owner can only judge the pieces together.** Items finish one by one, the board looks healthy, and the main result is still missing. Give the work a shared goal, and use the limit inside it.
- **Nobody has decided how much the work is worth.** Kanban finishes items in order. It never says stop. Set a budget and a stopping rule first.
- **A contract or an approval fixes scope and dates, or many pieces switch over together.** Let a plan with gates lead. Use the limit between the gates, so that unchecked work doesn't pile up in front of one.
- **The wait is for a skill or an approval that nobody here has.** A limit shows that wait. It doesn't end it. Take it to the owner as a decision about people or scope.

When `dev_cycle` is `locked` to Kanban and one of these is true, say so once, with the reason. The owner decides.

## Ask first

Ask an owner who isn't a professional two things: what counts as an emergency, and who tries the result. Take the rest from the starting points below, and show it. Ask a professional all of these:

| Question | What the answer decides |
| --- | --- |
| Which Kanban do you mean? (Only for an owner who named Kanban themselves) | The Kanban Guide asks for three practices, the full Definition of Workflow and four measures. The Kanban Method starts from how the work runs today, improves it in small agreed steps, and looks at all the connected services from the customer's side. If both are named, keep what each one requires |
| Who decides what comes next, and how often does that change? | Frequent changes are fine. Someone still has to keep a few items in order |
| What can be split off and still help someone? | The size of an item |
| When is it finished: checked and ready, or in use? | Where the clock stops. The wait after that point needs its own record |
| Which checks need a second person, and when is that person free? | The limit. Reserve that time before the work starts |
| What counts as an emergency? | Whether there's a written exception. Without one, urgent work gets the next place, not an extra one |
| Who uses the software and can try the result, and when? | Kanban has no rhythm for that, so agree on one |

For the Kanban Method, also hold its six practices: visualize, limit work in progress, manage flow, make policies explicit, set up feedback loops, and improve together through experiments.

Find out yourself: take three recent items, one that finished, one that came back, and one that still waits. Follow each one by its evidence, from the request to the release. Note where it sat in between, and where people mean different things by "done". That is what the board has to show. A new project has no such items. Then guess, call it a guess, and correct it after the first few.

## The rules that make it what it is

Three practices work together: define and show the workflow, manage the items in it, and improve it. A board alone is a list. It becomes Kanban when a full stage changes what someone does next.

**The Definition of Workflow.** It has six parts. Write all six on the plan ticket, where every role can read them.

| Part | What to decide | A starting point for this team |
| --- | --- | --- |
| Unit | What travels as one item | One result that can be checked on its own, on one design ticket, with an example of the behavior. Drafts, tests and second opinions about it belong to that ticket |
| Start and finish | Which events count | Start: a developer takes the ticket to plan it. Finish: the checks pass on the joined version, meaning the change together with everyone's current work, the developer has confirmed the context docs, and the architect has worked in what it built of its design patch. The release is a later event with its own record |
| States | Where an item can be, waiting included | The stages below |
| Limit | How work in progress (WIP) is kept down. WIP is everything that's started and not finished | One number for the whole workflow, and one for each scarce check |
| Movement | What lets an item move, who takes it, and what frees its place | The rules below |
| Service level expectation (SLE) | A forecast for one item from start to finish: a duration and a probability | For example "85% within six days". Without a history it's a guess, so call it one |

At the top of your comment on the Plan Board stand the cycle, the limit and how many pieces are open. Each design ticket has its stage in "Whose turn", and the date when it started.

**The stages.** Show each wait as its own state. One column called "doing" hides which item is stuck, and on whom.

| Stage | Who | It moves on when |
| --- | --- | --- |
| Ready, outside the limit | You | It's eligible, there's room, and a developer takes it |
| Plan | Developer | The plan is complete enough to check |
| Plan check: waiting, then checking | Architect | The architect says that the plan fits the design |
| Docs patch: waiting, then writing | Design engineer | The docs patch says what the context docs will say, or none is needed |
| Build | Developer | The change is committed and handed over, and its checks pass on the joined version |
| Docs: waiting, then writing | Design engineer | The context docs say what the code does now |
| Confirm | Developer | The docs are right. The item is finished, unless the last stage applies |
| Work in, when it rests on a design patch or has repaired a known difference | Architect | The design docs say it. The item is finished |

Returned work goes back to Plan, Build or Docs. Then it passes the check again, with fresh evidence.

The limit on a check covers what is being checked right now. What waits in front of it counts in the total. Every item needs the design engineer twice, for the docs patch and for the docs, so those two share one limit. Nothing new starts when work already waits for the design engineer's place or the architect's. A full place alone doesn't stop a new start, as long as the total has room.

**Moving work:**

1. **Pull, don't push.** The next worker takes an item when they can act on it. Nobody passes a draft on just because their own part is done. Check four things at every pull:
   - Fit: the item has what the next stage needs
   - Order: it's the one that the normal order picks
   - Room: the move keeps every limit
   - Capacity: someone who can do the next step, and is allowed to, can take it now. An empty stage means nothing while its only worker is away
2. **Waiting, blocked and returned work counts toward the limit.** It's started and not finished, and it will need checking time again.
3. **Every limit applies at once.** A move between stages frees a place in that stage. The total stays the same.
4. **An empty place is permission, not an order.** If the first item isn't eligible, leave the reason visible, and follow the agreed rule for passing it by. Without such a rule, leave the place empty and help with open work.
5. **Blocked is a mark on the stage where the item is.** The item keeps its place there, and its age keeps growing.
6. **Returned work keeps its first start date.** It stays on the same ticket, with the version that failed and what would let it pass. A new date would hide exactly the work that has waited longest.
7. **Finished means that the finish rule is met.** A merged branch, a green build and an agent's report are steps on the way. Put every check that matters into the rule, such as speed or access rights, because Kanban moves work and checks nothing by itself.
8. **Withdrawn isn't finished.** Record it as its own kind of exit, with the reason. Its place is free once the work has really stopped.
9. **The SLE is a forecast, not a deadline or a promise.** Used as a deadline, it makes workers pick easy items and hide hard ones. An item that passes it still needs an outcome, so keep tracking it.

**Four measures.** All of them use the same start, finish and clock. Waiting, nights and rework are inside the clock.

| Measure | What it counts |
| --- | --- |
| WIP | Items started and not finished at this moment |
| Work item age | Time since the first start, for an open item |
| Cycle time | Time from the first start to the finish, for a finished item |
| Throughput | Items finished in a period |

## How to run it with this team

**Plan: set it up.**

1. Write the six parts from what past items showed you, not from how the work should look.
2. Set the limit by the scarcest check, not by the number of agents. One ticket per agent is no limit: when four agents each open an item a day, and two a day can be checked, every day adds two to the queue.
3. Start with one open item when you don't know how much checking an item takes. Allow a second when all of this holds: the two can be checked apart, the checking for both fits the time there is with corrections included, and the second start shortens a wait that you can see. A next trial can be two in all, with one in plan check, and one in patches and docs together.
4. Keep changes that touch the same rule or the same test setup in one item, until they can change on their own. More agents working side by side on them only produce changes that don't fit together.
5. Count what is already started. With three open items and a limit of two, show three. Finish one, agree on a real withdrawal, or change the limit openly. Start again when the count is below the limit.
6. Set an age for a closer look that comes before the SLE, such as day five for six days.
7. Agree on a regular moment when someone who uses the software tries it.

For example, the owner of a bike shop can check for two hours on Monday, and keeps 40 minutes of that for surprises. A small change takes 40 minutes to check and correct, so two can be open. Then one comes back and needs 60. With 40 for the other one that makes 100, and only 80 are planned. Nothing new starts, however many agents are free.

**Get ready: keep a few items eligible.**

1. Keep a few items eligible, in the owner's order.
2. To find the unit, ask what would be useful if the team stopped after this change. Three technical steps toward one result are one item. So are two reports of the same fault. An internal result can be an item too, such as a warning when the nightly stock count fails.
3. An item is eligible when it has:
   - one result that can be checked on its own
   - an example of the right behavior, and the promises that must hold
   - the design that `required_before_code` asks for
   - no open question that would stop it halfway
4. When the behavior depends on a supplier, get a dated answer or example before the start. The wait doesn't go away. It moves outside, so write down the day of the request too.
5. Put design work in the order as well, with a limit of its own. A stream of small tickets wears the shared design down, and none of them is about it.
6. Let one place settle who has a ticket. The developer records the start there before any work begins, and before any other agent gets a part of it.

**Look: when your schedule or a message calls for it, and at the start of each conversation.**

1. Check that each stage matches its evidence: the version, the check and the decision. The name of a column proves nothing.
2. Walk from the finish back to the start. Which single action would finish an item, or move it to its next stage?
3. Look at the old items next. For each one past its age for a closer look, ask what uses up the remaining time, and what would remove that.
4. Look at every block, whatever its age. A new block on a fresh item needs an action at once.
5. Send free agents to open items first, each with a question of its own: reproduce the fault, collect the supplier's answers, prepare the examples for the check. One agent edits the change, and the others only read and suggest. That help belongs to the item. A result that's useful by itself is a new item, and needs its own place.
6. Only then ask whether something can start.

Write a block so that an agent who has never seen the item can act on it:

> Refund message, day 9. First start on day 3. Blocked in plan check since day 6, and takes the one place there. We don't know whether the payment provider reports a late refund as failed. Asked on day 6, answer due on day 10, and the project manager asks again that day. It can move when the plan covers paid, pending and failed.

Age runs from the first start. Blocked time runs from the day of the block. Report both, because an item can be old without ever being blocked.

**Replan: when something changes.**

| What happened | What to do |
| --- | --- |
| A check fails | Send the item back on the same ticket. The place in that stage is free, so the next waiting item can be checked. The total is the same, so a full board stays full |
| The owner doesn't want an item anymore | Withdraw it. It counts as no finish. If similar work comes later, link the two |
| An item turns out too big | Keep one item with steps while there's still one result. Split it only when the parts can finish on their own. Say what happened to the first item, and keep the time spent and the promise made. Fresh tickets for the same stuck result make age and throughput worthless |
| Finished work fails in use | Open a new item and link it. If the old finish never met its rule, correct that record, and say how the counts change |
| Users are stuck right now | Get them working again first, on a record of its own. The lasting repair is an item. It goes first in the order, and takes the next real place. Say how much time the interruption took from the rest |
| Checking time falls away | Stop ordinary starts. Show the real count, and use the next checking time for what is open |
| Two agents took the last place at once | Show the true count, and start nothing until it's back under the limit. Don't erase a start that really happened |
| An agent stopped halfway, or lost its memory | Give its replacement the first start, the last decision, the current version and the open check. A test result for an older version stays with that version. If a command got no answer, look at what it did before anyone repeats it |

**Urgent work.** The plain rule is no extra place. An urgent item goes first in the order, and takes the next real place. If the owner wants an exception, write it before it's needed:

- what counts as urgent, and who approves it
- who builds it, who checks it, and what waits meanwhile
- when the exception expires

The item still counts in the total. The limits on checks stay, and so do the checks. If it's open when the exception expires, the team is over its limit, and starts nothing ordinary until it's back under. Before you use the exception, ask whether an earlier start brings an earlier finish. While the only checker is busy, it doesn't. Checking time kept free, a second qualified checker or a workaround helps more.

**Dates and promises.**

- **One item:** begin with the SLE. When the item is already old, look at the item itself: its stage, what it waits for, the steps left. The SLE doesn't say how much longer an old item takes.
- **When people can use it:** add the wait before the start and the wait for the release. The SLE covers neither.
- **Several items:** replay past weeks. Draw past weekly finishes at random, many times, and see how often the total is reached. Don't add up cycle times, because items overlap. Keep the weeks without a finish, and count the runs that never got there.
- **Don't replay** when the next weeks won't be like the past ones: bigger items, one supplier that they all need, a checker who's away, new work that keeps coming, or new rules. Plan that dependency directly. Without any history, give an estimate, call it one, and name the day when you'll look again.
- **A count isn't a result.** Six finished items don't give the owner the whole thing if a seventh piece was never in the set.
- **When the chance is too low for a firm promise,** offer fewer items, a later date or a smaller result. The checks stay.

**Close: finish, count and improve.**

1. Check each finish against its rule, on the exact version. A test that passed on an older version finishes nothing.
2. Give finished work that waits for a release a named owner. It has left your limit, and otherwise nobody watches it.
3. Make the numbers add up: open at the beginning, plus starts, minus finishes, minus withdrawals, is open at the end. Check it ticket by ticket, because two mistakes can cancel each other out.
4. Report finished, withdrawn and open items side by side: "Of 20 finished items, 17 took six days or less. One was withdrawn after four days. Two are open, at 9 and 12 days."
5. Say what isn't known. A week without finishes is a result. A week without records is a gap. A finished item without a start date counts as finished, and has no cycle time.
6. Find the delay before you change a limit:

| What you see | What it can mean | What to try |
| --- | --- | --- |
| A full check queue, and a checker who's always busy | Too little checking time, or checks that cost too much | Smaller items, tests that can be repeated, another qualified checker. More room before the check only makes the queue longer |
| A checker with time, and items that arrive without examples | Poor preparation or splitting | Ask for the examples before the start. If prepared items run out, try a small buffer |
| Ready work that piles up and leaves on one day | A fixed release date | Look at the release agreement. Your limit can't help |
| Old items that nobody touches | An outside answer, a missing decision, or a board that isn't true | One precise question, one decision, or a corrected board |

7. Change one rule at a time. Small fixes, such as a visible state for waiting items, can happen the same day. A new limit is a trial. Write down the reason, the date, what happens to open items, what you expect, what must not get worse, and what would make you undo it.
8. Judge the trial on the same kind of work, with the same start and finish, after the same follow-up time, and with the unfinished items included.
9. When the start, the finish, the kind of work or the people who check change, write down the date, keep the old numbers apart, and call the new SLE a guess again.

A lower limit shortens the time per item only while as many items get finished as before. When the checker runs out of prepared work, fewer finish, and each one takes longer.

If the tickets hold the dates, these functions do the counting. Times are in days from any fixed moment. A period starts just after its opening and includes its closing, so that no finish counts twice.

```python
from dataclasses import dataclass
from math import ceil
from random import Random
from typing import Optional

@dataclass(frozen=True)
class Item:
    ticket: str
    start: float
    end: Optional[float] = None
    withdrawn: bool = False

def open_ages(items: list[Item], now: float) -> dict[str, float]:
    """Age of each started, unfinished item. The number of entries is the WIP."""
    live = [i for i in items if i.start <= now and (i.end is None or i.end > now)]
    return {i.ticket: now - i.start for i in live}

def cycle_times(items: list[Item], opening: float, closing: float) -> list[float]:
    """Finished items only. The number of entries is the throughput."""
    return [
        i.end - i.start
        for i in items
        if i.end is not None and not i.withdrawn and opening < i.end <= closing
    ]

def days_for_share(cycles: list[float], percent: int) -> float:
    """The past duration that at least this percent of finished items stayed within."""
    if not cycles or not 1 <= percent <= 100:
        raise ValueError("needs finished items, and a percent from 1 to 100")
    return sorted(cycles)[ceil(percent * len(cycles) / 100) - 1]

def chance(weekly_finishes: list[int], amount: int, weeks: int, runs: int = 20_000) -> float:
    """Share of replayed futures that reach the amount. Keep the weeks with zero."""
    rng = Random(7)
    totals = [sum(rng.choices(weekly_finishes, k=weeks)) for _ in range(runs)]
    return sum(total >= amount for total in totals) / runs
```

**Together with another cycle.** The limit works inside a Sprint, a bet or a stage between two gates. The goal says what comes first, and the limit says whether something can start. Starting every planned item at once cancels the limit. Taking in every urgent request cancels the goal. A free place is never an approval: whoever approves a scope or a release still has to.

## What changes for the other roles

Name `kanban` and the plan ticket on every design ticket. The first opens the other roles' version of this skill.

- **Owner.** Orders what comes next, agrees to withdrawals, and sees what waits outside the limit.
- **Architect.** A waiting plan is open work. Take the ticket that the project manager puts first, and otherwise the oldest.
- **Developer.** Start only when there's room. Help finish first. Returned work keeps its first start date.
- **Design engineer.** Patches and docs share one limit. When work already waits there, nothing new starts. Take the ticket that the project manager puts first, and otherwise the oldest.

Some habits only exist because people do the work. This takes their place:

| With people | With these agents |
| --- | --- |
| A short daily look at the board | A look when your schedule or a message calls for it, and at the start of each conversation |
| Everyone remembers what they had open | The ticket holds the first start, the current version, the last decision and the next step |
| A colleague checks the work | Another agent can prepare the evidence and look for holes. Where a rule asks for an independent person, an agent's check doesn't count |
| An idle colleague gets the next task | An idle agent is no reason to start. Its draft would use up the time of whoever has to check it |

## Watch for

| What you see | What it means | What to do |
| --- | --- | --- |
| Work starts whenever an agent is free | Being free has replaced the signal that there's room | Compare the start dates with what was open then. Enforce the limit on everything that's started |
| A blocked item is gone from the board, or came back with a new start | The count and the ages are wrong | Match the tickets with the commits and checks. Put the item back where it really is, with its first start |
| Every "urgent" label opens another place | The exception has become the rule, and ordinary work pays for it | Show the true count. Go back to the written exception and its expiry |
| A merged branch shows as finished, and a check is missing | The status changed on the wrong event | Find what changes the status, and tie it to the finish rule |
| More drafts and agent runs, while old items wait | The check is the bottleneck | Lower the limit, cut items smaller, and help with the check |
| The time inside got shorter | The wait may have moved outside, the finish may have moved, or the mix of work may have changed | Show the time from request to start beside it. Keep the old finish next to the new one for a while. Judge each kind of work apart |
| A report on finished items looks good | The slowest ones are still open | Follow everything that started in one period up to the same day |
| Throughput rises after items were cut into tasks | Tasks are being counted as results | Count what someone can use or check on its own |
| A date comes from dividing open items by throughput | That holds only for averages over a long and steady time. It says nothing about one item, or about a week without finishes | Look at the item itself, or replay past weeks |
| Each part is green, and a user still can't get through | Finished apart isn't finished together | Follow one example through the joined version |

## Done when

- The six parts are on the plan ticket, and every role can find them
- The count includes waiting, blocked and returned work. It's within the limit, or the overage is shown with the way back
- Every open item has its first start, a stage that matches its evidence, and a next step with a name
- Every item past its age for a closer look has a written reason and an action
- Finished, withdrawn and open items are reported apart, and the finishes match checks on the joined version
- You can name one start that the limit held back, and one rule that the measures changed

## Then open

- `subjects/keep_work_flowing.md`: when a ticket is stuck, in any cycle
- `subjects/cut_and_order_the_work.md`: to cut items that can be checked on their own
- `subjects/forecasts_and_promises.md`, then `cache/managing/which_one_fits_project_forecast.md`: when someone needs a date
- `cache/agile/scrum.md`: when the pieces only make sense together, and users can look at them regularly
- `cache/agile/shape_up.md`: when the work needs a limit on spending
- `cache/phased/hybrid.md`: when gates and fixed dates lead
- `cache/agile/which_one_fits_choosing_xp_practices.md`: when late mistakes or joining the code hold the work up
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when finished work waits for its release
