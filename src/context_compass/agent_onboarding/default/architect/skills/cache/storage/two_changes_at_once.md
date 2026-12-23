# Two changes at once: design version

Purpose
- Say in the design what the second person sees, so that the developer can choose the guard that gives exactly that.

Use it when
- The design says "only one of them gets it", and nothing about the other one.
- A developer asks whether the second one may wait, or reports that the database refuses more often than anybody thought.
- A plan answers a rule that must never break with "it's in a transaction".

What changes for you
- **"In a transaction" is no answer.** At the default level of most databases, two people who both read "free" can both save. Ask which guard refuses the second one.
- **Choose with the owner what the second one sees.** Each answer needs another guard:

| The second one | Fits when | The design also says |
| --- | --- | --- |
| Hears "just gone" at once | There are other seats, times or pieces | What is offered instead |
| Waits a moment, and then gets a yes or a no | The first one is done within a second or two | How long, and what they hear after that |
| Sees what has changed, and decides again | Two people work on the same text or order | Whose words stay on the screen |
| Gets it, and the first change is gone | Only when the owner wants the last word to count | Who is told |

- **Nobody holds a lock while a person thinks.** When somebody needs ten minutes to pay, the design has a reservation with an end. It says how long, and who gives it back.
- **A rule over several things needs one place that all of them go through,** such as "at least one guard stays". Each one changes only their own entry, so a check on that entry sees nothing wrong.
- **A refusal is normal, and the program tries again by itself.** The design says what the person hears when it gives up.
- **Another database keeps the same promise in another way, or not at all.** Write the promise into the design entry, and not the lock. In a plan, look for the database, its level, and a test on that one.
- `subjects/rules_that_must_never_break.md` has the questions for the owner, and how wide a guard has to be.
