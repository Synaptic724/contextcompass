# practices: how code is joined, checked, protected and released, in any cycle

For the developer. Open one of these, not all of them.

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
- `agent_onboarding/default/general/skills/cache/agile/which_one_fits_choosing_xp_practices.md` (5,554 tokens)
  - Helps you pick the Extreme Programming (XP) practices that catch the team's real mistakes earlier, and leave out the rest.
  - Open it when: The same kind of mistake keeps turning up late: in review, when changes are joined, or when users try the result; or the owner asks which XP practices are worth their cost; or agents write both the code and its tests, and both carry the same wrong assumption; or only one developer understands a rule that many changes touch.

## Then: how it's done

- `a_place_to_try_it.md` (4,781 tokens): A place to try it: coding version
  - Build a second place that behaves like the live one, and can't reach a customer, real money or a real record.
  - Open it when: "The test shop has just written to 300 real customers"; or somebody wants to try something, and the live system is the only place for it; or you're about to copy the live data, "just to test with"; or "Wait, is this the live one or the test one?"; or two agents test at the same time, and each one finds the other's rows.
- `ci_cd.md` (7,642 tokens): CI/CD: coding version
  - Land each change in a state that anyone can build on, and ship exactly what was checked.
  - Open it when: You are about to commit, and other changes have landed since you started; or the shared line is broken; or a check failed, was skipped, never ran, or passes only sometimes; or you build the package that real users will get.
- `git_in_one_folder.md` (3,695 tokens): Git in one folder: coding version
  - Commit, land and test your own change while others have unfinished work in the same folder.
  - Open it when: "The push was refused." Or somebody has pushed a fix that the folder doesn't have; or "Two of dev_3's files are in my commit." Or dev_3's lines are in your file; or "A hook stops me", because of a file that isn't yours. Or `index.lock` exists; or "The owner wants a pull request for every change."; or the clean copy is green, and you can't say whose code it ran.
- `release.md` (9,395 tokens): Release: coding version
  - Bring a checked version to the people it is for, see that it works there, and know at every step how to get back.
  - Open it when: You install or switch on something for real users; or somebody asks whether you can still go back; or an old and a new copy will run side by side, or only some people get it first; or a rollout went wrong, or nobody can say how it went.
- `scripts_run_by_hand.md` (2,460 tokens): Scripts that people run by hand: coding version
  - Write a script that says where it is, shows what it will do, does exactly that, and leaves a record.
  - Open it when: You write or start something by hand that changes data, settings or files that others use: a cleanup, an import, a repair, a second run of a job; or somebody says "I'll just run it on the live one"; or somebody runs the same script every week.
- `secure_development.md` (10,135 tokens): Secure development (SSDF 1.1): coding version
  - Build protections that hold on every route, start safe, and come with proof about the exact build and settings.
  - Open it when: The ticket asks for proof that a protection holds in the exact build that ships, or it names SSDF; or you add an outside component. For a new version of one that you have, `cache/practices/update_a_library.md` comes first; or you change a setting, a default or a build instruction; or you fix a reported weakness.
- `the_same_everywhere.md` (4,123 tokens): The same everywhere: coding version
  - Get the same program on every computer: the same versions, without a compiler, and with nothing lost when it starts anew.
  - Open it when: "It builds on my machine only." Or it's green here, and the server says `SyntaxError`; or "`pip` wants a compiler."; or "Since the restart, all uploads are gone."; or the same commit gives something else today than last week; or you write a Dockerfile, an installation or the list of packages.
- `trunk_based.md` (9,285 tokens): Trunk-based development: coding version
  - Land unfinished work on the shared line in small steps that each keep the product working.
  - Open it when: Your change is too big for one landing; or you replace something that other code calls; or you add, change or remove a feature flag; or an older version that is live needs an urgent fix.
- `update_a_library.md` (4,439 tokens): Update a library: coding version
  - Bring in a new version of somebody else's code without a surprise for the people who use yours.
  - Open it when: A library or package that the project uses has a new version, or gets none any more; or a bot proposes updates, or a scanner reports a weakness in a package; or since an update, something looks different, such as a time or a price.
