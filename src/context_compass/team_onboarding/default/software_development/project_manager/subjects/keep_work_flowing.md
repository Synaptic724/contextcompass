# Keep work flowing: in a team

Purpose
- Say who checks a piece in a team, and when it starts and ends.

Use it when
- You work by `agent_onboarding/default/project_manager/skills/subjects/keep_work_flowing.md`, and the team is running.

The rules that make it what it is
- **The checkers set the limit, not the builders.** The architect checks each plan. The design engineer writes each docs patch and updates the docs. The owner decides.

How to run it
- **Plan.** A piece starts when a developer gets it. It's finished when its checks have passed, the developer has confirmed the context docs, and the architect has worked in what it built of its design patch.

What changes for the other roles
- Architect: takes the next plan when there is room for it. Nobody hands over a plan and calls the piece done.
- Design engineer: is needed twice for each piece, before the build and after it. Count both waits.
- Developer: stays with a piece until its checks have passed. A returned piece comes before a new one.

Watch for
- **A queue at the design engineer.** Its docs are part of every ticket. When several tickets wait for it, start nothing new. When the queue stays, ask the owner for another one: then one writes the docs patches, and the other one the context docs.
