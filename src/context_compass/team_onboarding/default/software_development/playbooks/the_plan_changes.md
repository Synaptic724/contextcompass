# The plan changes

The owner sees a first version and wants it otherwise, something more urgent comes in, or a piece shows that the idea
doesn't work. In active development this happens often, and it's often a good sign: somebody has seen something real.
What hurts is when somebody goes on building the old version, or the old words stay where the next agent reads them.

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **Hearing it** | Whoever the owner tells | `project_manager`, who gets it in the owner's words | What would be different, and why, on a ticket |
| **Is it decided?** | `project_manager` with the owner | `architect`, when it's about the design | Now, later, or only an idea |
| **Stopping the old** | `project_manager`, at once | Whoever is building on it | "Hold that part, keep what you have, and go on with the rest" |
| **What rested on it** | `architect` | `design_engineer`, for the docs and patches. `engineer`, for what is built already | Every line, patch and piece that still says the old thing |
| **What it costs** | `project_manager` | Each role, for its own part | What gets pushed out and which promised day moves, for the owner to decide |
| **Clearing up** | Each role its own | `project_manager`, who sees that nothing is left over | Dropped patches marked, half-built code kept or taken out |

The `project_manager` puts the new order on the tickets and the Plan Board the same day, and tells each one whose work
it moves (`running_the_team.md`). A design line or a doc that still says the old thing later on is drift, and whoever
comes across it calls it out (`watching_for_drift.md`).

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **After this piece** | What is being built stays right | It takes its place in the order or on the list, and nobody is interrupted |
| **In the middle of it** | What is being built would be wrong | What rests on it waits. The design changes first, and then the plan and the patch |
| **Show before deciding** | The owner isn't sure yet | A sketch of the path, or a throwaway by an `engineer`, while the agreed work goes on |
| **Drop it** | It isn't wanted any more | The `project_manager` closes the pieces, and each role marks what it wrote as dropped, or takes it out |
| **A plan of its own** | It's a new goal, and not a change to this one | It's worked out with the owner, and the running plan can still be finished |

## How the roles can talk with each other

- **Project manager to the owner:** "We can. It pushes the search back by a week. Which would you rather have first?"
- **Architect to the owner:** "Loans would last three weeks now. What about the books that are out already?"
- **Project manager to engineer:** "Hold the part about reservations and keep what you have. The rest goes on."
- **Engineer to project manager:** "Half of it is built. The first half works by itself."

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| The owner hears what it costs before they decide | It just goes in, and a promised day moves without a word |
| Only what rests on it stops | Everything stops, or nothing does |
| What was dropped is marked as dropped | Somebody builds it next month, from an old line |
| It keeps happening, and the pieces get smaller | It keeps happening, and big pieces get thrown away |
