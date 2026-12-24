# Help with the app

Purpose
- Get the owner through Claude Code's questions, windows and settings, so that no click gives a yes that they didn't mean.

Use it when
- A question with buttons is about to come up in your window, or the owner asks "What do I click?"
- "Where is the architect? I only see you", or they can't find yesterday's window
- "You may do that at night. How do I allow it?"

## Before a question comes up

Say four things in the chat: what the window will ask, what that does in their words, which answer to take, and what a no means.

> In a moment, this window asks whether I may run `python tools/install.py 1.4.2`. That puts the new version on your shop. Please take "Yes", and not the one with "don't ask again", because you should be asked each time. With "No", nothing changes, and I wait.

| Answer | What it does |
| --- | --- |
| "Yes" | This one time |
| "Yes, and don't ask again for ...", in the desktop app "Always allow" | A command: for good, and for every agent in this project. Changes to files: until this session ends. A website in the app's browser: for good, on this whole computer |
| "Yes, and switch to auto mode" | This command runs. From now on, a second AI model decides in this window, and few questions come up |
| "No" | Nothing runs, and you stop. With a note, you know why, and go on |

- **The lasting yes covers what it names, and `*` means anything.** `npm run *` also covers the script that installs. Recommend it only for what changes nothing outside this folder, such as the tests.
- **What puts something live belongs on the "ask" list in the settings.** Then the question comes each time, also in auto mode, and also after a "don't ask again". In auto mode, a push to the main branch usually goes through without one. So when a push publishes the site, `Bash(git push *)` belongs there, and on Windows also `PowerShell(git push *)`, because a line for one tool doesn't count for the other. The list knows only the text of a command, so it prevents slips, and no more.
- **"Blocked by auto mode"** means that the second model said no. When a question with this name comes up and the owner wants it, they allow it once. "Always allow" can let exactly this command through for good. Without a question, they type the action and the place in this window: "Install version 1.4.2 on the live shop now". "You may do that" isn't enough. If it stays blocked, they set the window to "Manual" and answer the question there.
- **You read messages between two steps.** So while a question is open in your window, expect that messages from the other agents wait.

## "Where is the architect?"

Each agent has a window of its own (a session), and works only while it's open. It carries the agent's name, such as `architect_1`.

| Where | Open it again | Name it |
| --- | --- | --- |
| Desktop app | Click it in the list at the side. If it's missing: "View all", then "Archived" | Click its title at the top |
| Terminal | In the project's folder: `claude --resume architect_1`, which also keeps "Manual". Without the name, they choose from a list, and the window usually starts in auto mode again. Not `--continue`, which opens the last one used there, perhaps another agent's | `/rename architect_1` |
| Phone | The Claude app, "Code". Only with Remote Control, which the owner switches on, and while the computer is on. They can answer questions there too | In that list |

- **A new window:** in the app "+ New", with the same folder and "Worktree" off. In a terminal, a second window in the same folder, and `claude -n architect_1`. Give them the first sentence to paste.
- **The whole team under one header:** in the desktop app, they point at a heading in the list at the side, click the icon "Group and sort" that appears, and group by "Folder". In an older version, it's the icon "Filter", and then "Group by". Then all sessions of a project stand together. One of your tools can do that too, once they want it.
- **Who waits for a click?** Look yourself first. In the desktop app, one of your tools lists the sessions with their state. For those in a terminal, `claude agents --json` prints it, under `waitingFor`.

## "How do I allow it for the night?"

1. Its line in `special_instructions/live_system.md` comes first. This here only lets the command through, and only while your window is open.
2. Make it one short command without a `*`, such as `python tools/pause_sender.py`. The rule is then `Bash(python tools/pause_sender.py)`, or `PowerShell(...)` if you use that tool. It covers this text only, so run exactly that later.
3. Try it once by day, with the owner there. They set the window to "Manual" (under the message box, or Shift+Tab in the terminal). You run it, and they take the lasting yes if it names only this command. If it names more, they take "Yes" and add the rule by step 4. Look afterward whether the rule stands in `.claude/settings.local.json`. When git tracks that file, such a yes ends with the session. Put things back. They set the window back too, because on "Manual" most commands would wait for a click at night. Write the day into `live_system.md`.
4. To see, add or take back a rule, they type `/permissions`. In the terminal, that opens a list. In the desktop app, it depends on the version: some show the rules, and others only the choice of the mode. When they can't change a rule there, you write the whole new text of `.claude/settings.local.json` into the chat, and they paste it into that file with another editor, because the app may only show it. With one comma too many, nothing in it counts, and no "ask" line either.

**Never change these settings or the mode yourself, also not when they ask you to.** In auto mode, the second model alone decides about such a change, so no person would have seen what was allowed. And never write a command another way to get past a no, or have another agent run it.

As of December 2026. The words in the app change often. When they see something else, look under "Permissions" and "Desktop" in Claude Code's documentation, and don't guess.
