# Which one fits: How should a large effort proceed when important parts are uncertain?

Purpose
- Choose what the next round of work should buy: a piece that people can use, a measured improvement, or proof about a risk.

Use it when
- A commitment comes next that is large or hard to undo, and something it depends on is still a guess.
- The effort is large, `dev_cycle` is `open` or `choose`, and the project manager has to offer the owner a way to run it.
- Small pieces keep passing, but the joined system or the recovery test still fails.
- Round after round goes by, and what was learned never changes what comes next.

The options
- **One increment and one bounded check** (the plain way): build the next piece that someone can use. Beside it, test the one assumption that matters most. That check has a question, a spending limit, and a decision that hangs on the answer.
- **Iterative and incremental:** grow one joined system through usable pieces, and rework earlier parts when people have tried them.
- **Evolutionary delivery (Evo):** choose each small step by its expected value for its cost. Put it into real use, measure it, and let the result choose the next one.
- **Spiral:** let the risk that threatens the next commitment choose the work of each cycle. A cycle ends in a decision: go on, change direction, get more proof, or stop.

One project can use all of them. The choice is which kind of proof decides the next commitment.

Plans mix these words up, so keep them apart:
- An **iteration** goes over work again. An **increment** adds something that people can do. You can rework one screen for weeks and add nothing. You can also deliver planned pieces for months and never let real use change the plan.
- An **iteration release** is joined and tested, and often stays inside the team. It is only **incremental delivery** when the people it is for really get it.

Ask first

Look at `dev_cycle` in the project's config before you ask anything.
- `open` or `choose`: the project manager offers what fits, with the plain way beside it, and the owner chooses. With `choose`, offer only what is on the list. Iterative and incremental has no name there, because the plain list and most cycles can work that way. So you can still offer it.
- `locked`: the cycle is chosen. If the answers below point somewhere else, say so once, with the reason. The owner decides.
- `none`: use the plain way.

Don't decide by size. Ask which choices touch several teams, which data and interfaces have to keep working during the change, and what would be expensive to undo. A local feature in a huge project may need only a short plan. An open question about a supplier or a cutover can deserve a careful decision in a tiny team.

| Ask | Answer | Points to |
| --- | --- | --- |
| What would make the next large spend a mistake, and who can still change it? | One question about an interface, load, a data conversion or recovery. One test can settle it in time | The plain way. Run that check now |
| | Several linked commitments hang on such risks. A failed test would change a costly one, and the owner can stop, revise or switch | Spiral |
| | The technical risks are understood. The open question is whether people's work gets better | Evo |
| | The solution and every spending decision are already set | None of the cycles. Check the work directly, and write down the risk that is left. A review can't change what is already decided |
| What is the smallest result that someone could use while the rest is unfinished? | A thin piece that works beside what is already running | Iterative and incremental |
| | Nothing is safe to use until a shared contract or a migration works | Test that real combination first: the plain way for one question, Spiral for several linked ones. Until it works, a finished part is not a delivery |
| Which result in real use can we compare with today's level, before we pay for the next step? | Similar people do the same task before and after, and the numbers arrive in time | Evo. Agree on today's level, the worst acceptable level and the goal before the step |
| | The events are rare, access is restricted, or several changes reach the same people at once | Keep delivering useful pieces, and don't claim yet that they helped. Watch for longer, compare separate groups where that is allowed, or call the result provisional |
| Who has to act when the next piece changes? | One team, behind an interface that stays compatible | The plain way |
| | Several teams, a supplier and operations would commit to another architecture or date | Spiral, for the risk that they share. Use their real checks and the time they really have. Ask for the commitment afterward |
| What would make us hold the first rollout? | Something that was accepted before an outage can't be recovered, or an access control fails | Hold it under every option. Test the failing case, or choose a way that keeps the promise |

Where each one works best

