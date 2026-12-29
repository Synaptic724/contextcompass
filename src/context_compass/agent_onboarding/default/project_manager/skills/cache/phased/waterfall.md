# Waterfall: planning version

Purpose
- Run work in phases against agreed versions, so that others can rely on it before it is finished.

Use it when
- Others act on the agreement before the work is done, so a late change costs them: a supplier, a contract, a second team.
- The requirements can be written down now, and learning more won't change them.
- Someone outside has to see that each requirement was approved and checked.
- The owner asks for waterfall, for sign-offs, or for a fixed scope at a fixed price.
- The config locks `dev_cycle` to it.

## Don't use it when

- Nobody can say what users need until they try something. The requirements would be guesses with a signature on them.
- Changes are cheap, and nobody else acts on the plan. Then an ordered list of small tickets is enough. Agreed versions only pay off when somebody relies on them.
- The biggest risk can't be tried early. A long plan on an untried assumption breaks at the end, when most of the work rests on it.
- Something usable is needed soon. With one release at the end, nothing is usable before it. Several releases from one set of requirements can solve that.
- Every change has to reach users within hours. Then there is never a whole version to accept.

Two things don't settle it:

- Regulation alone doesn't demand phases. Short iterations give the same evidence, if they keep the same records.
- Complicated rules are no reason against phases, as long as they can be known in advance.

Most work is mixed. Run in phases what others rely on: an interface, published terms, money, a date. Run the rest in small steps, and show it early. That is a hybrid: open `cache/phased/hybrid.md`.

If the config locks waterfall and it fits badly, say so once, with the reason. The owner decides.

## Ask first

| Ask the owner | What the answer changes |
| --- | --- |
| What do you mean by waterfall? A fixed order of phases? A promise about scope, cost or date? Versions that change only by a recorded decision? | Each can exist without the others. You can promise the whole scope and still release it in pieces. Run what they mean, and no more |
| What is it for: the whole system, one release or one feature? | The gates, the versions and the schedule cover that piece, and nothing else |
| Who acts on the agreement before the work is done, and what does a late change cost them? | What nobody acts on needs no agreed version |
| Which decision, if it is wrong, would we find out last, when most of the work rests on it? | It gets a trial before the design is approved |
| Who decides each gate, each change, the acceptance and the go-live? | One name for each. The owner can hold them all |
| Does a date come from outside, such as a law or a contract? | It limits the plan. The promise goes inside it, with margin |
| Does anyone need an independent check? | Whoever did the work can't give it, and an agent can't either. Ask for a person, and wait for them |
| Will another team build to the same interface? | Agree on a version of that interface, and name who holds it. Keep one set of gates for the whole work. Each team brings evidence for its part, and works its own way inside |

Look at `required_before_code` as well. It says how much design has to exist before the build, and waterfall needs `whole`. With any other value, code can start before the design gate. Then the order of phases is gone, and only the promise and the recorded changes are left. Say that the two settings clash, and ask what the owner meant.

When you take over work that already runs, read the records and not the label. Look for these, and start with what is missing:

- the current version of the requirements, and who approved it
- gate records with evidence
- a change log with refusals in it
- test results that name a version

## The rules that make it what it is

A **baseline** is an agreed version that others rely on. A **gate** is the decision that ends a phase.

| Rule | Without it |
| --- | --- |
| Every phase has written exit criteria (what must be true at its end), and a named person decides each gate on evidence | The phase ends because the calendar says so |
| The baseline of the requirements has a version number, someone who approved it, a stated use and a way to change it | Nobody knows which promise counts |
| A baseline changes only by a recorded decision, after an impact analysis | It drifts, and nobody can rely on it |
| Test results belong to one version of the software, and lead back to requirements | "Tested" says nothing |
| Acceptance and release are two decisions | People think that it is in use, when it was only received |
| After go-live, the record of what is live stays current | The next change starts from a wrong picture |

The rest may vary:

- how many reviews there are. A small team needs one for the design
- how formal a record is. A table is enough, if it has the version, the approver, the use and the way to change it
- one release or several, once the requirements are agreed
- who holds which decision, and which tools you use

