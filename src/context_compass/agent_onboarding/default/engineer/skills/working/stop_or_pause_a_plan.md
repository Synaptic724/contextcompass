# Stop or pause a plan

Purpose
- Leave the code so that people can go on working, and a stranger can pick it up.

Use it when
- The project manager says that a plan stops or pauses, and you have a piece of it.

Steps
1. Switch the new way off, for new cases first. On the live system, that takes the owner's yes, or a line in `special_instructions/live_system.md`.
2. Finish a change to stored data, or take it back. Otherwise two forms of the same data stay for good (`cache/data/schema_evolution.md`).
3. Commit what is finished and tested. Take half-built code out, or mark it with the ticket and what is missing. Leave nothing uncommitted in the shared folder.
4. Close what you opened for trials: accounts, keys, jobs and made-up data.
5. Run the tests on a clean copy of the last commit. Then do there what a user does.

Write down
- On the ticket: what works and in which commit, what is off, what still costs money, what prevented the rest, and what to check before anybody uses this code again.

Stop when
- Somebody's open case still needs the new way, such as a payment. That part stays on until it's settled. Tell the project manager.

Done when
- What people use works as before, the new way is off, and a change to stored data is finished or taken back.

The same in every working skill
- Take the ticket before you write on it, and read what was added since the last turn.
- Find a document's section through its index, and open only that section.
- When you're done, fill in your part, change the three lines at the top, let go of the ticket, and message the next agent. When you close a ticket, tell the project manager, and name what is left over.
- When something is missing, send it back with the question. Don't fill the gap with a guess.
