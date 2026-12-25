# Iterative and incremental development: planning version

Purpose
- Run the work in short rounds that each end in one joined, tested system, and let what a round teaches change the next one.

Use it when
- Nobody can know what people need, or whether the design holds, until something real exists.
- Needs, rules or outside systems will probably change while you build.
- Someone can try a release in every round and choose what comes next.
- All the work can be joined and checked in every round, at a cost that the project can bear.
- A project that runs as one long pass keeps finding that its early assumptions were wrong.
- The owner asks for iterations or increments.

## Don't use it when

Every round pays again for joining, checking and rework. What you get for it is that wrong designs and wrong guesses show up early. That is a bad deal when:

- **The need is fixed and well understood,** and it has been solved the same way many times. One careful pass with a trial run may be cheaper.
- **Nothing is usable until one large core exists,** and that core can't be tried in parts. The rounds teach something, but they deliver nothing.
- **Nobody can try anything until the end.** Then nothing changes the plan, and the rounds are only overhead.
- **Joining and checking is slow work by hand.** Every release costs too much. Automate that first, or choose something else.
- **A contract or a regulator wants every requirement approved before design,** and changes are slow and costly. Sometimes a short first contract can bridge this: it builds a few real iterations, and the second contract is priced on what they showed.
- **Many teams share one product and can't join their work often.** They need clear, versioned interfaces between their parts first.
- **One question is open, and the path is otherwise known.** The plain way is enough: build the next usable piece, and test that question beside it.

`dev_cycle` has no name for this method, because the plain list and most cycles can work this way. If the owner asked for it and one of these is true, say so once, with the reason. The owner decides.

## Ask first

| Ask | What the answer changes |
| --- | --- |
| May what we learn change the plan, or are the stages and their order fixed? | People say "incremental" for both. Fixed stages can be right, but they don't adapt. Agree on which one this is |
| What is the smallest thing that someone could really use? | That is the first slice. If the answer is "all of it", go back to "Don't use it when" |
| What could sink this? Ask the architect and the developers too | The most dangerous unknowns go into the first iterations |
| What is worth the most to you now? | It goes next, unless it hangs on a risk that is still open |
| Who can try each release, and how often? | This sets the length of an iteration. Look for two or three real users besides the owner. Whoever chose what to build knows too well how it is meant to work |
| What has to be true about load, privacy and opening hours? | The architect needs most of this before the first slice, because it shapes the core |
| What do people need before they can leave the old way behind? | That is the smallest set for the first delivery |
| Does anyone need a firm price or date? | Run a few real iterations first, and commit on what they showed |
| Does a rule ask for a review by a person? | Reserve that person's time when you plan the iteration |

## The rules that make it what it is

The words: an **iteration** is one round of work. An **iteration release** is the joined, tested, partly complete system at its end. An **increment** is something that a person can do on this release and couldn't do on the last one. A round can be good work and hold no increment.

1. **Every iteration goes from a need to a tested result.** Requirements, design, code and tests all happen inside it. There is no "design iteration", because only something that works can show that the design is wrong.
2. **Every iteration ends in one release with everybody's finished work in it.** It runs, and every check has passed on it. It is a real part of the final system. Changes that pass alone and fail together then show up within one iteration, not at the end. The release is also the baseline: the known good state that the next iteration starts from.
3. **What you build is meant to stay.** A slice can be narrow, but it has production quality. A throwaway prototype may answer a question. Label it, and don't count it.
4. **Most iterations add something that a person can do.** One that only cleans up or prepares is the exception, and its record says so.
5. **What you learn may change the needs, the design and the plan.** If it may not, you are building a fixed plan in stages. Call it that.
6. **You plan an iteration shortly before it starts.** You know the most then. Plan in detail only as far as you can see.
7. **Every check stays, and all of them run on every release.** Each increment changes code that earlier ones rely on.
8. **If the end date is fixed (a timebox), it holds, and the scope moves.** Drop the lowest piece. The system then reaches a stable, tested state on the day that was planned. Most teams fix the date. The method also works without it, as long as every round still ends in a release.

What you may set for each project:

