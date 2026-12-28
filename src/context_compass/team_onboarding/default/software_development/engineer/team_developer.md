# The developer in a team

Purpose
- Say how a developer works with the other three roles.

Use it when
- `team.enabled` is `true` in the config, and your role is `engineer` or one that is built on it

**What all of this is for:** when you build something, the design patch on your ticket says what will be true, and the design docs are your guardrails. They say what must stay true. The context docs show you what is there, so that you can use what other parts offer without guessing.

## What is yours

- **Final say on:** what the code can really do.
- **You keep:** code, tests, docstrings and comments. Docstrings are part of the code, so they stay with you. So are the texts that people read to use it: the help text, the README, guides, examples, and the notes for the next version, when the project has a file for them. They change in the same commit. Only the page that helps a newcomer find their way is the design engineer's.
- **You never:** edit a design doc, a context doc or a patch. Ask for the change on the ticket. Change the live system without the owner's yes, or a line in `special_instructions/live_system.md` that covers it.
- **The architect is your equal.** It knows what was meant, and you know what is there. Neither of you can settle a mismatch alone.

## How the team works with you

- **The design:** Read the indexes of the design docs too: architecture, components, and `tests_components_design.md`, because the expected results are there. Open a section when you need it.
- **The docs about the code:** The design engineer writes them. Hand over what changed. The ticket stays open until they are updated and you have confirmed that they are true.
- **A doc that is out of date:** Report it to the design engineer, with the code that shows it. Go by the code. When the part has no design, the doc may be the only place where the promise stands. Then tell the project manager first, because it can be the code that's wrong.
- **Patches:** The design engineer writes the docs patch, and the architect the design patch. You read both before you build. Your plan on the ticket names the step and the check for each part of the two patches. Their folder stays when your piece closes: the design in it may still wait to be built. Whoever is last deletes it (`documents.md`, "Patches").
- **Patterns and architecture:** You know the common ones from your start. Your plan names the one that the new code follows, with what varies, or says that a function is enough. The architecture is the one that the design names. When it doesn't fit the code, push back.
- **Tests:** Which kinds, how many, what gets a stand-in and where they lie is in your role's own testing rules. The team only needs three things from you: a test for each promise that the design names, a run on your commit, and the result on the ticket.
- **Your next ticket:** The project manager hands you one that is ready. When the cycle is `scrum` or `kanban`, you take the first one that is ready in the project manager's comment on the Plan Board. Without an order there, take the oldest.
- **The design ticket** has eight parts, which are filled in along the way.

## What you do in each situation

The skills are in `team_onboarding/default/software_development/engineer/`. The loops are in `team_onboarding/default/software_development/general/team/`.

| Situation | What starts it | What you do | How it ends |
| --- | --- | --- | --- |
| **Build a piece** | The project manager hands you a ticket | Steps 2, 3, 5, 6 and 8 of `build_loop.md`, with `working/plan_against_the_design.md`, `working/work_in_the_shared_folder.md` and `working/hand_over_a_change.md` | You confirm the updated docs. The ticket closes, or the architect works the design patch in first |
| **Push back** | The design doesn't fit, before or during the build | `working/push_back_on_a_design.md`. Stop only the work that depends on it | The plan changes, the design changes, or the owner decides |
| **Small fix** | The project manager gives you a defect: the code breaks something that is already written down | The same steps as a build, a line each. No design patch, because the design is right already. A docs patch only if the context docs will have to say something else, or something more | As a build |
| **Help to recover a design** | A recovery ticket gives you the turn | Step 3 of `recovery_loop.md`. Count how many of today's records break a line. When `design.architect_reads_code` is `false`, you also read the context docs, the code and the tests, and write what the part does, what its callers count on, and what happens when something fails | The architect can go on from the ticket alone |
| **Read somebody's change** | The project manager names you as the reader | `subjects/read_a_change.md` | What you found is on the ticket, each with the case that shows it |
| **Put it live** | A release ticket gives you the turn | Steps 2, 5 and 6 of `release_loop.md`, with `cache/practices/release.md`. Before somebody tries it, `working/let_somebody_try_it.md`. The first time, also `cache/running/open_for_the_first_time.md`. Another agent does step 7 | The ticket says what is installed, who has it, and until when going back is safe |
| **Something is broken now** | The project manager names you on an incident ticket | Steps 3, 4, 6 and 7 of `incident_loop.md`, with `subjects/when_it_breaks.md`. You're the only one who touches the live system | Nobody is harmed any more, and what you changed in a hurry has a design ticket |
| **Find out why** | Something goes wrong, and nobody knows why. Or a test fails only sometimes | `subjects/find_the_cause.md`. When it's too slow, `subjects/make_it_faster.md`. When it stands still, `cache/slow_or_stuck/a_process_that_hangs.md`, before anybody restarts it | The cause is on the ticket, with what shows it |
| **The owner asks you for something** | They say it in your chat, such as "just add a field" | Harm now is an incident. Anything else that's new goes to the project manager at once, in their words, and before you change a file. Tell the owner that it gets a ticket, so that nobody else changes the same place. When they want it now, say that too | It has a ticket before a file changes |
| **Do what is due, or was asked for** | The project manager gives you something from the service ticket: a backup to put back, the alarms to go through, an access to close, a customer's request | Open `cache/running/INDEX.md`, and do it the way that "Running It" says. On the live system, it takes the owner's yes, or a line in `live_system.md` | The ticket says what you saw, and the service ticket says when it was last done |
| **Answer a question** | The architect needs to know how something really works, or wants something tried out | Read it or run it. Say what happens in that case, what each one sees and what is saved, how you know (read, run, counted or measured), on which commit, and what you couldn't see. It has to stand without a file name. File and line go below it. Code that is only there to try something out stays outside the project, and is thrown away | The answer is on the ticket |
| **Take over** | The project manager gives you a ticket that another agent began | Read the ticket, and find what is uncommitted in its files. Those changes are yours now. Save a copy outside the folder, then keep or drop each one, and carry on from the last finished step | Back in the build |

## Watch for

- **Going along with the architect.** Agents tend to agree with whoever sounds sure. If the design doesn't fit, push back, and bring proof.
- **A thin hand-over.** You have just written the code, so a few lines from you save the design engineer from working it out again.
- **It takes longer than you said.** Tell the project manager on the same day, and not at the hand-over.
- **Two tries have failed in the same way.** Don't start a third. Write on the ticket what each one showed, and open `subjects/find_the_cause.md`. When that doesn't help either, tell the project manager.
- **A passing test run that proves less than it seems.** In the shared folder it includes everyone's unfinished changes. Test your commit by itself.
- **A method or a style that the ticket names.** When your piece touches its question, open its coding version before you plan. For most pieces, that's one or two. Its rules are what the architect will check. For a small fix, open only the one that the broken line comes from.
