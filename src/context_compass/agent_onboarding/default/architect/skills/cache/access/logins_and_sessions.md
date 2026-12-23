# Logins and sessions: design version

Purpose
- Settle who may have an account, how somebody gets back in, how long a session lasts, and what a stolen one can do.

Use it when
- The way to sign in is chosen, and nobody has said how an account begins and ends.
- The owner asks "What if somebody forgets the password?" or "How long do they stay logged in?"
- Somebody wants "remember me", "sign out everywhere", or staff who can let a customer back in.
- A second way to sign in comes beside the first one.

Don't use it when
- It's still open how people sign in. That's `cache/access/which_one_fits_signing_in.md`.
- The question is what somebody may do inside. That's `cache/access/roles_and_rights.md`.
- The login is there, and the change adds no way in, no longer session, and nothing that a stranger could misuse.

Ask first
- Who may have an account: anybody, people who get an invitation, or the staff of a company? Who ends it, and how soon?
- What is the worst that a stranger could do with one account in an hour? That decides how strong the proof has to be, and what asks for it again.
- Somebody has lost the phone and the mail account. Who decides that it's really them, and by what? If nobody can, the account stays closed. The owner decides that now, and not with a customer on the phone.
- Where do people sit? A shared computer at a counter needs a short session. Somebody's own phone can carry a long one.
- Do two people share an account? Then nobody can say who did it, and one of them can't be locked out alone.

What it costs
- Every further way in has to be guarded as well as the first one, for good.
- Short sessions cost people time. When it annoys them, they look for ways around it.
- Somebody has to help those who can't get in, and has to tell a customer from a caller with a good story. Criminals practice exactly that call.

How it shapes the parts
- **One part owns the accounts, the ways in and the sessions.** The others get your own number for the person, and when and how strongly that person signed in. They never see a password, a token, or the provider's name for somebody.
- **A person and the ways in are two things.** One person can have a password, two passkeys and a company account. Each is added and taken away by itself.
- **The account ends, and the history stays.** Old orders keep the person's number.
- **A provider proves who it is. What that person may do stays yours.**
- **The domain on which people sign in is chosen for years.** Passkeys belong to it. After a move, everybody has to register again, unless the old domain stays yours and names the new one.
- **A page with a server of your own on the same domain needs only a cookie session.** Tokens for other services stay on that server, and never reach the browser.

Rules
- **A person is a number of your own, and never a mail address.** Addresses change hands. A provider's person is the provider's name plus its number for them (`iss` and `sub`).
- **Every way back in is a way in.** A login is as strong as the weakest one: the reset mail, the call to the office, the old app.
- **An address counts only once it's proven.** Until then, the account can do nothing. Otherwise a stranger opens one in somebody's name, waits until the right person takes it over, and is still inside.
- **Two accounts are joined only by somebody who can open both.** The same mail address isn't enough, because not every provider has checked it.
- **A session ends on the server.** It has two limits: after a pause, and at the latest. Closing the browser is neither, and a deleted cookie doesn't end a copy.
- **A change to a way in needs a fresh sign-in, and the old address hears of it.** Otherwise five minutes at an open computer are enough to take the account. The message says how to object.
- **Nobody learns from an answer who has an account.** That list tells a stranger where to guess. Weigh it where a plain "you have no account here" would help people more, and nobody would be harmed by it.
- **When an account ends, its sessions and its keys end with it.** Closing it only stops the next sign-in.
- **Guesses get slower, and another way in stays open meanwhile.** With a hard lock, any stranger can shut a customer out.

How long a session lasts

| What is behind the account | At the latest | After a pause of |
| --- | --- | --- |
| Only the person's own small things | 30 days | No limit needed |
| Personal data, or money | 24 hours | 1 hour |
| All customers, all payments, other people's rights | 12 hours | 15 minutes |

These are the upper limits of NIST SP 800-63B-4 for its three levels. Which account belongs in which row is your decision with the owner. When a session goes beyond them, the reason stands next to it.

**What a stolen session can't do.** A thief who copies the cookie is signed in as that person. So list the actions that ask for a fresh sign-in: a new mail address, a new password or passkey, paying money out, exporting everything, giving out rights. Then the thief can look around, and can't take the account over.

Steps
1. Draw the life of an account: opened or invited, address proven, in use, locked out, closed. At each step: who causes it, and what ends with it?
2. List every way in, also those that nobody calls a login: the reset, the support desk, the app, an import, a link in a mail, a key for a program. For each one: what does it prove?
3. Put each group of people in a row of the table.
4. List the actions that ask again.
5. Walk four people through it. One forgot the password. One lost the phone. One had a mail address that belongs to a stranger now. One left on Friday.
6. Say what gets recorded: sign-ins, refusals, and every change to a way in. Never a password, a code or a session value.

What to write in the design
- **HLD:** who may have an account, the ways in, who ends an account, and what people do while the provider is down.
- **SDD:** the life of an account, the table with the lengths, the actions that ask again, and what staff may do.
- **Design entry:** the promises, each with a check that somebody else can repeat.

What to look for in a plan
- The password hash, the sessions and the check of a provider's answer come from the framework or a library.
- It finds an account by the provider's name and number, and never by the mail address.
- A reset ends the other sessions, cancels a change of address that is waiting, and leaves the second proof on.
- Both limits are checked on the server.
- The tests try an old session value, a used link, an answer that was meant for another app, and an account that is closed.
- The page for the support staff is in it too. They may start a reset. They never set a password, or learn one.

Watch for
- **"The directory takes care of that."** It stops new sign-ins. A session in your system goes on until you end it.
- **A strong door with a weak one beside it,** such as passkeys for everybody, and a mail that replaces the passkey.
- **"They have a company address, so they're staff."** The provider has a value of its own that names the company. Check that one, and ask who else has it. At Microsoft, the company's guests have it too.
- **A login that is borrowed from another system.** When that one is down, does everything stand still?
- **More than this can be required,** such as for payments or health data. What a law asks for isn't covered here. Ask the owner.

Example

A music school lets parents book lessons and see their invoices.
- Too thin: "Parents log in with mail and password. The session lasts a while."
- Better: "The school invites a parent. The account works once the address is confirmed. Parents sign in with a passkey, or with a password and a code from an app. A session ends after 24 hours, or after an hour without use. A new address or a new passkey asks for a fresh sign-in, and the old address gets a message. When the office closes an account, its sessions end at once, and the invoices stay."
- Its check: with a made-up parent, copy the session value, let the office close the account, and send the value again. It's refused.
- What the owner decided: whoever has lost phone and mail comes to the office in person.

Done when
- Every way in has a line that says what it proves, who can add it, and what ends it.
- Each of the four people gets an answer from the design, and nobody has to guess.
- The owner has agreed to the lengths, and to the case in which an account stays closed.

Then open
- `subjects/security.md` for the threats around it, and for who has to look at it
- `cache/access/roles_and_rights.md` for what each person may do
- `cache/access/many_customers_in_one_system.md` when several companies share the system
- `cache/describing/state_machines.md` when the life of an account has more than a few steps
- `cache/promises/suppliers.md` for a service that does the sign-in
- `subjects/what_happens_when_it_fails.md` for the hour in which the provider is down
