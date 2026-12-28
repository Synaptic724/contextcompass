# A customer's security questions: coding version

Purpose
- Find the proof for an answer that a customer gets, and never pass on a yes that isn't true.

Use it when
- The project manager asks for a customer: "Are the backups encrypted? Does everybody sign in with a second factor?"
- Your change touches something that a customer has an answer about, such as where data is kept or who gets in.

What changes for you
- **Every answer is a promise, and only the owner gives it.** You find out what is true.
- **A yes needs a proof with a day on it.** Read the setting that is in effect on the live system, as far as `live_system.md` lets you look, and change nothing. The code, the docs and your memory only show what should be.
- **Answer what is true today.** What is planned, nearly done or half there is a no, and the text says how far it is.
- Give back four things: one sentence, what you looked at, the day and the version, and what it doesn't cover.
- With "all", "always" and "every", look for the exception: an old backup, an export, a test copy with real data, the account of a job, a log.
- "I don't know, and this would show it" is a good answer. A sentence that only sounds right is the worst one.
- When you find a weakness, tell the project manager and the owner directly. It never stands on a ticket that strangers can read. Say what was true when you looked, and repair it afterward, with the steps in `cache/practices/secure_development.md`.
- Leave out keys, addresses and account names.
- Where you can, let a check read that setting from now on. Then somebody hears of it when the answer stops being true.
