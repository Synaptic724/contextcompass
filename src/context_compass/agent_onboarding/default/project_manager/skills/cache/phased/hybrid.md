# Hybrid delivery: planning version

Purpose
- Hold a few commitments fixed and keep the rest open, so that what the team learns reaches the fixed decisions in time.

Use it when
- Some decisions are expensive to reverse, and people already act on them. Others get better with evidence from the work.
- A fixed date, a contract, money in steps or an outside check sits next to work that nobody can specify yet.
- A building, hardware or a supplier moves more slowly than the software.
- The owner asks for stage gates around sprints, or the config locks `dev_cycle` to it.

## Don't use it when

| What you see | What to do instead |
| --- | --- |
| Nothing is expensive to reverse, or nobody plans against it | Plain iterations or flow, with the checks that are required anyway |
| Nothing is left to learn | One plan in phases |
| A rule demands a complete design before any building | Phases, or a V-model |
| Everything changes every week, even what the fixed part should protect | Plain iterations |
| Nobody outside the team will look at anything until the end | Find someone who will. Without them, it turns into the first failure under Watch for |
| The person who decides won't come to the gates | Settle that first. One missing decision maker is enough to sink it |
| Both kinds of decision exist, but no evidence can reach the fixed ones in time | Change the arrangement. A new name won't help |

- A fixed date alone doesn't need a hybrid. Put first what has to exist by that date, and forecast after every iteration. That is enough while nobody plans against a decision in between.
- Look for the strongest reason, and don't count reasons. One date that several people depend on can justify a hybrid.
- It is a choice for one piece of work, not for the team. The next piece may need none of it.
- It costs something: two horizons to plan, gates to prepare, and changes to route.

If the config locks hybrid and it fits badly, say so once, with the reason. The owner decides.

## Ask first

Go through the decisions with the owner. For each one, ask them to finish this sentence: "Once I act on this, changing it will cost us ..."

| Ask | What the answer means |
| --- | --- |
| Who has already acted on it, or will soon? | People were booked, a contract was signed, or the public was told: it is fixed |
| What does it cost to reverse, and when does that cost jump? | Still cheap: keep it open, and put a gate just before the jump |
| Who can change it, and how? | Nobody knows: write "unknown" and find out. Don't make up a name |
| Could evidence from the work still change it in time? | No: don't plan a trial for it |
| Which open decisions may the team make without asking you? | None: then nothing is really open |
| Could the date move, and would you pay for all of it now? | Yes to both: plain iterations with a forecast are enough |

Sort by what a change costs and who pays for it, not by how important it feels.

Look at `required_before_code` as well. With `whole`, everything is designed before the first iteration. If that design leaves nothing open, the iterations have nothing to learn. Tell the owner. With `none`, code can start before anybody has worked out what is fixed, such as an interface that a supplier builds against. Say that the two settings clash, and ask the owner.

When the owner says that the work is already hybrid, look for three records:

- a commitment with a name beside it
- an open choice that evidence changed
- something that joins the two, such as a trial that changed the next decision about money

A schedule next to daily meetings shows none of them. If the records show something else, report both: what it is called, and what they show.

## The rules that make it what it is

1. Every fixed commitment has a reason, a name for who can change it, and a way to change it.
2. At least one decision that matters stays open. Whoever holds it changes it on evidence, without change control and without asking those who hold the fixed ones.
3. Every iteration ends in integrated, tested, working software. Documents and prototypes don't count.
4. Evidence from the iterations reaches the fixed decisions while they can still change.
5. Every gate has a question, criteria, evidence, someone who decides, possible results and a time. Its result answers only its own question.
6. A change goes to whoever holds what it touches.

The rest may vary: the number and names of the gates, the length of the iterations, how formal a gate is, and who holds which decision.

- In this team, the owner often holds both fixed and open decisions. Then each record says which of the two it was. Otherwise nobody can tell a choice made during the work from a change to something fixed.
- Any method can run inside the stages. Scrum needs someone who can really order the work, so don't fix everything of value. Shape Up needs open scope, so don't fix both time and scope. Kanban shows how finished work ages in front of a gate.

## How to run it with this team

### Plan

**1. Keep the list of fixed things.** Put the open ones beside them. Example: a school moves its enrollment online.

