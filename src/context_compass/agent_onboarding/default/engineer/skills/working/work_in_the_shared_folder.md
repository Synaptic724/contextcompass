# Work in the shared folder

Purpose
- Build next to other agents without touching or testing their unfinished work.

Use it when
- You're about to change the first file, and again before you commit.

Steps
1. See what is uncommitted, and whose it is. The open tickets list the files.
2. When the ticket says that another agent's unfinished changes go with it, save a copy of them outside the folder first. Then keep or drop each one, and write down which.
3. Change only the files on your ticket. If you need another one, look for a clash first, add it to the plan, and tell the architect.
4. Don't run anything that touches everybody's files, such as a stash, a reset or a formatter on the whole folder.
5. Run your tests, and note what else was in the folder at the time. If somebody else's unfinished change breaks them, say so on the ticket. Don't fix it.
6. Commit your own files, by name.
7. Run your tests again on a clean copy of that commit. In the shared folder, a green run also counts everybody's unfinished work.
8. Your change has landed when it's pushed. Whether you may push, merge or release is in the owner's own rules.

Write down
- Part 5 of the ticket.

Stop when
- One of your files has changes that you didn't make, and the ticket doesn't give them to you. Ask whoever made them. When nobody answers, ask the project manager.

Done when
- Your commit holds your change and nothing else, and passes by itself.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
