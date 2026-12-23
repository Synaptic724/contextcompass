# Which one fits: How should a new version reach the people who use it?

Purpose
- Choose how much changes at once, who meets the new version first, and how you get back.

Use it when
- Somebody asks: "Can ten customers try it first?"
- A mistake in this version would hurt, or the service may not stop while it goes in.
- Somebody says "10%", and nobody says of what.
- The last release broke something for everybody at once.

The options
- **All at once (the plain way).** Stop the old version, install the new one, and start it. Everybody gets it at the same moment. Other names are recreate and big-bang deployment.
- **One copy after another (rolling deployment).** The service runs in several copies. You replace one, look at it, and go on to the next.
- **Two copies and a switch (blue-green deployment).** The new version is installed beside the live one, and tested there. Then the traffic goes over to it. The old copy waits, in case you have to switch back.
- **A small group first (canary release).** A few people get the new version for a limited time. You compare them with everybody else, and then decide.
- **Installed now, opened later (feature flag).** The new behavior goes in switched off. Switching it on is a step of its own, for some people or for all.
- **Through somebody else's channel (phased release).** An app store hands the update to a growing share of people.

The others decide which version somebody gets. A flag decides what one version does, so it goes with each of them.

Ask first
- **Can the old and the new version work on the same data, in both directions?**
  - Yes, and somebody has tried it, with the waiting jobs too: every option is open.
  - No, or nobody knows: all at once, in a planned hour, with a rehearsal. Or change the data in steps first. Rolling, two copies on one database, a small group and a store all put both versions on the same data.
- **How many copies of the service run?**
  - One: rolling isn't possible. A second copy for a day gives you a switch.
  - Several: rolling needs no second set of machines.
- **May the service stop for a few minutes?**
  - Yes, at a quiet hour: all at once is the cheapest. But going back takes a second stop that is as long as the first one.
  - No: rolling, or two copies.
- **How many risky cases come in on a day?**
  - Enough to compare: a share of the traffic can go first.
  - Only a few: a share proves nothing. With nine risky cases on an average day, a random 10% has a 41% chance of meeting none of them on the first day, and still 7% after three days. Pick the people who do the risky thing, and do it once yourself, on a real device.
- **Can the effect be taken back?**
  - Yes: switching back or off is enough.
  - No, because messages, payments or records are out: begin with a few named cases. Where the system can see that one is wrong, let it stop by itself, and let whoever watches be the second protection.
- **Who has to be ready?**
  - Staff, a supplier or another system: install now, and open when they are.
  - Nobody: opening can come with the installation.
- **Do you hand it out yourselves?**
  - Yes: the first five are open.
  - No, a store does: ask what its share counts. It may only limit automatic updates, while anybody can fetch the new version by hand on the first day.

Where each one works best
- **All at once**
  - It works best when a short stop is fine and a mistake would do little harm, or when old and new can't share the data.
  - It works badly when a mistake would hurt. It reaches everybody, and they wait while the old version goes back in.
- **One copy after another**
  - It works best when several copies run, both versions get along, and the service may not stop.
  - It works badly when one version misreads what the other has written. Going back means going through all the copies again.
- **Two copies and a switch**
  - It works best for a small service with one database, when the change only adds to the data, and you want to be back within seconds. A day with both copies is usually worth its price, and a week usually isn't.
  - It works badly against a fault that the test of the new copy didn't show, because everybody meets it at the switch. And the switch only moves requests. Jobs that start by themselves run in both copies, unless each has a switch of its own.
- **A small group first**
  - It works best when enough cases come in to compare, and a fault shows while the group is still small.
  - **Choose the group because it meets the risk, not because it's small.** Ten customers who never pay by invoice say nothing about invoices. And ask what a share counts: places, requests or people. One network gave a change to 4% of its places, and these handled half of all its requests.
  - **Compare it with the others at the same time, not with last week.** Look at something that a fault would change. "Messages that failed" stays at zero while each message names the wrong day.
  - **Write down beforehand** how many finished cases you need, what stops it and what holds it. Wait until the slowest case has come to its end.
  - It works badly when nobody would look, and when the group shares a queue or a database with everybody else. Then a fault can reach them all.
- **Installed now, opened later**
  - It works best when people have to get ready first, or when only certain people may have it.
  - It works badly for a change that has no flag, such as an updated library. That one reaches everybody with the installation.
- **Somebody else's channel**
  - It fits when people get the software from a store anyway.
  - It works badly as a safety net. A version that is out can't be taken back. There can only be a newer one.

What each one costs

| | Who meets it first | How you get back | What you pay | What it doesn't protect |
| --- | --- | --- | --- | --- |
| **All at once** | Everybody | Install the old version again | A short stop, twice if it goes wrong | Anybody, from any fault |
| **One after another** | Whoever lands on the first new copy | Back through all copies | Old and new run together for a while | Data that one version writes and the other misreads |
| **Two copies and a switch** | Everybody, at the switch | Switch back | A second copy for a day, and a switch for each job that starts by itself | People, from what the test of the new copy didn't show |
| **A small group** | The group | Take the group off it | Comparing, and time | Everybody, from a fault that this group never meets |
| **A flag** | Whoever the flag names | Switch it off | Tests with it on and off, and its removal | People, from a change without a flag. Data that was written while it was on |
| **A store** | People with automatic updates, and whoever fetches it by hand | Only with a newer version | Waiting for the store | Whoever has it already |

- **Going back to an older version only works while that one can read today's data.** The first record in the new form can end that. Switching a flag off doesn't need the older version.
- **Write down what your choice doesn't protect.** Somebody has to look at exactly that.

What combines, and what clashes

Combines:
- **Two copies and a switch for the software, and a flag for each new behavior.** This suits a small team: a way back within seconds, and an opening that is a decision of its own. Add a group that you compare only when enough traffic comes in.
- **Two copies as a small group.** The new copy gets a growing share of the traffic, not all of it at once.
- **Rolling with a wait between the steps,** and an alarm that stops it.

Clashes:
- **Two versions side by side** clash with a data change that the older one can't read.
- **A percentage** clashes with a yes for certain people. "These eight orders" isn't "5%".
- **Two small groups at once** clash with each other. Nobody can tell which change did it.
- **A trial that goes on overnight** clashes with a promise that somebody can stop it. An agent looks only while its session is open.

What would change the answer
- **To all at once:** the two versions can't share the data, and making them fit costs more than a planned stop.
- **From all at once to two copies:** going back took too long the last time, or a stop hurts now.
- **From a share to named people:** the group has met none of the risky cases.
- **Away from a group:** you never have enough cases to compare, or nobody looks at the comparison. Test the risky task directly instead.
- **To fewer flags:** the switches of old features are still there, and nobody knows which combinations have been tested.

Then open
- `cache/practices/release.md` (project manager, developer): for each of them. How to install, open, watch, go back and close.
- `cache/practices/trunk_based.md` (project manager, developer): when you choose a flag.
- `cache/data/schema_evolution.md`: when old and new can't share the data yet.
- `cache/contracts/a_package_for_others.md` (developer): when people install it themselves, or a store hands it out.
- `cache/deployment/which_one_fits_what_runs_it.md`: when what runs the service decides how many copies you can have.
- `cache/practices/which_one_fits_approving_changes.md`: when it's open who says yes to each step.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when the question is how often, not how.