| Decision | Fixed or open | Who can change it | Why |
| --- | --- | --- | --- |
| Enrollment opens on March 1 | Fixed | The owner | The letter to the parents names the date |
| Who may read a child's health notes | Fixed | Nobody in this project | The law decides it |
| Money for the work | Fixed for each stage | The owner, at each gate | The owner wants to be able to stop cheaply |
| What has to work on March 1 | Open until gate 1, then fixed | The owner, at gate 1 | Gate 2 needs a stable list to check |
| How parents enroll a second child | Open | The architect, after each trial | Cheap to change, and nobody knows yet what parents do |
| The order of the work | Open | You | Everyday planning |
| How it is built | Open | The developer, within the design | Nobody outside relies on it |

When a row moves from open to fixed, write the date and the decision beside it. Keep the old version, because work was done under it.

**2. Choose what the gates protect.** Real work often combines two or three of these:

| Shape | What is fixed | It fits when | Main risk |
| --- | --- | --- | --- |
| Stage gates with iterations inside | Money, and the decision to go on | Someone wants to be able to stop cheaply | Gates that come too late, or that ask for documents instead of working software |
| Commitment in two steps | A price or a contract | A buyer has to agree on a price while the requirements are still forming | The second step is treated as certain, so the first can't change it |
| Gated release | When users get a change, and who decides that | Changes reach users in fixed windows, or after someone's approval | Finished work piles up behind a gate that rarely opens |
| Parallel streams | A plan for a building, hardware or a supplier | The other side moves more slowly than software | Each side assumes that the interface is settled |
| A different method for each kind of work | The kind that can be predicted | Planned work and unplanned support need the same workers | Two orders of priority, and nobody who decides between them |
| Outside assessments between phases | A standard to meet | An outside body checks before wider use | A passed assessment is taken for money or for a release |

- The last shape alone is no hybrid. It fixes a check, but no date, scope or budget.
- For a commitment in two steps, the first step has a firm limit and ends in working software, not only in documents. The price of the second step comes from what it showed. Check first that the buyer's purchasing rules allow this.
- For parallel streams, write down which side may change the interface, and which checks to repeat when it does.

**3. Start with the smallest one that works:** one fixed date or budget, one gate before users see the change, and ordinary iterations inside. Add a gate only where someone has to make a real decision. Gates follow decisions, not the size of the team. With several teams, each one merges its own pieces, and only what users see waits for a shared gate.

**4. Design each gate before its stage starts.** If one of the six parts is missing, the gate isn't designed yet.

| Part | Gate 2 of the school |
| --- | --- |
| Question | May parents start to enroll online? |
| Criteria | Everything on the fixed list works on the live system, hidden from parents. No child can be enrolled twice. The school office has enrolled a child without help |
| Evidence, and who brings it | The developer: test results on one identified version. You: what the office found |
| Who decides | The owner |
| Possible results | Go, or go with conditions: open on March 1 with the fallback. Hold isn't on offer, because the date is fixed |
| Time | The end of week 10, right after the iteration review and before March 1. Evidence counts until then |

**5. Plan on two horizons, from the same facts.**

- The stage horizon holds the gates, the fixed dates, what has to work, and the money. It changes rarely, and only through whoever holds those decisions.
- The iteration horizon holds the next iteration: its goal and its tickets. It changes every time.

Don't fill later iterations with tickets when the next trial decides which of them will exist at all. Estimates become usable only after a few iterations, so don't build a commitment on the first ones. Agents make trials faster, but not the people who decide. Tell the owner early when you will need a decision.

**6. Line the iterations up with the gates.** End one just before each gate, so that its results are finished when the gate looks at them. What turns up in the last review can't be built before the gate. If the school's iterations end in weeks 4, 6, 8 and 10, a missing piece found in week 8 can still be built. One found in week 10 can't, so the school has to open with the fallback. If the date could move, the gate would hold.

**7. Settle first what threatens something fixed.** Can the old student list be imported at all? That question comes before the look of a form, because March 1 depends on it. If the first stage only tries the easy part, its gate learns nothing.

**8. Agree on a fallback when a date can't move.** It has to keep the rules that must never break. If the office takes enrollments by phone and types them into the same system, no child gets enrolled twice. A separate spreadsheet loses that protection. Keep some margin in the last stage as well, because a fixed date tempts everyone into shortcuts there.

### Get ready