Three rules that people add are wrong:

- "No trials." Build the risky part twice: once to learn from, then for real.
- "Never go back." One step back is normal and cheap. Prevent the long way back, when the last tests show that the design or a requirement was wrong.
- "The customer sees it at the end." The owner reviews the requirements, what the design means for users, and the finished system.

## How to run it with this team

Where things live:

| What | Where |
| --- | --- |
| The numbered requirements | Sections 1 and 2 of the HLD, with a version of their own. The architect writes them |
| The gate plan, and the log of changes | The plan ticket |
| Each gate | A decision ticket, with its evidence |
| The links from requirement to check, and the results | `tests_architecture.md`, which the design engineer keeps |

### Plan

**1. Write the gate plan.** Agree on it with the owner before the conversation about the design goes into detail. How the gates fit into the design loop is in `team_onboarding/default/software_development/playbooks/adding_a_feature.md`, under "When the cycle has gates".

| Gate | It passes when | Evidence | Who decides |
| --- | --- | --- | --- |
| Requirements | Each requirement has a name, a limit case and a check. What is left out is listed. Each open question is answered, or deferred on the record | The numbered version, from the architect | The owner |
| Design | A part meets each requirement, and at least one check is planned for it. The riskiest assumption has been tried | Design entries, interfaces, what happens on failure, the trial's result, the test plan | The owner, once the architect says that the criteria are met |
| Test readiness | One identified version (the release candidate) installs in the test environment. Every planned check exists | The version, and the checks by requirement | The owner, or a person whom the owner names |
| Acceptance | Each requirement passed on that version, or its failure has a recorded decision | Results, and what happens to each known gap | The owner |
| Go-live | The outside dependencies are open, the people are told, and switching off was rehearsed | The go-live record, described under Close | The owner |

- The requirements gate comes once the need and the limits are clear. The design gate comes after the design entries and the comparison with the code.
- A gate is not a date. If the criteria aren't met on the day, the forecast moves, or the owner records that the work goes on with a named risk.
- A failed gate sends the work back to the phase that caused the problem, not to the start.
- An agent prepares a gate, and a person decides it. A text that sounds like an approval approves nothing.
- Record each gate on its decision ticket: who decided, the evidence, each criterion, the open risks, what is allowed now and what isn't yet.
- An approval covers one use. "Approved for design" doesn't allow going live.
- The yes at the design gate signs off the design. So its ticket names the HLD with its version, each SDD, and each file of the design patch with its folder. What it doesn't name is still a draft.
- Show an owner without design training what the design means for users: what they see, and what happens when something fails.
- The gates come on top of the steps that each ticket goes through. They don't replace the architect's check of a developer's plan.

**2. Be the second reader of the requirements.** Could two careful readers build different things from the same text? Send a requirement back to the architect when you find:

- an open question that nobody answered or deferred
- a product or a mechanism in the place of a need
- a word that nobody can observe, such as "fast"
- no example at the limit
- nothing about what must not happen

A check doesn't have to be an automated test. It can also be a look at the result, the owner doing the task, or a proof on paper. Have the kind written down.

**3. Get the riskiest assumption tried before the design is approved.** The architect names it. You open a ticket of its own for the trial: a throwaway version that answers one question. The decision rules are on it before it runs: "If we see this, the owner decides that instead." If no result could change a decision, drop the trial. Afterward, write down what it didn't show. Agents make trials cheap, so try more than one risky assumption.

Example: a parcel service has to send its customs forms electronically. The riskiest assumption is that the answer comes back before the van leaves.

- Written before the trial: "If every answer comes within ten minutes, the design stands. If one doesn't, the owner decides what happens to a parcel without an answer."
- Seen: three of 80 test forms got their answer after an hour.
- Decided: a parcel without an answer stays at the depot. This new requirement makes version 2. Version 1 is kept, because work was done under it.
- Not shown: how often this will happen in real use.

**4. Show something rough early.** Let the owner see a first screen or a sample result while the design is still open. Every test can pass while the need was misunderstood. When that turns up at acceptance, it costs the most to fix.