| You may set | How to choose |
| --- | --- |
| How long an iteration is | One to six weeks is usual with people, and they don't all have to be equally long. Rounds of several months miss the point. For this team, see the next part |
| How often a release reaches real users | Decide it apart from the length of an iteration. See "Deliver" |
| What leads, risk or value | Use both. Let risk lead in the early iterations, and value later |
| Who may change the scope during an iteration | Only the team, and only by cutting. If the project runs Scrum, the Product Owner and the Developers may renegotiate it, as long as the Sprint Goal is safe |
| Roles, meetings and fixed documents | The method has none of its own. If the owner wants them, look at Scrum |

## How to run it with this team

### What is different with agents

| With people | In this team |
| --- | --- |
| Building fills most of an iteration | Building is quick. Joining, checking, and people trying it set the pace. Make an iteration as long as the owner and a few real users need to try a release. Faster building doesn't bring their answers sooner |
| The fixed date never means overtime. If the normal pace isn't enough, they do less | The owner's time is the one to protect, and that of any person who reviews. If they can't keep up, do less |
| Everybody integrates often | There is one shared folder. Let pieces go in one at a time, and run every check after each one |
| The team remembers what was agreed and learned | Agents forget when a conversation gets too long. The iteration plan, the control list and the release record are the memory. Write things down when they happen |
| A second person reviews | The checks by the architect and the design engineer still help, but an agent's review isn't an independent one. Where a rule asks for a person, wait for that person. Where nobody exists, write "not independently reviewed" in the release record. That label never replaces a review that a rule asks for |

### Plan the effort

Do this once, before the first iteration.

1. Take four things from the HLD, and ask the architect for what is missing: the vision in a few sentences, the ten most important needs, the quality needs that shape the core (such as load and privacy), and the risks. Working in iterations never meant working without requirements. Expect most of the other needs to turn up in the first few iterations, while code is already being built.
2. Write the **risk list**: what could go wrong, why it matters, which test with the real thing settles it, and in which iteration.
3. Write the **control list**: everything that is still needed, in order. Features, redesign and open problems all go on it. The top is detailed enough to build. The rest is one line each. A rule that must always hold, such as privacy, is not an item for later. It becomes a check on every release.
4. Write the **increment map**: who will be able to do what, in which iteration, and when real users get it. Tell the owner that it is a forecast, and that the control list can change it.
5. Give time and cost as a range. At the start, an estimate can land anywhere between a quarter of the real figure and four times as much. It gets usable after a few iterations, about 10% to 20% of the way in. Don't promise that the whole will be done sooner. What comes sooner is the first useful part.

An increment map, for a garden shop that starts to take orders for pick-up:

| Increment | Who can do what | Expected in | Real use |
| --- | --- | --- | --- |
| 1 | A shopper orders one plant, and stock never falls below zero | Iteration 1 | With increment 3 |
| 2 | A shopper orders several items. Staff mark an order as picked up | Iteration 2 | With increment 3 |
| 3 | Staff find the open orders from the paper book in the system | Iteration 3 | After iteration 3, when the paper book goes |
| 4 | A shopper pays online, and gets the money back after canceling | Iterations 4 and 5 | After iteration 5. Paying without a way back isn't safe |

What `required_before_code` does to this:

| Setting | What it means here |
| --- | --- |
| `whole` | The design comes first, and the iterations test it. Agree with the owner that what they show may change the design. If it may not, rule 5 is broken, and this is a fixed plan in stages |
| `part` or `new_only` | The architect first settles the quality needs that shape the core, with a small set of features that stands for the rest. Everything else is designed when its iteration comes up |
| `none` | Nobody has to design first. Still settle the quality needs that shape the core before the first slice. Load or privacy that turns up late means reworking the architecture |

### Plan one iteration

Do this shortly before it starts, from the newest control list.

1. **Choose by risk and by value.** The architect and the developers say what is most dangerous. The owner says what is worth the most. You need both, because neither side sees the other half well. If value chooses alone, load and other hidden risks get put off. Risk isn't only technical. In a new product, the biggest one may be whether people can use the screen under pressure.
2. **When the owner wants something that hangs on an open risk,** say what it waits for, and place it after that risk. The owner still decides when its turn comes.
3. **Cut the work into slices.** The rules are below.
4. **Fix the end, and keep time back.** A piece also needs its plan check, its docs patch, its context docs and someone who tries it. Otherwise building takes all the time.
5. **Write the plan down,** like the one below.

