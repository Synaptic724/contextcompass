# CI/CD: planning version

Purpose
- Plan pieces that can land alone, keep the shared line usable, and see where finished work really waits.

Use it when
- Pieces pass on their own and fail when they come together.
- The shared line is broken, or nobody can say which commit last worked.
- A ticket says "done", and nobody knows whether the change is live or whether it works.
- The owner asks for continuous integration, continuous delivery, continuous deployment or "CD".
- A release went wrong, and there is work to hand out.

## Don't use it when

- **There is no repeatable check yet.** A rule to land often then gives you a line that is always broken. Plan one piece first: a quick build, and a check of the riskiest place where two parts meet. Every developer has to be able to run it and repair it.
- **Someone from outside sends a change now and then.** A branch with a careful review keeps such an experiment away from the product.
- **The product is stable and rarely changes.** Keep the shared line and its checks, and leave out the rest. A small proven build, a few release checks and a release that someone chooses now and then cost less than a full pipeline.
- **Only for continuous deployment: the result shows up late, the effect can't be taken back, or several parts have to move as one.** The other two practices still work there.

## Ask first

1. **Which practice does the owner mean, and for which changes?** There are three, and "CD" stands for two of them. Write the name and the scope on the plan ticket.
2. **Where did the last finished change wait?** It can wait to land, to get ready, for a yes, or for a sign that it works. Each wait has its own cure. See "Look" below.
3. **Who has to say yes, and what do they know that a check doesn't?** A yes that adds nothing is only a wait.
4. **What can't be taken back?** Think of messages, payments, and records that other people have already used. Changes that touch these get a path of their own.
5. **Who looks at the result, until when, and who may stop it?**
6. **Does a rule ask for an independent review?** Find out who counts as independent, and when they have time.
7. **How many parts are installed on their own, how many changes are open at once, and what does a failure cost?** These three decide how much control you need. The number of agents alone doesn't. With one part, it is enough to put the landings in order. With several, also plan the order in which their versions go live.

## The rules that make it what it is

To land a change is to put it on the shared line, often called `main`. When the owner names a practice, its rules have to hold. The rest is free.

| Practice | What has to hold | What the project can choose |
| --- | --- | --- |
| **Continuous integration** | Everyone who is working lands small changes on one shared line, at least once a day. An automatic build with tests checks each landing. A broken line gets repaired promptly | Direct commits or short branches, the tool, how reviews work, and which tests are in the fast group |
| **Continuous delivery** | The product can be released at any moment. The checked package can be identified, fetched and installed by a repeatable path. Every required check covers what ships | How many stages there are, who chooses the release, and how often users get a new feature |
| **Continuous deployment for named classes** | A qualifying change goes live by a standing rule, and no person chooses it. The rule may still hold a change back, stop a rollout, and pass on exceptions | The size of the rollout steps, an approval before users see a feature, the hours, and which changes take another path |

- If a person picks each package, it is continuous delivery, even when the installation runs by itself.
- All three fit inside any development cycle, also one with formal gates. But where a person has to approve every single package, that kind of change is on continuous delivery. What clashes is an endless wait before landing, a long-lived branch, and a last phase in which everything gets put together.

The developer works by these same rules. This is what each one means for your plan:

1. **Everyone lands small changes on one shared line.** A piece that can't land alone isn't ready to hand out.
2. **Check the combination that will land, then the commit that landed.** When two pieces are ready together, say which one lands first. The second one runs its checks again on the new line. An older check or review was about another program.
3. **A broken line gets repaired first.** Hand out the repair before any new piece, because whatever starts now starts from something broken. Open pieces go on if they don't depend on the broken part.
4. **Build once. What was checked is what goes live.** A package that is rebuilt on release day needs its checks again. So run the slow checks before that day, and keep the package.
5. **A missing answer is not a pass.** A check that was skipped, that never ran, or that passed only on the second try is open work.
6. **Old and new have to work together before anything writes the new form.** Plan at least two landings, with a look at the running system between them. The usual names are two-phase deployment, and expand and contract for stored data.
7. **Installed, switched on, used and working are four facts.** A ticket names the one that it promises, and closes on that one.
8. **Stopping, going back and putting things right are three jobs.** After a failure, each one needs an owner. The usual names are containment, rollback and reconciliation.
9. **Automatic release is for a named class, under a written rule.** The owner agrees to the rule before the first change goes out by it.

## How to run it with this team

Some habits in this practice exist because people do the work. This is what replaces them:

| With people | With this team |
| --- | --- |
| Land at least once a day, so that changes meet while they are small and fresh | Keep that limit. Also land a piece before its agent's conversation ends, because the reasons end with it. When other changes keep landing ahead of a piece, cut it smaller or find out what it waits for |
| The whole team turns to a broken line | You name one developer for the repair |
| Someone on duty watches a release | An agent whose conversation has ended watches nothing. Write on the ticket who or what looks, at what, and until when |
| A colleague reviews | An agent that checks its own work has done a self-review. If a rule asks for an independent person, the piece waits for that person |

