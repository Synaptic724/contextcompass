# Git in one folder: coding version

Purpose
- Commit, land and test your own change while others have unfinished work in the same folder.

Use it when
- "The push was refused." Or somebody has pushed a fix that the folder doesn't have.
- "Two of dev_3's files are in my commit." Or dev_3's lines are in your file.
- "A hook stops me", because of a file that isn't yours. Or `index.lock` exists.
- "The owner wants a pull request for every change."
- The clean copy is green, and you can't say whose code it ran.

Don't use it when
- You commit your files by name, and the push goes through. `working/work_in_the_shared_folder.md` is enough.

What it looks like in code

A commit with only your files:

```bash
git add -N labels.py    # only for a new file
git commit -m "Returns keep the discount (#214, dev_2)" -- prices.py labels.py
```

- Each named file goes in whole, as it is on disk. What others have staged stays out. Without names, it takes what anybody has staged, even while your hook runs.
- Name files. A folder takes everybody's changes in it, like `git add -A`.

Everything else goes through a copy, a second working folder:

```bash
git worktree add --detach ../copy-214 main
cd ../copy-214 && git status    # in the copy: change, test, commit
git restore --staged --source=<commit> -- <your files>    # back in the folder
git merge --ff-only --no-overwrite-ignore <commit> && git worktree remove ../copy-214
```

- **Begin each command for the copy with `cd ../copy-214 &&`.** Claude Code goes back to the project folder after every command. Without it, your merge runs there.
- `--ff-only` moves the folder forward to that commit. When a file that has to change has uncommitted changes, it refuses and does nothing. Without `--no-overwrite-ignore`, it would replace an ignored `.env` if the commit has one.
- The `restore` line is for files that you changed in both places. It tells git that the folder has this version already. The files stay as they are, also with another agent's lines in them. When you went on in the copy, put those last lines into them too. Otherwise the next commit takes them out again. Name only your own. Any other would keep its old version and look changed.
- Git doesn't warn you when a commit is only in the copy that you remove. So remove the copy only after the merge went through.
- The copy shares hooks, settings and the stash list, and lacks what git ignores, such as `.env` and the environment.
- Claude Code's own worktrees start from GitHub's branch by default, without your commit.

Rules
- **The shared folder only moves forward, with `--ff-only`.** Other commands reach everybody. `stash` and `--autostash` take all changed files away, and they don't come back by themselves when somebody has typed on. `rebase` and `--amend` give commits new numbers, and the tickets name the old ones. After `switch` or `gh pr checkout`, everybody commits to another branch. A merge with a conflict blocks every commit.
- **Push the commit that you tested:** `git push origin <commit>:main`. A plain push also sends what others committed since.
- **Never force `main`.** On your own branch, name the commit that you expect: `--force-with-lease=<branch>:<commit>`. Otherwise git trusts the last fetch, maybe another agent's, and you overwrite what you have never seen.

Steps

The push was refused
1. Read why. `fetch first` or `non-fast-forward` means that somebody has pushed. A protected branch, a rule or a secret: ask, and don't look for a way around.
2. Run `git fetch origin`. When nothing here waits to be pushed, the `--ff-only` line with `origin/main` is all.
3. Otherwise run `git merge origin/main` in a copy of `main`. Solve conflicts there, run the whole suite, and `git push origin HEAD:main`.
4. Then the `--ff-only` line in the folder. When somebody's changes in a file stop it, that agent takes the new lines in with `git diff HEAD origin/main -- <file> | git apply`. When that refuses, both have changed the same lines. Then the agent writes the new lines in by hand first, or their next commit takes them out again. Then come `restore` and `--ff-only`, both with `origin/main`. When somebody has committed since, go back to 3.
5. No merge commits allowed? Rebase in the copy, and correct the numbers on the tickets. When `git cherry origin/main main` shows no `+`, `git reset --keep origin/main` moves the folder, or refuses. But it overwrites ignored files, such as `.env`, without a word. So run `git diff --name-only HEAD origin/main | git check-ignore --no-index --stdin` first, and save a copy of each file that it names.

Their files are in your commit
1. Don't revert: it takes their work out of the folder too.
2. Last commit, and not pushed: `git reset --soft HEAD~1`, commit again by name, then `git restore --staged -- <their files>`.
3. Otherwise: `git restore --staged --source=<the commit before> -- <their files>`. When `git diff --cached --stat` shows only these, commit without names. Their work is still there, uncommitted. Tell them.

A hook stops you
- It reads the files in the folder, half-done ones too. Commit in a copy, where the same hook sees only your change. `--no-verify` would switch off a check that the owner wanted.
- Some hook managers clear the folder while they check: pre-commit always, lint-staged after a failure (as of December 2026). What another agent saves meanwhile can be lost. Commit only in a copy then, and tell the others.
- A commit by name holds `index.lock` while its hook runs, and nobody else can stage or commit. So slow checks don't belong there.

`index.lock` exists
- Another agent is committing. Wait a few seconds, and try again. Delete the file only when it's minutes old and no git process is running. Otherwise the other commit fails.

Two agents' changes in one file
- The plain way: one of you finishes first. When that can't wait, make your change again in a copy, test and commit it there, and bring it back. `git add -p` waits for a keyboard, and commits a version that nobody has run.

A pull request for every change
1. Nobody commits on `main` in the folder. Otherwise a pull request also holds the commits of others, and after a squash the folder can't move forward.
2. Make the copy with a branch: `git worktree add -b returns-214 ../copy-214 origin/main`. Build there from the start, or copy your files into it.
3. Push with `git push -u origin returns-214`, because git's own hint leads to `main`. Then `gh pr create --head returns-214`. The text says `#214`, without "fixes" or "closes", and nobody links the ticket by hand. Both close it with the merge.
4. After the merge, bring the folder to `origin/main`. Put the number of the merged commit on the ticket: a squash or a rebase makes a new one.
5. When the agents use the owner's login, the owner can't approve: GitHub lets nobody approve their own pull request. Say so before approvals become a rule.

Tests that prove it
- An installation for development points to the shared folder. With that environment, the tests in the copy run the folder's code, and a broken commit is green. Let the top `conftest.py` stop that, unless the tests are meant for an installed package:

```python
from pathlib import Path

import parcel  # your own package
import pytest


def pytest_sessionstart(session: pytest.Session) -> None:
    """Stop when the tests would run the code of another folder."""
    code = Path(parcel.__file__).resolve()
    if not code.is_relative_to(session.config.rootpath.resolve()):
        raise pytest.UsageError(f"These tests would run {code}")
```

- `python -c` proves nothing: it looks into the current folder first, and `pytest` doesn't.
- Give the copy an environment of its own, as `uv run` does, or set `PYTHONPATH` to its source folder.

Done when
- The commit holds only your files, and passed in a copy that ran its own code.
- The folder is at the pushed commit, with everybody's unfinished changes, and your copy is gone.

Then open
- `cache/practices/trunk_based.md`: for a change too big for one landing, or a fix to an older version.
- `cache/practices/ci_cd.md`: when the line or a check is broken.