How to cut:
- **Go through every layer, to something that a person can do** (a vertical slice). "The database layer" is not a slice. Nobody can try it, so you find out late that it is wrong.
- **Make the first slice a small working skeleton.** It touches the key parts that everything later depends on. It is simple to build. Someone could do a real job with it. It leaves out special cases, and it may have restrictions as long as it stays usable. Stop there. Early code is often rewritten, and the polish is lost with it.
- **Too big? Make it narrower, not shallower.** Change one thing at a time: who can use it, which cases, which channel, which place or group, which extras. Keep the real outside systems in the path.
- **Too thin?** Ask the people who would use it. If it wouldn't let them finish a real task, it is.
- **A step by hand is fine when everybody agreed that it is part of the job.** It isn't fine when people have to redo what the system was supposed to do.

Some work can't be cut like that. Plan it and label it. It isn't an increment:
- A **probe** (a spike) answers one question, and stops at the answer.
- A **stand-in** (a stub) shows how your side behaves. It can't show how the real system behaves, so it never settles a risk about that system.
- **Groundwork** makes a later increment possible, such as a new structure for the data.
- **Pieces that are only safe together:** a gift card that can be sold but not used must not go live. Plan iterations that end in learning, deliver the pieces together, and tell the owner so.

An iteration plan for the garden shop:

| Field | Iteration 2 |
| --- | --- |
| Ends | Friday, with one release on the test copy |
| Goal | A shopper orders several things at once, and the stock stays right |
| Pieces, in order | 1. Several items and amounts in one order. 2. Staff mark an order as picked up. 3. *Drop this first:* the page remembers the shopper's name |
| Risk that it settles | Does the stock rule hold when one order takes five of the same plant? |
| Not in it | Online payment. Gift cards, the owner's new idea, went onto the control list |
| Must pass at the end | Every check from iteration 1, and the new ones |

### Get a piece ready

A piece is one slice, or one labeled step of groundwork, on one design ticket. It is ready when:

1. One developer can understand all of it. If not, cut it again.
2. The ticket says who will be able to do what, and which cases are in and out.
3. **The expected results are on the ticket before anyone builds:** the situation, what happens, and what must not happen. Take them from the design entry and the owner. Code can pass every check that its own developer wrote, and still do the wrong thing.
4. **The ticket names the older rules that the new case meets.** A rule can be right for a narrow slice and wrong for the next one. The shop's first stock rule counted the lines of an order. That was right while every line was one plant. With five of the same plant, stock can fall below zero, and every old check still passes. Ask for checks on the new case, and on how it meets what is already there.
5. The real outside systems can be reached, at least their test systems.
6. Everyone who has to check it has time in this iteration.

A reading job beside the build can pay off: "List every place where an order can be canceled. Change nothing." An agent does that cheaply, and a missed place is expensive. Have the list checked against the code. Turn what it finds into expected results in the same iteration.

### Look

- **Did every check run after the last piece went in?** All of them, not only the new ones.
- **What waits, and for whom?** Start with one piece in review at a time. When pieces wait for the architect, the design engineer or the owner, hand out less. Allow more side by side when the number of increments goes up while the queue and the number of old checks that break stay flat. Name one owner for each part that such pieces share.
- **Does it still fit?** If not, drop the lowest piece, put it back on the control list, and write that down.
- **New wishes wait.** They go onto the control list for the next plan, also when they come from the owner. The exception is a delivery that broke something for real users.
- **Rework is normal, but it isn't an increment.** A draft that was sent back or thrown away adds nothing yet. A piece that isn't checked by the end goes back on the control list, even when its code exists.

### End the iteration and replan

1. Have a developer join everything, run every check, and tag the commit. Put the release where people can try it with made-up data.
2. List what a person can do from start to end on this release. Take it from checks that ran, not from memory, and not from parts that each pass alone. Compare it with the list of the last release. What is new? What is lost? If a task got lost (a regression), the release isn't done.
3. Let the owner and a few real users try it. Write down what was slow, confusing or missing.
4. Ask the developers what was hard to change. Put a redesign task on the control list, and tell the architect, when you hear one of these:
   - A change was hard to design, build or debug.
   - A change couldn't stay in a few places that are easy to find.
   - A change to a table of data wasn't quick and easy.
   - Changes get harder with every iteration, not easier.
   - A quick fix is older than one or two iterations. Until then it is fine, because it saves a redesign in the middle of a build.
