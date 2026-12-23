# The recovery loop

Purpose
- Give a part that was built without a design one that the owner has confirmed.

Use it when
- A project has code but no design, and either `design.required_before_code` is `whole` or the owner asks for a design
- Work is about to touch a part without a design, and `design.required_before_code` asks for one

It ends when the owner has confirmed the design for that part. Do it one part at a time, so that an old system doesn't have to stop and wait. When no part has a design yet, the project manager asks for the parts that the next two or three pieces touch, all at once and in order.

| Step | Whose turn | What happens |
| --- | --- | --- |
| 1. Look first | Project manager, then architect | The project manager opens the ticket (`architect-recover-design.md`) and names the piece that waits for it. The architect searches closed tickets, finished patches and old documents. A design that was worked out once may only be lost |
| 2. Check the ground | Design engineer | Makes sure that the context docs for the part are true. Lists everything that changes its data, outside the repository too: jobs on a server, imports, somebody by hand. Writes down what it couldn't confirm, and where to look. A developer looks there |
| 3. Read | Developer, then architect | The developer reads the context docs, the code and the tests of the part, and writes on the ticket what it does, what its callers count on, and what happens when something fails. From that, the architect works out what the part seems to promise, and asks where it isn't clear. For each line with "never" or "always", the developer counts how many of today's records break it. The architect marks each line "recovered" |
| 4. Confirm | Owner | Says which of those were meant and what for, and which are accidents. For an accident: fix it, or leave it? The answers are written down in the owner's words |
| 5. Write | Architect | An entry with the promises that were meant. The accidents are listed as known differences. What the waiting ticket wants goes in as well, marked "not built yet". Reads "Promises" and "Always holds" to the owner |
| 6. Compare | Design engineer | Checks that the pair has the same name, and that the only differences are the known ones |
| 7. Go on | Project manager | Lets the waiting work continue, and opens tickets for the accidents that the owner wants fixed. Tells the architect their numbers, for the entry |

**With no HLD yet,** the recovery ticket with the owner's answers is the record, and the design entry points to it.

**When the owner doesn't know,** the line stays open in the entry, and the rest goes on.

**The trap** is describing the code and calling it the design. Then nothing in the design could ever disagree with the code, and it helps nobody. That is why step 4 is the owner's.

**When the owner also wants the system to change,** the architect writes three things: what it is now, what it should become, and the way across. That is a new design loop, with this as its starting point.

## When nobody knows the system

The people who built it are gone, or the last one leaves soon. Then this comes before step 1, and the project manager gives each line to somebody.

1. **What has to keep working, and who relies on it?** The owner says. Nothing gets switched off before that is clear.
2. **Is this the code that runs?** A developer reads the version from the running system, and compares it with the repository.
3. **Who can get in, and has anybody ever put a backup back?** A developer finds out.
4. **What is there?** The design engineer lists the programs, the jobs, the data and the outside systems, from the code and from what really runs. Whatever stands on one side only is the next question.
5. **What does only one person know?** The last exception, what gets done by hand, and the reasons. Whoever takes over handles a case that nobody has explained to them, while that person is still there.

When people use the system, the service ticket comes next (`running_loop.md`). Then the parts go through this loop in order: first those where harm is likely, and those that the next changes touch.