**5. Cut the pieces from the approved design.** Each requirement is in a piece on the plan, and so is its check. A piece gets its ticket when it's near, and the ticket names the requirements that it meets. The gates put the decisions in order. They don't forbid joining the parts early, so do that.

**6. Build the schedule from the work,** never backward from a wished date. For each piece, with or without a ticket, write who does it, how many days pass, and what it needs first. Count the waiting. A supplier's answer can be ten minutes of work and three days on the plan. So can an answer from the owner.

Two things are different with this team:

- An agent works on one ticket at a time. Two tickets for the same agent come one after the other, even when the design lets them run side by side. A diagram of dependencies alone shows a finish that is too early.
- Review sets the pace, not writing. If a ticket needs six changes, and two a day get a careful review, it takes three days.

```python
from typing import Optional

Ticket = tuple[str, int, list[str]]  # who does it, how many days, what it needs first


def forecast(
    tickets: dict[str, Ticket], not_before: Optional[dict[str, int]] = None
) -> dict[str, tuple[int, int]]:
    """Return the first and last day of each ticket. List a ticket after what it needs."""
    outside = not_before or {}
    free: dict[str, int] = {}  # the first day on which each worker is free again
    days: dict[str, tuple[int, int]] = {}
    for name, (who, length, needs) in tickets.items():
        ready = [days[need][1] + 1 for need in needs]
        start = max([1, free.get(who, 1), outside.get(name, 1)] + ready)
        days[name] = (start, start + length - 1)
        free[who] = start + length
    return days
```

`not_before` holds dates from outside, such as the day on which a supplier opens an account.

The **critical path** is the longest chain of tickets that wait for each other. It sets the finish. Other tickets have **slack** (or float): days that they can slip without moving it. To find the path, make one ticket a day longer and calculate again. If the finish moves, the ticket is on the path. With one developer, nearly every ticket is.

**7. Forecast first, promise later.** Keep these apart:

| Word | What it is |
| --- | --- |
| Estimate | A judgment about effort or time. It can be wrong without breaking a promise |
| Forecast | When something will happen, from the estimates and what you know today |
| Target | What someone wishes. It can't make an impossible plan possible |
| Commitment | A promise by someone who has the right to make it |

A date from outside is none of these. It is a limit, and you report the forecast against it as well.

The owner commits to a date after the design gate, when the riskiest assumption has been tried. Write down the commitment, the forecast behind it, and the margin between them.

### Get ready

Write each ticket as an assignment against one version:

| On the ticket | What to write |
| --- | --- |
| Cycle | `waterfall`. That opens the other roles' version of this skill |
| Outcome | What will exist, and who decides whether it is good |
| Input | The version numbers of the requirements and the design. Nothing else counts as a requirement |
| May | The parts to change, and the tests to run |
| May not | Change a requirement, the design or published terms. Touch another part. Add behavior that no named requirement asks for |
| Result | Code, tests that name the requirement they check, and the output of the trace check |
| If something doesn't fit | Stop, and report which requirement seems wrong or missing. Don't work around it |
| Before stopping | What is done, what is open, and which versions it was built against |

- "May not" matters most. An agent that meets an awkward case may just pick an answer. This row turns the choice into a question for the owner.
- The ticket has to stand on its own, because the next agent may remember nothing. What was only said in a conversation isn't part of the baseline.
- The developer tests its own ticket. The planned checks come on top. Have them written from the requirements, not from the code, and by a different agent with different instructions. Otherwise both can share one wrong assumption, and everything passes.
- Start a ticket before its gate only if the work is cheap to throw away, and say so on the ticket. Agree first on how much rework you accept. What is expensive to undo, such as published terms, always waits for its gate.
- Finished tickets can join the main line every day, switched off for users by a feature flag. Only the go-live decision turns them on.

### Look

1. Start with what waits for a review or an answer. That queue sets the date.
2. Run the trace check. The **trace** is the set of links from each requirement to its part, its checks and their results. The design engineer keeps it in `tests_architecture.md`.
3. Compare each outside dependency with the plan. One that has slack today joins the critical path when it slips far enough.
4. Report five things:
   - what is finished, against the plan
   - the critical path, and how long it still takes
   - the forecast as of today, next to the unchanged commitment
   - each missing dependency, and who has to deliver it
   - each decision that you need, from whom and by when