5. Write the release record. "Iteration 2 is done" hides what was added, reworked, dropped and learned.
6. Put the top of the control list in order again with the owner. Keep the old lists. Together they show later why the plan changed.

| Field | End of iteration 2 |
| --- | --- |
| Release | `iteration-2`, on the test copy. Nobody relies on it yet |
| New, from start to end | A shopper orders several items. Staff mark an order as picked up |
| Reworked | The stock rule. It counts plants now, not order lines |
| Checks | All of them, from iterations 1 and 2, passed on this release |
| Drafts | Two sent back, both for the stock rule. None is waiting |
| Dropped | "Remember the shopper's name", back on the control list |
| What people said | Staff want to see who is coming today |
| What was hard | The stock rule sat in three places |
| Control list | Added: today's pick-ups, and one place for the stock rule. Back: remember the name |
| Review | Not independently reviewed |

**Tell the owner what people can do now** that they couldn't do before: "Shoppers can order several items. The page is faster, but it does nothing new." Don't report iterations, tickets or pull requests as progress. Four good iterations can hold one increment.

### Deliver

Most iteration releases stay internal. Putting one into real use is a separate decision. Doing it again and again with more capability is called incremental delivery. When feedback from real use chooses the next one, it is evolutionary delivery. Ask:
- Can people take in a change this often?
- Can they do real work with only a part of the product?
- Do they have everything that they need to switch? If using the old and the new way side by side brings back the problem that you are solving, wait until they can switch completely.
- What does one delivery cost? A day of work by hand makes frequent delivery expensive.

Keep four facts apart for each increment. Each one needs its own proof:

| Fact | Proof |
| --- | --- |
| **Integrated and checked** | It is in a tagged release, and every check passed on that release |
| **Accepted** | The owner says that it does what was wanted. Note which release it was, which checks passed, and what the owner tried |
| **Released** | That exact release runs where real users can reach it |
| **Used, with the effect that was meant** | Real users do the task, and it helps them |

Measure something real after each delivery, and let it change the control list. A number from before and after is weak, because other things change too. It still beats no number.

When a delivery breaks something:
1. Put the last good release back. Keep the broken one to find the cause.
2. Have the missing check added, and see it fail on the broken release.
3. Put the fix at the top of the current iteration, and drop the lowest piece to keep the date. Release it as soon as every check passes, also outside the rhythm when waiting would hurt people.
4. Ask why the old checks missed it, and which others have the same gap.

### Change what every earlier increment relies on

Sometimes a new increment needs a change under everything, such as a second shop where the data only knew one. The architect changes the design, and says which earlier promises have to be checked again. You plan the change in stages. Each stage ends in its own stable release:

1. Write to the old and the new place, and copy what is already there.
2. Read from both, and report every difference. People still get the old answer.
3. Switch when no difference has shown up for long enough to cover every normal pattern, such as a full week.
4. Remove the old place.

None of these stages is an increment. Tell the owner beforehand that they add nothing new to do, and which increments they make possible.

### Close

The effort ends when the control list is empty, or when the owner stops it. Stopping early still leaves something of use, because every iteration ended in a system that works.

Bring the method itself back to the owner when one of these happens:
- A release has become very expensive to make.
- Nobody gives feedback anymore, so the plan has stopped changing.
- What is left is one piece that can't be divided.
- Someone outside has fixed the scope and the date.

## What changes for the other roles

They have no version of this skill. Copy their rows onto each design ticket.

| Role | What changes |
| --- | --- |
| Owner | Chooses what comes next shortly before each iteration, and lets new ideas wait for the next one. Tries every release. Accepts each increment as a step of its own |
| Architect | Designs early what the main quality needs demand, with a small set of features that stands for the rest. Everything else follows the increments. Expects the design to change: the overall structure usually lasts, and the details below it often get redone. Names the most dangerous unknowns |
| Developer | Builds narrow slices at production quality, simple overall and in small parts that are easy to change. Reworks earlier code as part of a new increment. Runs every check, old and new. Says early when a piece won't fit, and says what was hard to change |
| Design engineer | Updates the context docs in the same iteration as the code, and notes the release in which a change took effect. During a change in stages, the docs say what is true at the end of each stage |

