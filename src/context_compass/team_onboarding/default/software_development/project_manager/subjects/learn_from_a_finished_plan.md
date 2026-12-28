# Learn from a finished plan: in a team

Purpose
- Say which role fixes what went wrong.

Use it when
- You work by `agent_onboarding/default/project_manager/skills/subjects/learn_from_a_finished_plan.md`, and the team is running.

What was wrong, and which file has to change:

| What was wrong | Who fixes it | What changes |
| --- | --- | --- |
| The code broke a design that was right | Developer | A test that fails on the old code. The design stays |
| Each part kept its promise, and together they failed | Architect | The design entries on both sides, and the check of the joined path |
| The team built what was agreed, and something was missing from it | The owner decides, the architect writes | The HLD or the SDD, and the design entries under it |
| The test setup was wrong, not the product | Developer | The test setup. Code and design stay |
| The context docs described something that wasn't there | Design engineer | The context docs |
| The plan missed a wait, a check or a name | You | The project's own rules for when a piece is ready |
| Only one agent knew it | The one who knew | The document in which the next one will look |

How to run it
- How something gets tested sooner, or on the joined path, is the engineer's to say.
- Give each change to the role that owns the file.
