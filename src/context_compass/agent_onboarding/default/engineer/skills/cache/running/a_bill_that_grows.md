# A bill that grows: coding version

Purpose
- Find what costs the money, stop the worst of it without breaking what people use, and build a limit that really holds.

Use it when
- Your ticket says: the bill has doubled, find out why.
- A job repeated itself all night, and each round called a paid service.
- You build something that pays for every call, such as text messages or a language model, and nothing would stop it.
- "We've set a budget of 50 dollars", and nobody knows whether it stops anything.

Don't use it when
- One call or one run of a model should cost less: `cache/language_models/a_language_model_inside.md`.
- The other side says that you're too fast: `cache/failure/rate_limiting.md`.
- Something runs that nobody here has started. Somebody may have your key: `cache/incidents/security_incident.md`.

Find it
1. Ask how fast it grows before you ask why. When it grows by the hour, stop it first, with the steps below.
2. Go down in this order: the day on which it changed, the service, the kind of use, the single thing. A whole month hides the day.
3. Look at the amount before credits. A free credit that is used up looks like more use.
4. Is it more use, or another price for the same use? A machine of another size shows up as one line that ends and one that begins.
5. Put next to that day what happened then: a release, a setting, a test that nobody stopped, a version that lost its support.
6. If nobody can tell whose it is, label what runs. A label counts from the day on which it's there, so it helps you the next time.
7. Say how old the figures are. The newest ones can be a day behind. And when a program asks for them, each question can cost money too.

What usually grows

| What | How it looks | What gets forgotten |
| --- | --- | --- |
| Files, backups, snapshots | A little more each month | When old versions are kept, each one is billed as a whole file, and a rule that deletes old files doesn't reach them. Uploads that broke off cost too |
| Logs | Follow the traffic, or jump with a release that writes more | Some services keep them forever until somebody sets an end |
| Traffic | A line of its own, for each gigabyte | Between two zones of one region, both sides can pay. A gateway (NAT) adds its price even on the way to the provider's own storage |
| Machines | The same every hour, also at night | A stopped one still costs its disks and addresses. At Azure, one that was shut down from the inside costs in full. A stopped database at Amazon starts again after seven days |
| A loop | A jump, without more users | The provider stops some loops by itself, but only through some of its services |
| A language model | Each task costs more, and there aren't more tasks | Every turn sends the whole conversation again. Twice the turns cost about four times as much. A cache makes the old part cheaper, and doesn't take it away |

What you may switch off
- **Stopping something to save money changes the live system.** It takes the owner's yes, or a line in `special_instructions/live_system.md` that covers it. Deleting takes a yes of its own. Tell the owner four things: what it costs in an hour, what stops and for whom, how it comes back, and what is lost.
- In the test place, stop what belongs to your ticket. Ask the project manager about the rest, because somebody may be using it.

| Step | How it comes back |
| --- | --- |
| Pause the caller: its switch, its schedule, or its number of copies set to zero | At once. So take this one first |
| Stop a machine | It starts again, but what lay on the disk inside it can be gone. If a group or another service has started it, that one brings it back. Stop it there |
| Delete, or set an end for old logs and files | It doesn't. The owner says what may go. One snapshot less may even save nothing, because later ones need its data |
| Take away the way to pay | Everything in the account stops, and some of it may be gone for good. Never use it as a brake |

A limit that holds

```python
import sqlite3

def reserve(db: sqlite3.Connection, day: str, cents: int, limit: int) -> bool:
    """Take the most that this call can cost. On False, don't make the call."""
    with db:
        db.execute("INSERT OR IGNORE INTO spent (day, cents) VALUES (?, 0)", (day,))
        taken = db.execute(
            "UPDATE spent SET cents = cents + ? WHERE day = ? AND cents + ? <= ?",
            (cents, day, cents, limit),
        )
    return taken.rowcount == 1
```

- **Count yourself, and before the call.** Every limit at a provider comes late, and most budgets only send a mail.
- **Reserve the most that it can cost, and correct it with the real amount.** When no answer comes, keep the reservation. It may have cost something.
- **One statement checks and takes.** When you ask first and take afterward, two workers both get the last cent.
- **Everything that pays goes through it:** repeats, night jobs and tests as well. What goes around it, nobody counts.
- **Each customer has a limit too.** Otherwise one loop uses up the day for all of them.
- **A limit that stops is an outage that somebody planned.** So the design says what people see then.
- **Set the provider's own limit above yours, as a second net.** Ask of each limit: does it stop or only tell, how late, what goes on running, and who else stops with it? As of December 2026, OpenAI and Claude have limits that stop, and Google and AWS have them for a few services. At OpenAI, a project's limit only warns until somebody switches it to stop. Look at the provider's page about limits, because this changes.
- **Read why you were refused.** "The money is used up" can come with the same number as "too fast" (429). Then trying again changes nothing until the next month begins, or somebody raises the limit.
- **An amount that stands in a model's instructions is advice, and not a limit.** Nothing stops when the model goes past it.

Tests that prove it
- 40 callers at once, with money for ten: ten get through, and the sum is right.
- With the limit reached, people see what the design says, and the paid service gets no more calls.
- In a test account, set the provider's limit to a small amount and reach it. Write down how late it came, and what ran on.

What a break looks like
- Your count says 10 dollars, and the bill says 40. Something goes around it.
- It was stopped, and an hour later it's back.

When to push back
- **The ticket asks for an alarm, and the amount must never be passed.** Work out what a loop spends in the hours before the alarm can come.
- **The design doesn't say what happens when the money is used up.** Show the page as people would see it.

Done when
- You can name the day, the line on the bill and the cause, and the next day's figures show that it's over.
- Somebody has seen the limit stop once.

Then open
- `cache/failure/retries.md`: who repeats, and how often.
- `cache/storage/two_changes_at_once.md`: when several workers take from one amount.
- `cache/running/monitoring.md`: an alarm on the number of calls, which comes long before the bill.
- `cache/running/switch_off.md`: to take something out for good.
- `cache/running/what_runs_out.md`: a trial or a version has ended, and that's why it costs.
