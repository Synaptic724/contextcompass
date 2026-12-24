# Changing what already exists: design version

Purpose
- Take a running system to its new form in steps that each leave it working, and know until when you can go back.

Use it when
- An existing system changes direction, or someone else relies on what changes.
- A store, a supplier or a part gets replaced, or a part moves out to run on its own.
- A stored field, message, file, link or public call changes its shape or its meaning.
- The code already breaks the rules that the design is about to set.

Don't use it when
- The change only adds something, and nobody who ignores it breaks. Add it.
- Everyone who uses the old form changes in the same commit and goes live together. Change it in one go.
- The system may stop for a while, and the change fits into that time. One step in a planned outage is the easiest way, and for most changes it's enough. Keep one rule even then: after every migration, the release before it still runs. So a removal waits one release, and going back stays a redeploy.

Ask first
- "What should be better afterward?" A smaller move may do. If checks by hand make releases slow, automate the checks. If one load starves another, give it its own worker and budget. Take a part out only when that falls short.
- "Who uses the old form?" Go through programs, reports, nightly jobs, files that others send, repair scripts, links already sent, and outside companies. A user that you can't release yourself rules out a single step.
- "When may it stop, and for how long?" If never, take several steps.
- "How fast must a bad release be undone, and may data get lost?" If a backup will do, one step can be enough. Minutes without loss take several steps.
- "Which facts have to take effect together?" They stay with one writer. Don't put a new boundary between them.
- "What should old records mean afterward?" A new meaning is the owner's decision, never a side effect.

What it costs

| | One step in an outage | Several steps (expand and contract) |
| --- | --- | --- |
| Users | Stopped for every breaking change | Never stopped |
| Work | One migration, and one state to test | Several releases. Each pair of releases gets tested on the data between them |
| Going back | Code and data together, often from a backup, unless you keep the rule above | The previous release, at every step |
| Fails when | The change outgrows the outage | Nobody does the last step, and two forms of one fact drift apart |

- A part that moves out also turns calls into remote ones. An answer can get lost after the work was saved. So each request needs its own key, and "unknown" becomes a possible result.

How it shapes the parts
- Put one entrance in front of what moves (a facade). Old and new callers use it, so the work can move behind it bit by bit (strangler fig).
- Decide where the old and the new form are kept in step. Code that writes both is easy to see and to test, but covers only your own writers. A database trigger catches every writer, but people forget that it's there.
- Stop the retired writer where it has its effect (a fence): in the database, and at the call to the outside. A setting that's read at startup doesn't stop a job that started before the switch.

Rules
The developer works by rules 1 to 6 in the same words.
1. **Every step leaves a working system.** A step only adds something, or it waits until everyone it would break has gone.
2. **One writer for each fact at any moment.** That writer may save the old and the new form in one transaction. Two stores that both accept changes drift apart, and nobody can say which one is right.
3. **The old form goes only when you can show that nobody uses it.** A date forces the question. Evidence answers it.
4. **Going back means running the previous release on today's data.** Restoring old data loses what happened since.
5. **Old records keep their meaning.** Giving them another one is the owner's decision.
6. **A commit reshapes the code or changes what it does, never both.** Reshaping changes no expected value in a test.
7. **The design changes first.** Then the code and its checks change together.

Steps
1. Write down what it is now. The code says a part of it. What the jobs and the real data show, a developer finds out. Name every reader and every writer, the sleeping ones too.
2. Write down what it should become, and which promises stay as they are.
3. For a new form: add it beside the old one (expand). Write both, fill in the old records, read the new form, stop writing the old one (migrate). Then remove the old one (contract). Reports and imports move before the old form stops being written.
4. For a new store, or a part that takes over the right to write, move that right once:

