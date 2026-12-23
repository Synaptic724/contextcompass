# Which one fits: how do people sign in?

Purpose
- Choose the way in by what happens when somebody loses a phone, a mail account or a job, and not by how easy the first click feels.

Use it when
- "People have to log in", and nobody has settled how.
- Somebody asks "Do we really need passwords?" or "Can't they just use their Google account?"
- A company wants its staff to get in with the account that they have at work (single sign-on, SSO).
- Somebody is about to build a login, or to pay a service for one.

**Not covered here:** what somebody may do once they're in. That's `cache/access/roles_and_rights.md`. When the way in is chosen already, open `cache/access/logins_and_sessions.md`.

## The options
- **No login.** The plain way. What is public stays public. One order or one poll gets a link with a long random value, and the link ends by itself.
- **A password,** with a second proof for everybody who could do harm.
- **A link or a code by mail.** Whoever can read the mail is in.
- **A passkey.** The phone, the computer or a password manager keeps a key for exactly this site, and opens it with a finger, a face or a PIN.
- **Somebody else's sign-in,** such as Google, Apple or GitHub. They say who it is, and you keep the account.
- **A company's own directory,** such as Microsoft Entra or Okta. The company says who its people are, and when they stop being that.

## Ask first

| Ask | The answer | It points to |
| --- | --- | --- |
| 1. What could a stranger see or do with somebody's account? | Nothing that would hurt | No login |
| | One thing, such as following one order | A link with a random value. It ends, somebody can take it back, and opening it changes nothing |
| | See other people's data, move money, or give out rights | A passkey, or a password with a second proof. A mail alone isn't enough |
| 2. Who are they? | Anybody | A password, and a passkey or somebody else's sign-in beside it |
| | The staff of a company | Its directory, if it has one. Otherwise accounts by invitation only |
| 3. How often do they come? | Once or twice a year | A code by mail, when question 1 allows it. Nobody remembers a password for that long |
| | Every day | A passkey, or a password with a longer session |
| 4. Who notices that somebody has left? | Their company | Its directory |
| | Nobody | Then somebody on your side has to close the account the same day, whatever you choose |
| 5. What do they do when the first way fails for good? | "Call us", or nobody knows | A second way for each person, from the first day. Then a loss is a nuisance, and not a case for support |

## What happens when something is lost

This table usually decides it. Go through it with the owner, line by line.

| | The phone is gone | The mail account is gone, or belongs to a stranger | They have left the company |
| --- | --- | --- | --- |
| **A link, no login** | It works for whoever has it | The same | The same, until it ends or you take it back |
| **Password** | Nothing happens, unless the second proof was on it. Then it takes a recovery code that they saved | They can still sign in. But the stranger can set a new password | It works until you close the account |
| **Code by mail** | Nothing happens | They are locked out, and the stranger is in | With a work address, it ends with the mailbox. Open sessions go on |
| **Passkey** | It comes back with their Apple, Google or Microsoft account, or with their password manager. One that is tied to the device is gone | They can still sign in. A way back that goes by mail is open to the stranger | It works until you close the account |
| **Somebody else's** | They settle it there. You can't help | When the account over there is gone, so is the way to yours | A private account goes on working |
| **Company directory** | The company's own help desk helps | The same | No new sign-in from that day on. Sessions that are open with you go on until you end them |

## Where each one works best
- **No login:** a page, a poll, the state of one parcel. Not when it shows something about a person that would hurt them. Links end up in histories, logs and forwarded mails, and nobody notices when one is misused.
- **Password:** everybody, on every device, without an account anywhere else. As the only proof, it has at least 15 characters today, and no rules about digits or capitals. Not as the only proof for staff with far-reaching rights. A fake page gets the password, and the code from the phone as well.
- **Code by mail:** small things that people do rarely. Not for money or other people's data. NIST SP 800-63B-4 doesn't accept mail as proof of who signs in, and neither does level 3 of ASVS 5.0.
- **Passkey:** people who come back on their own devices, and everybody with far-reaching rights. Nobody can type it into a fake page. Not as the only way for the public, because it doesn't work on every device yet. It's only as strong as the way back in.
- **Somebody else's:** strangers who want to start at once. Not as the only way in. And not to find out who works for a company: an address that ends in the company's name proves nothing.
- **Company directory:** staff who come and go. Not for a club of twelve people.

