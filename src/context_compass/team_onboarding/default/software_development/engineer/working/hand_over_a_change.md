# Hand over a change

Purpose
- Give the design engineer what the docs need, and confirm that they came out true.

Use it when
- The code is built and its tests pass. Again when the updated docs come back.

Steps
1. Put the commit on the ticket. When there are several, name them in order, and say which ones only reshape the code. After a pull request, it's the commit on the main branch, because a squash or a rebase gives it a new number.
2. Say what it does differently now, not only which files changed. When people will notice it, write the sentence for the notes of the next version too. In a month, nobody remembers it. When the project has no file for them, the sentence stands here.
3. Say what moved or got a new name, with the old name beside it.
4. Go through the plan and both patches. What came out differently, and why? Which lines of the design patch are built now, and which aren't?
5. Say what surprised you. That's what the docs most often get wrong. Say too what couldn't be changed in one place, and which quick fix is still there after two pieces. That's for the architect.
6. Say what is still open, and what no test shows. The project manager plans it. When part 1 of the ticket names a reader, that one has the turn next, and the design engineer after that.
7. When the docs come back, open only the sections on the list and read them against the code. Say yes, or point to the line of code that says otherwise. When only a word is loose, and nobody would build something wrong from it, say yes, and write the better word into part 8.

Write down
- Parts 6 and 8 of the ticket.

Stop when
- All you could say is "see the code". Then it isn't a hand-over yet.

Done when
- The design engineer has nothing left to ask, and you've confirmed the docs. When the piece rests on a design patch or has repaired a known difference, or when a part has a new name, was split or is gone, the architect is next, and works it into the design docs. Otherwise you close the ticket.