| On the ticket | What to write |
| --- | --- |
| Cycle | `hybrid`. That opens the other roles' version of this skill |
| What it serves | Something on the fixed list, an open question, or a repair |
| Which gate criterion it supports | Where its evidence goes |
| What is fixed around it | The rows that it comes close to. A ticket can't change them |
| May not | Turn on the switch that shows the work to users. Decide anything on the list of fixed things. Count its own check as an independent one |

Put the gate's evidence into the **Definition of Done**, the standard that every finished ticket meets. Then each ticket adds to it, and nobody has to collect it in the last weeks:

- It is merged into the shared main line, and the tests pass there. That includes tests for rules that cut across features, such as no child enrolled twice.
- It is released to the live system, switched off for users by a feature flag. If there is no live system yet, it runs behind a login for a few invited users.
- If it changes how someone works, that person has tried it there.
- Its evidence is written down next to the gate criterion.

How long is an iteration? For people, one to six weeks is usual. For agents, writing is fast and review isn't. So set the length by how much can be reviewed, and by how often someone who will use the software can try it. Two rules stay the same:

- The end date holds. If the work won't fit, cut scope, not checks. The iteration has to end tested and working.
- Once it runs, nobody outside changes its work. New wishes wait for the next one.

Limit what waits for someone to judge it. If about two changes a week get a careful look, let no more than two wait. Replace the numbers with what you see. An agent with nothing to do waits.

### Look

After every iteration, answer four questions:

1. What did we learn, and which open decision did it change? Name who decided. Iterations that nobody decides anything from are only a faster queue.
2. Which gate criteria have no evidence yet? An agent can list them after every release, weeks before the gate.
3. Does everything on the fixed list still fit before the gate? Forecast in review time, not in the time that agents take to write.
4. How much finished work waits in front of each gate, and for how long?

Report two states for each piece: done, and released to users. Work that waits for a gate isn't broken, so show it as waiting and not as a failed build. Keep one set of facts. The stage plan is a summary of the tickets and the gate criteria, not a second plan.

### Replan

**Route each change by what it touches.** Look it up on the list.

| It touches | Who decides | Example |
| --- | --- | --- |
| Only the order of the work | You | The reminder before the report |
| An open decision | Whoever holds it on the list | One form for two children instead of two forms |
| How it is built | The developer, and the architect when the design changes | Store the answers in a different way |
| Something fixed | Whoever can change it, through change control | Open two weeks earlier |
| What users can see | Whoever decides at the gate | Show the new form to parents |

- One change can need several of these decisions. List them all, not only the first. Make each one once, in one place.
- Change control covers the fixed rows and nothing else. Log the request. Compare its effects on load, privacy, support, cost and the launch. Then the person accepts, defers or rejects it. Until then the old version holds. Only an accepted change goes into tickets, tests and promises.
- Most changes should never reach change control. If many do, too much is fixed, or the team changes what it should leave alone.
- Adding or dropping a gate is a change to something fixed. It takes the same route.

**A result goes beyond what the team may decide.** Then it is a proposal. A good trial gives nobody the right to change something fixed. Write down what it touches, which options are allowed, what waiting costs, and who can decide. Hold back only the step in question, and go on with the rest. The answer says what it allows, under which conditions, for how long, and what would reopen it.

**The work runs late.** Change the forecast, and never move the gate quietly. Bring the gap to whoever holds the fixed decision, with options: drop something optional, open later, or use the fallback. When a date does move, ask which trials can still change a decision. Don't just shift everything.

**The change touches a contract.** A contract has two sides. The supplier quotes what the change costs and what it does to the date. The buyer accepts, defers or rejects it. Nothing changes until both have signed. The contract also has to say who orders the work inside the agreed price. Otherwise every reordering looks like a change to the contract.

### Close

**Close a gate** with a record. It has one of four results:

| Result | What it allows |
| --- | --- |
| Go | The next stage |
| Go with conditions | The next stage, with named work, a date, and someone who tracks it |
| Hold | Only the missing work. Then the gate decides again |
| Stop | Nothing more. The spending ends here |

Example, gate 1 of the school:

- Question: pay for the second stage, and what has to work on March 1?
- Seen: the office enrolled two children on a test system. The forecast is three to four iterations, and four fit before gate 2.
- Result: go with conditions. The import of the student list comes first. After week 6, you report whether the fixed list still fits. If it doesn't, the owner shortens it or prepares the fallback.
- Fixed from now on: enroll a child, correct an entry, confirm it to the parents, import the student list.
- Optional: enroll a second child on the same form.
- Unchanged: March 1.