**Plan**

First find out where the project stands. Follow three recent changes from the commit to the user: an ordinary one, one that waited, and one that failed. Note who made each next decision, and on what evidence. The first broken link is the next thing to improve. A new project starts with one thin path instead: one small change, built from a commit, installed, checked, and seen to work. Add deeper checks where they would catch a real risk.

1. **Cut pieces that can land alone.** The product works after each one. Each one can be checked by itself, and taken out again by itself. A big piece can land in several steps that each keep the product working. That is one ticket with several landings, and one hand-over at the end. So an owner who wants big pieces can have them together with "at least once a day".
2. **Put the riskiest meeting point first.** When two changes meet early, there are few suspects if they fail.
3. **When both sides of a contract change, plan three pieces.** First the reading side accepts the old and the new form. Then the writing side starts to use the new form. Last, the old form goes. Between the first two, someone confirms that the new reader runs everywhere: in every copy, in every background worker, and in the version that you would go back to.
   - Example: a parcel service adds "leave it with a neighbor" to its delivery jobs. First, the drivers' app and the worker accept jobs with and without it. Then the website starts to write it. The old form goes when no waiting job and no supported version needs it.
   - If old and new versions never meet, both sides can change at once. The developer can tell you. If everything can stop for one planned move, both sides can change at once too. Then plan a rehearsal of the move and of the repair, because going back may not work.
4. **A piece that isn't usable yet lands switched off.** Plan its check with the feature on and with it off. The removal of the switch is a piece too.
5. **Sort the pieces by what they can damage.** Wording and layout take the ordinary path. Payments, messages, stored data and access rights take a path with a decision of its own.
6. **Limit what is open to what can be checked** (a work-in-progress limit). Count a piece from the moment a developer gets it until it has landed, its checks have passed and its ticket is closed. Waiting drafts, repairs and interrupted work count. Two agents on one result are one piece.
7. **When several parts are installed on their own, keep one list for the release.** It says which version of each part runs where, and what has to be there before the next part may go. The order of the landings isn't enough, because these parts meet in the running system.

**Get ready**

Hand a piece out when its ticket says:
- the commit that it starts from, whose required checks passed
- what someone can see afterward, and what must still hold
- the checks by name, the slow ones too. A slow check that is needed stays required
- what stays switched off
- who reviews it, if a rule asks for that, with the time reserved
- what can't be taken back, and which version is the way back

When the piece also goes live, settle these:
- which step the checks are good for. A pass for an installation with the feature off is not a pass for opening it to everyone
- who decides to install it, to switch it on, and to show it to more people. These are three decisions, and they can have three owners
- how long that yes lasts. After that, it takes a new one
- what stops the rollout at once, and who may go back. That right must not end when the release window closes
- what gets looked at, and until when. Twenty minutes of watching say nothing about a job that runs once a day

Hold these back:
- a piece that builds on a broken part of the line
- a second piece that changes the same files as an open one. In one shared folder, the edits mix before there is a commit to check

**Look**

1. **The line.** Everyone has to be able to see two commits: the current one, and the last one whose required checks all passed. If they stay apart, ask who is repairing the line.
2. **The waits.** Ask of each open piece what it waits for:

| It waits | The sign | What helps | What doesn't |
| --- | --- | --- | --- |
| To land | Finished pieces sit. Checks and reviews go stale, because the line keeps moving | Smaller pieces, reserved review time, one landing at a time | A faster release rhythm |
| To be ready | It has landed, and the package or its slow checks aren't finished | Start those checks at the landing, and keep the checked package | One more approval |
| For a yes | It is ready, and nobody has decided | An earlier window, or a standing rule if the yes adds nothing | Faster tests |
| For a sign | It is live, and nobody has used it, or the answer comes from a later job or another company | Controlled test input, a longer watch, a smaller group | More deployments |

   When checks take long, ask how much of it is the test and how much is the wait for a free machine. Removing a test doesn't shorten that wait.
3. **The unknowns.** Look for a skipped check, a message whose delivery nobody can confirm, and a live request that someone started and nobody finished. Each one needs a name beside it.
4. **The numbers,** if there are enough releases to count. These are the five delivery measures, known as the DORA metrics:

| Measure | How to count it | The trap |
| --- | --- | --- |
| **Change lead time** | For each change, from its commit to the first live deployment that carries it | A squashed or merged commit hides the time before it. Going back to an old version carries no new change |
| **Deployment frequency** | Live deployments of one service in a period. Count a rollout once, when it first serves | It rises when you repair things |
| **Failed deployment recovery time** | From the start of a failure that a deployment caused to the moment when real use works again | "Rollback complete" isn't the end of it |
| **Change fail rate** | Deployments that needed immediate action, out of all deployments | An outage at a supplier isn't in it. A build that was stopped before it went live isn't either |
| **Deployment rework rate** | Unplanned deployments because of a live incident, out of all deployments | One failure can cause two of them |

   - Example: a team makes ten planned deployments in a month, and one fails. The team goes back to the old version that evening, and installs a fix two days later. That makes 12 deployments, a change fail rate of 1 in 12, and a rework rate of 2 in 12.
   - Fix the service, the period, and the start and end points before you count. A new way of counting isn't an improvement.
   - Read them together, for one service, to find where to look. They aren't targets. They can't judge an agent, and they can't rank unlike services.
   - Say how many cases a number rests on. Leave an unknown end open, and show it.
   - Older reports have "time to restore service". That one counted every outage, also those that a supplier caused. Don't compare it with failed deployment recovery time.

**Replan**

- **The line is broken.** Give the repair to one developer before any new piece starts. Open pieces that depend on the broken part wait, and the others go on. A package from before the break can still go out, if it qualified and is known not to contain the broken change.
- **The line breaks often, or repairs take long.** Look at the shared checks before you start more pieces side by side.
- **The same kind of failure keeps showing up late.** Plan a piece that moves this check to the earliest stage that can show it reliably. Some checks have to stay late, because they need real conditions.
- **Finished work waits for a yes.** Bring the owner the choices: leave it as it is, add a window, or write a standing rule for a narrow class. Start with a class that changes no stored data and sends nothing.
- **The owner wants a standing rule.** Write these on the plan ticket: which changes are in the class, which checks must have passed on this package, the hours, what blocks it, what stops it, who can respond, and who gets the exceptions. When one of these is unknown, the change waits.
- **Something new arrives: an outside approval, a payment change, a move of stored data.** Take that kind of change off the automatic path. The rest goes on as before.
- **A release failed.** Plan these as separate pieces, each with an owner:
  1. Stop the harm, and confirm in the running system that it stopped.
  2. Go back to a version that can read what is there now. If there is none, repair forward.
  3. Confirm the recovery with new real use.
  4. List every effect of the failed version as right, missing, doubled or unknown. Put each one right, or name who will.
  5. Fix the cause, with a check that would have caught it.
  6. Trying again is a new decision, with a new package and a new watch.

**Close**

- A piece closes when its last commit has landed, its required checks passed on that commit, and the context docs follow it.
- A ticket that promised something to users closes on their use, not on the installation.
- An incident closes when steps 1 to 5 above each have an answer. "The old version is back" only answers step 2. Its record has four times: when the harm stopped, when the old version was serving, when users could work again, and when the last effect was settled.
- When an agent stops halfway, the ticket names the exact commit, what is running with which settings, every open effect with its original ID, and who decides next. The next agent looks for the effect of an unfinished live request before it repeats the request.

## What changes for the other roles

- **Architect:** big changes land in steps that each leave the system working. The design says what holds after each step. When a change alters what people can rely on, that is a design decision of its own. It doesn't slip in with a release.
- **Developer:** leads this practice. There is one shared line. The developer checks each commit by itself, in a clean copy, because the shared folder also holds the unfinished edits of other agents. A broken line gets repaired first.
- **Design engineer:** updates the context docs from the last checked commit, never from the folder.
- **Owner:** decides what users get and when, which kinds of change may go out without a question, and who may stop a release. Ask the owner only where the answer adds something.

## Watch for

- **Green branches, and one big merge at the end.** Look at when each change really landed. Cut the work, or get reviews done sooner.
- **An approval that is older than the change or the line.** It was given for something else. Get the affected part looked at again.
- **A release without errors and without users.** No attempts means no evidence.
- **"Rollback complete", while an old worker still runs.** Ask for the list of what is really running.
- **A settings change that is treated as harmless.** It can start code that was installed weeks ago. Plan it like a release.
- **Deployments go up.** Count how many of them were repairs.
- **More drafts, and the same number of checked landings.** Checking is the limit, not writing. Start fewer.
- **An approval step that never said no.** Ask what it adds.
- **A pipeline that nobody owns.** Its steps, settings and flags are software too. Name an owner, and remove what is no longer used.

## Done when

- The plan ticket says which of the three practices the project uses, for which changes, and who decides.
- Every open piece can land alone, or the plan says what it waits for.
- Anyone can find the last checked commit.
- Every wait has a cure that fits it, or is a question for the owner.
- Every unknown result has an owner.

## Then open

- `cache/practices/trunk_based.md`: when pieces need flags, or when branches live too long.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: before you offer the owner another release rhythm.
- `subjects/cut_and_order_the_work.md`: when you cut the pieces.
- `cache/data/schema_evolution.md`: when a piece changes stored data that old and new versions share.
- `cache/agile/kanban.md`: when work waits for checks or reviews, and you want to limit what is open.
- `subjects/keep_work_flowing.md`: when a piece is stuck.
