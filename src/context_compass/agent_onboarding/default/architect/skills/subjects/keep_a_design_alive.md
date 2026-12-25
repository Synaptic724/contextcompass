# Keep a design alive: design version

Purpose
- Notice when a reason in the design is gone, before others keep building on it.

Use it when
- A "Revisit if" has come true, or somebody asks whether the design is still right.
- An incident is over, a release is out, or a plan is finished.
- A supplier, a law or a contract has changed something.
- Somebody new answers for the software, or nobody answers for a part any more.
- An exception has reached its day.
- A large change is coming to a part that nobody has looked at for a long time.

Don't use it when
- Something is still doing harm. Then `team/incident_loop.md` comes first.
- The code has left a design whose reasons still hold. That's `cache/judging/conformance.md`.
- You already know what has to change. That's `subjects/changing_what_exists.md`.

Ask first
- What has changed since we agreed on this: what the software is for, how much it's used, who supplies what?
- Who can agree to a change in each part today?

Rules
- **A decision governs until a new one replaces it, even when its reason is gone.** So whoever notices that says so, and you look soon. If each agent decides for itself which rules still count, nobody can rely on any of them.
- **"No change" gets a note with a day.** Without it, the next one has to wonder whether anybody looked.
- **Look when something happens, and read it all through with each new main version, or once a year.** Events miss what grows a little every month. A schedule alone turns into a ritual, and everything gets "still valid".
- **"Fine" and "accepted for now" rest on something.** Write down what that is, and what reopens it. Without that, it's forgotten, and not decided.
- **An exception has an end.** It names the rule, the one thing that's allowed, the reason, who agreed, what watches over it meanwhile, and its day. On that day, somebody decides again: the owner about a promise, you about how it's built. What was done under it doesn't go away with it.
- **Only its owner changes a goal, and the earlier version stays.** What was measured under the old number is judged by the old number.

Steps
1. Look at what rests on the thing that happened:

| What happened | Look at |
| --- | --- |
| An incident | Did the design promise this? If so, did the code fail, the design, or both? If not, a goal is missing |
| A release | Decisions that took effect with it, exceptions that should have ended with it, and guesses that are measured now |
| A supplier or another outside system changed | Every decision, goal and exception that names it |
| Somebody new answers for it | Which goals count now, in which order, and which risks the one before had accepted |
| A finished plan | Decisions still "proposed", checks that say "no test yet", patches still in `active/`, and what was left for later |
| A law or a contract changed | `cache/risk/outside_rules.md` |
| Nothing, for a long time | What grows slowly, such as load and data. Also parts that nobody answers for |

2. Take each reason by itself, and hold it against today. Ask "is this still true?", and not "is this still good?".
3. Sort what you found:

| What you found | What it becomes |
| --- | --- |
| The choice still fits | A dated note under the decision, with what has changed around it. Its text and its own day stay |
| A reason is gone, and the choice doesn't fit any more | A design change, with a new decision that replaces the old one |
| There is a new question, and the old rule still holds | A new decision. It says that the old one still counts |
| A goal was a guess, and the numbers say something else | Its owner decides on a new number |
| The design promised nothing about it | A new goal, agreed with the owner |
| An exception is past its day | Repair it, give it a new day, or change the design |
| A check was promised and never built | It gets built, or it says "no test yet", with the ticket for it |
| Nobody answers for a part | The owner names somebody. Until then, nobody can agree to a change in it |
| A goal or a section is about something that's gone | Retire it, with the reason |

When the HLD gets long
- Ask of each section who needs it, and what they would decide wrongly without it. When nobody can say, it goes. The version history keeps it.
- What only one part needs moves to its SDD. Decisions move to `decisions/`, and one line for each stays.
- A promise moves word for word. The lines "Details" and "Why" in the entries move with it, in the same commit.
- The first page changes only with the owner.

What to write in the design
- A "Revisit if" that somebody can notice: an event, a number or a day. "If things change" helps nobody.
- Beside each goal, who set it. An agent may propose a number, and never set one.
- After a look, the note: what set it off, which reasons you checked, who looked, and what came out.
- Tell the project manager every day and event that somebody has to watch for. They go on the calendar of the service ticket.

What to look for in a plan
- It builds on a decision whose "Revisit if" has come true. Look first, then check the plan.
- It copies an exception, or widens it.
- It loosens a check to get past it, instead of asking for a design change.

Watch for
- "Still valid" on every line, all on the same day. Nobody held the reasons against today.
- An exception without a day.
- A design that was edited in the same change as the code that it describes.
- Detail that every release makes wrong. Take it out. The context docs have it.

Example

A shop decided to count its stock once a night: "Revisit if we sell in a second place." In May, a second shop opens. The nightly count rested on "nobody sells the same item in two places". That's gone, so decision 14 replaces it. The decision for one program and one database had the same line, and its reasons hold:

```text
2026-05-04: The architect and the owner looked at this because of the second
shop. Still one team. Orders are up by a third, and that's still few. One
database keeps the stock right in both shops. No change.
```

Done when
- Each "Revisit if" that has come true has a note or a new decision behind it.
- No exception is past its day, and each part has somebody who can agree to a change.

Then open
- `subjects/record_a_decision.md` for the note, or to replace a decision
- `subjects/changing_what_exists.md` when it leads to a change
- `cache/judging/quality_scenarios.md` when a goal has to change
- `cache/principles/take_structure_out.md` when something was built for a reason that's gone
