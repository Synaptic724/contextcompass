# Turn a plan into a patch

Purpose
- Show what the context docs will say after a change, before there is any code.

Use it when
- The architect has said that the plan fits, or that no design is needed. Also when a pushback, or an answer from the owner, changes an open patch.

Open first
- The plan, and the sections of the context docs that it touches. When another open patch touches the same section, start from what that one says.

Steps
1. Read the sections as they are today. When one isn't true now, put it right first, in a commit of its own. Otherwise the patch mixes a correction with a change.
2. Ask of every statement in those sections: will it still be true afterward? And what is new, that none of them says yet? If they all stay true and nothing is new, write "none needed" and pass it on.
3. For each one that won't, and for what is new, write what it says now, what it will say, and what must hold.
4. Add why, who decided, and what else was considered, in a line each.
5. Add an architecture patch only when a boundary between parts moves. Add a code description only when the flow is hard to follow.
6. Hold it against the design entry.

How small a patch can be
- A change inside one component needs that component's patch and nothing else: what the doc says now, what it will say, what must hold, and why.
- Line numbers, indexes and the graph are brought up to date without a patch.
- When only a part of the plan is held, write the patch for the rest.

Write down
- The patch in `system_docs/patches/active/<patch_id>/`, and its id on the ticket.

Stop when
- The plan is too vague to say what will be true. Or when the patch and the design don't fit together, which is a pushback.

Done when
- The developer can build from it without asking what changes.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
