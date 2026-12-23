# Which one fits: Should a processing job use pipes and filters, a workflow engine or orchestrated services?

Purpose
- Find out what the job has to remember between its steps, and pick the smallest shape that can remember it.

Use it when
- A job gets a new stage, crosses an outside system, or has to go on from a half-finished result.
- An item has to wait for a person, a timer or a reply before it can finish.
- A rerun after a failure takes so long that the job misses its deadline.
- The `processing` setting is `open` or `choose`, and this job has no answer yet.

The options
- **One routine (the plain way).** One scheduled job reads the input and does every step in one place. Local changes share one transaction. What has to survive a restart gets a stored record.
- **Pipes and filters.** Every step has a contract and passes records to the next one: in one process, through saved files, or over queues with a limit.
- **Workflow engine.** A runtime stores the progress of every item. It goes on after a timer, a retry or a reply from outside.
- **Your own coordinator (orchestrated services).** A small part of the application, called a Process Manager, stores the progress. It calls each service through its contract and decides what comes next.

In all four, the part that owns a fact still makes every change to it. An engine or a coordinator only decides which step comes next.

Ask first

Write the promise down before you ask, and hold every option to the same promise. An option that drops part of it isn't cheaper. For a batch, the promise says who may see the complete result and what happens to rejected input. For a payment, it says what has to settle, and how somebody can check that after a lost reply.

Question 1 decides the most. After a "no", go on with 2 to 4. After a "yes", go on with 5 to 7. Questions 8 and 9 are for every job.

| # | Ask | If the answer is | It points to |
| --- | --- | --- | --- |
| 1 | When the run is over, does the system still owe somebody something? | No. The result can be made again from the input | One routine, or pipes and filters |
| | | Yes. A hold has to end, money has to settle, somebody has to reply | Stored progress: a work record, your own coordinator or an engine |
| 2 | When may people use the result? | Only when it is complete | One routine, or a batch that is saved first. Check that it is complete, then publish it in one step. If that fails, the last result stays, marked as old |
| | | Each piece is useful right away | Pipes and filters over queues with a limit, if the reader accepts partial results and the order is clear |
| 3 | Do the steps change together? | Yes, in one release, for one owner | One routine. Named functions keep the steps apart |
| | | No, or another job needs the same step | Pipes and filters in one process. Host a step apart only for its load, its permissions or its owner |
| 4 | How much can be done again after a failure? | Everything, and the job is still on time | One routine |
| | | A full rerun misses the deadline | Saved results between the steps, with a checkpoint (a stored record of how far the work got) |
| 5 | What can change an item that isn't finished? | One due time | A stored work record and a worker. No engine |
| | | Several timers, people or replies, perhaps while the system is down or in the wrong order | Your own coordinator or an engine. What it stores has to tell a current reply from a late one |
| 6 | May a result be pending for a while, and can an earlier step be repaired? | Yes. People can see "on hold", and a late payment can go back | Your own coordinator or an engine, with a repair for every step (compensation) |
| | | No. The rule must hold at every moment, or the effect can't be undone | One owner's guarded operation for that rule. An effect that can't be undone comes after the facts it depends on |
| 7 | Can the outside provider say what happened, or recognize a repeat? | Yes, and its contract says in which scope and for how long | A step that can be tried again inside those limits |
| | | The contract doesn't say | The unclear result stays pending until somebody settles it. If that can't keep the promise, change the provider or agree on a weaker promise |
| 8 | What if work arrives faster than it gets done? | The sender can slow down, or keep the work | A signal to send less (back-pressure), or scheduled batches |
| | | Everything has to be taken in, at a rate that the last step can't handle | More capacity, or another agreement about what comes in. A queue only fills up later |
| 9 | Who repairs it after a failed run? | One team, with a job runner and a few stored states | The runner and the stored states that are already there |
| | | Several owners, and an engine that is already in use | The engine, when handoffs, deadlines and changes to running items justify it |

Where each one works best

| Option | Works best when | Look elsewhere when |
| --- | --- | --- |
| One routine | One team owns the job. The input has an end, the steps change together, and a rerun is still on time. Example: a shop loads one price file a night | One function reads formats, applies changing rules and retries for several receivers. Or people have to repair one step, or see what is still open |
| Pipes and filters | Formats and rules change separately, or another job needs the same step. Or the input never ends, and each result is useful on its own | The flow waits for a decision after each step. That needs stored progress, even when the drawing is a straight line |
| Workflow engine | Items wait for people, timers or replies. Branches change while older items are still under way. Somebody has to resume one item at a time. It costs less when the team already runs one. Check its limits, how long it keeps a run, and what a release does to running items | There is one due time and one action. A row in a table and a regular sweep are easier to recover |
| Your own coordinator | A short flow crosses several owners and leaves a duty behind after the request. The services can report what they did, and one team can keep a state table and a recovery job | Many flows need the same timers and repairs. Then the team is rebuilding an engine |
| A read-only combiner, the smallest form of orchestration | One request only reads from several services, and may simply fail. It stores nothing. It needs a deadline, and an answer for a service that is down | Any call can leave an effect behind |

- None of them fits a rule that must hold at every moment, such as "a seat is never sold twice". Keep that decision and its write in one transaction, with one owner.
- When a law, a contract or special hardware binds one step, set only that step apart. Every extra store or connection then needs an owner and a recovery plan.