## Build it, or use a service?
- **Your framework's own login** is the plain way. It's enough for one app, and a library adds passkeys. Go through its settings first, because not every default is safe.
- **A service** pays off when companies bring their directories, when several apps share one login, or when nobody on your side would hear of a hole.
- **Nobody writes these three alone:** the password hash, the check of a provider's answer, and the check of a passkey. A library that many others use does it.

Before the owner signs up for a service, get three answers:
1. **What can we take along when we leave?** Some hand over the password hashes on request only, so ask in writing. Passkeys belong to the domain on which they were made. So let the login run under a domain of your own from the first day. Otherwise everybody has to register again.
2. **What does it count?** One counts the people who signed in this month, another those who came back. Companies with a directory and text messages often cost extra. Their price pages change, so work it out from today's: next year's people times the price, plus companies times the price, plus messages times the price. One company with a directory can cost as much as a few thousand people.
3. **What still works while it's down?** Nobody new gets in. Those who are in stay in, as long as the session is yours.

## What each one costs

| | To build | Every month | What it doesn't stop |
| --- | --- | --- | --- |
| No login | Nearly nothing | Nothing | Whoever has the link |
| Password | The most: storing it, comparing it with leaked ones, slowing down guesses, a way back, a second proof | People who can't get in | A fake page. The same password, stolen somewhere else |
| Code by mail | Little | Links that a mail scanner has used up before the person clicks | A fake page. Whoever reads the mail |
| Passkey | A library, a second way and a way back | Explaining it | A weak way back. A stolen session |
| Somebody else's | A connection to each provider | Their changes | Somebody who has taken over the account over there |
| Company directory | A connection to each company | Each new company is a small project | A mistake in the company's own list |

## What combines, and what clashes
- **A passkey, and a way back by mail:** then the mail decides how strong it is. That's fine for a club's calendar, and not for money.
- **A password and somebody else's sign-in for one person:** join them only when the person can open both. The same mail address proves nothing.
- **A directory and a password for one person:** whoever has left gets in with the password. Switch passwords off for that company.
- **A text message as the second proof:** better than none, and too weak for money or other people's data. Offer another one beside it, because a phone number can be moved to a stranger's SIM card. Each message also costs money, and strangers can ask for thousands.
- **"Remember me"** isn't another way in. It's a longer session, and the design says how long.

## What would change the answer
- The first customer company asks for its directory.
- An account begins to hold money, or shows other people's data.
- The site moves to another domain. Passkeys don't move along.
- "I can't get in" becomes the most frequent request.

Write it beside the decision, such as: "Mail codes hold while an account shows nothing but its own bookings. Look again when we take payments."

## Programs that sign in
A program isn't a person. It never gets a person's password, and nobody reads it a code from a phone.
- When the platform that it runs on can vouch for it, it needs no stored key at all.
- Otherwise it gets a key of its own, with few rights: `cache/access/keys_and_secrets.md` (developer).
- When it acts for a person, such as reading their calendar, the person signs in at the provider and agrees there (OAuth). A tool on the command line opens the browser on the same computer for that. A code that is typed in on a second device is only for things without a browser, because strangers use it to trick people.

## Then open
- `cache/access/logins_and_sessions.md` for the design (architect), and for building it or connecting a service (developer)
- `cache/access/roles_and_rights.md` for what somebody may do inside
- `cache/access/many_customers_in_one_system.md` when several companies share the system
- `cache/existing/which_one_fits_make_buy_or_reuse.md` for the service itself: the trial, the terms and the way out
- `cache/running/requests.md` for people who call because they can't get in (project manager)
- `cache/risk/outside_rules.md` when a law or a contract asks for a certain proof. What it asks for isn't covered here, so ask the owner (architect)
- `subjects/record_a_decision.md` to write it down (architect)
