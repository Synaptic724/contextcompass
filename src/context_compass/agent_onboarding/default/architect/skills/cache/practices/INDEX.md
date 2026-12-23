# practices: how code is joined, checked, protected and released, in any cycle

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_approving_changes.md` (5,305 tokens)
  - Settle who agrees to which kind of change on the live system, and what may be done when nobody answers.
  - Open it when: People are about to depend on the software, and nobody has settled who may change it; or somebody has the key to the server, and asks whether they may use it; or the owner agrees to everything out of habit, or doesn't want to be asked about every small thing; or a change went out as "routine" and did harm; or it broke at night, and nobody was allowed to stop it.
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_release_frequency_and_control.md` (6,055 tokens)
  - Decide how often a package gets its release checks, who says that it may go live, and when people get to use it.
  - Open it when: A finished fix sits and waits, and someone wants to release more often; or every release needs a yes, and nobody remembers the last no; or a release fails, and nobody can tell which of its changes did it; or the owner asks for "CD", or wants changes to go live without anyone choosing them; or a product gets its first real users, and it has no release rhythm yet.
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_rolling_out_a_new_version.md` (4,233 tokens)
  - Choose how much changes at once, who meets the new version first, and how you get back.
  - Open it when: Somebody asks: "Can ten customers try it first?"; or a mistake in this version would hurt, or the service may not stop while it goes in; or somebody says "10%", and nobody says of what; or the last release broke something for everybody at once.
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_secure_development_effort.md` (5,735 tokens)
  - Choose how much security work and proof a change needs, and no more than that.
  - Open it when: A change affects who can see or act on data, what a supplier can do, or what happens when a safeguard fails; or a customer, a contract or a policy asks for SSDF, for traceability or for an independent review; or nobody can say which protections were checked on which build and settings; or a security check runs on every change, finds nothing new, and someone wants to drop it.
