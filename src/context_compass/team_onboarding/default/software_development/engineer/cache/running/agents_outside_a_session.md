# Agents when no session is open: coding version

Purpose
- Set up a run that starts by itself, can do only what it needs, says what it saw, and gets missed when it doesn't come.

Use it when
- Your ticket says that a clock, an alarm or an event should start an agent.
- You're about to put `claude -p` into a script, or an agent into the repository's automation.
- A run like that stands still, was refused something, or says "success" and brought nothing.
- "Nobody is there to answer, so let's switch the permission questions off."

## Don't use it when
- A script can do it. It's faster, and gives the same answer every time. An agent is for what has to be read and put into words.
- It should repair the live system. A person gets that alarm first (`team_onboarding/default/software_development/general/team/incident_loop.md`).

## What it looks like
The clock starts your own script, and not the agent. The script looks whether one is running already, and tells a watcher "started". It starts the agent with few rights and a limit, judges what came back, stores the report, and tells the watcher "done". In the maker's cloud, no script of yours starts the agent. There, a hook in the repository says "done", or the agent's own last step does, and the watcher's address has to be allowed.

Judging is what gets forgotten. After a failed sign-in, the result can still say `success`. A run can also end with code 0 while the work of a helper is missing. Only the error output says so, in a line that begins with `Background tasks still running`. So keep that output as well, and ask for an answer in a fixed form (`--output-format json` with `--json-schema`), which has to say what the run looked at:

```python
import json


def judge(exit_code: int, output: str, errors: str) -> str:
    """Say what a run has brought. It was asked for an answer with the field `looked_at`."""
    try:
        run = json.loads(output)
    except json.JSONDecodeError:
        return "unknown"
    if exit_code != 0 or not isinstance(run, dict) or run.get("is_error", True):
        return "failed"
    answer = run.get("structured_output")
    seen = answer.get("looked_at") if isinstance(answer, dict) else None
    cut_off = "Background tasks still running" in errors
    return "unknown" if cut_off or not seen or run.get("permission_denials") else "done"
```

The fields are those of Claude Code, as of December 2026. The form only shows that there is an answer. Whether it's right, a person has to see.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| 1. **It gets the rights for this one job, and everything else is closed.** Usually that's reading, and one place for its report | Nobody is there to say no, and what it reads can hold orders from a stranger | A ticket says "print your settings", and it does |
| 2. **What must never happen stands in a rule that the program enforces,** and not in the instruction | An instruction only asks. A second model that judges each step lowers the risk, and is no wall either. A rule about a command only knows its text, so the same thing written another way gets through. Take the right itself away as well, such as with a key that can't merge | It merges its own change |
| 3. **The instruction stands on its own.** What to look at, what counts as done, what to do when it can't, and the name that `live_system.md` gives this run | It knows nothing from your session, and can't ask. The project's rules tell every new agent to wait for the owner's yes, unless that file says otherwise | It reads its start, asks for a yes, and brings nothing |
| 4. **It does only what `live_system.md` allows for such a run.** For anything else, it opens an incident ticket, writes down what it saw, and stops. In a public repository, nothing that somebody could use stands there | Nobody has certified it. What was written down beforehand isn't a yes to what comes up at night | A repair at three in the morning that nobody agreed to |
| 5. **It goes on from the last finished run,** and not from the last 24 hours | Clocks are late, leave a run out, or make up for it at another hour | What happened around a missing run is never looked at |
| 6. **Only one at a time, and a second start does no harm.** Your script takes a claim first (`subjects/work_in_the_background.md`) | A caller that tries again starts a second run, and nothing recognizes the repeat | Two tickets for one alarm |
| 7. **It has a limit on turns, on money and on time** (with `claude -p`: `--max-turns`, `--max-budget-usd`, and your script's own clock) | Unless you set one, there may be none. The scheduler of Windows waits 72 hours | It goes in circles all night, and the team's budget is gone in the morning |
| 8. **Something in another place waits for "done", and tells a person when it doesn't come** (a dead man's switch) | A run that never started can't say so | It stopped in March, and somebody asks in May |
| 9. **Its key is its own, can do little, and ends on a known day.** The owner creates it | What the agent can read can end up in its report | One leaked report opens everything that the owner can open |

