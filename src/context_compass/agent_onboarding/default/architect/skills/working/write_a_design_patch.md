# Write a design patch

Purpose
- Say what will be true about one part or about the whole, so that the owner can sign it off, and a plan can be checked against it.

Use it when
- A version of the HLD is signed off, and the first pieces need their design. With gates, its draft is finished.
- A piece is next, and what it changes has no design yet.
- The design has to say something new, or something else: the owner has answered, a pushback changes it, or you close a gap yourself.
- A part has been recovered from its code.

Open first
- The section of the HLD or SDD that it comes from, and the part's entry in the design docs, if there is one.
- The open patches for the same part. They have its name: `component_design_patch_<part>.md`, in the folders of `system_docs/patches/active/`.
- `templates/component_design_patch_template.md` for a part, with `templates/design_entry_template.md` for the lines of an entry. For the whole, `templates/architecture_design_patch_template.md`.

Steps
1. Make the folder `system_docs/patches/active/<id>/`. The id is the number of the ticket that you write it on, and a few words, such as `200_refunds`. When the design that this belongs to has an open folder already, go on there, also for a part that gets its file later.
2. For a new system, begin with `architecture_design_patch.md`: the main parts, who may use what, what holds everywhere, and which kind of promise is proven how. A goal that belongs to no single part would be lost otherwise. Later it's only needed when something about the whole changes.
3. Then write a file for each part that the first pieces touch, or for every part when the whole system has to be designed first.
4. A part without an entry gets the whole entry. For a part that has one, quote what changes, as it is today and as it will be: one statement in each row, such as one promise, and never the whole line "Promises". Another patch can change the promise next to yours. What you don't quote stays. When another open patch changes the same statement, the two clash. Say so on the ticket, and settle with the owner which one goes first. Then start yours from what the first one says, and name it under "Builds on".
5. Use exactly the name that the part has in the context docs. With `design.architect_reads_code: false`, ask the design engineer for it, or whoever may look. For a new part, choose the name that the code will use.
6. Write what must stay true (the list below), and nothing else. No files, classes or lines.
7. Name what the part uses, and also what the whole system follows, as far as it holds for this part. Whoever builds opens their pages by what the entry names, and never sees your list in `config/roles/`.
8. Point to the decision behind it, and to the place of the details. A long page, such as an SDD, lies in the same folder until all of it is built. Name it by its file name only, because it moves. When an SDD that is built already has to change, quote the section in the patch, as it is today and as it will be.
9. Open `subjects/testing.md`. Then write under "Its checks" how each promise will be proven, with the expected results.
10. Commit it. Until now it's a draft, and its top says so. Ask the owner for the sign-off (`subjects/a_yes_that_counts.md`): name each file, and read them "Promises", "What people see" and "Always holds", as far as they haven't heard these words yet. An owner who builds software gets the patch itself. One yes can cover several files, when you name each one. Then write the day and the ticket at the top, and commit again. With gates, ask for all of it at the design gate.

When it's signed off already, and something in it changes
- A new or changed promise, limit, or rule that always holds takes another yes. So does what people see, and a contract, a boundary or a lifecycle rule that is already in use. Until then the new line stands beside the old one, marked "draft", the top names it, and the old one counts.
- How a promise is kept, you settle, unless the owner has chosen it themselves, such as a method, or it changes a contract, a boundary or a lifecycle rule that is already in use. It goes in at once, with the reason, your name and the day, and the owner sees it with the next sign-off. When a patch has nothing else in it, its top says that it needs no sign-off.
- A link, a ticket number or a clearer word just goes in.

What an entry says
- its job, and what it must not do
- what it promises to whoever uses it
- what they see when there's nothing, while it's still working, and when it fails
- what must always hold, and who else may change the data
- who may use it, what it may use, and what it must use
- how we'll know
- which methods and structure it uses, and any pattern that is fixed, with the promise it keeps
- where the details are: contracts, events, use cases, tables of states, the word list
- where the reason is written

What nobody can answer yet isn't in it. That goes to the end of `src_architecture_design.md`, under "Open questions", with the part's name, who can answer it, which piece or day needs the answer, and what holds until then. In a new project, that file begins with these questions. When a skill wants open questions in the HLD, an SDD or an entry, they go there as well.

It leaves out files, classes and lines. Those belong in the context docs. An entry fits on a page. What needs more goes where the line "Details" says. When a skill tells you to write something into the design entry, it means the entry in your patch, as long as that isn't built.

Write down
- The files in the patch folder, and the folder's name on the ticket. Nothing but an open question goes into the design docs yet (`working/work_in_a_design_patch.md`).

Stop when
- The change goes beyond what the owner agreed to. That's back to the conversation.

Done when
- Whoever builds could say "this plan breaks that line". A line that no plan could ever break says nothing.
- Everything that whoever builds needs is in the patch, or the patch says where it is.
- The top of each file says "signed off", or that it needs no sign-off.
