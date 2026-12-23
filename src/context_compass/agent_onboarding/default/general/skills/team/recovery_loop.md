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
| 3. Read | Architect | Works out what the part seems to promise, from the context docs, the code and its tests. Asks a developer how something really behaves. For each line with "never" or "always", the developer counts how many of today's records break it. Marks each line "recovered" |
| 4. Confirm | Owner | Says which of those were meant and what for, and which are accidents. For an accident: fix it, or leave it? The answers are written down in the owner's words |
| 5. Write | Architect | An entry with the promises that were meant. The accidents are listed as known differences. What the waiting ticket wants goes in as well, marked "not built yet". Reads "Promises" and "Always holds" to the owner |
| 6. Compare | Design engineer | Checks that the pair has the same name, and that the only differences are the known ones |
| 7. Go on | Project manager | Lets the waiting work continue, and opens tickets for the accidents that the owner wants fixed. Tells the architect their numbers, for the entry |

**With no HLD yet,** the recovery ticket with the owner's answers is the record, and the design entry points to it.

**When the owner doesn't know,** the line stays open in the entry, and the rest goes on.

**The trap** is describing the code and calling it the design. Then nothing in the design could ever disagree with the code, and it helps nobody. That is why step 4 is the owner's.

**When the owner also wants the system to change,** the architect writes three things: what it is now, what it should become, and the way across. That is a new design loop, with this as its starting point.
