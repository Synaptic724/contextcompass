# Which one fits: How often should a team deploy and release?

Purpose
- Decide how often a package gets its release checks, who says that it may go live, and when people get to use it.

Use it when
- A finished fix sits and waits, and someone wants to release more often.
- Every release needs a yes, and nobody remembers the last no.
- A release fails, and nobody can tell which of its changes did it.
- The owner asks for "CD", or wants changes to go live without anyone choosing them.
- A product gets its first real users, and it has no release rhythm yet.

The options
- **Continuous integration with periodic qualification (the plain way).** Land small changes on one shared line, and check the combined result each time. When a release is due, run the remaining release checks on one named package.
- **Continuous delivery with a deliberate decision.** A checked package is ready at any moment. A person chooses the one that goes live, on a schedule or earlier when there is a reason.
- **Continuous deployment for an eligible class.** A standing rule sends each qualifying change of a named kind live, and nobody picks it. The rule has stops, and a person handles the exceptions.

Keep these words apart:
- To qualify a package is to decide that it has enough evidence for its next use. To deploy it is to install it. To release it is to make it available to the people it is for.
- "CD" means delivery to some people and deployment to others. Ask which one is meant.
- If a person has to choose each package after it qualifies, it is delivery, even when a script installs it.
- Continuous deployment can still include a review before landing, allowed hours and someone on call.
- A canary is a limited rollout to a few users or machines first. It works with a person's decision and with a rule, so it doesn't decide between them.

Ask first

Settle what is binding first: an approval, a promise about availability, a safety rule. Then answer these from the last few real changes.

- **What does the window bind, and who set it?**
  - A supplier, a contract or the owner set it: ask whether it binds the installation, the opening, the interruption, or all three. Keep the window for exactly that. Build and check earlier, and let the rest follow its own needs.
  - It's a habit, or nobody knows: ask whether people could be there at other times too. Then compare what the wait costs with a release on demand.
- **Where did the last finished fix wait?**
  - It wasn't on the shared line yet: make changes smaller, and review them sooner. The release rhythm can stay.
  - The package or its checks weren't finished: run the checks earlier, and keep the checked package. A weekly decision can stay.
  - It was ready and waited for a routine yes: add an earlier window if the yes adds information. Write a standing rule if it doesn't.
- **What does it cost to hold a change?**
  - Most changes can wait: periodic checks and a named window are enough. Keep an urgent route.
  - A ready fix often leaves a known problem live until the next window: release on demand first. Make it automatic later, if the same clear conditions decide every such fix.
- **Who has to agree, and what do they know that no check knows?**
  - An outside approver has to see this package, or staff have to be ready for a new way of working: keep the decision there. Run the checks early, and install the code switched off if the rules allow it.
  - The rules allow this kind of change, and the checks settle it: a standing rule, with a hold and a way out for exceptions.
- **What happens while the old and the new version run together?**
  - Both can read and change the real data, and the older package still works after the new one has written: automatic steps are possible, if the other answers fit too.
  - The meaning of some data changes, or the older package can't read the result: make the change compatible in steps, or use one planned window with a rehearsed repair forward. Keep this kind of change out of the automatic class.
- **How soon can you see whether it works?**
  - Enough real use happens while someone can respond, and you can tell which version and settings served it: a limited rollout can move on by evidence.
  - Nobody uses it in that time, or the answer comes from a later job or another company: leave the result open. Test with controlled input, and wait for the answer before you widen it.
- **What has to be put right when it fails?**
  - Switching it off or going back is enough, and you can check that it worked: an automatic stop may be worth its cost.
  - Messages are out, money has moved or records have changed: plan who checks, who contacts people and who repairs the records. The stop itself can still be automatic.
- **Does this part already fail more than was agreed?**
  - Yes: risky changes to it wait, however free the window is. The repair goes out, and so does a change that shares nothing with this part.
  - No: that alone is no reason to go. The other answers still decide.
- **Who can respond when the evidence disagrees?**
  - A named person can act before real harm is done: more kinds of change can be automatic.
  - Someone is there only at certain hours: those hours set the window. Keep the automatic class narrow.

Fix the stage that holds the work. A faster stage in front of it buys little.

Where each one works best

- **Periodic qualification**
  - It works best when changes are rare, the release checks are short and proven, and a planned window is fine. It also fits when a check is expensive, such as one on real hardware, or when another company sets the release dates.
  - It works badly when an urgent fix has to wait behind late checks, a rebuilt package, or the one person who knows the steps.
- **Deliberate delivery**
  - It works best when the person adds something that no check knows. They know that staff are ready or that an approver has seen this package. Or they can weigh a change to payments, suppliers, stored data or the way people work.
  - It works badly when every release gets a yes. The wait grows, unrelated changes pile up, and people read the same evidence twice. If only a window and exact checks matter, write them into a rule.
- **Automatic deployment for a class**
  - It works best when small changes come often, the same checks settle each one, versions can run side by side, results show soon, and going back has been practiced.
  - It works badly when there is little use to learn from, when several parts have to move as one, or when effects last. A rule can keep advancing a bad setting for as long as nobody has used the new path.

