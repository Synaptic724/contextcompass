# Serverless: design version

Purpose
- Decide whether work should run on functions that a provider starts for each input, and design it so that nothing is lost when one of them stops.

Use it when
- Work is short and comes in bursts, with idle time between them, and it can wait a little.
- Background work needs a place to run, and there is no suitable host yet.
- The owner says serverless, functions, or "scale to zero".
- The design entry or the design ticket names serverless.
- An existing system runs on functions, and you have to work out what it promises.

## Don't use it when

- The team already runs a host with free, separate capacity, and the work fits into it. A small worker gives the same result with fewer pieces.
- One item runs long, keeps a connection or a session open, or needs local files or much memory. Look at a managed job, a managed container or a resident service.
- The functions would be busy all the time. Then they turn into a worker that is less predictable and costs more.
- A person waits for the answer, and even the slowest calls have a strict limit. A cold start (the wait until a fresh function is ready) breaks it. Warm capacity can repair that, and it can also use up the savings.
- The data may not go where the platform keeps its logs, its copies and its failed inputs.
- "It scales to zero" is the only reason. A timer that runs all day never lets the calls go to zero. Storage, network and monitoring cost money while nothing is due.

The plain way is a small resident worker: one process from the same release that polls a table of due work. A scheduler that the host already has is just as good, if it separates and recovers the work equally well. The worker needs the same saved work and the same alert on old work, because an unwatched process can stop quietly, too.

## Ask first

| Ask | If the answer is | Then |
| --- | --- | --- |
| Which result has to be in the immediate answer, and how long can a person wait? | One change has to be certain at once. The rest can follow | One short transaction for the change. The rest becomes saved work. Pay for warm functions only where a person really waits |
| How much work comes in an ordinary hour, in the worst burst, and after an outage? | Mostly nothing, then strong bursts that can wait | Functions can help, if the database and the provider can take the rate. A steady load speaks for a small worker |
| How long does one item take, and what does it hold? | Long, or it holds sessions, files or much memory | A job, a container or a resident service |
| What has to change together? | Two things have to be reserved at once | One transaction with one owner. Decide this before you decide where code runs |
| What waits for somebody else? | A payment or a confirmation, for minutes or hours | Saved state with a due time. A workflow engine only when several such steps depend on each other |
| Who notices on a quiet Saturday that nothing was sent? | The same few people, and they don't know the platform | The smallest thing to run that meets the deadline |
| Where may the data go? | Some regions, logs or providers are not allowed | An approved boundary around the data first. If no setting of the platform is allowed, keep that part on the approved host |
| What changes most often? | Texts and provider adapters. The data stays coupled | One release for all of it. A separate release needs a reason of its own |
| When nobody can tell whether a message went out, what is worse: a second one, or none? | The owner picks one | It decides what happens to unknown outcomes. For money, automatic sending stops at that point |

If the config locks serverless, know what is fixed and what is free:

- Fixed: functions that can be stopped at any moment, shared rules in one transaction, a delivery and recovery contract for every trigger, narrow rights, and work that stays visible until it is done.
- Free: the platform, the number of functions, how they are packaged, warm capacity, and whether there is a queue.
- If it fits badly, say so once, with the reason from the list above. The owner decides.

## What it costs

Compare the function with a small worker that gives the same result: the same deadline, the same saved work, the same recovery. Check first that each of them can keep up. Compare the money after that.

Can a function on a schedule keep up?

1. Items in a run = (useful seconds minus seconds to scan) divided by seconds for each item, rounded down.
2. Count only the full runs between "due" and the deadline. Work can become due just after a run has looked.
3. Take away one run for a missed start, and more for retries, lookups and slow calls.
4. Do the sum again with the provider at its slowest.

An example: a run every minute, 20 useful seconds, 1 second to scan, half a second for each item. That makes 38 items in a run. For a deadline of five minutes, four full runs count, so 152 items at best. With one missed run it is 114. When the provider needs 2 seconds for each item, it is 9 in a run and 36 in all.