What to keep in mind at every gate:

- When the date can't move, hold and stop aren't on offer. The gate then decides how to open: as planned, or with the fallback.
- Read a result only as the answer to its own question. A passed check against a standard isn't money, and it isn't a release.
- The iteration review and the gate are two things. The review changes the order of the work. The gate makes one decision.
- An assignment gives an agent no right to decide. An agent drafts the summary for a gate, and a person decides. When an independent check is required and nobody can give it, wait.

**End the hybrid** when its last fixed decision is made:

- Stop the gates. Remove the switches that hid the work.
- Close the list and the change log, and keep their history.
- Move what was optional to the ordinary list of work. It has no date to meet anymore.
- Keep what was never part of the fixed half, such as the iterations and the regular releases.
- Look back at what it cost: the time from a finding to a decision, evidence rewritten for one more reader, approvals that went stale. For each gate, decide whether to keep it, simplify it or drop it next time.

**End it earlier** when the facts change. If only repeatable checking is left, a plain plan is enough. If one group can now change every commitment cheaply, plain iterations are enough, with the checks that are still required. "We already have the board" is no reason to go on.

## What changes for the other roles

| Role | Rules that they follow |
| --- | --- |
| Architect | Mark what is fixed, and who can change it. Settle first what threatens something fixed |
| Developer | Join your work to the main line often, however far away the gate is. Finished isn't released |
| Design engineer | Say what is built but still switched off |
| Owner | Decides at the gates, on working software. Gets the evidence while the decision can still change |

## Watch for

**A waterfall with iterations in the middle** is the most common failure. People call it water-Scrum-fall. A complete specification is approved first, so the iterations have nothing left to learn. Integration, testing and users come last, when the money, the date and the scope are spent. Ask one question: in which week does someone outside the team first use working software?

| Where | Signs |
| --- | --- |
| In the plan | Weeks of specification before the first iteration. A phase at the end for integration, hardening or acceptance. No gate in the middle that looks at working software |
| In the records | "Done" ends at "merged". Only the team attends the reviews. All evidence for a gate is from the last weeks before it |
| In the code | One project branch that lives for months. A switch that stays off everywhere until the end. Tests for rules across features written last |

One sign can have an innocent reason. Several together usually don't. The first remedy: put one small working piece in front of someone who will use it, on the real system. Let what they find change the plan.

With agents, the same failure can come back through volume. They finish work faster than anyone reviews it, and faster than the gates open. Watch the pile in front of each gate.

| Sign | What is wrong | First remedy |
| --- | --- | --- |
| Nobody can name a decision that the team may make alone | The open half exists only in name | Agree on which rows are open, and who holds them |
| Every small edit goes through the gate or through change control | The gate is theater | Limit change control to the fixed rows |
| The stage plan and the tickets report different things | There are two plans | Keep one set of facts |
| A demo against a simulator counts as proof of the whole product | Weak evidence passes the gate | Say in each criterion what kind of evidence counts |
| Approval is sought in the review, or the review is skipped because "the gate will look at it" | Two decisions are mixed up | Do both, each for its own purpose |
| Code and tests come from the same instructions | The evidence shares the agent's blind spot | For criteria that matter, get one example that a person wrote from the rules, and one look at the real system |
| A gate asks for a change in the middle of an iteration | The iteration loses its goal | Take it into the next one |
| Every merge reaches users automatically | The gate has nothing left to decide | Put a switch between deploying and showing |

## Done when

- Each fixed thing has a reason, a name and a way to change it, and its old versions are kept.
- You can point to an open decision that evidence changed, and to evidence that reached a fixed decision in time.
- Each gate had its six parts before its stage started, and has a record of its result.
- Someone outside the team used working software long before the last gate.
- Each finished piece is released, or you know which gate it waits for.
- After the last gate, the switches are gone, and the list and the log are closed.

## Then open

- `cache/agile/scrum.md` or `cache/agile/kanban.md` for the work inside the stages
- `cache/phased/waterfall.md` for a part that is fixed from start to end
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` when the owner hasn't chosen yet
- `cache/practices/trunk_based.md` for switches and a shared main line
- `cache/practices/which_one_fits_release_frequency_and_control.md` when the only question is how to hold releases back
- `subjects/forecasts_and_promises.md` before anyone names a date
- `subjects/learn_from_a_finished_plan.md` after the last gate
