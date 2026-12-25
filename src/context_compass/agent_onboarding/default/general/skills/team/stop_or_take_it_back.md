# Stop, or take it back

Purpose
- Stop everything that runs when the owner says so, and undo only what they mean.

Use it when
- The owner says "stop", "wait", "undo that", "revert it" or "put it back how it was".

## Stop

1. **Stop now, at the next point where nothing is half done.** Finish one save, and not one task. On the live system, say which way is the safe one, forward or back, and ask for that yes.
2. **Until you know better, it means everything.** Tell the project manager, who tells all the others. Anybody may pass on a stop, and it counts at once. When the owner has told everybody themselves, send nothing: a message only wakes them again.
3. **Look at what goes on by itself:** commands in the background, jobs, the schedule, other agents, and a release that is half open.
4. **Then say three things:** what is done, what is half done, and what has left the house already, such as a mail or a payment.
5. **Ask what they mean:** this step, this piece or the whole plan? For the whole plan, the project manager has `working/stop_or_pause_a_plan.md`.
6. **Only the owner's own yes starts it again.** Another agent's word isn't enough for that.

**For a short pause, such as a restart of the computer,** keep your claim, and stay `active` on the board. Save what lies in a folder for temporary files, and write on the ticket what is done, what is left and where it lies. What ran in the background doesn't start again by itself. After a day without you, others may take you for gone. So release the ticket before a longer pause.

## Take it back

1. **First say what they could mean:** the changes since then, by day and in their words. "Yesterday" can be three of them. Then ask one question.
2. **Say what goes away with it, before the yes.** "Going back to yesterday also loses today's nine orders."
3. How it's done depends on where it stands:

| What it is | Who does it | How |
| --- | --- | --- |
| An answer that they gave | Whoever has the ticket | Mark the old line as replaced, with the day. Then go through what rested on it. In a design, that's `working/change_a_design.md` of the architect |
| A piece that is under way | Project manager | Step 5 of `working/replan.md`: what is in the code already, and what has to go from the docs and the design |
| A change that is built, and not live | Developer | A new commit that takes it back, and never a changed history. Look first at what was built on top of it. The context docs and the design docs go back too. What they said before stands in the finished patches |
| Something that is live | Developer, with the owner's yes to this step | When it has a switch, turn it off. Otherwise find out whether the old version can still read today's data (`cache/practices/release.md`) |
| Stored data | Developer, with the owner's yes to this step | An old copy loses everything that came after it. Repair the records that are wrong (`cache/incidents/repair_wrong_data.md`) |
| A mail, a payment, a message | Nobody can take it back | A correction or a refund puts it right. The owner agrees to it first |

4. **Look in the running system whether it's now the way they wanted,** and tell them.
