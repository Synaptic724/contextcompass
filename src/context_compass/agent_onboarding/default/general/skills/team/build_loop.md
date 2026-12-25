# The build loop

Purpose
- Carry one piece of work from a ticket to code that works and docs that are true.

Use it when
- A piece is next in the plan. Every change goes through this loop, also a small fix. Only what is doing harm right now goes through `incident_loop.md` first

It ends when the developer has confirmed the updated context docs, and the architect has worked in what the piece has built of its design patch.

| Step | Whose turn | What happens | What the ticket says afterward |
| --- | --- | --- | --- |
| 1. Ready | Project manager | When the config asks for a design of this part, checks that what the piece changes stands in a design patch, and that its top says "signed off". Checks that every role is running, that no other open ticket changes the same rule or the same files, or what this piece counts on, and that whoever has to check the piece has room for it | What is wanted, by when, the folder of the design patch with the lines that this piece builds, which design entries it touches, what the part uses, and who reads the change, if anybody does |
| 2. Plan | Developer | Claims the ticket. From then on, the piece has started. Reads the design patch, for what will be true. Finds the part in the indexes, and reads its design entry and what that points to, for what has to stay true. Then the context docs of this part, and of every part that it wants to use, for what is there. Then the code that it will change. Looks for open tickets that list the same files, or that change a part it uses | What will change and in which files, what it uses from other parts, what must stay true, how we'll know it works, and what the design doesn't say |
| 3. Check | Architect | Holds the plan against both, the design patch and the design docs, and talks it through with the developer. What fits goes on, also when another part of the plan has to wait | For each part of the plan: it fits, it doesn't, the design doesn't say, or there is no design and none is needed. Always with the reason |
| 4. Docs patch | Design engineer | Writes the docs patch from the plan, if the context docs will have to say something else, or something more. When an answer has changed the design on this ticket, it compares that first (`working/compare_a_pair.md`) | Its folder, or "none needed" |
| 5. Build | Developer | Reads both patches, then writes tests and code | What was tested, and what else was in the shared folder at the time |
| 6. Hand over | Developer | Commits its own files, and tests that commit by itself. Says what came out differently from the plan or the two patches. When part 1 of the ticket names a reader, that one has the turn next | What changed and the commit, what moved, anything surprising, and what is still open |
| 7. Update | Design engineer | Reads the changed code. Merges the docs patch into the context docs, corrected to what was really built. Updates the indexes and the graph. Commits the docs. Compares them with the design patch and the design entry | Which sections changed, and any difference from the design |
| 8. Confirm | Developer | Reads the updated sections. Are they true? | Confirmed. When the piece rests on a design patch, or changes something else in the design docs, the architect has the last turn. Otherwise the ticket closes |

- **The last turn.** The architect works what is built now into the design docs (`working/work_in_a_design_patch.md` in its folder). Until then they describe the time before. Something else in the design docs changes when the piece has repaired a known difference, or gave a part a new name, or split, joined or removed one. Then the ticket closes.
- **The owner's read comes last,** when the config has `owner_sign_off.code_changes: true` and the piece changes code that the project ships. After the other boxes, the ticket goes to the project manager. It gives the owner the link to the commit, one ticket at a time, and asks whether they have read it. Their yes stands on the ticket with its day, and then it closes. Nobody else can give that yes. When the owner wants something changed, it goes back to the developer. Meanwhile, other work goes on.
- **A small fix takes the same steps, a line each.** When the plan says that the context docs stay as they are, step 4 is only the words "none needed". The architect writes them with its answer and gives the turn straight back to the developer. At step 7 the design engineer sees whether that was right.
- **The tests at the hand-over, and the graph, use a clean copy of the last commit,** not the shared folder. That folder also holds other developers' half-written code. It can make a test pass or fail for the wrong reason, and it would end up in the docs.
- **What was changed in a hurry comes here afterward,** and so does what the owner has changed alone in the code. Nobody hands them a form: a developer fills in the ticket from the commit, and asks only what it doesn't show. The code is there already. So the plan says what was done and why, the architect holds it against the design, and it goes on at step 6.
- **A second developer reads the change** when a mistake would be expensive or hard to take back: money, stored data, who may see what, or a rule that must never break. The project manager names the reader at step 1. With only one developer, it's the architect, who reads code and never writes it. The reader has the turn after step 6, with `subjects/read_a_change.md` from the developer's folder. What it finds goes back to step 5, and the reader says whether it needs to see the repair. When it doesn't, the design engineer is next. The owner may want this for every piece, or for none. The plan ticket says so. When they want to read every change themselves, that turn is theirs, after step 6. Then their hours decide how many pieces may be open, and a piece has to be small enough to read in one go.
- **Finished isn't live.** A piece gets to people with a release (`release_loop.md`).