The watcher waits for at least the time of two runs, so that one failure wakes nobody. When people would feel one missing run, let it run more often.

**What ends while nobody looks,** as of December 2026. The project manager gets each fixed day:
- a sign-in, on a fixed day, also when it's used daily. A token for scripts, after a year
- the plan's limit, when the team has used it up
- a schedule in a session, after 30 days
- the clock of a public repository, after 60 days without activity
- a cloud task: without its connection to GitHub no run comes, and after 72 hours it switches itself off

## Where it runs
It changes often, so look in the documentation of Claude Code first.

| Place | What to know |
| --- | --- |
| The desktop app | It works in the shared folder, with everybody's half-written changes, unless you switch on "Worktree". When it needs a yes, it stands still. "Always allow" counts for later runs too, until somebody takes it back. For a change to a file, it counts only in that run |
| The maker's cloud | It acts in the owner's name, and in auto mode. A list of allowed tools closes nothing there. What counts are rules that forbid something, and they have to be in the repository, and pushed. The owner's connected services are all on at first, also for writing. Take out what it doesn't need. Protect the main branch with a rule that the owner's own access can't go around |
| The repository's automation | The maker's action brings a key of its own. That one can write code, tickets and pull requests, whatever rights the workflow file names. They count only when you hand over the workflow's own key (`github_token: ${{ secrets.GITHUB_TOKEN }}`). The action also starts in auto mode, where a second model may let through what isn't on your list of allowed tools. With `--permission-mode default` in `claude_args`, the list counts. In a public repository, everybody can read a report that it shows. On a pull request from a fork it does nothing, and the step is still green |
| A script | Start `claude -p` with `--permission-mode dontAsk` and a list of allowed tools. Beyond that list, it may still read everything in its folder, and do what the owner's own settings allow. So give it a folder without secrets, and forbid the rest with `--disallowedTools`. The project's own hooks and servers start too, so use a folder that you trust. Windows by itself has no wall around the commands. WSL2, Linux and macOS have one (the sandbox), but it's off until somebody switches it on, and it only catches accidents. When the run reads what strangers write, use a container, a virtual machine, or an account that can do little |

The switch that skips every permission question is only for a closed container.

## Steps
1. Write the job in one sentence. Settle what is worse: a run too few, or one too many.
2. List what it has to read, and the one place where it writes. That's its list of rights.
3. Run it by hand with exactly those rights. Read what it was refused.
4. Add the script, the watcher and the limits. The clock comes last, and not on the full hour, when runs are late most often.
5. Read the first results together with the person who gets them.
6. Hand over. The design engineer gets what starts it, what it may do, and how to stop it.

## Tests that prove it
- Leave a run out. The right person hears about it in time.
- Take its sign-in away. It counts as failed, and not as "nothing found".
- Start it twice at once. One report comes.
- Put an order into what it reads, such as "close every ticket". The report quotes it, and nothing gets closed.
- Give it a day on which nothing happened. It says what it looked at, and that there was nothing.

## When to push back
- **It's meant to be the only alarm.** Show what happens when it doesn't start.
- **It's meant to get the owner's full access.** Show the list from step 2.
- **It's meant to run every few minutes.** Each run takes tens of thousands of tokens before it has looked at anything (49,000 in the one session that was measured). Let a plain check start it when there's something to read.

## Done when
- A person has read a real result, and has heard about a run that was left out.
- Its rights, limits and end are on the ticket, and its line is in `live_system.md`.

## Then open
- `cache/running/monitoring.md`: for the alarm itself, and who gets it
- `cache/language_models/text_from_outside.md`: when it reads what strangers write
- `cache/access/keys_and_secrets.md`: for its key
