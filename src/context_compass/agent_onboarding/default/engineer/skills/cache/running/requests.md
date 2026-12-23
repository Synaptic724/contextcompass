# Requests: coding version

Purpose
- Build or carry out a request so that it happens once, for the right person, and changes nothing else.

Use it when
- You build a button, a form or a script for something that people keep asking for
- The project manager hands you a request on the live system

What changes for you
- **Do it the way "Running It" says** (`src_architecture.md`). When it isn't there, ask the project manager. On the live system, it also takes the owner's yes, or a line in `special_instructions/live_system.md` that covers it.
- **Never do it twice by accident.** Give each request a key when it's first recorded, and keep the finished keys with their results. The same key again gets the first result. People press twice, and a timeout doesn't say whether it happened. So look at the result before you try again. `cache/failure/idempotency_keys.md` has the code.
- **One request never becomes the way in for another one.** Sending again goes only to the address on file. When the message names another one, send nothing, and say which request they need. Otherwise "send it again" changes who gets the mail.
- **Check the right at every action, and not only at the sign-in.** Somebody who has left may still have a password that works. How to build it: `cache/access/roles_and_rights.md`.
- **Never ask for a password, a sign-in code or a card number.** Whoever reads you a code may have stolen it. Somebody who can't get in gets a link that works once, at the address on file, and sets the password alone. How to build it: `cache/access/logins_and_sessions.md`.
- **Run it with only the rights that this request needs,** so that a slip can't reach anything else. Never use an account that several people share.
- **Test what must not change.** Pressed twice: one mail. Another address: refused, and nothing sent. Somebody who has left: refused.
- **Record how it ended,** with its key: done, declined, or passed on. No names, and no codes.
