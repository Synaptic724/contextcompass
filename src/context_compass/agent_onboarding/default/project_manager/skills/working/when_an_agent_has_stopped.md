# When an agent has stopped

Purpose
- Find out why an agent is silent before its work goes to somebody else, and get everything going again without doing anything twice.

Use it when
- An agent hasn't said or changed anything since your last look.
- The computer was restarted, and all the sessions are closed.
- Your own last look was days ago.

Steps
1. Look before you ask: at the ticket, the commits, and the unfinished changes in its files. Then see what its window does. Does it work, does it wait for a click, or has it ended? In the desktop app, one of your tools lists the sessions with their state. For those in a terminal, `claude agents --json` does, under `waitingFor`. Where you can't see it, ask the owner to look.
2. Go by the cause:

| What it is | What helps |
| --- | --- |
| It waits for the owner's click or answer | Only the owner can end that, in that window. Tell them which one, and where it is: in the desktop app, in the list at the side. In a terminal, `claude --resume <name>` in the project's folder opens it. The ticket stays where it is |
| It's in a long run | Leave it, and ask it for one message when it's done |
| Your message didn't arrive | When one of the two sessions runs without permission prompts and the other one doesn't, a message waits for approval, and gets dropped after a few minutes. So silence is no answer, and sending it again ends the same way. Ask the owner to pass it on. Messages get through when both sessions ask before they act |
| The limit is used up | `subjects/when_the_limit_is_reached.md` |
| Its session was closed | The owner opens the same session again, and you ask it to go on. A new agent costs a whole start, and the owner's yes |
| It's gone for good | Step 4 |

3. Before anything is done a second time, find out what it was in the middle of. A release, a message to people, or a change to stored data? Look there first whether it happened.
4. Before the ticket goes to somebody else, see to it that the old agent can't go on with it. A turn that was interrupted can continue as soon as somebody opens its session. A closed session gets no message, so ask the owner to end the old one for good. Then take the ticket back, and message the next agent. The unfinished changes in its files go with the ticket.
5. When all of them have stopped: you first, then the piece that could do harm, then whoever checks, and then the others, one after another.
6. When it was you: read the tickets, and not your memory. When you keep lines on a board, write them again. Set the entry in the schedule again, and tell the owner since when nobody has looked.

Write down
- On the ticket: why it stopped, what is finished, what may have happened twice, and who has it now.

Stop when
- Nobody can tell whether something went out to people or was changed on the live system. That's `subjects/when_it_breaks.md`.

Done when
- Every open ticket has somebody who works on it, or a reason to wait.
- The owner knows what was lost, and which promised day it moves.
