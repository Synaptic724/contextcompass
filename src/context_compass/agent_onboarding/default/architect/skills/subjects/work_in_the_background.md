# Work in the background: design version

Purpose
- Choose the smallest way to run work that waits, takes long or runs on a schedule, and always know what is still owed.

Use it when
- Work waits, runs on a schedule or outlasts the caller, and something is still owed when it fails.
- A job gets another step, calls an outside system, or has to go on from half a result.
- A plan adds a queue, a worker, a workflow engine or overlapping calls.
- After a failed run, nobody can say what is still owed.

Don't use it when
- A person is waiting for the answer. Decide and save it in their request. Only what can come later goes to the background.
- A rule has to hold at every moment, such as "never sell a seat twice". Keep the check and the write in one transaction of the part that owns the rule. Separate commits let half-done states show.
- A request just reads from other parts, and leaves nothing owed when it fails. A deadline is enough.

Ask first
- **When can people use the result?** Only when it is complete: one job writes it aside, checks it, and switches to it in one step. Each item as soon as it is ready: let items flow through, with a limit on how many wait.
- **Does one at a time miss a real deadline?** No: keep to one at a time. Yes: overlap only the waits that don't depend on each other, with a limit that the other side can take.
- **Can a person, a timer or a reply change an unfinished item?** No, or only one due time can: a job that can run again is enough. Several of these can: save a state for each item, with a process manager or an engine (below).
- **What if work comes in faster than it gets done?** The sender can wait: read the next batch only when ready. It can't wait: save the work first and say at what size someone gets told, or refuse it openly. Drop work only if the owner agreed. It never slows down: get more capacity or take in less.
- **Which is worse, doing it twice or missing it?** Ask this for each outside effect. Missing it is worse: repeat it under the same key. Twice is worse, as with a payment: hold the item and ask the provider.
- **Who notices when it stops on a weekend?** Choose something that those people can already run.

What it costs

| Way | Fits when | Price |
| --- | --- | --- |
| **One job** that reads saved work, often on a schedule | The input has an end, the steps change together, and a rerun fits the deadline | A slow step holds up the rest. A failed run starts over |
| **Pipes and filters:** a chain of steps | Rules have different owners or change at different times, or another job needs the same step | Each step needs a contract, and an outcome for each item that it can't use |
| **Process manager:** a coordinator of your own with a state table | A short flow crosses parts, and something is still owed after the request ends | The timers, the retries and the repair of stuck items have to be built |
| **Workflow engine:** a platform that saves progress and wakes up after long waits | Many items wait for days on timers, people or replies, and your own timers and repairs would cost more | A platform to run and learn. New code has to serve items that started under the old version |

- Start with the first row. Take another one only when you can name the promise that one job breaks.

How it shapes the parts
- **The saved work comes before the worker.** Test it: stop every worker right after the change is saved. Is enough written down to find the work again?
- **The schedule only wakes the job.** The saved rows say what is due. Then the next run finds what a missed run left.
- **Save the work in the same transaction as the change that causes it** (transactional outbox). It may arrive twice, so the receiver has to recognize a repeat.
- **One part answers for the whole flow, from start to end.** It keeps the state of each item and asks the other parts. They decide. "Release this seat if it is still held" is one step inside the part that sells seats.
- **Cut steps where a rule has another owner or another reason to change.** Steps that always change together stay one step.
- **Keep the steps in one process.** Move one out only for its own scaling, hardware, owner, release or permissions. Each move adds a stored queue, its recovery and its monitoring.
- **Run it on what already runs and is looked after.** With no host for a worker, use a function that a platform starts on a schedule, if a run fits its time limit. Add a queue with several workers only when a measured burst misses the deadline and the systems behind them can take the load.
- **Give background work its own budget** of connections and calls. A catch-up run must not slow down the people who are waiting.

