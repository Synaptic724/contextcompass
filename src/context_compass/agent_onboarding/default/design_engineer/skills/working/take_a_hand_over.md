# Take a hand-over

Purpose
- Bring the context docs in line with what was really built, and not with what was planned.

Use it when
- The hand-over is on the ticket and the turn is yours.

Open first
- The changed files, whole. Then the hand-over, your docs patch and the design patch.

Steps
1. Read the code before the hand-over convinces you. The hand-over says where to look. Only the code is proof. Read it at the commit on the ticket, and not in the shared folder, where others are still changing files.
2. Go through your docs patch line by line. Was it built as written, built differently, not built, or built without being in the patch? Correct it to what is there. With "none needed" on the ticket, look whether that was right.
3. Merge it. Change only what the change made untrue, and add what is new. Search all four documents for the names of what changed, because other entries mention them too. Write the commit that you read on each entry, or on each section where a document has no entries, and not on the whole document: other pieces have landed meanwhile, and their entries still describe the code from before.
4. Keep an entry for a flag, or for an old form beside a new one, until its code is gone. When the change brings in an outside component, or takes one out, bring the list of them in `src_architecture` up to date. When a part got a new name, was split or is gone, open `working/rename_split_or_remove_a_part.md`.
5. Rebuild each index right after you've changed its document. When the project has a graph, build it from a clean copy of the last commit.
6. Look for other open docs patches that quote a line that you've just changed, and bring what they say about "now" up to date. Commit the docs. Then delete the folder (`general/skills/team/documents.md`, "Patches"), unless a design patch in it still has to be worked in. In that case, the architect deletes it.
7. Compare the part (`working/compare_a_pair.md`) with the design patch of this piece, and with its design entry.

Write down
- Which sections changed, what you corrected in the docs patch, and any difference, with the ticket that it has now.

Stop when
- You can't tell which files belong to the ticket, whether something was moved or rewritten, or why it differs from the plan. Ask one question for each gap.

Done when
- The developer can open just those sections and say yes or no.
