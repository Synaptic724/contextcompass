# V-model: planning version

Purpose
- Plan every check together with the work it proves, so that a broken join or a missed need shows up while it's cheap to fix.

Use it when
- The owner asks for the V-model, or the config locks `dev_cycle` to it.
- Someone who doesn't watch the work has to rely on its evidence, such as a regulator, a sponsor, a customer or an auditor.
- Parts from different builders, or outside systems, have to fit together, and a broken join is costly and hard to see from either side.
- A mistake at one level is expensive to find at another.

## Don't use it when

- Nobody knows yet what people need. Each early decision would be a guess with a check attached, and each lesson from real use would cost a formal change. Find out first, then add the checks.
- The requirements change every week, and nobody outside relies on the record. The record would only chase the changes.
- It's one application with few outside joins, and the whole is cheap to check. The light V below is enough.
- Nobody will keep the links current. A half-kept record is worse than none, because it looks complete.

Keep the two top checks even then: the whole system against its promises, and real use against the need.

If the setting is `locked` to the V-model and one of these is true, say so once, with the reason. The owner decides.

## Ask first

| Ask the owner | What the answer changes |
| --- | --- |
| Which V do you mean? | The name covers four things: the whole path from the need to real use, a V of test levels that often leaves real use out, a V around short cycles, and one single pass. Agree on one before you plan |
| Who outside the team relies on the evidence, and what will they ask? | Nobody: the light V. Somebody: add the formality that answers their question, and no more. If a standard or a contract applies, read it. The V-model doesn't say what it asks for |
| Who approves the promises, who accepts, who allows the release, and who judges real use? | Each decision needs a name, even if it's the same person four times |
| How sure are you about the need? | Sure: plan all the levels. Not sure: plan early looks at drafts and working pieces, with the people who will use them, before the promises are fixed. An early look tests the idea, not the finished system |
| Which outside systems do we join, and when can we reach the real ones? | This sets the order of the joins. Where the real one isn't there yet, plan a stand-in now and the real check later |
| Does anyone require an independent check, and who does it? | If it's required and nobody can do it, that work waits. Approving your own work doesn't replace it |
| How is it today, for each need? | You compare real use with this figure. Where there is none, the owner sets a level before the release, or measures a first period and sets the rule from it |

## The rules that make it what it is

Read the V across, not down. Each decision on the left has a check on the right, and the check is planned when the decision is made.

| Level | The decision, and where this team writes it | Its check | What a pass doesn't tell you |
| --- | --- | --- | --- |
| **Need** (concept of operations) | Who uses it, for what job, on a normal day and a bad day, and how anyone will know that it helped. In the HLD | **Validation** in real use | Whether every promise was kept |
| **Whole system** (system requirements) | What it must do and must never do, under stated conditions. In the HLD | **System verification**, on the release candidate | Whether these were the right promises |
| **Joins** (high-level design) | Which part keeps which promise, and what the parts and the outside systems agree on. In the HLD and the design entries | **Integration check**, with the real other side | Whether the whole system keeps its promises |
| **Inside a part** (detailed design) | How one part works. In its SDD, if it has one, and in the developer's plan | **Unit test**, or a device test for bought equipment | Whether the part gets the right input from the others |

- A **promise** is anything on these levels that a check can prove wrong: a requirement, an agreement at a join, or the design of one part.
- **Verification** asks whether the build keeps a promise. **Validation** asks whether it meets the need, in the place where it's used. Either one can pass while the other fails.

The six rules:

1. **Every promise gets its check when it's agreed, at the same level.** Later on, nobody can say what result would be a pass. And a check one level down can't see the promise.
2. **Every need gets its own look in real use.** A system can keep every promise and still miss the need.
3. **The links run both ways.** From a need you reach its promises, their checks and the results. From a result you reach the promise and the need behind it. This is called the trace.
4. **Every result names the version it ran on: the commit, and each outside part that could affect it.** A pass on an earlier version is history, unless someone says why it still applies.
5. **A failure goes back to the decision it contradicts.** A miss in real use goes to the owner, for example, and not to the developer who wrote the last test.
6. **Acceptance, release and the look in real use are separate decisions.** Each has a name beside it, even if it's one person.

Without rules 1 to 3 it isn't a V-model, whatever the phases are called. Without 4 to 6 it has the paper and not the protection. The number of levels, the formality, the tools and the timing may vary. One long pass is only one way to schedule the pairs.

**The light V** fits on one page and in the test suite:
- a short account of how people will use the system, and what will show that it helped
- promises that each name their need and their check
- tests named after the promises, run on every release candidate
- one check with each real outside system
- a look at real use after some weeks

