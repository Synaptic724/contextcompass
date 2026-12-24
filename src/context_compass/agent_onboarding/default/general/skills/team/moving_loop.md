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
| It's someone's turn, and they are working on it | Nothing, as long as each look finds something new, such as a commit or a case that works now. When "nearly done" comes for the second time, `working/when_a_piece_takes_too_long.md` in its folder |
| It's someone's turn, and they have gone quiet | Looks first why (`working/when_an_agent_has_stopped.md` in its folder). While its window waits for the owner's click, that agent reads no messages, and keeps its ticket. Otherwise asks them once, and says when it will look again. Without an answer by then, it takes the ticket back and gives it to another agent, with the unfinished changes |
| Nobody has the next turn | Takes the ticket, gives the turn to whoever can do it, and lets go of it again. Only a service ticket has nobody on purpose |
| Several tickets wait for the same agent | Starts nothing new, and helps finish the first one. If the queue stays, asks the owner for another agent |
| Two tickets change the same rule or the same files, or one changes what the other counts on | Holds one until the other is finished, and says so on both |
| An answer is missing that another role can give | Puts the two agents in touch |
| Somebody says that something is wrong | Asks first whether it harms somebody now. Then it's `incident_loop.md`, at once. Otherwise sorts it with `working/take_in_what_comes.md` in its folder: an open ticket about the same thing gets the report, a fault that is back gets a ticket that asks why, and what the software offers already is a request. When it's none of these, opens a design ticket for it. The build loop finds out what really happens, and whether the design promised it. If it did, it's a small fix. If it didn't, it's something new, and the owner decides |
| Work that no ticket lists | Asks who is doing it and why. It gets a ticket, or it stops. When it was the owner, it gets one, and a developer fills it in (`build_loop.md`). A changed design doc goes to the architect |
| The tests are red for everybody | Asks one developer whether the last commit is red by itself, in a clean copy. If it is, that gets repaired before any new piece starts (`cache/practices/ci_cd.md`). If only the folder is red, it's somebody's unfinished change, and the open tickets list the files |
| An agent's work was overwritten, or went into another one's commit | Stops both. Whoever lost it still has it in its window, and writes it down before anything else. Then one of them goes on, and the ticket says who |
| A piece is finished, and people can't use it yet | It goes out with the next release (`release_loop.md`). When none is planned, opens the ticket for one, with the day that was promised |
| Something flips back and forth, or a ticket comes back again and again | Stops both sides, and finds the two sources, such as two wishes or an old document. The architect gets one answer into the design, and a check goes red when it flips again |
| The owner's answer is overdue | Tells them once more what it holds up, and from which day that costs something. Moves work forward that doesn't need the answer |
| An agent only did more than its ticket asked for | The extra leaves the commit. It gets a ticket of its own, or it goes (`working/guide_an_agent.md` in its folder) |
| An agent did harm, such as deleting something that its ticket didn't name | Saves what is left, and tells the owner. Then asks what let it happen, such as access that it didn't need |
| Only the owner can answer | About dates, order, money or people: adds it to the list of decisions, with the options and what it holds up, and tells the owner in the chat. About the design, or a draft that waits for the sign-off: the architect asks them, in its own chat |
| The owner has put it on hold | Leaves it on hold |

A small fix that is moving needs nothing from this loop.