Never report a percentage. "90% done" can mean that the last ticket is on the critical path and has no end date.

```python
def trace_gaps(
    requirements: set[str], checks: dict[str, set[str]]
) -> tuple[set[str], set[str]]:
    """Return requirements without a check, and checks that name none or an unknown one."""
    covered = {name for names in checks.values() for name in names}
    strays = {check for check, names in checks.items() if not names or names - requirements}
    return requirements - covered, strays
```

`checks` holds the names of the requirements that each check covers. Both results should be empty. A stray check looks at something that nobody asked for, or it shows that a requirement is missing. The function can't tell whether a check ran, passed on this version, or tests the right thing. So somebody still reads them.

### Replan

**Someone says that it is wrong.** Find out which agreement failed before anyone changes anything. A developer's pushback goes through the same table.

| What happened | Who acts |
| --- | --- |
| The requirement and the design agree, and the code breaks them | The developer fixes the code. The baselines stay. The fixed build is a new version |
| Each part does what its own design entry says, but they don't fit together | The architect reopens the design with everyone who is affected. The owner approves the new version |
| The system does what was agreed, but the agreement misses something, or someone wants something new | The owner decides, once the impact is known. If it is approved, the requirements get a new version |
| The test setup caused the result, such as a test service with last year's rates | Whoever ran the test corrects the setup and runs it again. Nothing else changes |

Go back to the first decision that turned out false, not to the start. It isn't always in the code.

**Someone wants to change a baseline.** This is change control:

1. Write down the state before and after, and which version it changes.
2. Analyze the impact. Follow the trace from the requirement to its parts and checks. Then add by hand what the trace can't know: published terms, another person's consent, people who have to be told. Say how many of the extra days are on the critical path.
3. List the options. "Later" is one of them.
4. The owner approves, defers or refuses. Until then the old version holds, and nobody works on the request.
5. Log it on the plan ticket, even when it was deferred or refused: the reason, what would reopen it, and who watches for that. Otherwise the same request gets argued again every week.
6. Tell whoever asked, and everyone who relies on the baseline.

| Request | Raised | Decision | Effect on the baseline |
| --- | --- | --- | --- |
| A parcel without an answer stays at the depot | Day 6, by the trial | Approved on day 7 | Requirements version 2 |
| Send forms for returned parcels too | Day 12, by the depot | Deferred on day 12, because the start date stands. Look again after two months of real forms. The owner watches for that | None |

- An approved change can wait for the first release after go-live. Acceptance then runs against the old version, and users hear how to manage until then.
- Control only what others rely on: requirements, interfaces, published terms and dates. Choices inside a part belong to the developer. If a rename needs a request, people start to work around you.
- The owner replaces the change control board and its meetings. Bring what blocks work at once, and collect the rest.

**The forecast moves.** Report it the same day, as of a stated date:

- the commitment, unchanged
- the forecast, before and now, and the cause
- what doesn't help, such as more speed on a ticket with slack
- the options, each with its new finish: less scope on the critical path, a later date, or early tests against a stand-in, which squeezes the tests with the real supplier. Moving a ticket to another agent costs a handover, and more agents don't shorten a queue for review
- the decision that you need, and by when

Tie the choice to a trigger: "If the connection isn't finished on day 20, the start moves, and the depot hears it that day." Don't report "on track" because you hope to catch up. Only the person who made the commitment can change it.

**A test fails.** The repaired build is a new version. The old results stay on record as facts about the old one. Run every test again that leads to a changed part, and all the fast ones. Write down why the others didn't run.

### Close

"Done" hides four states. A signature on one is no evidence for the next.

| State | The question | Evidence |
| --- | --- | --- |
| Verified | Does this version meet the requirements? | Results on one identified version |
| Accepted | Does the owner take this version against the agreement? | A recorded decision, with its conditions |
| Released | May it be used, by whom and from when? | The go-live record |
| In use as intended | Does it run, and does it do what it was for? | What you see in real use |