- Allowing more parallel functions does nothing for a single scheduled run. Run it more often, give it more time, or split the work between consumers that are started separately.
- Functions that are busy at once = items per second times seconds for each item. That is the average at a steady rate. Retries and a growing backlog come on top. At 10 items a second and 0.4 seconds each, 4 are busy. When the provider slows down to 3 seconds, it is 30, and each of them may hold a database connection.
- A backlog shrinks only when more work gets finished than comes in. The time to clear it is the backlog divided by the difference.

What does it cost?

- Count what is billed, not the pieces of work: runs that find nothing, repeats, cold starts, memory times seconds with the provider's rounding, and any minimum capacity.
- Add what stands around it: the timer, queue operations, workflow steps, network, logs, and how long all of that is kept.
- Add the hours for releases and incidents. Half an hour a month can outweigh the whole difference in hosting.
- Divide by the work that was done on time, not by the calls. A system that drops work looks cheap for each call.
- At a small volume, the fixed charges and the empty runs decide.
- Change one number at a time: ten times the work, a slow provider, more retries, two warm functions, free room on an existing host. Warm functions or free room can each turn the answer around.
- A calculated break-even holds only for the numbers that you fixed. At that volume, check the deadline, the bursts, the price steps and the size of the worker again.

| | Function on a schedule | Small worker from the same release |
| --- | --- | --- |
| Understanding it | A small handler. Much of the behavior sits in settings outside the code | One runtime and one release |
| Testing it | The logic is easy to test. The real trigger needs a check on the deployed system | Starting and polling run against a test database. The provider and the races still need real checks |
| Speed | Starts vary, most of all after a quiet time or in a burst | Connections stay open. One process can become the limit |
| Growth | Bound by the rhythm and the work in a run. Parallel consumers help only within the limits of what stands behind them | You add workers yourself |
| Failure and privacy | Narrow rights for each function. Every trigger, log and failure store is one more boundary to set up and check | Fewer boundaries. It needs its own identity and its own connections, so that it can't starve the main application |
| Work for the team | Less hosting and upkeep. Timers, logs and incidents stay | Somebody answers for a process that has to be up |
| Time to deliver | Quick on a platform that the team knows | Quick where supervised workers already run |

## How it shapes the parts

The provider starts, reuses and ends the functions. What the work means stays with the design:

| | The provider runs | The design still decides |
| --- | --- | --- |
| Compute | Starts, limits, scaling | What one limited piece of work is, its time limits, its identity, and the load on others |
| Storage | The engine, transactions, backups | The records, the transaction that keeps a rule, rights, and what a restore has to show |
| Trigger | Delivery as it was configured | What an acknowledgment means, who retries, age limits, and how missing work is found |
| Workflow engine | Saved progress, timers, callbacks | Which steps may repeat, where the truth lives, what has to be undone, and what a person can repair |
| Network and logs | Connections, traces, log storage | Who reaches which data, which fields may appear, and how to see that a user was let down |

Draw three paths before you pick a runtime: the change with its transaction, the handoff to the function, and the recovery. Then test the drawing. Stop every function right after the change is saved. Is enough saved to find the work again?

- **The owner of the records** keeps each rule over shared records in one transaction. Several functions can share one database and one release.
- **The work record** says what is due, for which version, how long it makes sense, and what came of it. It is saved together with the change.
- **The function** is a thin adapter around the application's own code. The trigger only wakes it up.
- **The boundary around personal data** hands a function the one value that it needs, and records the access. The provider gets the address and the agreed text, and nothing else.

Pick the smallest shape that meets the deadline:

| Shape | What runs | It earns its place when | You take on |
| --- | --- | --- | --- |
| Small resident worker, the plain way | One process polls the work records | A host with a supervisor and free room exists | Watching the process and the oldest work, and stopping it without losing claims |
| Function on a schedule | One run at a time does a limited share | There is no suitable host, or the approved identities are already on the platform | The timer, the time limit, the identity, and checks on the deployed system |
| Queue and functions | A relay copies due work into a queue. Functions take it in parallel. The work records stay the truth | Measured bursts don't fit into single runs, and the database and the provider can take the parallel load | The relay, batches, a dead-letter queue (for work that was given up), replay, and hard limits |
| Workflow engine | It saves the progress over several steps | Steps wait for callbacks, branch on earlier results, and have to recover together | Versions of running workflows, limits on history and callbacks, and still a way to settle outside effects |
| Managed job or container | A whole process | Job: long work with a clear start and end. Container: an API that needs a process of its own | The life and the resources of that process |

Parts can also react to each other's events without a coordinator (choreography). Then every part still needs its own saved work, and somebody has to be able to see how far the whole thing got.

Each trigger promises something different. These are the usual promises, so check them for the platform that you pick:

| Trigger | What you can count on | What the design has to add |
| --- | --- | --- |
| Direct call or HTTP | The caller waits, with a time limit of its own. It can't tell a lost answer from a failure | A request key, and a confirmation only after the commit |
| Asynchronous call | "Accepted" means that the input is queued. It may come twice, or expire | A saved record and a reference of your own before you accept, an age limit that fits the deadline, and a place for failed input |
| Schedule | It calls at least once for each time on the schedule, within its retry rules | Due times in a table, so that a later run finds what an earlier one left |
| File or object event | It reports a change, perhaps twice or in the wrong order | A version number of your own for the content, and a check that an expected file came at all |
| Queue | Messages come in batches. What isn't acknowledged in time comes again | An outcome for each message, somebody who looks at the dead-letter queue, and rules for sending old work again |
| Stream | Records come in order inside one partition. One bad record can hold up those behind it | What later records may do while there is a gap, and a saved position |

When work waits for a payment or a confirmation:

- What is on hold counts as taken. Holds and final reservations live in one place, under one rule.
- Confirming and expiring change the same record, so one of them has to come first. Read the clock after the lock is held. A message that came in time but waited for the lock can be too late.
- Decide with the owner what happens to a payment that comes after the release, such as a refund.
- Save the account, the checkout, the amount and the currency when the checkout is opened. Match every notice from the provider with them. What doesn't match goes to a person.
- One charge can be reported many times. A second charge is a new fact. Keep the ID of the charge, and not only the ID of the notice.
- An answer can arrive before anything waits for it. Save it, so that it has somewhere to land.
- A run every minute can't keep a promise of one minute. Waiting for the next start can use up all of it.
- Undoing a finished step is new work (a compensating action), with a key, a deadline and a recovery of its own.
- Switching the feature off stops new holds. Something still has to settle the open holds, payments and refunds.

## Rules

All 15 have the same numbers and the same words in the coding version.

1. **A function keeps nothing that matters in memory.** The platform can replace it at any moment, and functions that run side by side don't share anything. Use memory to be faster, never to decide what is true.
2. **Save the work in the same commit as the change that needs it (transactional outbox).** Two separate writes fail in both directions: a message about a change that never happened, or a change whose message got lost.
3. **Say "done" only when the outcome is saved, or when the work is saved where something will pick it up.** After an acknowledgment, nobody else looks for that work.
4. **Expect every input again, late and out of order.** A trigger that delivers at least once can repeat after every lost acknowledgment. A promise of "exactly once" counts only for the unit and the scope that it names.
5. **Check the version and the state again at the moment of the change.** The input says what was true when it was sent.
6. **Save the intent before a call that changes something outside, and the outcome after it.** Between the two commits, the outcome is unknown. A crash there looks the same as a call that never went out.
7. **An unknown outcome is not a failure.** The effect may have happened. Look it up under its original key. Send again only with the same key and the same content, while the work still makes sense and the provider still recognizes the key. When that can't be known, a person settles it.
8. **One layer owns the retries of an effect, with a budget and a deadline.** Three layers with three tries each can make 27 calls for one piece of work.
9. **A rule over shared records is kept in one transaction that every writer uses.** Reading first and writing later lets two writers both see "free".
10. **Limit the load on what stands behind the functions.** New functions can start faster than a database or a provider can take them. Keep a share of the connections for the work that people wait for.
11. **Stop before the platform stops you.** A run that is cut off leaves an unknown outcome. Start the next item only when the time that is left covers it, together with saving its outcome.
12. **Inputs, logs and failure stores carry references, never personal data.** Each of them is one more store, with readers and a lifetime of its own. A reference that can be matched with the real records needs protection, too.
13. **Measure from due to done.** Green runs show only that functions started and ended.
14. **A function runs under its own identity, with only the rights that it needs.** It never borrows the identity of the main application. A mistake in the function then can't reach what the application owns.
15. **A rollback of the code takes nothing back that was already done outside.** Keep a version running that can settle the old work.

