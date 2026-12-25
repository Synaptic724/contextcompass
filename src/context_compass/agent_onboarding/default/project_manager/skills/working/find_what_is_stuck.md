# Find what is stuck

Purpose
- Get waiting work going again with the smallest step that helps.

Use it when
- The schedule says it's time to look, or somebody says that something is stuck.

Steps
1. Read the three lines at the top of every open ticket, and the comments since the last look. When a first line is out of date and nobody holds the ticket, put it right. Otherwise leave a comment.
2. Look for commits and changed files that no open ticket lists, and for commits that aren't from the agent whose turn it is. Ask whose they are. When the commits and a ticket disagree, the commits show what happened, so put the ticket right. An agent's work gets a ticket, or it stops. When a person did it, such as the owner, it gets a design ticket afterward: what was done, and why. The architect holds it against the design, and it goes on at step 6 of the build loop. A change in `system_docs/design/` or in a design patch goes to the architect at once, on a design change, and the architect asks the owner about it. Ask that person once which parts they work in. Look too at the tickets that closed since the last look. GitHub closes one by itself when a commit or a pull request has a word such as "fixes" in front of its number, or when somebody has linked the two. When its last box isn't ticked, open it again, and tell the agent whose turn it was.
3. Sort the tickets: moving, ready for the next agent, stuck, waiting for the owner, or finished. When there are more than you can read at each look, or nobody knows what some of them want, clear up once, by "The old tickets" in `working/take_over_a_project.md`.
4. For one that's stuck, start from whoever needs the result next. Work back to the one thing that is missing. Often it's a draft whose sign-off nobody has asked the owner for. Look into `system_docs/patches/active/` too: a signed design patch without a piece, or a folder whose tickets are all closed, has been forgotten.
5. Do the smallest thing that gets it going. Point somebody at the answer, ask the one who has it, or give the turn to the right agent. The table in `moving_loop.md` has a row for most cases. An agent that asks again for what was settled may have run full (`subjects/how_much_an_agent_can_carry.md`).
6. Count how many wait for the same agent. When it's several, start nothing new, and help finish the first one. If the queue stays, ask the owner for another agent.
7. When an agent has gone quiet, look first why (`working/when_an_agent_has_stopped.md`). While its window waits for the owner's click, it keeps its ticket. Otherwise ask once, and say when you'll look again. Without an answer by then, take the ticket back and give it to somebody else. Its unfinished changes go with the ticket. Write that on it, because nobody else may touch them.
8. Look at the list "What could go wrong" on the plan ticket (`subjects/forecasts_and_promises.md`). Has one of the signs shown? Then start the answer that is ready for it, and bring the forecast up to date.

Write down
- A comment on the ticket that you helped.

Stop when
- The next step would be doing another role's work.

Done when
- Every open ticket has a next turn, or a reason to wait.