## How to run it with this team

### Plan

1. **Start from the agreed promises, not from the tests.** A list of tests hides every promise that nobody thought to test.
2. **Decide how often you go through the V.**
   - One pass fits work with a low risk of change. It keeps the first feedback from real use until the end.
   - Otherwise settle the needs, the promises of the whole system and the main parts first. Build in short cycles. Then come back for the whole system and for real use. Each piece names the promise it serves. That link holds the V and the cycles together.
   - After the first release, each change gets a small V of its own.
3. **Put every check in the plan as work.** A check without a place in the plan gets lost.

| Check | Its place in the plan |
| --- | --- |
| Unit test | In the ticket of the piece. The piece is finished when it's joined with the rest, and its own tests and the earlier ones pass |
| Integration check | In the ticket of the side that's built last. In its own ticket when the real other side comes later |
| System check | In its own ticket, on the release candidate, with room to run it again after a fix |
| Look in real use | In its own ticket, dated after the release, with the names of the people who judge |

4. **Write the order of the joins:** what joins when, and what each join has to show. It depends on when each side can be reached. Join step by step, and check each new combination.
5. **Reserve early what isn't yours:** a partner's test service, a test copy of another system, the people who will try it, the independent checker.
6. **Plan the look in real use before the release.**
   - Name the version and the place, the situation, what counts as done, which people and how many, and each measure with today's figure.
   - The owner sets the rule for each measure before anyone reads the figures it judges.
   - Say who can stop it, how ordinary work goes on then, and where a miss goes back to.
   - Have a person watch the people who will use it, at their own work, on a busy day, and ask them first. An agent that tries the system only checks its own understanding.
   - Start with a small group, so that a problem stays small.
7. **Add formality only where it answers someone's question.**

| What you add | The question it answers |
| --- | --- |
| A baseline: promises fixed at a revision, and changed only by a recorded decision | Which promises was this build tested against? |
| The exact version, settings and environment in every result | Is the thing you tested the thing you want us to accept? |
| An independent check, designed or run by someone who didn't build the part | Could the builder's assumption hide a fault? |
| A witnessed test | Did we see it ourselves? |
| A signed acceptance, with conditions | Who decided, on what evidence, with what limits? |
| Kept records: procedures, raw results, defects, decisions | Can we check this again next year? |
| Change control: first the effects, then the decision, then the check | What else did this change affect, and was that checked again? |

Judge by what an error would do, not by the size of the change: who could be hurt, how far it spreads, how soon someone would notice, and whether it can be undone. One thread can be heavy, such as access to private data, while the rest stays light. Drop a record that supports no decision. Keep it if, without it, nobody could tell which version passed or who decided.

### Get each piece ready

Name `v_model` on the design ticket. That opens the other roles' version of this skill. A piece is ready when the ticket answers these questions:

1. Which promises does it carry, by name, and which need does each one serve?
2. Which level and which method does each check use? There are four methods: **inspection** (look at it, or read the code), **demonstration** (watch it happen), **analysis** (work it out from data) and **test** (run it, then confirm the result). Take the one that would convince a doubtful reader. A refusal on the screen doesn't prove that nothing was saved. The stored data does.
3. What result is a pass? Name a result, not a test. Say whether the limit itself counts.
4. What must not happen?
5. Which one part keeps the promise? If it spans two, one of them answers for the whole. Otherwise each side assumes that the other one does it.
6. What do both sides of each join agree on: the fields, their meaning, and what happens on failure? One sample message isn't an agreement.
7. Can the check reach the real other side? If not, write down what the stand-in (a stub or a simulator) imitates and what it doesn't, and open a ticket for the real check.

Hold the piece back when an answer is missing:
- **If nobody can write the pass rule, the promise isn't ready.** Send it back to the architect. "Fast", "easy", "secure" and "reliable" are the usual signs. Speed needs a workload, a measure, a way of counting, a limit, and a rule for when a run is inconclusive.
- **Anyone can propose a pass rule. Only the owner makes it the rule for the whole system, and only the architect for a join or a part.**
- Split a promise when its halves can fail on their own. "Labels print on time and can be scanned" is two promises. Otherwise a pass on one hides a fail on the other.
- Don't hand out a vague promise and hope. An agent turns it into a fast, confident and wrong build.

Keep the check independent of the code. An agent that writes both from the same text can make the same mistake twice, and a second agent with the same instructions can repeat it. Have the check written from the promise alone, by an agent that hasn't seen the code, with facts from outside, such as the partner's real messages. Call a check independent only when the record says who did it, what they were asked to look at, and what they found.

### Look