## Steps

To design new work:

1. Write the outcome from the person's side: what gets done, by when after it is due, and what happens when it is late.
2. Find the rule that must never break. List everything that writes the records behind it, including imports and repair scripts. Give it one transaction.
3. Draw the change, the handoff and the recovery, and stop every function on paper.
4. Get the load: an ordinary hour, the worst burst, the time after an outage, and the time for each item when the provider is slow.
5. Put the small worker beside the function. Check the deadline first, then the cost.
6. Pick the shape and the trigger, and fill in the trigger's contract.
7. Fill in the contract of each outside effect. Find out how long the provider recognizes a key, whether it answers a lookup, and whether it can refuse a request that arrives too late.
8. Set the limits: the time limit, the useful time, items in a run, parallel functions, connections, tries, and the last moment to send.
9. Decide with the owner what happens to an unknown outcome, and which data may appear where.
10. Name what has to be tried on the real platform before anything depends on it: the installed trigger, the real transaction, the provider in its test mode, and a crash in the middle.
11. Write down what would reverse the choice.

To work out what an existing function promises:

1. Start at the deployed trigger, not at the code. A handler in the code may be called by a platform, a resident process or only by a test.
2. Follow one made-up input to its saved outcome.
3. List every writer of the same records: repair scripts, older versions that still run, scheduled imports.
4. Read the live limits, the identity and the failure store.
5. Bring what you found to the owner, who says which of it was meant.

## What to write in the design

In the HLD:

- The choice, the small worker beside it, and the numbers behind both.
- The three paths: the change, the handoff and the recovery.
- What would reverse the choice. Slow starts or slow calls use up the target. The cost of finished work rises. The provider's proof gets weaker. Data reaches a new place. The team or the rhythm of releases changes.

For each trigger: what comes in and which ID it has, what an acknowledgment confirms, who retries and for how long, the order, the batch size, the age limit, where failed work goes, and who looks at it.

For each outside effect:

- The key, and the exact content that belongs to it.
- How long the provider recognizes the key, and how long it answers a lookup. These are two different times.
- The last moment at which the effect may happen, and whether the provider enforces it.
- The number of tries, and what happens to an unknown outcome.

For the work record, its states:

| State | It means | It ends when |
| --- | --- | --- |
| Ready | It is due now or later, and nothing has happened yet | A try is allowed, or the work is withdrawn |
| Unknown | A try was allowed. It may have happened | A receipt is found, the provider has clearly refused, or a person takes over |
| Accepted | The provider's receipt is saved | It doesn't. If delivery matters, it needs proof of its own |
| Withdrawn | The change made it pointless before any try | It doesn't |
| Needs a person | Refused for good, out of tries, or still unknown at the end | Somebody has settled it |

In each design entry, only what must stay true. For pickup notices of a shop:

- Stopping every function loses no notice.
- After a pickup time changes, no new try starts for the old one. A notice that was already handed over may still arrive.
- Notices never take the connections that orders need.
- Logs and failure stores hold references and outcomes, and no names, addresses or texts.

Its line "Details" says where the triggers, the effects and the states are written out, because the developer builds from them.

## What to look for in a plan

