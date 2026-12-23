# The build loop

Purpose
- Carry one piece of work from a ticket to code that works and docs that are true.

Use it when
- A piece is next in the plan. Every change goes through this loop, also a small fix. Only what is doing harm right now goes through `incident_loop.md` first

It ends when the developer has confirmed the updated context docs, and the design entry no longer calls the piece "not built yet".

| Step | Whose turn | What happens | What the ticket says afterward |
| --- | --- | --- | --- |
| 1. Ready | Project manager | Checks that the part has the design that the config asks for, that every role is running, that no other open ticket changes the same rule or the same files, and that whoever has to check the piece has room for it | What is wanted, by when, which design entries it touches, and what the part uses |
| 2. Plan | Developer | Finds the part in the indexes. Reads its design entry and what that points to, for what must stay true. Then the context docs of this part, and of every part that it wants to use, for what is there. Then the code that it will change. Looks for open tickets that list the same files, or that change a part it uses | What will change and in which files, what it uses from other parts, what must stay true, how we'll know it works, and what the design doesn't say |
| 3. Check | Architect | Holds the plan against the design, and talks it through with the developer | For each part of the plan: it fits, it doesn't, the design doesn't say, or there is no design and none is needed. Always with the reason |
| 4. Patch | Design engineer | Writes the patch from the plan, if the context docs will have to say something else, or something more | The patch's id, or "none needed" |
| 5. Build | Developer | Reads the patch, then writes tests and code | What was tested, and what else was in the shared folder at the time |
| 6. Hand over | Developer | Commits its own files, and tests that commit by itself. Says what came out differently from the plan or the patch | What changed and the commit, what moved, anything surprising, and what is still open |
| 7. Update | Design engineer | Reads the changed code. Merges the patch into the context docs, corrected to what was really built. Updates the indexes and the graph. Commits the docs. Compares them with the design | Which sections changed, and any difference from the design |
| 8. Confirm | Developer | Reads the updated sections. Are they true? | Confirmed. If a mark has to come off the design entry, the architect has the last turn. Otherwise the ticket closes |

- **The last turn.** When the design entry says "not built yet" or names a known difference, and this piece took care of it, the architect takes the mark off. Then the ticket closes.
- **A small fix takes the same steps, a line each.** When the plan says that the context docs stay as they are, step 4 is only the words "none needed". The architect writes them with its answer and gives the turn straight back to the developer. At step 7 the design engineer sees whether that was right.
- **The tests at the hand-over, and the graph, use a clean copy of the last commit,** not the shared folder. That folder also holds other developers' half-written code. It can make a test pass or fail for the wrong reason, and it would end up in the docs.
- **What was changed in a hurry comes here afterward.** The code is there already. So the plan says what was done and why, the architect holds it against the design, and it goes on at step 6.
- **A second developer reads the change** when a mistake would be expensive or hard to take back: money, stored data, who may see what, or a rule that must never break. The project manager names the reader at step 1. With only one developer, it's the architect, who reads code and never writes it. The reader has the turn after step 6, with `subjects/read_a_change.md` from the developer's folder. What it finds goes back to step 5. The owner may want this for every piece, or for none. The plan ticket says so.
- **Finished isn't live.** A piece gets to people with a release (`release_loop.md`).

## When the design doesn't say something

It can turn up in the plan (step 2) or while building (step 5). The developer writes the question on the ticket, gives the architect the turn, and goes on with what doesn't depend on it.

1. **Whose is it?** When the answer changes what somebody was promised, or what they see, it's the owner's. The architect writes the question with its options, and sends it to the project manager, who puts it on a decision ticket. When it only changes how the parts keep a promise, the architect decides, with the reason.
2. **The answer goes to the architect first.** What the owner decided goes into the HLD or the SDD first, and then into the design entry. With no HLD yet, the ticket with the answer is the record. Then the architect says on each waiting ticket what that means for the plan, and closes the decision ticket.
3. **The developer brings the plan up to date,** and gives it back to the architect. Then the design engineer corrects the patch, if one is open, and the held part goes on.

Only the work that depends on the answer waits. When that takes long, the project manager may give the held part a ticket of its own.

## When it doesn't go straight through

| What happens | What to do |
| --- | --- |
| At step 2, another open ticket lists the same files | The project manager decides which one goes first |
| At step 3, the plan doesn't fit the design | The developer changes the plan, or pushes back |
| At step 3, the part has no design | If `design.required_before_code` allows that, the architect says so and the work goes on. What the context docs and the tests say has to stay true. If it doesn't, this is a recovery |
| At step 5, the design turns out not to fit | The developer stops that part and pushes back |
| At step 5, something turns up that isn't in the plan: another file, another place that writes the same data, or a rule that the change touches | The developer adds it to the plan and tells the architect. If it changes the answer, it's step 3 again |
| At step 7, the hand-over is too thin | It goes back to the developer with the missing question |
| At step 7, the code has moved away from the design | The context doc says what the code does. The difference becomes a pushback |
| At step 8, a section isn't true | The developer points to the code that shows it, and it goes back to step 7 |
| It takes longer than somebody said | They tell the project manager on the same day, and not at the hand-over |
| An agent is interrupted | It starts again from the last finished step on the ticket |
| An agent is gone | The project manager gives the ticket to another one, and writes on it that the unfinished changes go with it. The new one saves a copy of them outside the folder first, and then keeps or drops each one |
| Nobody takes the next turn | The project manager follows it up |
