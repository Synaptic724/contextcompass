# Write a design entry

Purpose
- Say what must stay true about one part, in a form that a plan can be checked against.

Use it when
- A version is agreed, the owner has answered something that the design didn't say, a pushback changes the design, a part has been recovered, or something marked "not built yet" now exists.

Open first
- The section of the HLD or SDD it comes from, and the entry if there is one.
- `templates/design_entry_template.md`, the form of an entry. `templates/design_docs_template.md` says what goes in each of the four design docs.

Steps
1. For a new design, begin with the two docs about the whole system, `src_architecture_design.md` and `tests_architecture_design.md`: the main parts, who may use what, what holds everywhere, and which kind of promise is proven how. A goal that belongs to no single part would be lost otherwise.
2. Then write the entries: for the parts that the first pieces touch, or for every part when the whole system has to be designed first.
3. Use exactly the name that the part has already. The design engineer gives it to you. For a new part, choose the name that the code will use.
4. Write what must stay true (the list below), and nothing else. No files, classes or lines.
5. Mark what isn't built yet, also under "What holds everywhere", and any known difference with its ticket. Take the mark off when it's done.
6. Name what the part uses. The project manager copies it to the design ticket, and that opens the other roles' skills.
7. Point to the decision behind it, and to the place of the details.
8. Write how each promise will be proven, with the expected results, in `tests_components_design.md`.
9. Rebuild the index, check it, and commit the design docs. The command is at the top of `templates/design_entry_template.md`.

What an entry says
- its job, and what it must not do
- what it promises to whoever uses it
- what they see when there's nothing, while it's still working, and when it fails
- what must always hold, and who else may change the data
- who may use it, and what it may use
- how we'll know
- which of it is built, which is agreed and not built yet, any known difference, and what the owner couldn't say
- which methods and structure it uses, and any pattern that is fixed, with the promise it keeps
- where the details are: contracts, events, use cases, tables of states, the word list
- where the reason is written

It leaves out files, classes and lines. Those belong in the context docs. An entry fits on a page. What needs more goes where the line "Details" says.

Write down
- The entry, in the design docs for the code and for the tests.

Stop when
- The change goes beyond what the owner agreed to. That's back to the conversation.

Done when
- A developer could say "this plan breaks that line". A line that no plan could ever break says nothing.
- Everything that the developer has to build from is in the entry, or the entry says where it is.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
