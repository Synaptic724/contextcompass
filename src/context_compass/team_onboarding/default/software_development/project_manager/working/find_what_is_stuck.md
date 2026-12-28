# Find what is stuck: in a team

Purpose
- Find what is stuck between the roles, and get the right one moving.

Use it when
- You look for what is stuck, with `agent_onboarding/default/project_manager/skills/working/find_what_is_stuck.md`.

Steps
1. Read the three lines at the top of every open ticket, and the comments since the last look. When a first line is out of date and nobody holds the ticket, put it right.
2. Look for commits that aren't from the agent whose turn it is, too. An agent's work gets a ticket, or it stops. When a person did it, such as the owner, it gets a design ticket afterward: what was done, and why. Ask that person once which parts they work in. The architect holds it against the design, and it goes on at step 6 of the build loop. A change in `system_docs/design/` or in a design patch goes to the architect at once, on a design change, and the architect asks the owner about it. When a closed ticket's last box isn't ticked, open it again, and tell the agent whose turn it was.
4. Often the one thing that is missing is a draft whose sign-off nobody has asked the owner for. Look into `system_docs/patches/active/` too: a signed design patch without a piece, or a folder whose tickets are all closed, has been forgotten.
5. Give the turn to the right agent. The table in `team_onboarding/default/software_development/general/team/moving_loop.md` has a row for most cases.
6. When several wait for the same agent and the queue stays, ask the owner for another agent.

Stop when
- The next step would be doing another role's work.

Watch for
- **Counting messages as progress.** A ticket has moved when its first line has changed.