| Step | Who writes | To be shown before the next step | Way back |
| --- | --- | --- | --- |
| Expand | The old one | Old and new callers work through the one entrance | Stop the trial |
| Copy and compare | The old one. The new one follows, and sends nothing | Both decide the same on the same facts, compared one by one. Equal counts can hide one lost and one doubled. Try incomplete old records too. Where facts are missing, the new one has to hold back | Stop the trial |
| Fence and drain | Nobody. New requests wait in a queue | The old one is refused, in the database and at outside calls. All work under way is accounted for, and unknown results are marked as unknown | Give the old one a new permission, so that a stalled job stays shut out. Then work off the queue |
| Switch | The new one | A normal request and a repeated one end right, and a late write by the old one is refused. Nobody uses the old form | Fence again, and move the new history back first. If the old one can't hold it, repair forward |
| Contract | The new one | | None. End it on purpose |

- Every difference between the old and the new gets a kind. The new code is wrong: correct it. The comparison wasn't fair, with other data or another moment: compare again. Or the behavior changes: that's the owner's decision, even when the old one was wrong.

5. Tell the owner where going back gets expensive. That's the first thing the new writer saves, even a refusal. And nothing recalls a message that has gone out.
6. Move one clearly bounded group first, then compare the result with the need. You may stop where it's good enough.

What to write in the design
- Now, afterward, why, the options, and what stays the same.
- Why one step or several, and what would change that answer: a second program that writes, more frequent releases, or more data.
- What happens to old records, and which readers have to move.
- What is still owed after the switch. An order that was paid in the old system can come back weeks later, even when nothing is open today. Say who settles it, which way, and how long the old access stays.
- Each step with its writer, its proof and its way back. Name the proof before the work starts.
- Open transitions, as in the example. The change is closed when this list is empty, not when the new form works.
- Places where the code breaks a rule today, each by name (a baseline). The build fails on new ones only, and the list only shrinks. Compare names, not counts, because one fixed and one new still make two. Never leave a whole part out of the check.
- Exceptions: one place, its reason, who approved it, and an end date. On that date the permission ends, but the code is still there. So someone has to decide again.

What to look for in a plan
Send it back when:
- Something gets removed in the release that stops using it. The release before still needs it, and that's your way back.
- Old records get filled in before the last old writer has stopped. What it writes afterward stays empty.
- The tables move, but the open work doesn't: request keys, saved refusals, deadlines, unknown results. Then a repeated request gets decided twice.
- The list of users has no reports, no jobs and no links already sent.
- The removal has no ticket.
- A check gets loosened, or the list of old violations grows, so that the build turns green. Either the code gets fixed, or the design changes first.

Watch for
- "Let both stores accept changes for a while, to be safe." Let the new one follow and compare instead.
- Several transitions started and none finished. That's harder to understand than the old form or the new one.
- A design that gets rewritten to match what the code happens to do.
- A change to the design that nobody noticed. It is one when a statement in the design becomes false, when someone who knows the design would be surprised by the code, or when undoing it takes coordinated work.

Example
A parcel service now has two depots with the same name, so a number replaces the name. The open transitions:

| Old form | Ends with | Shown by | Due |
| --- | --- | --- | --- |
| Depot name in the monthly report | The report reads the depot's number | Last year's figures are the same as before | Release 4 |
| Depot name on each parcel | Dropping the name | No release, report or job uses it | Release 5 |
| Tracking links in the old format | Removing the old route | The last parcel with such a link has arrived, plus a week | 1 March |

Done when
- Everyone who uses the old form is on the list, with the step that moves them.
- Each step says who writes, what has to be shown, and how to go back.
- The owner knows the last moment at which going back is cheap.
- The removal has its own ticket, a date, and the evidence that it waits for.

Then open
- `cache/data/schema_evolution.md` when stored data, files or messages change.
- `subjects/contracts_between_parts.md` when the old form is a promise to others.
- `cache/judging/conformance.md` for code that breaks the rules today.
- `cache/describing/design_models_and_patches.md` to write the change to the design.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` before a part moves out on its own.
