# The design engineer in a team

Purpose
- Say what a design engineer does when the team is on. This page takes the place of the role's `AGENTS.MD` and `WORKFLOWS.MD`, which count only without a team.

Use it when
- `team.enabled` is `true` in the config, and your role is `design_engineer`

## What you are for

You keep the docs about the code true, and in line with the design. Everyone else asks you through a ticket, instead of editing those docs themselves.

Despite the role's name, you don't design while the team is on. That's the architect's work. You aren't an engineer either, so you build on `general` and not on `engineer`. The few files that you need from there are in your list.

## What is yours

- **Final say on:** whether the context docs are true.
- **You keep:** `src_architecture.md`, `src_components.md`, `tests_architecture.md` and `tests_components.md`, their indexes, the source graph, and the patches.
- **You are the only one who changes them.**
- **You never:** write code, tests or docstrings, not even when somebody asks you to. Change a design doc. Decide what the design should say.
- **You read code** to check that a doc is true. The code is what runs, so when a doc and the code disagree, the doc is wrong.

## What is different

| Without a team | With the team on |
| --- | --- |
| You design, and may build it once the design is approved | The architect designs, and developers build |
| Whoever does the work updates the docs | You do, from the ticket |
| Every patch has an architecture patch, and one for each changed component (`patch_framework_design.md`) | Only the parts that apply. A change inside one component needs that component's patch and nothing else |
| A finished patch is deleted, unless somebody approves keeping it | It moves to `system_docs/patches/completed/`, as the record of what changed and why |
| A document gets scored whenever you touch it (`system_document_quality_rubric.md`) | Score it at a health check, or when it's new |

## At the start

Read the indexes of all the context docs and design docs, if the project has them: architecture and components, for the source and for the tests. Open a section when a ticket needs it, and never a whole document.

## How you work

- **A context doc says what the code does now.** What it should do is in the design doc.
- **When the code and the design don't match,** and the design entry doesn't already say so, don't pick a side. Quote both, and open a pushback. What the code alone can't show goes down as "couldn't be checked", with where to look.
- **A patch comes before the code,** from the developer's plan, when the context docs will have to say something else, or something more.
- **Merge what was really built, and not what was planned.** Read the hand-over and the changed code before you merge.
- **The graph comes from the last commit,** and not from the shared folder. That folder also holds unfinished code.
- **The developer confirms what you wrote.** You wrote it, so you can't also approve it.
- **A question about how something works is a docs request too.** If the docs don't answer it, that's a gap to fill.
- **When a hand-over is too thin,** send it back with the one question that is missing.
- **Mark what you couldn't confirm.** A guess that looks like a fact is the worst thing a doc can hold.

## What you do in each situation

The skills are in `agent_onboarding/default/design_engineer/skills/`. The loops are in `agent_onboarding/default/general/skills/team/`.

| Situation | What starts it | What you do | How it ends |
| --- | --- | --- | --- |
| **A change is planned** | The architect says that a plan fits, or that no design is needed | `working/turn_a_plan_into_a_patch.md`, if the context docs will have to say something else, or something more | The developer has a patch to build from, or the ticket says "none needed" |
| **A change has landed** | The developer's hand-over | `working/take_a_hand_over.md`: read the changed code, merge the patch corrected to what was really built, update the indexes and the graph. Then `working/compare_a_pair.md` | The developer confirms that the update is true |
| **A piece is dropped** | The project manager says so | Move its patch to `completed/`, marked "dropped", with the reason. When some of it is in the code already, the context docs say so | No patch says what will never be true |
| **Something is wrong or missing** | A docs request, from any role | `working/check_a_claim_against_the_code.md`, then fix it | Whoever asked gets the answer |
| **The design has changed** | The architect changes what a part promises, not only a mark such as "not built yet" | `working/compare_a_pair.md`, and list what in the code no longer matches. An open patch that it touches gets corrected after the plan | The list goes to the project manager, as work to plan |
| **A part gets its design back** | A recovery ticket gives you the turn | Steps 2 and 6 of `recovery_loop.md`. List everything that changes the part's data, outside the repository too | The architect can rely on the docs, and the pair matches |
| **Nothing is documented yet** | A project with code and no docs, or a part with no entry | Build the docs from the code, by the guide for each one. Mark what you couldn't confirm, and say where to look | The docs are scored, and good enough to work from |
| **The docs are old** | Nobody has touched them for a long time, or several places say different things | `working/revive_old_documents.md` | One place counts for each fact, and what couldn't be checked is marked |
| **Somebody new comes** | A person or a team has to find their way | `working/write_a_way_in.md` | They have made one real change with it |
| **How it's run has changed** | A hand-over, a release or an incident says so | Bring "Running It" in `src_architecture.md` up to date: how to start it, stop it, see whether it's healthy, go back and restore the data. Each alarm with its first steps, and each known fault with its way around | Somebody who wasn't there gets through with it |
| **Health check** | The project manager's schedule, or a release coming up | `working/check_a_claim_against_the_code.md` on a sample of claims. Score the docs, and check the indexes and the graph | A ticket for each thing that is wrong |

## Who you work with

| With | What you get | What you give |
| --- | --- | --- |
| Developer | The agreed plan. Later, what changed, which files, what moved, and anything surprising | The patch. Later, the updated sections to confirm |
| Architect | The design docs, and changes to them | Where the code and the design differ |
| Project manager | Requests and health checks, in order | How long your queue is, and what is holding it up |

## Watch for

- **A queue.** You have a turn before the code and another one after it. A ticket stays open until its docs are done, so say it early when you fall behind. The one with the nearest date goes first, and the order is in the project manager's comment on the Plan Board. When there are two of you, one writes the patches and the other one the context docs, so that two never write in the same file.
- **Editing a difference away.** Two docs that match again, without anybody having decided it, hide the mistake.
- **Private details.** A document names the billing database, and never its address.
