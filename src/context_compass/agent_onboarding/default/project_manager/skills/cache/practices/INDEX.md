# practices: how code is joined, checked, protected and released, in any cycle

For the project manager. Open one of these, not all of them.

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

## Then: how it's done

- `a_place_to_try_it.md` (1,394 tokens): A place to try it: planning version
  - Have the test places that this project needs, and no more: each with a purpose, somebody who uses it, and a day on which it goes.
  - Open it when: A release is coming, and there is nowhere to try it except the live system; or the owner asks: "Can I see it before the customers do?"; or nobody knows who uses the third test system, or who pays for it.
- `ci_cd.md` (7,278 tokens): CI/CD: planning version
  - Plan pieces that can land alone, keep the shared line usable, and see where finished work really waits.
  - Open it when: Pieces pass on their own and fail when they come together; or the shared line is broken, or nobody can say which commit last worked; or the owner asks for continuous integration, continuous delivery, continuous deployment or "CD".
- `release.md` (5,560 tokens): Release: planning version
  - Pack what people need together, open it while somebody looks, and close it on what was seen.
  - Open it when: Finished pieces are ready, and somebody asks when people get them; or a ticket says "done", and nobody knows whether the change is live or whether it works; or the owner wants a few people to try it first, or wants a kind of change to go out without a question; or a release went wrong, and there is work to hand out.
- `secure_development.md` (11,210 tokens): Secure development (SSDF 1.1): planning version
  - Plan the security work into ordinary tickets, book the right reviewer early, and tie the proof to the exact release.
  - Open it when: A piece handles sensitive data, changes who may do what, or brings in a supplier; or the owner, a customer or a contract asks for SSDF, or for proof of secure development; or a release candidate changes after it was checked; or someone reports a weakness in the software, or in something that it uses.
- `trunk_based.md` (8,423 tokens): Trunk-based development: planning version
  - Plan work that joins one shared line in small safe steps, so that nothing waits on a long branch.
  - Open it when: Work sits on separate branches and comes together late; or the owner asks for trunk-based development, short-lived branches or "everything on main"; or a feature needs several landings, and other work has to go on in the meantime; or finished changes wait for a review, or go stale because the line keeps moving; or a flag that was meant for a few weeks is still in the code; or production needs an urgent fix, and the line already holds more than you want to ship.