Rules
- **Never start something that nobody waits for.** Nobody hears its error or knows when it ended. A loop may run as long as the service, if the service waits for it at shutdown.
- **Don't report a job as done until everything it started has ended.** An earlier result can be half a result.
- **Every place where work waits has a limit, and an answer for when it is full.** Without one, an outage fills the memory. Only a small, fixed set needs no limit.
- **Save owed work outside memory. A queue in memory holds only copies.** A crash empties memory.
- **A stop is not an outcome. After a timeout or a cancel, the status is "unknown" until someone has checked.** The other side may have done it before the answer got lost.
- **Every item ends in exactly one saved outcome, and the totals add up.** A dropped item makes no noise.
- **If an item can change while it waits, check it again right before the effect.** Waiting makes facts old.
- **Give each outside effect a key that stays the same on a repeat and changes when the facts change.** Repeats are normal after a crash. The key only helps if the other side honors it.
- **Give each retry one place, and cap the tries across all layers.** Retries in several layers multiply.
- **Say which order the reader needs: none, per key, or one order for everything.** Overlap and retries change the order.

Steps
1. Start at the end. Name the result, who reads it, by when, and what they have if the run fails. An old result that is marked as old is often better than half a new one.
2. List every outcome of an item: done, valid but not needed, rejected, held back, unknown.
3. Write down the load in a normal hour, in a burst and after a long outage.
4. Design one job that does one item at a time. Check it against the deadline, a crash and an outage.
5. If it breaks a promise, name the promise, and take the way that keeps it.
6. Decide what stops when one item fails. Only the item, when items are independent. Its whole group, when they only make sense together: the group keeps its last good result. The run, when the input as a whole can't be trusted.
7. Read what each provider promises. Can you ask what happened to a request? Does it recognize a repeat, and for how long? If it says nothing, the owner accepts a weaker promise, or you change the provider.
8. Choose an answer for each kind of failure:

| Kind | Answer |
| --- | --- |
| Bad input, or refused for good | Set it aside with the reason. Another try won't help |
| Temporary | Try again with growing pauses and a limit |
| Outage | Stop, leave the items due, tell someone, and try one at intervals (circuit breaker) |
| Too late to matter | Set it aside at a time that the owner chose, and tell someone who can still act |
| Unknown | Ask the provider, or follow the owner's choice |
| Defect | Stop the run |

What to write in the design
- The promise: the result, the deadline from due to done, and what people have when a run fails.
- The part that answers for the flow, and where owed work is saved.
- Every outcome, and who hears about it.
- What one failure stops, each limit, and the order that the reader needs.
- What happens to an unknown outcome, and that the owner chose it.
- What would change the choice, such as a message that waits for a reply.

What to look for in a plan
- A queue for work that already sits in a table. Ask what the table can't do.
- A timeout that gets saved as "failed" and sent again.
- An item that counts as done when it is taken from the queue.
- Two runs that can overlap and pick the same items.
- Rows written into what people read while the run is still going.
- No test for one failure, a stop halfway, a full queue or a repeat.

Watch for
- **A bigger queue as the answer to overload.** It fills too, and the last item waits longer. Keep the limit no larger than the finish rate times the longest wait that people accept.
- **A green schedule, or an engine's history, as proof.** They say that something was tried. Count what is overdue, and ask the other system what it did.
- **More workers behind one shared limit.** Nothing gets faster, and more items are open at once.

Example
- A parcel service texts people the day before a delivery. Every hour, one job reads the deliveries that are due a text and have no final outcome. It checks each one again, sends the text and saves the outcome. The table is the queue.
- Later the service wants a second text when nobody answers, and a phone call after that. Each parcel then waits for days on timers and people. Now a state table or an engine is worth its price.

Done when
- For a stop at any point, the saved records show what is done, what is owed and what is unknown.
- Everything beyond one job has a named promise behind it.
- Every kind of failure has an answer, and someone who hears about it.

Then open
- `cache/processing/which_one_fits_processing_and_coordination.md` when the table above leaves two ways open
- `cache/concurrency/which_one_fits_concurrency_and_lifetimes.md` when calls might overlap
- `cache/processing/pipes_and_filters.md` for a chain of steps
- `cache/deployment/serverless.md` when a platform would start the work
- `cache/describing/state_machines.md` when items move through several states
- `subjects/what_happens_when_it_fails.md` for retries, repeats and outages
- `cache/data/times_and_time_zones.md` when it runs at a time on the wall
