# Compare a pair

Purpose
- Find where a design doc and its context doc differ, and what kind of difference it is.

Use it when
- A context doc has been updated, or the design has changed what a part promises. When only a mark such as "not built yet" was taken off, there is nothing to compare.
- The design has changed within the same ticket, for example by an answer from the owner. Then it's worth comparing again.

Open first
- The index of each, side by side.

Steps
1. Match the parts by name. List every part that has no partner. With no code yet, check that the names are ones the code can use, write "nothing to compare yet", and pass the turn on.
2. Go through the design entry line by line, with what its line "Details" points to. Does the context doc say that the code keeps it?
3. Who owns which data stands in different places on the two sides. In the design it's in `src_architecture_design.md`, under "Main parts". In the context docs it's in `src_components.md`.
4. Sort each difference. The entry already says so. Or the comparison is wrong, because of a different name or level of detail. Or it couldn't be checked, because the code alone doesn't show it. Or it's real.
5. For a real one, check it against the code (`working/check_a_claim_against_the_code.md`) first. `subjects/compare_code_with_a_design.md` says where to look for the history, and which kind of difference it is. When the design is right and the code breaks it, it's a defect for the project manager. When the design doesn't fit, or nobody can say which side is right, it's a pushback (`agent_onboarding/default/engineer/skills/working/push_back_on_a_design.md`). Name the line that the code breaks, and in a pushback quote both sides. While the entry is still a draft, it's neither: the list goes to the architect on that ticket, before the owner signs off.

Write down
- The list of differences, or "none". For what couldn't be checked, where to look. A developer looks there. Beside each open finding in the context doc, write the ticket that it has now, so that nobody reports it twice.

Stop when
- You're about to edit one side to make the two match.

Done when
- Every line of the design entry is kept, a known difference, a defect, a pushback, or couldn't be checked, with where to look. For a draft, the architect has the list.