What each one costs

| | One routine | Pipes and filters | Workflow engine | Your own coordinator |
| --- | --- | --- | --- | --- |
| **Changing it** | Easy to read while it is short. Rules hide each other as formats and exceptions grow | One step changes behind its record. Check the meaning too, not only the format | Waits and branches are visible. New code has to cope with items that started on an older version | Rules stay with their owners. Somebody maintains the coordinator, its stored state and the contracts |
| **Testing it** | One entry point. A failure in the middle is hard to trigger | Each step alone, then all together for order, rejects and restarts | Timeouts, early and repeated replies, and replay | Each contract, then the whole flow with one service down |
| **Speed** | Almost no overhead. A slow step delays the rest | Cheap in one process. Queues add waiting, transfer and ordering | Storing each transition slows down short paths. Waiting items use no computing time | Remote calls and stored states add time. A few meaningful calls beat many small ones |
| **Growth** | The whole job, or one run for each independent input | Copies of the slowest step, if the work divides and the receiver has room | Many waiting items resume on their own. Shared services can still fill up | Each service on its own. The coordinator has a limit too |
| **Protected data** | Few copies, but the job holds all rights at once | One sensitive step can be set apart. Files, queues and rejected items need protection | Limit who can read the history, and keep sensitive data out of it | One identity for each service. More calls and stores to guard |
| **Money and care** | Cheap when a rerun is enough. Repairs by hand take time | Cheap in one process. Queues add backlog, storage and recovery work | The engine, its bill and its skills. In return, less recovery code of your own | No engine. The team owns stuck items, state repair and compensation |
| **First delivery** | Usually the fastest for a familiar batch | Named steps ship with the job. Separate deployments take longer | Fast when the team already runs one. For a short job, adopting one can cost more than the job | A small state table ships fast. A home-made engine doesn't |
| **After a crash** | One commit can hold the result and what is still owed. A call to a provider can still end unknown | Work goes on from a checkpoint. Each outside effect is recovered on its own | The history shows what the engine recorded, not what the provider did | Each service commits alone. A repair can fail too, and then needs its own recovery |
| **What to watch** | The result of the run, and a clear mark on old output | Rejected, waiting and published counts, and the age of the oldest open item | Open items, timers, and unclear items that a person has to settle | One identity for the flow across all services. "The service answers" says little about stuck work |

What combines, and what clashes
- **An engine can run a pipeline as one task.** It waits for the approved input, and the pipeline does the batch. Keep the work on single rows inside the task when the flow only cares about the whole batch.
- **A pipeline can hand over a duty.** Store the duty in the same transaction as the change (transactional outbox). It can be delivered twice, so the receiver has to recognize a repeat.
- **Every change of state and every retry has one owner.** When an engine, a worker and a client all retry on their own, the attempts multiply. Cap them across all layers.
- **Proof of one thing isn't proof of the next.** A checkpoint shows how far the work got. It doesn't show that people can see the result. An engine's history shows an attempt. Only the provider can say what the provider did.
- **Count the right work.** The number of waiting items leaves out the ones that are being worked on. Count both when the promise covers everything you took in.
- **Keep the order for each business key where it matters,** or let the receiver refuse an old version. A late item can pass every test of its step and still do harm.
- **Where it runs is a separate choice.** A worker that is always on, a scheduled function and a queue consumer can all do the same due work. When a batch can hit the time limit of a function, look at a worker, or at small tasks that are sent out one by one.
- **A clash: a rule that must hold at every moment, in a chain of separate commits.** There is always a moment in between. No engine closes it.

What would change the answer
- **From one routine to pipes and filters:** changes to one format keep breaking another, or a failure in a late step makes the rerun miss the deadline.
- **From one process to queues or separate hosting:** the measured age of waiting items, a recovery test or an access rule asks for it. Check the order and the room at the receiver before you add copies. A queue can hide steady overload.
- **From your own coordinator to an engine:** waits, changes to running items and repairs keep taking more than the team can give, or miss the recovery deadline. Try three things first: a crash while an item waits, a reply that comes early, and a release while older items are still running.
- **From an engine to a smaller job:** the flow has settled into one scheduled action, and a small stored record answers the same recovery questions. Give every open duty one owner, and settle the unclear ones before you switch senders.
- **To another boundary:** an outside effect can't be confirmed or safely repeated, or a rule spans separate commits. Change the design of the business step first. Another tool doesn't fix it.

Then open
- **One routine:** `subjects/work_in_the_background.md`
- **Pipes and filters:** `cache/processing/pipes_and_filters.md`
- **Workflow engine:** `cache/deployment/serverless.md` for runtimes, their limits and durable waits. `cache/describing/state_machines.md` (architect, developer) for which event counts in which state
- **Your own coordinator:** `cache/contracts/service_oriented.md` for the contracts it calls. The architect goes on with `cache/failure/integration.md` and `cache/failure/resilience.md`, the developer with `cache/failure/orchestrated_sagas.md` and `cache/failure/idempotency_keys.md`
- **A rule that must hold at every moment:** `subjects/rules_that_must_never_break.md` (architect, developer)
- **Parts that react to the same facts on their own, with nobody deciding the next step:** `cache/communication/which_one_fits_integrating_parts_of_a_system.md`
