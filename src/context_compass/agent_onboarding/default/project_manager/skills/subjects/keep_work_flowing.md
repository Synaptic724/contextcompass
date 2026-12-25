# Keep work flowing: planning version

Purpose
- Finish more by having less open at once, and help the right piece first.

Use it when
- A developer is free, and you're about to hand out the next piece.
- You look for what is stuck.
- Finished drafts pile up in front of whoever checks them.

Don't use it when
- Pieces seldom overlap, and everybody sees what waits. Then do one piece at a time, without further rules.

Ask first
- Who has to check this piece, and when can they really do it?
- What did the last few pieces wait for? If it was a supplier, a decision or a release date, fix that. A limit on open work won't.
- What is started and not finished? Count the pieces that wait for a check, came back or are blocked.

The rules that make it what it is
1. **The checkers set the limit, not the builders.** The architect checks each plan. The design engineer writes each docs patch and updates the docs. The owner decides. Every new draft gives them more to read. A free developer tells you nothing about how much room the checkers have.
2. **Start with one open piece when you don't know how long the checks take.** Add a second one when three things are true. The two can be checked separately. Both checks fit, with a round of rework. And the second start really shortens a wait.
3. **Count everything that is started and not finished.** Blocked and returned pieces count too. When a piece goes back, its checker is free again, but the piece keeps its place in the total.
4. **Finish before you start.** A free developer helps with an open piece first: reproduce the failure, collect real examples, or get the one missing answer. Help means facts and checks, not a second draft of the same code. Something new needs a place of its own.
5. **Start a piece only when four things are true.** An empty place is a permission, not an order.
   - Fit: it has what the next step needs, and no open piece changes the same rule or the same files, or what this one counts on. The same part alone is no clash.
   - Order: it's next in the agreed order.
   - Room: the limit allows it.
   - Somebody: the one who does the next step can really take it.
6. **A returned piece keeps its first start date.** Otherwise each new attempt hides how long it has taken.
7. **Look at the old pieces, not only at the blocked ones.** A piece can get old without anybody calling it blocked. Agree on an age at which you look at any open piece, early enough to still help.
8. **Write a rule for urgent work before you need it.** It says what counts as urgent, what waits for it, who agrees and when the exception ends. Urgent work still counts, and its checks stay. Ask first whether an earlier start means an earlier finish. The only checker may be busy anyway.
9. **Agree beforehand after how many bad cases repairs go first.** Settle it with the owner in a calm week. In a bad one, whoever wants something new argues with whoever is tired of repairs.
   - The number: whole cases in a period, such as 20 lost orders in 28 days. While nobody can tell, it counts as reached.
   - What waits: new features, and every risky change to that part. What never waits: repairs, and fixes for harm or security.
   - When it doesn't apply: the fault was a supplier's alone, and nothing on your side could have softened it.
   - What ends it: the count is back under the number. Or the cause is fixed, somebody has seen the fix work, and the owner agrees. Without that second way, one bad day stops new work for weeks after its repair.
   - Who decides when two people read the number differently.

Example for rule 2: the owner has two hours this week and keeps 20 minutes back. The refund screen needs 60 minutes with rework, and the new label needs 30. Both fit, so two may be open. With 90 minutes, only the refund screen may.

How to run it with this team
- **Plan.** Write down when a piece counts as started and as finished, who checks each step, the limit and the order. Here a piece starts when a developer gets it. It's finished when its checks have passed, the developer has confirmed the context docs, and the architect has worked in what it built of its design patch.
- **Get ready.** Prepare the next piece before the checker is free. A piece without an agreed example isn't ready, even when it's first in line. Put it on hold with the reason, and take the next one that is ready. If none is, leave the place empty, and help elsewhere.
- **Hand out.** A piece is taken when its ticket says so, and only one agent can take it. If too many pieces got started anyway, count them all. Start nothing new until you're back under the limit.
- **Look.** Do it when your schedule or a message calls for it, and at the start of each conversation.
  1. Begin at the finish. Which one action would finish a piece, or move it a step on?
  2. Go to the blocked pieces, then to the oldest.
  3. Is a piece in line needed by a date? Count the pieces before it, and divide by what the checker finishes in a day. Stopping new pieces behind it doesn't help. Move it forward. If that pushes back a promise, ask the owner first.
  4. Only then decide whether something new may start.
- **Replan.** Raise the limit by one when independent pieces wait while a checker has nothing to do. Lower it when checks get older and more comes back, while finished results don't grow. Look at the same numbers before you add an agent.

Find out what stopped a piece. Each cause needs its own help:

| What stopped it | What helps |
| --- | --- |
| A decision that nobody has made | Take it to the one who can decide, with the options |
| A next step with no name on it | Give it to one role, by name |
| A line in front of one checker | Start nothing new. Help finish the first in line, and make the next pieces smaller |
| No access, or no test system | Get it. No report replaces it |
| An answer from outside | Ask once, clearly. Go on with what doesn't need it |
| The result exists, and the receiver doesn't know | Show them where it is. Don't build it again |
| Two roles read the same rule differently | Put both readings beside one example. Take what stays open to the one who decides it |

Leave a note on each held piece, so that an agent without your memory can go on:

> **Held:** address check for parcels going abroad. Started May 3, blocked since May 6. We don't know what the address service returns for an unknown country. Asked its support on May 6. The project manager looks again on May 8. It takes one of our two places. Until then nobody offers those countries at the counter. It goes on when the answer is in, and its check runs again on the current version.

What changes for the other roles
- Architect: takes the next plan when there is room for it. Nobody hands over a plan and calls the piece done.
- Design engineer: is needed twice for each piece, before the build and after it. Count both waits.
- Developer: stays with a piece until its checks have passed. A returned piece comes before a new one.

Watch for
- Every developer is busy, and the number of finished pieces doesn't grow.
- A blocked piece taken off the count, so that another one can start.
- Everything is urgent. Then the rule protects nothing.
- Pieces finish fast, and people still can't do the whole job. Set a shared goal, and look at the joined result.
- The pile moves to where nobody counts: before the start, or between finished and released.
- A check from before the last change, used as proof.
- A limit so tight that a good checker has nothing to do.

Done when
- You can say for each open piece how old it is, what it waits for and who acts next.
- Each stuck piece has one next action, one name and a date to look again.
- No piece was started without somebody who can check it.

Then open
- `cache/agile/kanban.md` to run the whole plan this way.
- `cache/agile/which_one_fits_one_person_and_several_agents.md` when one person checks several agents.
- `cache/managing/which_one_fits_project_coordination.md` when next steps keep losing their owner.
- `subjects/cut_and_order_the_work.md` when the pieces are too big to check.
- `subjects/forecasts_and_promises.md` when a stuck piece threatens a date.
