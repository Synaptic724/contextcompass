# access: who gets in, and what they may see and do

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/access/which_one_fits_signing_in.md` (4,544 tokens)
  - Choose the way in by what happens when somebody loses a phone, a mail account or a job, and not by how easy the first click feels.
  - Open it when: "People have to log in", and nobody has settled how; or somebody asks "Do we really need passwords?" or "Can't they just use their Google account?"; or a company wants its staff to get in with the account that they have at work (single sign-on, SSO); or somebody is about to build a login, or to pay a service for one.

## Then: how it's done

- `logins_and_sessions.md` (4,061 tokens): Logins and sessions: design version
  - Settle who may have an account, how somebody gets back in, how long a session lasts, and what a stolen one can do.
  - Open it when: The way to sign in is chosen, and nobody has said how an account begins and ends; or the owner asks "What if somebody forgets the password?" or "How long do they stay logged in?"; or somebody wants "remember me", "sign out everywhere", or staff who can let a customer back in; or a second way to sign in comes beside the first one.
- `many_customers_in_one_system.md` (5,274 tokens): Many customers in one system: design version
  - Settle what keeps customers apart inside one system, and what each way costs on the day when one of them leaves, needs old data back, or gets very big.
  - Open it when: It's decided that customers share a system, and nobody has said what keeps them apart; or one customer needs a key, a country or backups of their own, and the system stays one; or "Can you give us our data back as it was on Monday?" And everybody's data is in the same tables; or one customer is a hundred times bigger than the rest, and all of them get slower.
- `roles_and_rights.md` (4,658 tokens): Roles and rights: design version
  - Settle who may do what to which records, so that the owner can read it, change it and check it.
  - Open it when: "Kim runs the north branch, and should see everything there except the wages."; or the roles multiply: "manager north", "manager south", "manager without prices"; or the owner wants to decide who may do what, without asking a developer; or people share single things with each other, such as a folder or a plan; or "The help desk has to see what the customer sees.".

## What only the developer has

`keys_and_secrets`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
