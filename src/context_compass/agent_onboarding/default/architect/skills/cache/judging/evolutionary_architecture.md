# Evolutionary architecture: design version

Purpose
- Keep the promises that matter true while the system changes: name each one, give it an owner and a check that can fail, and shape the parts so that the next change stays small.

Use it when
- The system will change often, and some promises have to hold through every change.
- Everybody repeats a promise, such as "we never charge twice", and nothing would fail if it broke.
- You know the next changes already, and have to decide which parts should be able to change alone.
- Somebody has to show that a rule holds all the time, such as logging every look at private data.
- A quality gets worse one reasonable change at a time, and nobody decided it.

## Don't use it when
- The system will rarely change, or will be retired soon. Design up front with a sign-off is more predictable there.
- It is a prototype or a one-off tool, or nothing bad happens when a quality slips for a while.
- There is no pipeline with automated tests, and nobody wants one. Building that practice is the real cost.
- Nobody will answer the alerts or keep the checks up to date. The cost grows with the number of checks, not with the size of the team.
- The system is released rarely and in large steps, and that can't change. The checks still work. But a failure no longer points at its cause, and going back is expensive.
- You still have to choose between two qualities. A check confirms a decision once it is made. It gives no help in making it.

The plain way is a periodic review of the code against the design. It is cheap to start, leaves no checks to maintain, and can judge what no check can. It is enough when a weakened promise can wait for the next review. It isn't enough when the damage would be found weeks later, and nobody would remember which change did it. Most projects need some of both.

## Ask first

A **promise** is what somebody relies on. Architects call the quality behind it an **architectural characteristic**. A **fitness function** is an objective, repeatable check of a named promise: a test, a scan, a monitor or a written review. Ask the owner about the promise before you think about the check, in words that they would use themselves.

| Ask | What the answer decides |
| --- | --- |
| Who relies on this, and who may change it? | Who owns the promise. It is usually not the one who writes the check |
| What would you see if it failed? | The criterion. "Fast" can't fail. "A customer taps Pay and waits more than three seconds" can |
| Would two people who look at the same evidence always agree on pass or fail? | If not, it isn't precise enough for a check yet. Sharpen it, or have it reviewed by hand against a written criterion |
| Must it hold every time, or is there a target that may move? | Binding or negotiable |
| Has it failed before? Which failure would nobody notice? | Which promises get a check first |
| When it fails, should that stop the release, alert somebody, or only be written down? | The action, fixed before the first failure |
| Which changes do you already expect? | Which parts to tie together, and which to keep apart |

- A **binding** promise always holds. Nobody may trade it for a gain elsewhere. Its owner still decides how to respond when it fails.
- A **negotiable** promise has a target. Its owner sets it, may revise it with evidence, and may weigh it against other promises.
- When a law sets the promise, its owner decides only within what the law requires.

Ask about the project too: how often does it release, and can a release be undone?

When the owner asks for evolutionary architecture by name, find out what they mean. Some mean only the checks in the build. Checks alone leave out the small steps and the chosen coupling. Those two make each check cheap and each step possible to undo.

## What it costs

| | You gain | You pay |
| --- | --- | --- |
| Maintainability | Damage to the structure is caught when it happens, and coupling stays a choice | The checks are code too, and change with the system |
| Testability | Promises become statements that can fail | Some, such as privacy or ease of use, resist automation and need a check by hand |
| Performance | A slower release is caught against a baseline | Load runs and test transactions need time and environments |
| Scalability | The option to split later stays open | Nothing directly. This doesn't make a system scale |
| Security | A rule such as access logging is checked all the time, not once a year | False comfort, when the measure is narrower than the rule |
| Cost | A problem found in the pipeline is cheaper than one that a customer finds | Pipeline time, monitoring, test environments, and time to answer alerts |
| Team load | Fewer surprises | Thresholds, exceptions and alerts are ongoing work |
| Time to deliver | Small, safe releases keep delivery steady | The first checks slow down the first releases |

