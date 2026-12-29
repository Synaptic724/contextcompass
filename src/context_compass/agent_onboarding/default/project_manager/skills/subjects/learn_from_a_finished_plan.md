# Learn from a finished plan: planning version

Purpose
- Turn the mistakes of this plan into changes in the files that the next agents will open.

Use it when
- You're about to close a plan, finished or stopped.
- The same kind of mistake has come back.
- A release went wrong, and it works again.

Don't use it when
- The plan is still running, and one piece is stuck. Open `subjects/keep_work_flowing.md`.
- You want to know why the software failed, and not how the mistake got through. That's `cache/incidents/problem_management.md`.

Ask first
- Where did the last serious mistakes first show, and where could they have shown earlier?
- What was the first decision that turned out to be wrong?
- What is still open, and who has agreed to take it?
- After a release that went wrong, ask four more:
  - What reached people, compared with what was planned?
  - Why did nobody see it sooner? Somebody may have answered the calls one by one, and never seen that they were all the same.
  - Was the way back still open, and did anybody notice when it closed?
  - Which rule let it through? Change that one. The new check has to fail on the version that went wrong.

The rules that make it what it is
1. **Keep two questions apart.** Is the result good? And did the work go well? The owner and the users answer the first. You and whoever did the work answer the second.
2. **Follow real pieces, not impressions.** Take the ones that came back, waited longest, moved a date or led to a pushback that was right. Follow each one from its first example to its first real use. Read the tickets, because agents don't remember.
3. **Go back to the first decision that turned out wrong, and fix that one.** Don't go to the code by habit, and don't start over.
4. **A lesson is a changed file, with a name and a next test.** Agents lose their memory. What isn't written where the next one looks is gone. A project's own rules go into its own files. Agents don't change the files that Context Compass ships: an upgrade that changes one too replaces the edit (`agent_onboarding/default/general/skills/package_upgrade.md`). A lesson that belongs in one of those is a proposal to the owner, on a ticket.
5. **After one serious mistake, add the check that would have caught it. When the same kind comes back, change how the work is done.** Try one change on the next similar piece before you make it a rule for everything.
6. **Take away what changed nothing.** A report, a check or an approval that never led to a different decision only costs time. Keep it when somebody outside requires it.
7. **Compare fairly.** Count unfinished and dropped pieces too. Don't credit or blame a way of working when the work, the people or a supplier changed at the same time.
8. **A redesign goes on the same list as everything else, with the failure that it prevents.** That is the list on the service ticket. There, the owner can weigh it against the wishes.

First ask where it showed. That tells you which check comes too late:

| It first showed | What to try in the next plan |
| --- | --- |
| In a test of one rule, after the code was written | Put the example into the ticket. How it gets tested sooner is for whoever builds it, by the guidelines of their role |
| After every test had passed, because the tests repeated its mistake | Take the expected result from the owner or what was agreed, before anybody starts on it |
| When two pieces that had both passed came together | Make pieces smaller, and join them sooner. How the joined path gets tested is for whoever builds it, by the guidelines of their role |
| When the real outside system answered | Put the real system into the first pieces. A stand-in can't show this |
| When the owner or a user looked at it | Settle the disputed example with the owner before the piece is ready |
| In real use | Add that case to the checks for every change of that kind |

Then ask what was wrong. That tells you which file has to change:

| What was wrong | Who fixes it | What changes |
| --- | --- | --- |
| The work broke what was rightly agreed | Whoever built it | A check that fails on the old work, such as a test. What was agreed stays |
| Each part kept its promise, and together they failed | Whoever decides what it should be | What was agreed on both sides, and the check of the joined path |
| What was agreed got built, and something was missing from it | The owner decides, whoever keeps it writes | What says what it should be |
| The test setup was wrong, not the product | Whoever built it | The test setup. The work stays |
| The documents described something that wasn't there | Whoever keeps them | The documents |
| The plan missed a wait, a check or a name | You | The project's own rules for when a piece is ready |
| Only one knew it | The one who knew | The document in which the next one will look |

How to run it
- **Close.**
  1. Compare the results with the original promise and the original plan, not with their last versions.
  2. If somebody else will run the result, let an agent that didn't build it handle a case that nobody explained beforehand, with the docs alone. A demonstration by the builder shows something else.
  3. Give each open matter to somebody who agrees to take it, with a date for the next look. Writing "accepted" for somebody who wasn't asked leaves it yours.
  4. Take the few mistakes that cost the most, and put each one through both tables.
  5. Give each change to whoever owns the file. Open a ticket for each proposal to the owner. Close the plan when the changes are in and those tickets exist.
  6. Have temporary access and temporary switches removed.
  7. Write the closing note: what was promised and delivered, what is open and who has it, and which files changed.
- **Note the same few numbers for every plan.** How long until a mistake first showed, how often pieces came back, how long finished work waited, what stayed unfinished and what people really used. Compare only plans with similar work.
- **Say when the benefit gets measured.** It's too early to claim it now. Write down who measures it, when, and against which original number. Measure the harm that it could do as well.
- **Close a stopped plan the same way.** Add what was answered, why it stopped and what would reopen it. What is already in use still needs an owner.
- **In the next plan,** look at the piece that you named as the next test. If the change didn't help, take it out again.

A lesson that can work looks like this:

> **Mistake:** the test list had ten pupils, and the real one had 900. The page took a minute to open.
> **First showed:** on the first school day.
> **Change:** the first piece that shows a list is checked with a list of real size.
> **File:** the project's own rules for when a piece is ready. **By:** pm_1.
> **Next test:** the timetable page.

Watch for
- All tickets are closed, and no file has changed.
- A lesson without a file, a name or a next test.
- A new rule for every mishap, and none taken away.
- The cycle gets the blame for a missing skill, decision or test system.
- One good number hides a bad one. Report both, even when they disagree.

Done when
- Each open matter has somebody who agreed to take it.
- Each lesson is in its file, or on a ticket as a proposal to the owner. It has a name and the piece that will test it.
- The closing note says when the benefit gets measured, and by whom.

Then open
- `cache/agile/which_one_fits_choosing_xp_practices.md` when earlier tests, pairing or earlier joining would have shown it sooner.
- `subjects/choose_how_to_run_the_work.md` when the way of working itself didn't fit.
- `subjects/cut_and_order_the_work.md` for the next plan.
- `cache/managing/project_management.md` for a formal handover and closing.
