# Sort the design docs

Purpose
- Take everything out of the design docs that is still a plan, or that the owner hasn't signed off. From then on, they say what counts today.

Use it when
- The design docs are older than the rule that a design is a patch until it's built, as after an upgrade from Context Compass 3.1 or before. The signs: "draft" or "not built yet" stands in them, or there is a folder with drafts beside them.
- Somebody has written a plan straight into them.

Open first
- A design change ticket for this. Open one when there is none. "When a design counts" in `subjects/documents.md`.
- The index of each design doc. Every other page in `system_docs/design/`, except the HLD. A folder with drafts, such as `system_docs/design/draft/`.

Steps
1. Make one patch folder with the number of this ticket. A design that has an open ticket of its own gets a folder with that number.
2. Go through each entry line by line, because most of them mix what is built with what isn't. Two questions sort a line:
   - Has the owner signed it off? Look for the yes to this very entry: on the design session, the recovery and the decision tickets. A yes to the HLD isn't one, and neither is a yes to the work.
   - Does the code keep it? Ask the design engineer, or look in the code when you may, and don't go by the mark that stands there.

| | The code keeps it | The code breaks it, and it was meant all along | It's new, and not built |
| --- | --- | --- | --- |
| **Signed off** | It stays. The day and the ticket of the yes go to the top of the entry | It stays, as a known difference with a ticket | It goes into a design patch, with its day and its ticket |
| **Not signed off** | It goes into a design patch, as a draft. That something is built is no yes | It goes into a design patch, as a draft, with "known difference" beside it | It goes into a design patch, as a draft |

3. Do the same with every other page, such as an SDD. When all of it is signed off and built, it stays. Otherwise the whole page goes into a patch folder, and its line "Built" says which sections are.
4. Take the marks out: "draft" and "not built yet". Questions that nobody has answered go to the end of `src_architecture_design.md`, under "Open questions", sorted by part.
5. Write the folder on each open ticket that builds something in it, also on those that are under way, so that you work it in when they're done. Rebuild the indexes, check them, and commit. A folder for drafts goes when it's empty.
6. Name all the drafts to the owner at once, first the ones that open work rests on (`subjects/a_yes_that_counts.md`). One yes covers a whole patch, with what is built in it and what isn't. For each known difference, ask what they want: the code repaired, or the line changed to what the code does.
7. After the yes, put back what the code keeps, and the known differences (`working/work_in_a_design_patch.md`). Open a ticket for each repair. The others wait in the patch, with the same yes.

Meanwhile, a piece that was under way before goes on. A new one waits for the sign-off.

Write down
- On the ticket: each entry, what became of it, and which ones wait for the owner.

Stop when
- Nobody can say whether a line was meant. Then it's a question for the owner, and not a known difference.

Done when
- Everything in `system_docs/design/` has the owner's yes, except the open questions. Only the HLD still says what is planned.
- Every open ticket names the patch that it builds.
