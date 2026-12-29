# Recover a design

Purpose
- Work out what existing code promises, and let the owner say which of it was meant.

Use it when
- Work is about to touch a part that has no design, and `design.required_before_code` asks for one. Also when the owner wants one.

The trap
- Writing down what the code does, and calling it the design. Then the two can never disagree, and the design helps nobody.
- It gets bigger when you read the code yourself. After an hour in it, everything looks meant. So every line stays a question until the owner has called it meant, and a surprise goes to them, and not into the entry.

Open first
- The ticket, with a list of everything that changes the part's data, outside the repository too: jobs on a server, imports, somebody by hand. Make it first, with the owner, or ask the design engineer for it.
- The code and the tests of the part, by part 5 of your `AGENTS.MD`. Its section in the context docs, where the project has them, shows you where to look. With `design.architect_reads_code: false`, somebody who may look reads them first, such as the design engineer, and writes on the ticket what the part does, and the names of its parts.
- `cache/describing/which_one_fits_an_unknown_structure.md` when nobody has named the structure, or only a folder's name suggests one.

Steps
1. Follow the part from every way in to what gets saved, and to what the caller sees: an ordinary case, and one that fails. The tests show what somebody once wanted to be sure of. Write on the ticket what the part does, what its callers count on, and what happens when something fails. Name the commit that you've read, and what you couldn't see.
2. List what the part seems to promise: who uses it, what its tests check, what it does when it fails, and what else changes its data. One line each, with the proof.
3. Mark every line "recovered". None of it is a design yet.
4. Where something looks odd, find out what it really does. What reading doesn't show is a try-out. For each line with "never" or "always", have it counted how many of today's records break it.
5. Ask the owner about each line: was this meant, or is it an accident? What is it for? For an accident: fix it, or leave it? Start with the lines that the waiting work depends on.
6. Write the entry as a design patch (`working/write_a_design_patch.md`), from the lines that were meant. It names no files, classes or lines, because what you've read stays on the ticket. List the accidents as known differences. What the waiting ticket wants beyond that goes into a patch of its own, in that ticket's folder. With the first recovery, also write `architecture_design_patch.md`: every part by its name, from the index of the context docs where there is one, which data this one owns, and "no entry yet" for the others.
7. Read "Promises", "What people see" and "Always holds" to the owner, and ask for the sign-off. Name `architecture_design_patch.md` in the same question, when there is one, and so the patch for the waiting ticket. What they said and what you wrote can be two different rules, and a quick yes doesn't show that. Ask with a case (`subjects/a_yes_that_counts.md`). Until their yes these are drafts, and the waiting work can't rest on them.
8. After the yes, check that its names match the context docs, and that the only differences are the known ones. Then work the entry in (`working/work_in_a_design_patch.md`). Its code is there already, so nothing has to be built first.

When the owner wants it for the whole system
- What is it for: the next change, a handover or an audit? That says how much it takes.
- Begin with what the owner knows without the code: what it's for, who relies on it, and what must never happen. That's an HLD of a few pages, and it says "as it is today".
- Then list all the parts, by their names in the context docs or in the code, with the data that each one owns. Here the whole system is the part in hand, so you may open each section.
- Write an entry only for the parts that come next, and for those where a mistake costs money, private data, or something that can't be undone. The others get theirs with their first change. The owner hears that before you start.
- Put lines with the same effect together, and ask each group as a case: "Today, a guest who cancels at eleven pays nothing. Do you want that?" First what the waiting work rests on, then money and private data.

Write down
- The table on the ticket, with the answers in the owner's words, and then the patch. With no HLD yet, that ticket is the record, and the patch points to it.

Stop when
- The owner doesn't know either. That goes under "Open questions" at the end of `src_architecture_design.md`, with what the code does today. A plan that touches it brings the question back. The rest goes on.

Done when
- Every line has the owner's answer or says "unknown". Nothing is in the design only because the code does it.
- The owner has signed the entry off, and it stands in the design docs.