Try them on one real fix before you choose. Example: a shop's checkout fails on phones. The fix landed this morning, and the people who can respond leave at six.
- Periodic: someone asks for a release at noon, and only then do the release checks start. They end at five. That leaves no time to install the fix and watch it, so it waits until tomorrow. Running those checks earlier is what helps first.
- Deliberate: the same checks started at the landing and ended at noon. The support desk still has to say whether it can handle the stuck orders. It can, so someone picks the package, and the first phone order works at two.
- Automatic: it ends the same way, if the rule can tell that the desk is ready. If only a person can judge that, the rule saves no time.

Compare the moment when the first user has it working, while someone can still respond. The moment of the installation tells you less.

What each one costs

Judge them under the same requirements. A process that skips a required check only looks faster.

| | Periodic qualification | Deliberate delivery | Automatic for a class |
| --- | --- | --- | --- |
| **Upkeep** | Little. But rare steps end up in one person's memory | The stages, the settings and the decision record need care between releases | Rules, rollout steps and flags pile up if nobody retires them |
| **Finding the cause of a failure** | Several changes fail together, and someone has to pull them apart | The checks run on the kept package all week, so most failures show early | Small changes leave few suspects. A healthy dashboard says nothing about a job that hasn't run yet |
| **Speed of the product** | One load check before a rare release is practical. A slowdown has several suspects | A large change can be held for a proper load check | A slowdown can be pinned to one change, if the traffic is typical. An overall average can hide a local problem |
| **Growth** | Cheap for each rare change. One shared window jams when changes and parts multiply | The checks can be reused. The approver, the test environment or the window can become the queue | No coordination for parts that deploy alone. Mixed versions, monitoring and build machines cost more |
| **Security and privacy** | Few releases to inspect. Evidence can be out of date when a dependency or a setting changed | A person can look at changed access and data effects | A wrong rule, or an installer with too many rights, spreads damage fast. Restrict both |
| **People's time** | Release days take full attention, and an urgent fix interrupts other work | Attention goes to the changes that need judgment | Routine choices cost nobody time. Watching, practicing recovery and keeping the rules still do |
| **Time until a fix helps** | It waits for the checks and then for the window | It is ready sooner. The decision and the preparation of staff still take time | No routine wait. Flags, scheduled jobs and data moves can still set the date |
| **Recovery** | One planned stop and a rehearsed way back can be enough. Going back may remove unrelated fixes | A person picks the way back. It can wait for the right person | The rule can stop a bad rollout at once. Stopping, switching off, going back and repairing records stay separate jobs |

What combines, and what clashes

Combines:
- **Everyone's work on one shared line** goes with all three. A weekly release is no reason to integrate weekly.
- **A canary with a stop rule** goes with a person's decision and with a standing rule.
- **A feature flag** lets code go live before people can use it. First make sure that the installation, the data changes and the background jobs are safe with the flag off. Check both settings. Give the flag an owner and an end.
- **Scrum, Kanban and plans with formal gates** go with all three. Keep it visible which decision each one makes.

Clashes:
- **A long-lived branch that joins just before the window** clashes with all three. The first combined check comes when no time is left.
- **Replacing copies one at a time** clashes with a data change that the running old version can't read. Add the new form, move everything over, and remove the old form after its last reader and after the time in which you may go back. Or stop everything for one planned move. A flag alone isn't enough. It can hold the new form back until every reader is ready, but it can't undo a change to the data.
- **Automatic deployment** clashes with an approval that a person has to give for every single package. That kind of change is on delivery.
- **Showing a feature to more people than was approved** clashes with the approval, even when the same package already runs everywhere.

What would change the answer

- **Back to periodic qualification:** changes are rare, and the cheap route keeps meeting its dates. The urgent route has been used and it works.
- **From periodic to delivery:** urgent changes keep waiting for assembly, late checks or one irreplaceable person. The first gain is a package that is ready, with a known way to install it and check it.
- **To more frequent windows:** waiting costs users more than before, and people are there at those times. Stay with a decision as long as the person knows something that the checks can't show.
- **To automatic, or to a wider class:** the rule keeps reaching the decision that the person would have made. You can verify what belongs to the class, the evidence comes in time, and going back has been practiced. Start with a class that changes no stored data and sends nothing.
- **To less automatic:** the class stops giving evidence, a recovery turned out unclear, nobody can take the exceptions, or a new approval is binding. Take out that class, and leave the rest as it is.
- **To see whether a change helped,** take one service. Measure the time to qualify, the wait after that, the installation, the first real use, and the work that is still open after a stop. More deployments can leave users waiting as long as before.

Then open
- `cache/practices/ci_cd.md` (project manager, developer): for each of the three. It covers landing and checking.
- `cache/practices/release.md` (project manager, developer): for each of the three too. It covers going live and recovering.
- `cache/practices/trunk_based.md` (project manager, developer): when changes wait to land, or when code has to go in before people may use it.
- `cache/data/schema_evolution.md`: when old and new versions meet the same stored data.
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`: when an outside approval or a fixed date decides.
- `cache/practices/which_one_fits_secure_development_effort.md`: when the question is how much security evidence a release needs.
