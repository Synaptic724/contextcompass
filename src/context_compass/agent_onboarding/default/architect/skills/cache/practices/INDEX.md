# practices: how code is joined, checked, protected and released, in any cycle

For the architect. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_release_frequency_and_control.md` (3,131 tokens)
  - Decide how often a package gets its release checks, who says that it may go live, and when people get to use it.
  - Open it when: A finished fix sits and waits, and someone wants to release more often; or every release needs a yes, and nobody remembers the last no; or a release fails, and nobody can tell which of its changes did it; or the owner asks for "CD", or wants changes to go live without anyone choosing them; or a product gets its first real users, and it has no release rhythm yet.
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_secure_development_effort.md` (3,154 tokens)
  - Choose how much security work and proof a change needs, and no more than that.
  - Open it when: A change affects who can see or act on data, what a supplier can do, or what happens when a safeguard fails; or a customer, a contract or a policy asks for SSDF, for traceability or for an independent review; or nobody can say which protections were checked on which build and settings; or a security check runs on every change, finds nothing new, and someone wants to drop it.