| Option | Works best when | Not when |
| --- | --- | --- |
| One increment and one bounded check | The path is known, one important question is open, and an early answer settles it | The same small check is repeated part by part, and nobody owns the decision for the whole. The commitments cover several groups and have to change together |
| Iterative and incremental | Usable pieces can come out while needs and technical details still move. They show problems early enough to change the design | Rounds end in demos of components, and nobody can use anything. The open question is whether a later migration is safe, or whether people gained anything. A working slice answers neither |
| Evo | You know who should benefit, but not which change helps. The numbers arrive before the next decision, and someone may act on them | The specification is known, a contract fixes the scope, or there is one big release. The value shows too slowly. The measure is a weak stand-in for what people need, so the project improves the wrong thing |
| Spiral | A wrong supplier, data model, integration design or cutover could sink the whole investment, and proof can still change the decision | The decision is set in advance. Nobody can judge the risk, or act on the result. The meetings about risk never lead to a test or a choice |

When the situation is mixed:
- **A serious risk and an open value question together:** spend a spiral cycle on the risk that blocks safe use. Then learn from a checked increment or an Evo step.
- **Scope, dates or approvals are fixed from outside:** keep the gates that you can't avoid. An internal increment can supply proof without putting anything in front of people. Evo needs permission to watch real use and to change the next step. Spiral needs a decision that could still change.
- **The specialist, the provider's test or the users aren't available:** plan around the real wait, or make the commitment smaller. More cycles only help when they can answer another question that matters.

The same job, four ways. A parcel service has one depot and opens a second. No parcel may ever be loaded onto two vans.

| Option | What the first money buys | What would change the next decision |
| --- | --- | --- |
| One increment and one bounded check | Can today's scan path refuse a parcel that is already loaded at the other depot? Try two competing scans on the versions in use. Then add the smallest loading path that the second depot can use | It passes: go on like this. It turns out that several systems have to agree first: that is a larger, shared decision |
| Iterative and incremental | Dispatchers see the right loads of both depots. Next they load one kind of parcel from either depot, through the same write path. Other kinds follow | The rule fails across depots: change the next iteration before more people get it. The rule holds, but people pick the wrong depot: rework the screen before you add more kinds |
| Evo | Count how many of 100 parcels go to the wrong depot today. Agree on the worst acceptable number and the goal. Then change one thing on the loading screen for a similar group | Fewer mistakes, and extra work stays under the agreed limit: keep it. Too much extra work, or too few cases to tell: hold, and find out why |
| Spiral | Two designs: extend today's system, or buy a separate one for the second depot. Test both on the same two things: one system decides who has a parcel, and a lost update can be recovered | One design can't keep the depots in step: drop it. Both can: choose by the risk that is left, the cost and the readiness. Pay only for the next step |

What each one costs

| | One increment and one bounded check | Iterative and incremental | Evo | Spiral |
| --- | --- | --- | --- | --- |
| **What you pay** | One modest check | Joining and rechecking in every round. It pays off through the rework it avoids | Measuring, and people's time, in every cycle. All of it is wasted on a wrong measure | Specialists, good judgment of risk, and people who can make the investment decision |
| **First useful piece** | Fast, unless everything waits for one outside answer | Early, while the rest is unfinished. Real use still waits for readiness and permission | Early. The signal about its value can take longer than the cycle | Later, when a risk has to be settled first. A good test brings the stop-or-go decision forward |
| **What it can miss** | Everything outside the narrow check | Old and new versions that fail together, while each part passes alone | Slow or indirect benefits. A changed mix of people behind the numbers | A convincing prototype that never met real conditions or a recovery |
| **The code later** | The smallest change. Throwaway code that gets kept becomes a burden | Stays in shape when earlier design is reworked. Pieces that nobody coordinates repeat the same rules | Gets better where a number rewards it. Protect upkeep from short-term numbers | Expensive choices are made while they are still open. Too much detail freezes them early |
| **Load and growth** | Rehearse the known bottleneck if the change touches it. A tiny slice may never see the real load | Measure the critical shared path early, and again as it grows | Treat a wait that people notice as a value, and compare similar loads | Run a load like the real one before you choose a structure that is expensive to replace |
| **Before people rely on it** | A small change can use the usual release path. A large recovery promise needs its own rehearsal | Prepare support and recovery in each slice, and rehearse the real cutover for the joined system | Know who got which version, and for how long, before you read an effect into it | Recovery, support and the first group of users are part of the decision |

