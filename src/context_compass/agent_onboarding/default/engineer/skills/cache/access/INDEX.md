# access: who gets in, and what they may see and do

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/access/which_one_fits_signing_in.md` (4,544 tokens)
  - Choose the way in by what happens when somebody loses a phone, a mail account or a job, and not by how easy the first click feels.
  - Open it when: "People have to log in", and nobody has settled how; or somebody asks "Do we really need passwords?" or "Can't they just use their Google account?"; or a company wants its staff to get in with the account that they have at work (single sign-on, SSO); or somebody is about to build a login, or to pay a service for one.

## Then: how it's done

- `keys_and_secrets.md` (4,993 tokens): Keys and secrets: coding version
  - Get a program the key that it needs without anybody seeing it, change it without a stop, and do the right thing first when one has leaked.
  - Open it when: "The payment provider's live key came by chat. Where do I put it?"; or "The password has been in the repository since March." Or a scanner reports a key, or a push is refused because of one; or a live key has to change, and nothing may stop; or you have printed, pasted or logged a key yourself; or other people's programs need keys for your interface.
- `logins_and_sessions.md` (7,393 tokens): Logins and sessions: coding version
  - Build a login that stays shut for everybody else, also after a reset, a lost phone or a stolen database.
  - Open it when: You build or change a login, a page for a forgotten password, a session cookie, or "Sign in with ..."; or people come back from Google or from their company's sign-in, and aren't signed in; or everybody is signed out after each release; or customers move over from an old system, and somebody asks whether their passwords come along; or a review says "session fixation", "CSRF" or "user enumeration".
- `many_customers_in_one_system.md` (6,620 tokens): Many customers in one system: coding version
  - Make sure that nobody ever meets somebody else's data, everywhere it goes.
  - Open it when: Several companies share the system, and you add a table, a job, a file or a report; or you write a query, a job or an export, and can't say where the customer in it comes from; or the database has row rules (row-level security, RLS), and you have to know what goes around them; or one customer has to be moved, put back or deleted, and the others mustn't notice.
- `roles_and_rights.md` (5,215 tokens): Roles and rights: coding version
  - Let one rule decide what somebody may do and what they get to see, and prove it for every role with every right.
  - Open it when: "It says 40 results, and I can open 7 of them."; or you are about to write `if user.role == "admin"`, or there are twenty of those already; or the owner wants to give and take rights without asking you; or somebody lost a right this morning, and it still works; or you build a way for the help desk to see what a customer sees.
