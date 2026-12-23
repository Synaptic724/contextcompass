# Recover a design

Purpose
- Work out what existing code promises, and let the owner say which of it was meant.

Use it when
- Work is about to touch a part that has no design, and `design.required_before_code` asks for one. Also when the owner wants one.

Open first
- The ticket. It has what the developer wrote about the part: what it does, what its callers count on, and what happens when something fails. It also has the design engineer's list of everything that changes its data.
- `cache/describing/which_one_fits_an_unknown_structure.md` when nobody has named the structure, or only a folder's name suggests one. A developer or the design engineer looks into the code.

Steps
1. List what the part seems to promise, from what stands on the ticket: who uses it, what its tests check, what it does when it fails, and what else changes its data. One line each, with the proof.
2. Mark every line "recovered". None of it is a design yet.
3. Where something looks odd, ask a developer what it really does. For each line with "never" or "always", have the developer count how many of today's records break it.
4. Ask the owner about each line: was this meant, or is it an accident? What is it for? For an accident: fix it, or leave it? Start with the lines that the waiting work depends on.
5. Write the entry (`working/write_a_design_entry.md`) from the lines that were meant. List the accidents as known differences. Add what the waiting ticket wants, marked "not built yet".
6. Read "Promises" and "Always holds" to the owner. What they said and what you wrote can be two different rules.

Write down
- The table on the ticket, with the answers in the owner's words, and then the entry. With no HLD yet, that ticket is the record, and the entry points to it.

Stop when
- The owner doesn't know either. That line stays open in the entry, and the rest goes on.

Done when
- Every line has the owner's answer or says "unknown". Nothing is in the design only because the code does it.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