The strongest point against it: people manage what is measured. A green pipeline can stop them from asking whether the promise is kept.

## How it shapes the parts

This is a set of practices around any structure, not a structure of its own. A modular monolith, layers or microservices can each be run this way. It shapes the parts through **appropriate coupling**. Coupling is how far a change in one part forces a change, a test or a release of another. "Appropriate" doesn't mean the least possible. Splitting parts that have to change together only moves the coupling to where it is harder to see.

- **Decide two kinds for each pair of parts.** Static coupling is how they are wired before they run: imports, shared packages, a shared data structure, one deployment. Dynamic coupling is how they depend on each other while they run: one waits for the answer, or leaves a message and carries on.
- **Know what ships together.** An **architecture quantum** is a part that can be deployed on its own, with everything that it needs, including its data. One program with one database is one quantum, however many modules it has.
- **Keep the option to split, and don't pay for it early.** Each module keeps its own data and talks through its interface, and checks keep it that way. Then taking one out later is a contained change. Without the checks the modules grow together quietly, and the option closes without a decision. Split when a part has a named need to be deployed, scaled or secured alone.
- **Don't build flexibility that nobody needs.** A stable interface makes a later change cheaper. A general scheduler, a plug-in system or a distributed queue costs more to run and to recover, and earns nothing without a named need.

Start from the changes that the owner expects. For a shop:

| Expected change | Parts that it touches | What that says |
| --- | --- | --- |
| Gift cards | Orders, refunds, a new Payments part, an outside provider | Payments becomes a part of its own. Orders reaches it through an interface, and the provider sits behind it |
| A second warehouse | Stock, delivery, the pick list | The warehouse is part of how a shelf is identified, from the start or cheap to add |
| The message provider goes down | Messages only | Placing an order must never wait for that provider |

Then write the **coupling map**: one row for each pair, with its reason.

| From, to | Before running | While running | Why this is right |
| --- | --- | --- | --- |
| Orders, Stock | Through Stock's public interface | Waits for the answer, in one transaction | "Never sell the same item twice" spans both. They succeed or fail together |
| Orders, Messages | Orders writes to an outbox: a table that is written in the same transaction as the order | Messages reads it later | A message can be a minute late. An order can't wait for it |
| Messages, the provider | Behind an adapter | Retries, and no order waits for them | An outage stops messages, not orders |
| Any part, another part's data | Never writes it | Nothing | The data can change together with the part that owns it |

## Rules

The developer has these rules in the same words and under the same numbers.

1. **Start from the promises, not from the checks that are easy to write.** Import rules and test coverage are easy. A team that starts there leaves data, privacy and operations open. A promise that nobody names isn't protected, because nothing fails when it erodes.
2. **Keep the promise, the measure and the action apart, and write down what the measure leaves out.** The measure is always narrower than the promise. That can be fine, but it has to be a decision.
3. **Define the population before you measure, and keep every attempt in it: what failed, what timed out, what is still waiting and what was never tried.** A measure that drops failures gets better as the system gets worse.
4. **A binding promise has no threshold to tune. The threshold of a negotiable one changes only through whoever owns the promise.** When a binding promise is about data, give it three things: a guard where the data is written, a test on every change, and a scan of the running system.
5. **Measure at the boundary that the user experiences. Budgets for single components only help to find the cause.** No component sees the time that passes between components.
6. **Give each promise its own verdict, binding ones first. Never blend them into one score.** Otherwise a fast system that charges twice looks as good as a slower one that doesn't.
7. **Fix the criterion before you see the result. When it depends on context, such as opening hours, fix that rule in advance too.** "It was busy, so slower is fine" is a relaxed threshold.
8. **Give every check a known-bad case that it must reject and a known-good case that it must accept. Run both whenever the check changes.** A check that can't fail protects nothing. Name the known-bad case in the design.
9. **Report a breach and a regression separately. A breach is outside the criterion. A regression is worse than the baseline.** A regression without a breach deserves a question: what did this buy? A breach without a regression isn't the fault of this change. Tell whoever owns the promise that it was broken already.
10. **Grant an exception, don't loosen the rule. Give it a scope, a reason, a check that covers the gap, and an expiry date that the build enforces.** Use one when a rule can't be met for a while, for a good reason. An exception is visible and it ends. A loosened rule stays loose for everybody.
11. **Keep every change small, and possible to undo.** Then a failing check points at its cause, and going back is cheap.
12. **Tie together what must change and succeed together. Keep apart what changes for different reasons or fails separately.** Coupling erodes like any other quality, so give the rows that matter a check.
13. **Somebody else reviews a change to a check, apart from the change that it would let through.** The owner looks at it when something passes afterward that fails today. Whoever owns the promise looks at the rest. You may draft the change. Say in plain words what would pass afterward that fails today.
14. **Never retire a check because it fails often.** It is either right, and the system needs fixing, or wrong, and it needs revising. Retire it when the promise no longer matters, or when a better check has been shown to catch the same failures. If a check is expensive and hasn't failed for a long time, run it less often instead, as long as it still rejects its known-bad case.

