# The pushback loop

Purpose
- Settle it when the design and reality don't fit, with proof, and leave a design that everyone can read.

Use it when
- A developer finds while planning or building that the design doesn't fit
- The design engineer finds that the code and the design differ, the design entry doesn't already say so, and it isn't a plain defect

It ends when the work that was held goes on.

| Step | Whose turn | What happens |
| --- | --- | --- |
| 1. Raise | Whoever found it | Names the part of the design and what is really there, with proof: a failing test, the code, or a measurement. Says whether it's doing harm right now, and what would stop that. Offers options, including leaving things as they are. Holds only the work that depends on it |
| 2. Answer | Architect | Looks for the decision behind that part of the design. Then explains why the design stands, or accepts that it has to change |
| 3. Try it | Developer, together with the architect, if they still disagree | Turns the disagreement into a test or a concrete example that both would accept, and the developer runs it. If that doesn't settle it, or it's about a promise, a limit, or a rule that always holds, the architect puts it to the owner, with both sides, each in its own words, and what the trial showed |
| 4. Settle | Depends on what it's about | The answer and the reason go on the ticket |
| 5. Change | Architect first | **If the design changes,** the architect changes it. A new or changed promise takes the owner's sign-off. What they decided goes into the HLD first, and then into a design patch. With no HLD yet, the ticket with the answer is the record. The design engineer compares the patch with the code, and the project manager hears about it. When the code does it already, the architect works it in right away. Otherwise that happens once it's built. **If the design stands,** the developer changes the plan, or fixes the code on the design ticket. When that one is closed, or there is none, the project manager opens one |
| 6. Go on | Whoever raised it | Carries on, and closes the pushback. A changed plan goes back to the architect first. Then the design engineer corrects the docs patch, if one is open. When the plan only got smaller, a line on the ticket is enough. Work that is needed in another part becomes a piece of its own, and the project manager plans it |

- **Who settles it** is in `team_rules.md`, next to this file, under "Who settles what".
- **When something is doing harm now,** that comes first, as an incident (`incident_loop.md`). The design is settled afterward.
- **When there is no HLD yet,** as after a recovery, the ticket with the owner's answer is the record, and the design patch points to it.
- **When the answer changes a line that is there,** stay in this loop. When it asks for something that no line is about, that's a design loop of its own, and the held work doesn't wait for it.
- **A larger change to the design** gets its own ticket, `architect-design-change.md`. A small one fits on the pushback.

**Being equals only works if pushing back is part of the job.** Nobody gives in to a tone. Whoever changes their mind says which proof did it.