- Nothing that matters is in memory: no list of finished IDs, no lock, no counter.
- The work is saved in the commit of the change. No message goes out beside it.
- For each trigger, the plan says when it acknowledges, and why that is safe.
- An outside call sits between two commits. No transaction stays open during the call.
- The unknown outcome has a path of its own, with the original key.
- One layer retries. The others are switched off, or only wake it up.
- The sums are there: items in a run with the slowest provider, and parallel functions times their connections.
- Every writer of the same records goes through the same rule, also scripts, imports and older versions.
- Late work about an old version changes nothing.
- Old and new versions can run side by side during the change, and one of them settles the work that is still open.
- The trigger, the limits, the identity and the failure store are part of the change, not something for later.
- The tests stop the code at each commit, run two real database sessions at once, and fire the installed trigger. A mock in memory proves nothing about the provider.

## Watch for

- **The word itself.** "Serverless" on a product page tells you little. Ask what gets deployed, how work comes in, and what is billed while nothing happens.
- **Functions that wait for functions.** Time limits, running copies and bills add up, and one lost answer leaves several places ready to try again. Put what needs one decision into one function. Save a handoff where later is good enough.
- **Functions that are taken for services.** A handler is a way in. It isn't a part with its own data, its own release and its own team.
- **A workflow engine as proof.** It knows where to go on. It doesn't know whether a provider acted. "Exactly once" in its documents is about its own steps.
- **A lock that is held during an outside call.** It is meant to stop the race between a change and a message. It blocks the people who wait, and the call can't be taken back anyway. Write the race into the design instead.
- **A green check on the function.** It stays green while the oldest work gets older.
- **A restored backup.** It can bring back work that was already done. Compare it with the provider's records before anything is sent.
- **Warm functions as a cure for everything.** They shorten the start. They don't limit the load, and they don't free connections.

## Example

A shop lets customers pick up orders in a time slot, and sends a notice a day before. In most minutes none is due. Before a holiday, 150 can be due at once. The target is five minutes.

1. **What must stay true.** Moving a slot and replacing its notice are one commit. The new notice belongs to the new revision. A notice that was already handed over can still arrive. The owner knows that, and accepts it.
2. **With a host that has room**, the plain way wins. A second process from the same release polls the notices, with its own identity. The database can spare 8 connections, so it gets 6, and 2 stay free for settling unknown outcomes.
3. **Without such a host**, a function runs every minute. With the numbers above, it fits 38 notices in a run, and 152 in the four runs that count. So 150 fit only when nothing goes wrong, and that isn't good enough.
4. **Two ways out.** The owner accepts 15 minutes before holidays. Or a queue feeds several functions at once, after a test has shown that the provider and the database take the parallel load.
5. **Unknown outcomes.** The provider recognizes a key for 24 hours, and answers a lookup for 48. After that, a person looks. For notices, the owner prefers none to two.

## Done when

- The owner has seen a small worker beside the function, with the same result and the same deadline, or the config locked the choice.
- The load is known for an ordinary hour, the worst burst and the time after an outage. The sums fit the deadline with the provider at its slowest.
- On paper, every function can be stopped at any point without losing work.
- Every trigger and every outside effect has its contract filled in.
- The owner has decided what happens to an unknown outcome.
- What would reverse the choice is written down.

## Then open

- `subjects/work_in_the_background.md` for background work on any runtime
- `subjects/what_happens_when_it_fails.md` when failures are the main worry
- `cache/deployment/modular_monolith.md` when the work can stay in the application's own release
- `cache/deployment/microservices.md` when a function is meant to become a part with its own data and release
- `cache/communication/event_driven_architecture.md` when functions react to events from several parts
- `cache/failure/integration.md` for queues, streams and the identity of messages
- `cache/failure/resilience.md` for retries, limits and slow providers
- `cache/describing/state_machines.md` for the states of the work record
- `cache/data/schema_evolution.md` when the form of an input changes while old ones are on their way
- `subjects/security.md` for identities, and for where data may go