Go through the promises, not the tickets. For each one: which checks does it have, and what's their state on the version we want to release?

| State | What it means | What you do |
| --- | --- | --- |
| Planned | The check is written down, with its expected result | See that it has a ticket. A check can be agreed on and then never built |
| Not run | There's no run on this version | Schedule the run. An older pass doesn't fill the gap |
| Passed | A proper run met the rule | Count it for that version and those conditions, and for nothing else |
| Failed | A proper run went against the rule | Follow "When a check fails" |
| Inconclusive | Something ran, but a condition or a measurement was missing | Run it again. Don't judge by the part that was recorded. The missing values can be the bad ones |
| Superseded | A newer decision replaced the promise | Keep the result as history |
| Accepted exception | The owner allowed a gap, within limits | Keep the promise as not verified, and watch the end date |

- **A promise is verified only when every check planned for it has passed on the version to be released.**
- **A pass with a stand-in leaves the real check open.** The stand-in usually comes from the same understanding as the code. If that's wrong, both are wrong in the same way, and the check passes.
- **A unit test never proves a promise of the whole system.** It can't see what the other parts send.
- **An inconclusive run isn't a pass.**
- Read forward, from each need to its results. Every break is work that nobody planned, so give it a ticket.
- Read back, from each failure to the promise and the need it threatens. That shows who decides next.
- Count conditions, not links. "Eight of eight promises have a test" can hide a promise with two conditions and a test for one.
- Have each result written on the ticket when the run ends: the version, the conditions, the outcome, and what it didn't cover. Agents forget the run. The ticket doesn't.
- Start no more than can be checked, for example one change being built and one being checked. More agents don't raise that limit. Deciding what's wanted and checking what was made are the slow parts now.
- Report the changes that are verified at every level they touch, not the changes that agents finished.

An example. A parcel service lets customers move a delivery to another day.

| Level | Promise or need | Pass rule | State on candidate 5 |
| --- | --- | --- | --- |
| Inside a part | The cut-off is 18:00 on the day before | 18:00 is accepted, 18:01 is refused | Passed |
| Join | The route planner gets every change | The planner shows the new day. If it doesn't answer, the old day stays | Passed with a stand-in. The real check is open |
| Whole system | A parcel has one delivery day, also when two changes arrive together | One change wins, the other is refused, and one day is stored | Passed on candidate 4. Not run on 5 |
| Need | Fewer failed deliveries | At most 6% in the first eight weeks, against 9% today | Planned |

Every run so far was a pass. Still, only the promise inside one part is verified.

### When a check fails

1. Find the first link that doesn't hold. Compare what was agreed, what was sent, what was received, and what happened in the end.
2. Send it to the right place:

| What failed | Who gets it |
| --- | --- |
| A unit test | The developer of that part |
| A join, and the agreement is clear | The developer of the side that broke it |
| A join, and the agreement is unclear | The architect, who settles the meaning for both sides before anyone changes code |
| A system check, although every part did its job | The architect. No part was given the promise, or two parts each left it to the other |
| Real use, although every promise is kept | The owner and the architect. The promise is wrong, not the code |

3. Keep the results that are still true. They hold for what they tested.
4. Name the reruns on the new version: the failed check, and every check that the fix could affect.
5. Tell **resolved** from **closed**. Resolved means that someone says it's fixed. Closed means that all the reruns passed on the new version.
6. A small defect goes into the current or the next cycle. A critical one can stop the other checks until it's fixed.

### Replan

Every change enters at one decision. Send it there first.

| What changed | It goes back to | Check again |
| --- | --- | --- |
| The need, or how the system is used | The owner | The promises that came from it, their checks, and real use |
| A promise of the whole system | The owner, with the architect | Its checks, the parts that carry it, and earlier decisions that relied on the old words |
| The design, or an agreement at a join | The architect, with both sides | The checks at that join, and the system checks that pass through it |
| The code, or something it depends on | The developer of the part | Its unit and integration checks, and whatever worked before and could break now |
| The surroundings: a new supplier, a new device, new firmware | Whoever answers for that boundary | The checks that relied on the old one, and real use if people will notice |
| The contract, or a condition for acceptance | The owner, with whoever set it | Whether the old evidence still satisfies the new condition |

- **Follow the links instead of guessing.** Go down from the changed item to every check that runs through it: those run again. Go up to every promise and need it serves: those may need another look.
- This finds only what the links record. Make updating them a part of every change.
- Old results stay, with their versions. A change adds new evidence and never edits the old.
- During a release, old and new parts meet. Someone still has the old page open while the server is new. Plan a check for each combination that can exist, for as long as it can last.
- Bought equipment that looks the same isn't checked yet. Each delivery and each firmware update gets its device test.