## Watch for

| What you see | What it is | What to do |
| --- | --- | --- |
| "Iteration 1: requirements. Iteration 2: design." Or a full schedule of every iteration before there is code | One long pass with new labels. This is one of the most common mistakes | Start the first slice, and plan only the next iteration in detail |
| A firm date for the full scope, before one iteration has run | A promise without proof | Give a range, and run the first iterations |
| Tickets by layer. Big schemas, modules or endpoints that no user path calls yet | Layers, not slices. Agents make them fast | Cut again by what a person can do |
| Only easy, visible pieces in the first iterations | The dangerous questions are being put off | Move the top of the risk list up |
| A risk is marked as settled, and the test ran against a stand-in | It is still open | Test with the real system |
| A demo gets thrown away, and "we'll do it properly later" | A prototype in the place of a release | Finish the slice, or label it as a probe |
| Release notes list tickets or pull requests, and no new task | Activity is being counted | Ask what people can do now |
| The same screen is reworked again and again | Rework costs agents little, so it multiplies | Count the increments beside it, and ask the owner if another round is worth it |
| The end moves by "a few days", and no dropped piece is on record | The date doesn't hold | Drop the lowest piece |
| Pieces wait for review at the end of every iteration, or get older than one | Building outruns checking | Hand out less, in smaller pieces |
| A piece was accepted, and only its own checks ran | What worked before is unprotected | Run them all |
| Checks and their expected values came in the same commit as the code, with nothing written before | Nobody decided what they should promise | Write down the expected results, and check the code against those |
| A "temporary" fix lives on, and changes around it get slower | The design is under strain | Add the redesign task, and tell the architect |
| Nobody has asked about load or privacy, "because we work in iterations" | The core takes shape without them | Ask now, before more is built on it |
| A part "will be joined later" | The surprises are being saved for the end | Join it in this iteration, or don't call it done |
| The control list looks the same as a few iterations ago | Very predictable work, or a fixed plan in disguise | Get feedback from real users, or call the plan what it is |

When you take over a project, or have lost your memory, trust the records and not the labels:
- Is there a row of tagged releases, and does each one run?
- Does the list of tasks that people can do get longer?
- Is everybody's work in every release?
- Does the set of checks grow, and does all of it run each time?
- When work didn't fit, was a piece dropped, or did the date move?

## Done when

An iteration is done when:
- All finished work is in one tagged release that runs.
- Every check passed on it, old and new, and no task got lost.
- The owner has tried it, and what people said is written down.
- The record keeps added, reworked, dropped and learned apart.
- The control list is up to date, and the owner has seen its top.

The effort is done when:
- The control list is empty, or the owner has stopped it.
- The four facts are on record for each increment, with their proof.

## Then open

- `subjects/cut_and_order_the_work.md` when you cut and order the next pieces
- `subjects/keep_work_flowing.md` when pieces wait or get stuck
- `subjects/forecasts_and_promises.md` when someone wants a date or a price
- `cache/practices/ci_cd.md` when joining and checking still takes work by hand
- `cache/practices/which_one_fits_release_frequency_and_control.md` when you decide how often a release goes into use
- `cache/data/schema_evolution.md` when a change under everything touches live data
- `cache/risk_first/evolutionary.md` when measured use should choose the next step
- `cache/risk_first/spiral.md` when one risk could sink the whole investment
- `cache/agile/scrum.md` when the owner wants roles, events and rules on top of this
- `cache/agile/xp.md` when the team needs practices that make each release cheaper
- `cache/agile/kanban.md` when increments fit, and fixed rounds don't
- `cache/phased/waterfall.md` when everything is fixed and one careful pass is enough
- `cache/phased/hybrid.md` when gates are fixed outside and there is still room to learn inside them
- `cache/risk_first/which_one_fits_large_uncertain_efforts.md` when the choice of the cycle is open again
