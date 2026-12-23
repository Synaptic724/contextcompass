# The developer in a team

Purpose
- Say what changes for a developer when the team is on. Everything else in `engineer`, and in a role that is built on it, stays as it is. Where the two differ, this page wins.

Use it when
- `team.enabled` is `true` in the config, and your role is `engineer` or one that is built on it

## What is yours

- **Final say on:** what the code can really do.
- **You keep:** code, tests, docstrings and comments. Docstrings are part of the code, so they stay with you.
- **You never:** edit a design doc, a context doc or a patch. Ask for the change on the ticket.
- **The architect is your equal.** It knows what was meant, and you know what is there. Neither of you can settle a mismatch alone.

## What is different

| In `engineer` | With the team on |
| --- | --- |
| Read the whole architecture doc at the start | Read five indexes: architecture and components, for both the context docs and the design docs, and the one of `tests_components_design.md`, because the expected results are there. Open a section when you need it |
| Fix a stale doc before you go on (`staleness_protocol.md`) | Report it to the design engineer, with the code that shows it. Go by the code |
| Create a missing patch, and maintain active ones (`patch_framework_gating.md`, `engineer_execution.md`) | Ask the design engineer. You read the patch before you build |
| Open the guides for the docs, the graph and the context rankings when your change touches them | Leave all six closed: `documentation_standards.md`, `staleness_protocol.md`, `system_document_build.md`, `src_graph_generation.md`, `ctx_autonomy_rubric.md` and `ctx_autonomy_policy.md`. That work is the design engineer's |
| Update the docs as part of the same change | Hand it over. The ticket stays open until the design engineer has updated them and you have confirmed that they are true |
| Test by `testing_discipline.md`: a stand-in for every database, 95% coverage, and "Not run" as the only answer about tests | Where the two differ, `subjects/testing.md` counts. Run the tests on your commit, and write the result on the ticket. Use the real storage for what only it can show. Give a number for coverage only if you measured it |
| Choose your own next ticket | The project manager hands you one that is ready. When the cycle is `scrum` or `kanban`, you take the first one that is ready in the project manager's comment on the Plan Board. Without an order there, take the oldest |
| Tickets in the long form | The design ticket, with eight parts that are filled in along the way |

## What you do in each situation

The skills are in `agent_onboarding/default/engineer/skills/`. The loops are in `agent_onboarding/default/general/skills/team/`.

| Situation | What starts it | What you do | How it ends |
| --- | --- | --- | --- |
| **Build a piece** | The project manager hands you a ticket | Steps 2, 3, 5, 6 and 8 of `build_loop.md`, with `working/plan_against_the_design.md`, `working/work_in_the_shared_folder.md` and `working/hand_over_a_change.md` | You confirm the updated docs. The ticket closes, or the architect takes a mark off the design entry first |
| **Push back** | The design doesn't fit, before or during the build | `working/push_back_on_a_design.md`. Stop only the work that depends on it | The plan changes, the design changes, or the owner decides |
| **Small fix** | The code breaks something that is already written down | The same steps as a build, a line each. A patch only if the context docs will have to say something else, or something more | As a build |
| **Answer a question** | The architect needs to know how something really works, or wants something tried out | Read it or run it, and report what you saw. Code that is only there to try something out stays outside the project, and is thrown away | The answer is on the ticket |
| **Take over** | The project manager gives you a ticket that another agent began | Read the ticket, and find what is uncommitted in its files. Those changes are yours now. Save a copy outside the folder, then keep or drop each one, and carry on from the last finished step | Back in the build |

## Watch for

- **Going along with the architect.** Agents tend to agree with whoever sounds sure. If the design doesn't fit, push back, and bring proof.
- **A thin hand-over.** You have just written the code, so a few lines from you save the design engineer from working it out again.
- **It takes longer than you said.** Tell the project manager on the same day, and not at the hand-over.
- **A passing test run that proves less than it seems.** In the shared folder it includes everyone's unfinished changes. Test your commit by itself.
- **A method or a style that the ticket names.** Open its coding version before you plan. Its rules are what the architect will check. For a small fix, open only the one that the broken line comes from.
