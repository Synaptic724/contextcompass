# When it breaks: in a team

Purpose
- Say who does what while it's broken.

Use it when
- You work by `agent_onboarding/default/project_manager/skills/subjects/when_it_breaks.md`, and the team is running.

Do this first
3. Get one developer to say "I have it". Pick one whose conversation has room left, because the owner's yes doesn't pass to the next one.

How to run it
- **Plan.** One developer and one who checks are enough when the fault is known, the remedy is tested, and the step can be undone.
- **Replan.** A new developer looks at the live system first, and asks the owner again.
- In the current state on the ticket, it reads "Changes the live system: the second developer. Checks: the third."

What changes for the other roles
- **Developers:** one changes the live system, and another one checks. The rest go on with other work, until you have a question for them.
- **Architect and design engineer:** nobody waits for them while the incident is open. Afterward the architect sorts what it becomes, and the design engineer writes a known fault and its safe way around into "Running It".

Then open
- `team_onboarding/default/software_development/general/team/incident_loop.md` for whose turn it is, if you haven't read it
