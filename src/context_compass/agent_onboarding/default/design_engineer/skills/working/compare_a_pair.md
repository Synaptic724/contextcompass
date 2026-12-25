# Compare a pair

Purpose
- Find where a design and its context doc differ, and what kind of difference it is.

Use it when
- A context doc has been updated after a build. Then compare it with the design patch of that piece, and with the entry.
- There is a new design patch, or one has changed, for example by an answer from the owner. When the architect has only worked in what you've compared already, there is nothing to compare.

Open first
- The index of the design docs and of the context docs, side by side. For a design patch, its files.

Steps
1. Match the parts by name. List every part that has no partner. With no code yet, check that the names are ones the code can use, write "nothing to compare yet", and pass the turn on.
2. Go through the design entry line by line, with what its line "Details" points to, as far as its top says that it's built. Does the context doc say that the code keeps it? For a new design patch, say of each line whether the code keeps it already, does something else today, or has nothing of it yet, and whether a test shows it. That's no list of faults. The architect knows which line is new, and which one was meant all along.
3. Who owns which data stands in different places on the two sides. In the design it's in `src_architecture_design.md`, under "Main parts". In the context docs it's in `src_components.md`.
4. Sort each difference. The entry already names it. Or the comparison is wrong, because of a different name or level of detail. Or it couldn't be checked, because the code alone doesn't show it. Or it's real.
5. For a real one, check it against the code (`working/check_a_claim_against_the_code.md`) first. `subjects/compare_code_with_a_design.md` says where to look for the history, and which kind of difference it is. When the design is right and the code breaks it, it's a defect for the project manager. When the design doesn't fit, or nobody can say which side is right, it's a pushback (`agent_onboarding/default/engineer/skills/working/push_back_on_a_design.md`). Name the line that the code breaks, and in a pushback quote both sides. When something in a draft can't be right, such as what it says about today, it's neither: that goes to the architect on the same ticket, before the owner signs off.

Write down
- The list of differences, or "none". For a new design patch, the lines that the code keeps already. For what couldn't be checked, where to look. A developer looks there. Beside each open finding in the context doc, write the ticket that it has now, so that nobody reports it twice.

Stop when
- You're about to edit one side to make the two match.

Done when
- Every line of the design entry is kept, a known difference, a defect, a pushback, or couldn't be checked, with where to look. For a design patch, you've said of each line what the code does today.
