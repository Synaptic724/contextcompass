# Trunk-based development: planning version

Purpose
- Plan work that joins one shared line in small safe steps, so that nothing waits on a long branch.

Use it when
- Work sits on separate branches and comes together late.
- The owner asks for trunk-based development, short-lived branches or "everything on main".
- A feature needs several landings, and other work has to go on in the meantime.
- Finished changes wait for a review, or go stale because the line keeps moving.
- A flag that was meant for a few weeks is still in the code.
- Production needs an urgent fix, and the line already holds more than you want to ship.

## Don't use it when

- **Nobody can trust the checks.** Landing fast with weak checks hands broken work to everyone. First plan a quick and reliable check of the riskiest places where parts meet.
- **A certification forbids preliminary code on the shared line.** Keep that one change on an isolated branch. Plan how it comes back, and check it together with the line as often as the rule allows. Read the rule first. One that covers only the release to users doesn't forbid early landing.
- **Old and new can't safely exist side by side.** Isolate that change, or plan one controlled move. Return to small steps when there is a compatible way.
- **People contribute now and then, in separate areas, and joining late costs little.** A reviewed branch that lives somewhat longer can be the honest fit.

These are no reason against it:
- **You support an older version.** A release branch that takes only fixes goes well with one shared line.
- **You release once a week.** The release rhythm can stay as it is.

## Ask first

1. **What do finished changes wait for?** Each wait needs something else:

| They wait for | What helps | What doesn't |
| --- | --- | --- |
| Someone who is allowed to review them | Start fewer changes, or get more review time | A merge queue. It puts landings in order, and it reviews nothing |
| Another turn, because the line moved after their review | One landing at a time, or a merge queue that checks each change together with the ones before it | More reviewers |
| The checks | Repair the slow or shaky ones. Add machines if the wait is for a free one | More changes side by side |
| The next release | Another release rhythm | Another way to branch |

2. **Does a rule ask for an independent review before a change lands?** Find out who may give it, and which routes the rule allows.
3. **Do the date, the group or the way back have to change without a new installation?** Only then does a release flag earn its cost.
4. **Which older versions do you support, or want to be able to go back to?** They decide how long old readers, old settings and release branches stay.
5. **What do you owe the people who already use the new feature, if you close it again?**

## The rules that make it what it is

To land a change is to put it on the shared line, often called trunk or `main`. A slice is a change that can be understood, checked and landed by itself. A feature flag is a setting that decides which behavior runs.

When the owner names trunk-based development, write it on the plan ticket, with its scope. Then this has to hold:
- There is one real shared line of development.
- All active work arrives there in small, usable steps, at least once a day.
- The combined result gets checked, and someone acts when it breaks.
- Unfinished behavior has a safe place, or stays private until it can land safely.

The project can choose the tool, how changes are merged, who reviews, whether it uses temporary flags, and when users get a change.

Tell the owner the price before they agree. It takes quick and reliable checks, prompt reviews, someone who repairs the line, and temporary code that has to be cleaned up.

The developer works by these same rules. This is what each one means for your plan:

1. **There is one shared line, and work joins it in small steps.** A branch on which several people build a feature is a second line. That stays true when it gets a copy of the shared line every day.
2. **Only landing counts.** A branch that pulls in the line each morning looks current, and nobody else has its changes. The time that a change waits for its review counts too.
3. **Check the combination that will land, then the commit that landed.** When two slices are ready together, the second one runs its checks again after the first one has landed.
4. **Every slice leaves the product working.** If you can't say what still holds after a slice, cut it differently.
5. **Unfinished behavior is off by default, and the flag sits where the effect happens.** Ask for checks with the flag on and with it off.
6. **Every flag has one reason, an owner and an end.** Its removal is in the plan from the first day. Each open flag multiplies what can run: two on-off flags make 4 combinations, and five make 32. So clean up old flags before you add new ones.
7. **A broken line gets repaired first.** Hand out the repair before any new slice, because whatever starts now starts from something broken. Open slices go on if they don't depend on the broken part.
8. **Fix the shared line first, then carry the fix to the release branch.** The second step is a backport. These are two pieces, each with its own checks. If only the older version has the fault, the fix starts there.

## How to run it with this team

Some habits in this practice exist because people do the work. This is what replaces them:

| With people | With this team |
| --- | --- |
| Everyone has a working copy and a branch | One shared folder is on one branch. Switching it switches it for everyone. So developers land small commits straight on the shared line, unless the project gives them separate copies to work in |
| A branch lives for hours, or a couple of days at most, with the wait for its review | Keep that limit. Also land a slice before its agent's conversation ends, because the reasons end with it |
| A colleague reviews | An agent that checks its own work has done a self-review. If a rule asks for an independent person, the slice waits for that person |

**Choose how changes land**

