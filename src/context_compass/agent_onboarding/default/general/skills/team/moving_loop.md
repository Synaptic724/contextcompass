# Keeping it moving

Purpose
- See the work that stopped without telling anybody, and do the smallest thing that gets it going again.

Use it when
- There is work to do. The project manager runs this loop, and each round begins with its schedule or with a message
- Somebody reports that something is wrong

It ends when nothing is open. As long as people use the software, its service ticket is open, and `running_loop.md` goes with this one.

| Step | What the project manager does |
| --- | --- |
| 1. Look | Reads the first line of every open ticket, and everything added since the last look. Later comments count, even when the top of the ticket still says something older. Then looks for commits and changed files that no open ticket lists |
| 2. Sort | Puts each one in a group: moving, ready for the next agent, stuck, waiting for the owner, or finished |
| 3. Help | Does the smallest thing that gets it going again, from the table below |
| 4. Line up | Gets the next piece in the plan ready, when a developer is free and whoever has to check it has room |
| 5. Write it down | Brings its two comments on the boards up to date, with the time of this look |
| 6. Set the next look | Sooner when a date is close. When only a service ticket is open, in a week, or on the next date that it names. None when nothing is open |

**To see what is stuck,** start from whoever needs the result next, and work back to the one thing that is missing.

| What it finds | What it does |
| --- | --- |
| A result is there, and nobody has used it | Points the next agent at it |
| It's someone's turn, and they are working on it | Nothing |
| It's someone's turn, and they have gone quiet | Asks them once, and says when it will look again. Without an answer by then, it takes the ticket back and gives it to another agent, with the unfinished changes |
| Nobody has the next turn | Takes the ticket, gives the turn to whoever can do it, and lets go of it again. Only a service ticket has nobody on purpose |
| Several tickets wait for the same agent | Starts nothing new, and helps finish the first one. If the queue stays, asks the owner for another agent |
| Two tickets change the same rule or the same files | Holds one until the other is finished, and says so on both |
| An answer is missing that another role can give | Puts the two agents in touch |
| Somebody says that something is wrong | Asks first whether it harms somebody now. Then it's `incident_loop.md`, at once. Otherwise looks for an open ticket about the same thing, and adds the report there. When there is none, opens a design ticket for it. The build loop finds out what really happens, and whether the design promised it. If it did, it's a small fix. If it didn't, it's something new, and the owner decides |
| Work that no ticket lists | Asks who is doing it and why. It gets a ticket, or it stops |
| A piece is finished, and people can't use it yet | It goes out with the next release (`release_loop.md`). When none is planned, opens the ticket for one, with the day that was promised |
| Something flips back and forth, or a ticket comes back again and again | Stops both sides, and finds the two sources, such as two wishes or an old document. The architect gets one answer into the design, and a check goes red when it flips again |
| The owner's answer is overdue | Tells them once more what it holds up, and from which day that costs something. Moves work forward that doesn't need the answer |
| An agent did something that its ticket didn't ask for | Saves what is left, and tells the owner. Then asks what let it happen, such as access that it didn't need |
| Only the owner can answer | Adds it to the list of decisions, with the options and what it holds up, and tells the owner in the chat |
| The owner has put it on hold | Leaves it on hold |

A small fix that is moving needs nothing from this loop.