Who decides what:

| Decision | Who |
| --- | --- |
| The promise and its threshold | The owner. For a rule about structure: you |
| How it is measured | The developer, who shows that the measure still tracks the promise |
| What a failure in the pipeline does | Fixed in advance. Usually it holds the release |
| What happens after a failure in production | The developer: roll back, fix forward or wait. Only whoever owns the promise accepts a failing one, and only for a stated time |
| An exception, or retiring a check | Whoever owns the promise. The owner sees it first (rule 13) |

## Steps

1. **List the candidates.** Go through data, security, operations, performance, structure, delivery and cost. Start with what the owner says must never happen. Most promises aren't about the structure of the code.
2. **Ask the questions above for each one.** Mark it binding or negotiable.
3. **State it precisely enough to check.** Name five things. The scope: which requests, records or parts. The observation points: where measuring starts and stops. The population: which events count, failures included. The criterion, with its unit. The context, if it changes the criterion.
4. **Cut the list.** Keep the few whose silent failure would hurt most, and the ones that have failed before. Those get a check in the first release. The others follow.
5. **Choose the kind of check by what it has to see.** Use the table below. One check has a place on several of these lines at once.
6. **Draw the coupling map.** Decide which rows need a check: only through interfaces, no foreign writes, no waiting for an outside provider.
7. **Agree on the thresholds and the actions with the owner.**
8. **Do it again for every design change.** Write down three things: the promises that the change adds, the existing checks whose scope it changes, and the coupling that it changes. The change isn't fully designed until all three are there.
9. **Look through the list at fixed times.** A promise without a working, tested check is a defect, like any other.

| Kind of check | Choose it when | Its limit |
| --- | --- | --- |
| Atomic: judges one promise | Usually, also when the path crosses several components | Can't see two promises that pull against each other |
| Holistic: judges several promises on the same run | A fix for one can hurt the other. A lock keeps the stock right and makes everybody wait | Needs a run that puts both under pressure |
| Triggered: runs on a commit, a merge or a release | You want to stop a bad change before release | Can't see real traffic, real data or a provider's outage |
| Continual: watches the running system | You want to find what no test imagined | Finds a problem only after it has started |
| Fixed criterion (static) or a criterion that depends on context (dynamic) | Dynamic only when the promise itself depends on context | Choosing the criterion after the result breaks it |
| Manual: somebody follows a written criterion | Automating is hard or too expensive, such as who may see what on a new screen | An empty ritual once nobody can say what would make it fail |
| Temporal: tied to a date or an event | An exception has to end, or a choice has to be looked at again | It forces a decision. It fixes nothing |

Give the most important promises both a triggered and a continual check. With little traffic, lean on the triggered ones, and add test transactions in production. Too few real events pass by to judge from them alone.

Not every change needs step 8:
- A feature that fits the design is an ordinary change. The checks show whether it fits.
- A new or changed promise, part or coupling is a design change, and its checks belong to it.
- A new threshold is a new version of the criterion. Whoever owns the promise decides it.