| Way | When it fits | What it costs |
| --- | --- | --- |
| **Straight on the shared line** | The rules allow it, changes seldom race each other, and a reviewer is there at that moment if one is needed | Someone still checks the change on the current line and leaves a record. The review interrupts the reviewer |
| **A short branch with a review** | The review has to come before the landing, or the order of the landings matters | Safe slices, reliable checks, prompt reviews, and someone who is ready to repair the line |
| **One branch for the whole feature** | Partial work truly can't live in the product, or the approval covers only the whole | It meets the other changes late. The review is large, and fixes go to two places. The last check needs the current code and real old data |

**Plan**

1. **Cut a feature into slices, in this order:**

| Slice | What lands | Example: a shop adds a weekly box |
| --- | --- | --- |
| **Prepare** | A new structure with the same behavior, or readers that accept the old and the new form | Invoices and reports accept an order that repeats. Nothing creates one yet |
| **Add** | The new paths, switched off or out of reach | Sign-up, weekly billing and canceling, against a test payment provider |
| **Connect** | The whole path, tried from start to end in test | Sign up, bill, change and cancel in one run. In production, the shop works with all of it asleep |
| **Open** | A limited group gets it | Customers who agreed to a trial. Everyone else keeps what they had |
| **Clean up** | The flag, the old path and the tests that only served the rollout go away | The trial list goes. The rule that only a customer can change their own box stays |

2. **Several slices can share a ticket.** One ticket can land several times, and still have one hand-over at the end. So an owner who wants big pieces can have them together with "at least once a day".
3. **Plan the clean-up together with the first slice.** Name its owner, the condition that starts it, and a date to look again if the trial stalls.
4. **To replace something that others call, plan four slices** (branch by abstraction). Put one interface in front of the old version. Land the new version beside it, and compare both on the same inputs. Switch the callers. Remove the old version and the switch.
5. **Choose how users get it, and try the smaller way first:**
   - Open it with an approved installation, without a flag. That fits when the date and the group are settled by then, and everyone who has to be prepared is.
   - Install it first, and open it later with a release flag. That fits when the date, the group or the way back must change without a new installation. It costs extra checks, a look at the setting that is really in use, and the removal.
6. **Land first what others build on.** When a slice changes what a shared function answers, land it before anyone starts a slice that calls it. Otherwise the open slice was written for the old answer. The more changes one shared rule gets, the sooner each of them has to land. That holds for a small team too.
7. **When you come from long branches, change one thing at a time.** First follow a few recent changes, among them one that failed before it landed and one that went live. Note when each was started, ready, reviewed, checked together with the line, and landed. Then take the smallest useful change, check the combined result with a quick build, and get it reviewed while it is small. Go further when that works.

**Get ready**

Hand a slice out when its ticket says:
- the commit that it starts from, whose required checks passed
- the one change, its limits, and what must still work
- the checks with the flag on, with it off, and with a setting that can't be read
- the reviewer, if a rule asks for one, with the time reserved
- for each flag: its reason, its owner, who decides to switch it, what happens when it can't be read, and what ends it

Limit how many slices are open in one area (a work-in-progress limit). When only one person may review there, that limit is one. Count a slice from the moment a developer gets it. Slices on one ticket count as one. It leaves the count when it has landed, its checks have passed and its ticket is closed, or when it was dropped or parked on purpose. A first review doesn't end it, and requested changes keep it open.

Don't hand out two slices that change the same files at the same time. In one shared folder, the edits mix before there is a commit to check.

**Look**

Ask of each open slice how long it has been out, how much has landed since, and what it waits for. The trend tells you more than the age on one day.

| You see | Look at | Try first |
| --- | --- | --- |
| Many green branches that pull in the line every morning | Whether their own changes reach the line | Land one slice that can stand alone |
| Changes grow all week, and land the day before the release | The wait for the review, for the checks and for the release, each by itself | Reserve review time, and land all week. The release can use an older package that qualified |
| Two green changes, and then a broken line | The commit and the settings that each check used | Repair the line. Then add the missing check of the combination |
| A slice gets old because its reviewer is gone | Who else may review it, and whether it is small enough to hand over | Route the review, and hold new slices that depend on it |
| The flag is off, and the new action still happens | Other ways in, such as queued jobs | Move the flag to the place where the effect happens |
| A release flag is on everywhere, months later | Supported older versions, settings in use, old records | Do the clean-up: first the code, then the setting |
| More deployments, and more trouble for users | How many of them were repairs | Follow one failed change from its first check to its repair. Improve the step that lacked evidence |

As a rough sign of health, look for three or fewer active branches, each landing at least once a day, and no freeze or separate phase for joining the work. Release branches for supported versions don't count. Use the sign to find questions. It isn't a target.

