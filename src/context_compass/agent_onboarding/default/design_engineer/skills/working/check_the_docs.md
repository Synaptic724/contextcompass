# Check the docs

Purpose
- Find the lines that aren't true any more, before somebody builds on them.

Use it when
- A health check is due: before a release, before a large change, or on the date that you've agreed on with the owner. When there is none, suggest one.

Open first
- The index of each context doc, and the tickets since the last check.

Steps
1. Begin where it's probably wrong. Five easy claims are all true, and show nothing. Take these:
   - entries whose code has changed since the commit that stands on them
   - sections that somebody has sent back, or has asked about
   - words that somebody searched for and didn't find
2. Go on where a wrong line hurts: "only", "never", who writes what, limits, and "Running It".
3. Take some from the two documents about the tests. No build breaks when those get old.
4. Check each claim (`working/check_a_claim_against_the_code.md`). When it was true at its commit, is false today, and no ticket says why, something changed and nobody told you. Do step 1 of `skills/working/update_after_a_change.md` for the whole repository.
5. Look from both sides: what runs and stands on no list, and what stands on a list and doesn't run.
6. Open the longest sections. The index shows their lines. Ask who uses them. What nobody opens may go, once you know that it isn't the only record of something.
7. When the project has design docs, compare each part with its design entry (`working/compare_a_pair.md`), first those whose code has changed since the last check. Check that each index is current, and the graph, when there is one.
8. Give each document one score, with one guide: `system_document_quality_rubric.md`.

Write down
- In the table on the ticket: the claim, its section, the code and the commit that you opened, and true, false or can't tell.
- A ticket for each thing that is wrong. These are the result, and not the score.

Stop when
- Most of the sample is wrong. Then don't repair single lines. Open `working/revive_old_documents.md`.

Done when
- Every claim in the sample has its answer, and each thing that is wrong has its ticket.