- **Security and privacy have the same floor in all four.** Check the real control on the real path, and again when the path or its owner changes. Keep trials on data that you may use. A good number never excuses a breach. A test that went around a control proves nothing.
- **When agents do the building, it gets quick.** Checking, measuring, deciding, and what people can take in don't. Weigh the options by those, and not by how much gets built.

What combines, and what clashes
- **Combine risk and increments:** let the biggest risk choose the check, and let its result choose the next increment. If an earlier run under the same conditions already proved it, reuse that proof, or retest only what changed.
- **Combine increments and Evo:** a usable increment is an Evo step when the people it is for really get it and you measure what happens. Say beforehand which other step you would take if the number stays flat. If there is only a test build, call it that, and leave the value open.
- **Combine at different levels:** settle a shared risk together, and let independent work go on without waiting for it.
- **Always check the versions that will really run together.** When each part passes alone, that says nothing about the joined system.
- **Iterative and incremental clashes** with stages that may not change. What a round teaches can't be used then.
- **Evo clashes** with a feature list that stays fixed whatever the numbers say, with fixed-scope contracts, with a big specification up front, and with rewards for output.
- **Spiral clashes** with a review whose result is decided beforehand.
- **Time clashes everywhere.** A risk check takes time from building, and a measurement can outlast the next round. Schedule both before the decision that they are meant to inform.

What would change the answer

| When you see this | Go to |
| --- | --- |
| Everything open comes down to one thing you can check, and the answer reaches the owner in time | The plain way. A larger risk process has nothing left to buy |
| Usable pieces keep showing problems early enough to change the design, and what already works stays safe | Iterative and incremental |
| Tests under real conditions have settled the large shared risks | From Spiral back to ordinary increments |
| Results from real use regularly change which step comes next | Evo |
| Evo's numbers never change the priorities | A planned row of useful increments |
| The measured events are rare, or the group keeps changing | A better measurement first. Don't change the plan on these numbers |
| Small pieces pass, and the joined system or the recovery still fails. Or local reviews keep missing a risk that several teams share | Spiral, for the shared risk |
| The next contract, architecture or expansion is costly to undo, and proof can still change it | Spiral |
| The one check that would change the decision can't be had for the money allowed | Stop, or make the commitment smaller |

Compare two options on the same promised result, with the same versions, checks, people and access. Otherwise a smaller audience or another measure looks like a win. Write the costs, the open risks and the failed tests next to the gains.

When something breaks, carry it into the next decision:

| What broke | What it means |
| --- | --- |
| A rule that must always hold | Stop giving it to more people, under every option. Iterative: fix and check the shared rule before the next slice. Evo: hold the step. Spiral: reopen the choice of architecture if something that everybody relied on turns out to be false |
| An import or a conversion, and the recovery then worked in a rehearsal | A reason to look at the hold again, not to lift it. Open again when an authorized person confirms three things: the live data matches reality, earlier changes are reconciled, and exactly one system may write |
| An outside service, while you were measuring | Write down who was affected before you read the numbers. Otherwise an outage looks like a change in behavior |

Then open
- `cache/risk_first/iterative_incremental.md` for the project manager, when usable pieces lead
- `cache/risk_first/evolutionary.md` for the project manager, when measured value leads
- `cache/risk_first/spiral.md` for the project manager, when a risk to the whole investment leads
- `subjects/cut_and_order_the_work.md` for the project manager, when the plain way is enough
- `cache/risk_first/which_one_fits_deciding_what_to_build.md` when the open question is which problem to solve at all
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` when a contract, a date or an approval is binding
- `cache/teams/which_one_fits_coordinating_teams.md` when several teams have to deliver together