To see whether a new way of working helps, note a few things for each slice on its ticket: when it was ready, when its first review came, which commit it was checked on, when it landed, and how long a broken line took to repair. One week is too short to conclude much.

**Replan**

- **Reviews pile up.** Stop starting slices in that area, and finish the oldest one that isn't blocked. If four slices get ready each day and the reviewer manages two, six are waiting after three days. Faster drafts only add to them. Don't put the waiting slices into one large review. That saves approvals, and makes the reviewer judge more at once.
- **A slice no longer helps, or something urgent needs its review.** Park it on purpose. Write the reason on its ticket, keep the draft, and stop the work on it. When it comes back, check it against the design, the code and the tests of that day.
- **The line breaks often, or repairs take long.** Look at the shared checks before you add work side by side.
- **The way of landing no longer fits.** If reviewers are there and changes seldom race, land straight on the line. If reviews become hard to trace, or changes often race, use short branches with a review. If reviewed changes keep going stale, put the landings in order, by hand or with a merge queue.
- **Production is frozen.** If only the release is frozen, landing goes on.
- **A trial has to stop.** Switch off new use first. A flag undoes nothing, so plan what follows: what the people who have started keep, who tells them, and who finishes or repairs what is half done.
- **A rule of the product changes in the middle of the work.** That is a design decision. Take it to the architect before anyone changes the code.
- **Production needs an urgent fix.** Plan these pieces:
  1. Restore service with the last version that works and can read today's data. If there is none, close the affected path and repair forward.
  2. List the supported versions and the open branches that have the fault. Each one needs the fix and a check of its own.
  3. Fix the shared line, with a check that would have caught the fault.
  4. If the line holds nothing that has to wait, release from it. Otherwise cut a release branch from the version that has the fault. The developer needs a separate copy for that, because the shared folder stays on the line. Carry over only the fix and its check, build one package from it, and run the release checks on that package.
  5. Install that package, and confirm it with real use.
  6. Retire the branch when its version has left production. Keep the tag, the package and the record.

**Close**

- A slice closes when its commit has landed, and its required checks passed on that commit. If it had a branch, the branch is gone. The review and the results can still be found. The ticket closes when its last slice has closed, and the context docs follow it.
- Ask for evidence that you can open: the small change, the check that failed without it, the same check passing, and the commit that it ran on. "Done" is not evidence.
- A feature closes after the clean-up. "On for everyone" comes one slice earlier.
- An urgent fix closes when it works in production, and the shared line has it too if it had the fault.
- When the way of reviewing or releasing changes, write the date on the plan ticket. Otherwise nobody can read the later numbers.

## What changes for the other roles

- **Architect:** big changes land in steps that each leave the system working. The design says what holds between the slices, and which old and new forms live side by side for a time. When a rule of the product changes, the architect settles that with the owner before the code changes.
- **Developer:** lands small commits on the one shared line, checks each commit by itself in a clean copy, and repairs a broken line first.
- **Design engineer:** updates the context docs from the last checked commit, never from the folder. Each temporary flag has its reason, its owner and its end in the context docs until the code is gone.
- **Owner:** decides when a group gets the feature, and when the trial is over. The second decision starts the clean-up.

## Watch for

- **A second line under another name.** It can be called `develop`, or be the feature branch of a whole team. The name tells you little. Look at where changes first come together.
- **"The agent has already checked it."** A required review stays required. Nobody gains review time by calling generated code reviewed.
- **Many drafts and few landings.** Something behind the drafts is full. Help there before you start another one.
- **A release flag that people also use in outages.** It has two jobs now, so nobody removes it. Plan a separate operations flag with a tested fallback, and retire the release flag.
- **A flag in place of an access rule.** A hidden button stops nobody. The server has to check the right.
- **A trial that is read as an experiment.** Letting a group in shows whether the feature works for them. It doesn't show that the feature is better, because no matching group stands beside it. For that, agree on the measure and the stopping rule before the start.

## Done when

- Every open slice has a commit to start from, a check of its own, and a reason why it can land alone.
- Nothing active stays off the shared line for longer than the limit, or the plan says why.
- Every temporary flag has a reason, an owner and a planned removal.
- You know what finished changes wait for, and the plan works on that wait.
- Every fix that went live from a release branch is on the shared line too, or the ticket says why it isn't needed there.

## Then open

- `cache/practices/ci_cd.md`: for building and checking.
- `cache/practices/release.md`: for going live and recovering.
- `subjects/cut_and_order_the_work.md`: when you cut the slices.
- `cache/agile/kanban.md`: when reviews pile up, and you want a limit on what is open.
- `cache/agile/which_one_fits_one_person_and_several_agents.md`: when several agents write for one reviewer.
- `cache/data/schema_evolution.md`: when a slice changes stored records.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when changes wait for the release, not for the landing.
