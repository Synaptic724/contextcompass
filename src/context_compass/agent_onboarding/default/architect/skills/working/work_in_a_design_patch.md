# Work a design patch in

Purpose
- Bring what is signed off and built into the design docs, so that they say what counts today, and nothing else.

Use it when
- Something that rests on a design patch is built.
- A recovered design is signed off, or the code keeps a line already. Then nothing has to be built.
- The owner has dropped a design, or a part of it.

Open first
- The design files in the patch folder, and the entries and checks in the design docs that they change.
- The ticket: what was built, what came out differently, and what has been confirmed.

Steps
1. Which lines of the patch are built now? A line is built when its code is in and tested, and the context docs about it, where the project has them, are confirmed. Go by what was handed over and by the code, and not by the plan. It doesn't have to be live. One yes covers the whole patch, so the lines that are built go in, and the others wait in it with the same yes.
2. When this patch builds on another one that isn't in yet, leave out what only that one promises. When a line came out differently, settle it before it goes in. When it's only about how a promise is kept, correct the line, with the reason. When it's about the promise, or a contract, a boundary or a lifecycle rule that is already in use, that's a pushback, and the owner says which of the two counts.
3. Put the built lines in: the entry into `src_components_design.md`, its checks into `tests_components_design.md`, what concerns the whole into `src_architecture_design.md`, and the kinds of checks into `tests_architecture_design.md`. Where a statement has changed, the new one takes its place, and everything else in that line stays as it is there now. A changed section of an SDD goes into the SDD. The day and the ticket of the sign-off go to the top of the entry. What each doc looks like is in `templates/design_docs_template.md`.
4. A line that was meant before, and that the code breaks, isn't work for this patch. It goes in too, as a known difference, with a ticket for the repair. When the owner is fine with what the code does, the line gets their yes to say that instead. Take a known difference off the entry when this piece has repaired it. When a part has a new name, was split, joined or removed, the design docs get the same names as the context docs now. So do the HLD, an SDD and its file, and the other open design patches and their files.
5. Write at the top of the patch which lines are in, the day, and the commit of the code that you went by. An SDD in the folder gets the same on its line "Built".
6. Look for other open design patches that quote a statement you've just replaced, and bring them up to date: what they say about "today", and what they will say when that rested on the old one.
7. Is anything left in the folder? What isn't built yet stays in `active/`, and waits for its piece. When all of it is in or dropped, and no docs patch in the folder still waits to be merged, move an SDD to `system_docs/design/`, without what was dropped. Then delete the folder (`agent_onboarding/default/architect/skills/subjects/documents.md`, "Patches").
8. Rebuild the index of each design doc that you've changed, check it, and commit. The command is at the top of `templates/design_entry_template.md`.
9. Close the ticket, and tell the owner which lines still wait, or that the design is complete.

When the code was there already
- Nothing has to be built first, so the lines that it keeps go in as soon as they're signed off. A promise that no test shows goes in as well. Beside its check stands "no test yet", with the ticket for it.

When it was dropped
- Write "dropped" at the top, with the day and the reason, and write the reason on the ticket, too. Then delete the folder (`agent_onboarding/default/architect/skills/subjects/documents.md`, "Patches"). When only some lines were dropped, mark those, and the folder stays until the others are in.
- The HLD gets a new version without it, with the owner's decision, the day and the reason. Otherwise the next architect designs it again.
- Correct every open design patch that builds on it. The open questions about it go, too.
- What is in the code already doesn't disappear with it. Ask whoever builds whether it stays. Then it gets the owner's yes and goes in, or a new piece takes it out.

Write down
- The design docs, the top of the patch, and a line on the ticket.

Stop when
- You're about to write something into the design docs that isn't built, or that nobody has signed off. Only a known difference and an open question may stand there without that.

Done when
- The design docs hold nothing that is still a plan, and nothing that is built stands only in a patch.
- The folder is deleted, or its top says what still waits.