### Close

1. **Write the summary for the version:** each promise, its checks and their state. Put what's missing, failed or inconclusive first.
2. **Show the owner what the results didn't cover.** The owner knows which of those cases happen on a busy day. Each one that does becomes a new check, with a ticket.
3. **Ask for acceptance of the whole system.** Accepted parts don't add up to an accepted system. The owner can accept, accept with conditions or for a limited use, or refuse. The record names the version, the evidence, the exceptions, the conditions, and what's still to come. Each condition gets a ticket and a date.
4. **Write down each exception:** the promise and its check, what still stands, who allowed the gap, until when, the fallback in the meantime, what's left to do, and what would reopen the decision early. The promise stays not verified until the check passes.
5. **Record the release:** which version, where, and since when. Published isn't the same as installed and working.
6. **Run the look in real use.** The verdicts are met, not met, and not yet judged when the period isn't over. Count the way it was counted before, over comparable weeks. Keep tries with help apart from tries without. Look for work that has quietly moved to someone else.
7. **When real use misses the need,** the results of the checks are still true, so keep them. Take the miss to the owner. Change the promise, check it on the new version, and look again with the same measures.

## What changes for the other roles

- **Architect:** leads the pairs, and writes every promise with its check, at the same level. In a developer's plan, looks whether each test sits at the level of its promise. Settles unclear agreements.
- **Developer:** says in the plan which test proves which promise, and names the tests after them. Tests joins with the real other side. Hands over each result with its version and with what it didn't cover.
- **Design engineer:** follows each promise to its result and back. Reports promises without checks, and checks for promises that are gone.
- **Owner:** approves the promises of the whole system and their pass rules, accepts the system, and judges real use together with the people who use it. No agent can stand in for them.
- **Links:** an agent may draft them. The design engineer compares each one with the test before it counts. The final word stays with a person, so the owner sees them before accepting.

## Watch for

| Sign | What's wrong | What to do |
| --- | --- | --- |
| Hundreds of unit tests with faked partners, and no test that touches a real outside service | All the checks are at the bottom | Plan a check with each real partner, and a system check for each promise of the whole system |
| "Accepted" is the last state that anything reaches | The top of the V is missing | Get measures from the owner, and plan the look in real use |
| An "acceptance test" that replays the promises, run by developers | It's verification under another name | Rename it. Real people at their own work are still to come |
| People liked a trial, so a promise counts as proven | A trial rarely hits the hard case | Keep their answer as an early look, and run the check |
| "Passed", with no version beside it | It says nothing about the next release | Run it again on the candidate, and record the version |
| Full marks for planned checks in a progress report | A plan isn't a result | Report what passed, and on which version |
| Criteria for accepting each part, and none for the whole | Nobody will ever judge the system | Ask the owner for them before the first part is accepted |
| Links to promises that are gone, or links nobody has touched since the first release | It looks complete, and it isn't | Have the design engineer go through them |
| A link that an agent made up | It's worse than a missing one, because it looks like proof | Treat a link as missing until someone has looked at the test |
| A survey figure used as an error rate | It shows what people feel | Take it as a new question, and count the errors themselves |

## Done when

- Every promise has a check with a level, a method and a pass rule, and every check has a ticket.
- Every check that passed with a stand-in has also passed with the real other side, or its ticket is open and in plain sight.
- On the released version, every promise is verified, or it's listed as an exception with an end date.
- The owner accepted the whole system, and the record names the version and the conditions.
- Every need has a verdict from real use, by a rule that was set first, or a date for it.
- Someone who wasn't there can go from any need to its results, and back.

## Then open

- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md`: when you doubt that the V-model fits
- `subjects/cut_and_order_the_work.md`: when you turn the pairs into tickets
- `cache/phased/waterfall.md`: when the V runs as one pass, with baselines and gates
- `cache/phased/hybrid.md`: when an outside date or slot is fixed and other choices are open
- `cache/agile/scrum.md`: when the building runs in Sprints. The checks for each piece go into the Definition of Done. A Sprint Review is an early look, not the acceptance
- `cache/agile/kanban.md`: when work flows step by step. The check of each level becomes a rule for finishing a step
- `cache/agile/xp.md`: when the tests come first and the owner helps to write them. XP doesn't keep the links from a need to its checks, so you still do
- `cache/practices/ci_cd.md`: when a pipeline runs the checks on every build. It can't look at real use
- `cache/risk_first/spiral.md`: when a trial has to settle a big risk before the promises are fixed
- `cache/risk_first/lean_discovery.md`: when nobody knows the need yet