In a system that runs already, look first at what is there: rules in the build that can fail, releases compared with a baseline, monitors that name a promise and an action, exceptions with dates, rollbacks that are routine. Then hold them against the promises.

## What to write in the design

- **In the HLD:** the promises with who owns each and whether it is binding, the coupling map with its reasons, and the catalog of fitness functions.
- **In `tests_components_design.md`:** each check of a part in full. The design entry's line "How we'll know" points there.
- **In each design entry:** the promises that the part has to keep, each with who owns it, whether it is binding, the criterion and what a failure does. Also what the part may wait for, and what it must never wait for. Nothing about files or classes.
- **For each exception:** the rule, the exact departure, the reason, the scope, the expiry date, the check that covers the gap, and who granted it.
- **For each design change:** the new promises, the promises that must stay true, the coupling, the new and the changed checks, the change to the data, the way back, and who decided what. A design change that adds a promise without a check is incomplete.
- **For each fitness function, eight things.** For example:

| | Order messages go out on time |
| --- | --- |
| Promise, and who owns it | Customers hear about their order soon after they place it. The owner |
| Measure | For each order, whether the provider accepted its message within 10 minutes of the order |
| Population | Every order that is due a message, whatever happened to it: sent, failed, still waiting or never tried |
| Criterion | At least 98% within the 10 minutes, for each day |
| Kind | Atomic, continual, fixed criterion, automated |
| When it runs | Every 15 minutes, over the orders whose 10 minutes have passed |
| Action on failure | Alert the developer, and show a warning at the service desk so that staff can call customers |
| Evidence kept | The order numbers, the outcome of each, and the version of the criterion |

Write the gap below it: "The provider accepted the message. That doesn't show that the customer read it."

**The catalog** gives each check one line. A good one covers more than structure:

| Check | Promise, and who owns it | Kind | When it runs | What a failure does |
| --- | --- | --- | --- | --- |
| Stock scan | Nothing is sold that isn't there. The owner | Atomic, triggered and continual | In the tests, and every hour | Stops the build. In production it alerts the developer and the service desk |
| Burst for the last item | The stock is right and the answer is quick. The owner | Holistic, triggered | Every merge | The candidate moves no further |
| Register probe | The cash registers work while the shop is open. The owner | Atomic, continual, depends on context | Every minute. Planned work at night is recorded and doesn't count | Alerts the developer |
| Order messages | As above. The owner | Atomic, continual | Every 15 minutes | Alerts, and the service desk calls customers |
| Log completeness | Every look at an address leaves an entry. The owner, within the law | Atomic, continual | Every night | Alerts the owner |
| New screens | Only the right roles see addresses. The owner | Manual, against a written table | Before every release | Holds the release |
| Interface rule | Parts use each other only through their interfaces. The architect | Atomic, triggered | Every commit | Stops the build |
| Rollback drill | A release can be undone. The architect | Atomic, triggered | Every release candidate | Holds the release |

## What to look for in a plan

- **It names the promises that it touches.** A plan that changes a guarded path and names none isn't ready.
- **It goes through the existing checks.** For each one that it touches, it says whether the scope still matches the promise.
- **It brings a check for each new promise**, with a known-bad case.
- **Its measures count failures**, timeouts and things that were never tried.
- **A new call inside a path with a time limit is measured over the whole path.** Two parts can each stay within one second while a new call between them takes two.
- **A fix for one promise that can hurt another gets one run that judges both.**
- **It can be undone.** A change to the data structure comes in three steps: expand, migrate, contract. The last step ships alone.
- **It changes no threshold, no population and no exception for its own benefit.** Those come separately, with a decision behind them.
- **It respects the coupling map.** No writes to data that another part owns. Nothing on the main path waits for a provider that the map keeps away from it.

## Watch for