1. **Accept.** The owner does real tasks, and nobody explains the screens. Record the version, the requirements version behind it, each condition and who checks it, and the gaps that are known and accepted. Say what the record doesn't decide: whether it goes live.
2. **Treat a missed need as a gap, not as a defect.** Every test passes, and the owner still can't do the job. Verification passed and validation failed, so the agreement missed something. It goes through change control. Nobody adds it quietly.
3. **Go live.** The record says:
   - which version, and what changed since acceptance
   - that the outside dependencies are open, proven with one small real case that the owner allowed
   - who was told, and what they do when something fails
   - how to switch it off, and what that can't undo, such as a form that was already sent
   - who watches what in the first days
   - who decided, and from when it holds
4. **Name what is live** (the as-deployed baseline): the versions of the software, the requirements, the design and the outside interfaces. The next change starts there. From now on, each change that goes live also changes the requirements, the design and the trace wherever it touches them. The architect and the design engineer see to that.
5. **When something breaks in use,** limit the damage first. Then sort it with the table under Replan. Find the check that should have caught it, and repair both. The owner can let releases that only fix defects go out without a decision each time, if every one is logged.
6. **Keep two claims apart in your reports.** "It works" can be true on the first day. "It helped" needs weeks of numbers beside the numbers from before, and a look at other causes.
7. **Go through the deferred requests.** Bring back the ones whose condition is met.

## What changes for the other roles

| Role | Rules that they follow |
| --- | --- |
| Architect | Give every requirement a name, a limit case and a check. Name the riskiest assumption, and have a developer try it before the design is approved |
| Developer | Build against a named version of the requirements and the design. Add nothing that no requirement asks for. Report a misfit at once. Don't work around it |
| Design engineer | Link each requirement to its part and its check. Every patch names the version that it follows |
| Owner | Decides the gates and every change to a baseline. Is asked twice at the end: once to accept, once to go live |

## Watch for

| Sign | What is wrong | What to do |
| --- | --- | --- |
| An approved document with open questions in it | It is a draft with a signature | Answer or defer each question, and approve it again |
| A gate record with a date and a name, but no criteria and no evidence | The gate was only a date | Decide it again, on evidence |
| A promised date that is older than the trial of the riskiest part | A promise about something unknown | Tell the owner, and forecast again after the trial |
| Code or a test that leads to no requirement | Someone added it quietly. Agents make that easy | Bring it to the owner as a request |
| Work that follows a version nobody has approved yet | The work runs ahead of the decision | Get the decision before more work rests on it |
| Approved changes that keep coming, week after week | The baseline froze a guess | Offer to run that part in small steps instead |
| A change log with approvals only | It may just list what was done anyway | Log refusals and deferrals too |
| Requests for renames and other inner details | Control is too tight | Limit it to what others rely on |
| Accepted long ago, and still not in use | Acceptance was taken for release | Bring the go-live decision to the owner |
| "We'll roll back", and nothing about what was already sent or paid | The plan fails when it is needed | Write down what can't be undone, and what happens to it |
| Every link in the trace is there, and nobody outside has used anything | Records stand in for evidence | Let the owner try it now |

## Done when

- Every gate has a record with its criteria, its evidence, the version and the person who decided.
- Every requirement has a check that passed on the accepted version, or a recorded decision about it.
- Every test and every new behavior leads to a requirement.
- Acceptance and go-live are two records.
- The log shows refused and deferred requests, with what would reopen them.
- The record of what is live names every version.

## Then open

- `cache/phased/hybrid.md` when only some of the work needs phases
- `cache/phased/v_model.md` when each level of requirements needs its own level of checks
- `cache/risk_first/iterative_incremental.md` when the requirements come first and the releases come in pieces
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` when the owner hasn't chosen yet
- `subjects/cut_and_order_the_work.md` when you cut the design into tickets
- `subjects/forecasts_and_promises.md` before anyone names a date
- `cache/practices/trunk_based.md` when finished work ships switched off