## When the design doesn't say something

It can turn up in the plan (step 2) or while building (step 5). The developer writes the question on the ticket, gives the architect the turn, and goes on with what doesn't depend on it.

1. **Whose is it?** When the answer changes what somebody was promised, or what they see, it's the owner's. The architect asks them in its own chat, with a case, the options, what each one costs, a recommendation, and the sentence that the design would then say. Their yes signs that sentence off. The question and the answer stand on this ticket, and the project manager hears what waits for it. Only when the owner doesn't answer there does the project manager put it on a decision ticket. When it only changes how the parts keep a promise, the architect decides, with the reason, and the owner sees it with the next sign-off.
2. **The answer goes to the architect first.** What the owner decided goes into the HLD first, and then into the design patch. When the piece has none yet, the architect begins one in this ticket's folder. With no HLD yet, the ticket with the answer is the record. Then the architect says on each waiting ticket what that means for the plan, takes the question out of "Open questions", and closes the decision ticket, if there is one.
3. **When the answer changes the plan,** the developer brings that part up to date, and gives it back to the architect. When the answer only adds a line that the plan has to keep, the architect writes it into part 3, and nobody has to ask again. When it adds a method or a pattern that the part uses, the architect puts it on the line "The part uses" in part 1, too. Then the design engineer corrects the docs patch, or writes one when the context docs will have to say something else now, and the held part goes on.

**Only the work that depends on the answer waits.** When the answer isn't there before the build begins, the held part gets a ticket of its own from the project manager, and the rest goes through to the end: build, hand-over and docs. Otherwise the docs patch stays half built, and the docs go on saying something that isn't true any more.

## When it doesn't go straight through

| What happens | What to do |
| --- | --- |
| At step 2, another open ticket lists the same files | The project manager decides which one goes first |
| At step 3, the plan doesn't fit the design | The developer changes the plan, or pushes back |
| At step 3, the part has no design, or only a draft | If `design.required_before_code` allows that, the architect says so and the work goes on. What the context docs and the tests say has to stay true. If it doesn't, a draft needs the owner's sign-off first. When there is nothing yet, this is a recovery |
| At step 2 or 5, the piece turns out too big for one agent, or for one check | The developer says where it could be cut. The project manager cuts it where each part gives a result of its own (`subjects/how_much_an_agent_can_carry.md` in its folder). This ticket keeps the first part, its start and its promise, and names the new tickets. When there is only one result in it, it stays one ticket, with steps |
| At step 3, somebody sees something else that should be done | It goes into this piece only when the piece can't keep its own promise without it. Anything else goes to the project manager, as a piece of its own |
| At step 5, the design turns out not to fit | The developer stops that part and pushes back |
| At step 5, something turns up that isn't in the plan: another file, another place that writes the same data, or a rule that the change touches | The developer adds it to the plan and tells the architect. If it changes the answer, it's step 3 again |
| At step 7, the hand-over is too thin | It goes back to the developer with the missing question |
| At step 7, the code has moved away from the design | The context doc says what the code does. A plain defect goes to the project manager. Any other difference becomes a pushback |
| At step 8, a section isn't true | The developer points to the code that shows it, and it goes back to step 7 |
| At step 8, only a word is loose, and nobody would build something wrong from it | The developer confirms, and writes the better word into part 8. The design engineer puts it right with the next docs patch for that section |
| It takes longer than somebody said | They tell the project manager on the same day, and not at the hand-over |
| An agent is interrupted | It starts again from the last finished step on the ticket |
| An agent is gone | The project manager gives the ticket to another one, and writes on it that the unfinished changes go with it. The new one saves a copy of them outside the folder first, and then keeps or drops each one |
| Nobody takes the next turn | The project manager follows it up |
