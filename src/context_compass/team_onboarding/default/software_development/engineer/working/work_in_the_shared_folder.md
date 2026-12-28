# Work in the shared folder

Purpose
- Build next to other agents without touching or testing their unfinished work.

Use it when
- You're about to change the first file, and again before you commit.

Steps
1. See what is uncommitted, and whose it is. The open tickets list the files.
2. Note the commit that you start from, and run the tests that reach your part on a clean copy of it (step 11 says how). What is red there was red before you. Tell the project manager, and don't repair it on the side.
3. When the ticket says that another agent's unfinished changes go with it, save a copy of them outside the folder first. Then keep or drop each one, and write down which.
4. Change only the files on your ticket. If you need another one, look for a clash first, add it to the plan, and tell the architect.
5. Don't run anything that touches everybody's files, such as a stash, a reset, a revert or a formatter on the whole folder. The only exceptions are the two resets in `cache/practices/git_in_one_folder.md`, each in its case. The tool that you're building can do that too. Try it on a copy outside the folder.
6. The folder is on one branch, for everybody. Don't switch it, and don't pull or rebase in it. When a push is refused, a hook stops you, somebody has pushed a fix, or the owner wants a pull request, open `cache/practices/git_in_one_folder.md`.
7. While you build, run the tests that reach what you change, and note what else was in the folder at the time. If somebody else's unfinished change breaks them, say so on the ticket. Don't fix it. When a test turns red that has nothing to do with your change, see whether another agent's tests are running right now. Then wait, and run yours again. How two runs stay apart is rule 8 in `cache/practices/a_place_to_try_it.md`.
8. Read your whole change, line by line, before you commit it. Each line belongs to something in the plan. Take out what only helped you: files from trying, output for yourself, a guard against something that can't happen, a comment that tells what the code did before.
9. Commit your own files by name, with `git commit -m "<message>" -- <files>`, and never with "add all". A new file needs `git add -N <file>` first. The message says what is different now and why. Its first line ends with the ticket and your name, as in "(#214, dev_2)", because all agents commit under the same Git name. Put no word such as "fixes" or "closes" in front of the number: GitHub would close the ticket with the push, before the docs are done.
10. Does a tool make a file from all the others, such as an index or a list of hashes? Make it new in a clean copy of your commit, copy it back, and commit it too. When somebody else was faster, make it again. Don't merge it by hand.
11. Run the whole suite once, on a clean copy of your last commit: `git worktree add --detach ../copy-214 <commit>`, and afterward `git worktree remove ../copy-214`. Keep it next to the project's folder. In a deep one, such as the folder for temporary files, git on Windows stops with `Filename too long`. When the copy has to be there, take only what the tests need: `git archive -o <file>.tar <commit> <code> <tests>`, and unpack that with `tar -xf` from the folder in which it lies. In Git Bash, `tar` takes a path that begins with `C:` for another computer. Make sure that the tests run the copy's own code, because an installation for development points to the shared folder. There, a green run also counts everybody's unfinished work.
12. Your change has landed when it's pushed. Push the commit that you tested, and not the branch: `git push origin <commit>:main`. Whether you may push, merge or release is in the owner's own rules.

Write down
- Part 5 of the ticket.

Stop when
- One of your files has changes that you didn't make, and the ticket doesn't give them to you. Ask whoever made them. When nobody answers, ask the project manager.

Done when
- Your commit holds your change and nothing else, and passes by itself.
