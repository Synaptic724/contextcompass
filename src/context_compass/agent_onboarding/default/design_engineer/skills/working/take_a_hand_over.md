# Take a hand-over

Purpose
- Bring the context docs in line with what was really built, and not with what was planned.

Use it when
- The hand-over is on the ticket and the turn is yours.

Open first
- The changed files, whole. Then the hand-over, the patch, and the writing guide of each document you'll touch.

Steps
1. Read the code before the hand-over convinces you. The hand-over says where to look. Only the code is proof. Read it at the commit on the ticket, and not in the shared folder, where others are still changing files.
2. Go through the patch line by line. Was it built as written, built differently, not built, or built without being in the patch? Correct the patch to what is there. With "none needed" on the ticket, look whether that was right.
3. Merge it. Change only what the change made untrue, and add what is new.
4. Keep an entry for a flag, or for an old form beside a new one, until its code is gone. When the change brings in an outside component, or takes one out, bring the list of them up to date.
5. Update the indexes, and build the graph from a clean copy of the last commit.
6. Move the patch to `completed/`, and commit the docs.
7. Compare the part (`working/compare_a_pair.md`) with its design entry.

Write down
- Which sections changed, what you corrected in the patch, and any difference, with its pushback ticket.

Stop when
- You can't tell which files belong to the ticket, whether something was moved or rewritten, or why it differs from the plan. Ask one question for each gap.

Done when
- The developer can open just those sections and say yes or no.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
