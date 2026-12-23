# practices: how code is joined, checked, protected and released, in any cycle

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_release_frequency_and_control.md` (3,131 tokens)
  - Decide how often a package gets its release checks, who says that it may go live, and when people get to use it.
  - Open it when: A finished fix sits and waits, and someone wants to release more often; or every release needs a yes, and nobody remembers the last no; or a release fails, and nobody can tell which of its changes did it; or the owner asks for "CD", or wants changes to go live without anyone choosing them; or a product gets its first real users, and it has no release rhythm yet.
- `agent_onboarding/default/general/skills/cache/practices/which_one_fits_secure_development_effort.md` (3,154 tokens)
  - Choose how much security work and proof a change needs, and no more than that.
  - Open it when: A change affects who can see or act on data, what a supplier can do, or what happens when a safeguard fails; or a customer, a contract or a policy asks for SSDF, for traceability or for an independent review; or nobody can say which protections were checked on which build and settings; or a security check runs on every change, finds nothing new, and someone wants to drop it.
- `agent_onboarding/default/general/skills/cache/agile/which_one_fits_choosing_xp_practices.md` (3,054 tokens)
  - Helps you pick the Extreme Programming (XP) practices that catch the team's real mistakes earlier, and leave out the rest.
  - Open it when: The same kind of mistake keeps turning up late: in review, when changes are joined, or when users try the result; or the owner asks which XP practices are worth their cost; or agents write both the code and its tests, and both carry the same wrong assumption; or only one developer understands a rule that many changes touch.

## Then: how it's done

- `ci_cd.md` (5,743 tokens): CI/CD: coding version
  - Land each change in a state that anyone can build on, and ship exactly what was checked.
  - Open it when: You are about to commit, and other changes have landed since you started; or the shared line is broken; or a check failed, was skipped, never ran, or passes only sometimes; or you build, install or switch on something for real users; or a rollout went wrong, or nobody can say how it went.
- `secure_development.md` (5,531 tokens): Secure development (SSDF 1.1): coding version
  - Build protections that hold on every route, start safe, and come with proof about the exact build and settings.
  - Open it when: The ticket asks for proof that a protection holds in the exact build that ships, or it names SSDF; or you add or update an outside component; or you change a setting, a default or a build instruction; or you fix a reported weakness.
- `trunk_based.md` (5,079 tokens): Trunk-based development: coding version
  - Land unfinished work on the shared line in small steps that each keep the product working.
  - Open it when: Your change is too big for one landing; or you replace something that other code calls; or you add, change or remove a feature flag; or an older version that is live needs an urgent fix.