| Mistake | How you notice it | Do this |
| --- | --- | --- |
| Only the structure is checked | Put the promises next to the checks. Most promises have none | Start again from the promises |
| A check's scope stops matching its promise | After a growth step it reports false alarms, or it goes quiet | Decide the new scope for each check, and add a case that must still fail |
| Green becomes the goal | Checks are skipped, or marked as allowed to fail | A check that may always fail isn't one. Have it fixed or removed |
| Thresholds creep | They were raised several times, and nobody knows who agreed | Give each criterion a version, a reason and a name |
| The outcome gets worse while the check stays green | More customers ask where their order is | The measure has lost the promise. Have the measure revised |
| "Holistic" for a timer that crosses several components | It judges one promise | It is atomic. That is fine, but it won't see a conflict between two promises |
| Checks and exceptions without an owner | Alerts that nobody answers, exceptions without a date | Name who owns each, and what a failure does |
| A promise that everybody quotes | No check stands behind it | Put it at the top of the list |

## Example

**One growth step, two checks.** A shop opens a second warehouse. Two promises are binding: nothing is sold that isn't there, and no order is charged twice.

- **The stock scan has to change.** It compares what is reserved with what is on the shelf. If it keeps adding up both warehouses, a shortage in one hides behind a surplus in the other. The design change says: compare within each warehouse.
- **The charge scan must not change.** An order can ship from both warehouses, and it is still charged once. If somebody tidies up and groups every check by warehouse, an order that was charged once in each disappears from view.
- **Two known-bad cases go with it.** A shelf that is short in one warehouse must fail, even when the other has plenty. An order with one charge in each warehouse must still fail.
- **The data moves in three steps.** Expand: every shelf gets a warehouse, filled in for the old rows. The old release ignores it. Migrate: the new release reads and writes it, and the old and the new scan run side by side for a week. Contract: the warehouse becomes required. That step can't simply be undone, so it ships alone.

The step changed one check and left the other alone. Decide that for each check, in the design, before there is code.

**A design change with its checks.** The same shop starts to take payments online.

| | Online payment |
| --- | --- |
| New promises | An order is charged at most once. A canceled order is refunded exactly once. Card data never enters the system |
| Must stay true | Nothing is sold that isn't there. Orders carry on when the message provider is down |
| Coupling | Orders calls Payments through its interface and waits, so that the customer can pay first. The provider's confirmation arrives later. The item is held for a short time, and released if nothing comes. Refunds go through an outbox |
| New checks | The same confirmation, sent several times, leaves one charge. Every night, each cancellation has one refund, and each refund has a cancellation. No card number is found in the code or the data. A burst of paid orders is judged on correct stock and quick answers together |
| Changed checks | The time limit gets a separate criterion for paid orders. The owner sets it |
| Data, and the way back | One new table, and nothing is removed. A switch turns the feature off. Refunds of earlier payments go on |
| Decided by | The owner: the amounts, the deadlines, the new criterion. The architect: the parts and the coupling |

The burst is there for a reason. A payment inside the order path is exactly where correct data and quick answers pull against each other.

## Done when
- Every promise that the owner can't afford to lose has a check, or a written reason why it has none.
- Each promise has a scope, observation points, a population, a criterion and a context, and is marked binding or negotiable.
- Each check says what it leaves out, what a failure does, and which known-bad case it must reject.
- The coupling map covers the changes that the owner expects, and each row has a reason.
- Every exception has an expiry date, and a name behind it.
- The owner has agreed to every threshold and every action.

## Then open
- `cache/judging/quality_scenarios.md`: first, when a promise is still a word such as "fast" or "secure".
- `cache/judging/atam.md`: when goals compete and the choice is expensive, to find out what needs protecting.
- `cache/judging/conformance.md`: to state the rules about structure and data ownership, and to decide on findings.
- `cache/data/schema_evolution.md`: when a change touches data that a running release reads.
- `cache/describing/decision_records.md`: to record a decision, and to name the check that confirms it.
- `cache/judging/which_one_fits_checking_design_conformance.md`: when you aren't sure that a rule needs a check in the build.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md`: when a part seems to need a deployment of its own.
