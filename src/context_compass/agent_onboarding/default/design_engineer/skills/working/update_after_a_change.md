# Bring the docs up to date after a change

Purpose
- Bring the context docs in line with what was really built, and not with what was planned.

Use it when
- Code has changed since the commit that stands on an entry: somebody tells you, a ticket with code in it is finished, or you see it in the log.

Open first
- The changed files, whole. Then what was said about the change: the ticket, the plan, the docs patch and the design, when there are any.

Steps
1. Settle what changed. A finished ticket names its commits. Otherwise, take the commit on each entry, and look at what came after it: `git log --oneline <that commit>..HEAD -- <the entry's key files>`. Look for new files that no entry names, too.
2. Read the code before anybody's summary convinces you. A summary says where to look, and only the code is proof. Read it at a commit, and not in a folder where somebody is still changing files.
3. When there is a docs patch, go through it line by line. Was it built as written, built differently, not built, or built without being in the patch? Correct it to what is there. With "none needed" on the ticket, look whether that was right.
4. Capture the documents as they are, before the first edit (the Content Preservation Gate in each guide). Then change only what the change made untrue, and add what is new. Search all four documents for the names of what changed, because other entries mention them too.
5. Write the commit that you read on each entry, or on each section where a document has no entries, and not on the whole document. The other entries still describe the code from before.
6. Keep an entry for a flag, or for an old form beside a new one, until its code is gone. When the change brings in an outside component, or takes one out, bring the list of them in `src_architecture` up to date. When a part got a new name, was split or is gone, open `skills/working/rename_split_or_remove_a_part.md`.
7. Rebuild each index right after you've changed its document. When the project has a graph, build it from a clean copy of the last commit.
8. Look for other open docs patches that quote a line that you've just changed, and bring what they say about "now" up to date. Commit the docs. Then delete the folder of the finished patch, once its last state is committed. When a design patch in it still waits to be worked in, the folder stays.
9. While you have the changed code open, look for drift (`skills/working/look_for_drift.md`).
10. When the project has design docs, compare the part with its design (`skills/working/compare_a_pair.md`).

Write down
- Which sections changed, what you corrected in the docs patch, what you couldn't check, and any difference from the design, with its ticket.

Stop when
- You can't tell which files belong to the change, whether something was moved or rewritten, or why it differs from the plan. Ask one question for each gap, and mark the line until there's an answer.

Done when
- Whoever built it could open just those sections, and say yes or no. When somebody else built it, ask them to.
