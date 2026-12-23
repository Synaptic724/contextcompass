# Failure patterns: docs version

Purpose
- Write down what the code does when something fails, so that nobody relies on a protection that isn't there.

Use it when
- The ticket or a design entry names a skill from `cache/failure/`, such as `idempotency_keys`, `transactional_outbox` or `orchestrated_sagas`.
- The code has a `processed` column, or a loop that works through waiting rows.

What to write down, and what shows that the code has left it

| Pattern | Write down | The code has left it when |
| --- | --- | --- |
| Retries | Which failures are tried again, until when, and what happens to the work then | A clear no is tried again. The tries run out in an ordinary outage, so good work is set aside |
| Keys | What each one stands for: a message, or a deed such as one refund. Where it's saved, who checks it, for which caller, and when that side forgets it | Each try makes a new key. The check and the effect aren't saved together. Two messages about one payment count twice |
| Outbox | What is owed, the row that says so, and the change it's saved with. Who passes it on, in which order, and how the receiver spots a repeat | The message goes out next to the commit, and no row says that it's owed |
| Sagas | For each step: who saves it, the state that it ends in, what moves that one on and by when, and what makes up for it | The compensation sits in an `except`, and a crash loses it. It restores an old number, over what others did since |
| Breakers | What each one guards, when it tries again, and what becomes of the work that it turns away | Accepted work is dropped while it's open |
| Set-aside messages | Each place, what lands there and why, who gets the alarm, and when one may go back: the cause is fixed, it's still of use, and being late does no harm | Nobody reads it. A handler swallows the failure, or only logs it |

- **For limits alone,** `subjects/compare_code_with_a_design.md` is enough.
- **No answer means unknown.** Write down what the code saves then, and who finds out. A lost reply that counts as a no is a break.
- **A key protects only the side that checks it.** Write "our side only" until the supplier's documents or a test show more.
- **Several states in between** need a table: `cache/describing/state_machines.md`.
- **In a patch,** say what happens to work already waiting in the old form.
- **"Running It" gets** each alarm with its first steps, and the age of the oldest work still owed. A short queue can hide a stuck one. Sending something again changes the live system, so say whose yes it needs.
