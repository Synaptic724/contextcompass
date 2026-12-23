# Pipes and filters: design version

Purpose
- Design a job as separate steps that pass records, and decide what happens to every item, including the bad, late and repeated ones.

Use it when
- Data moves one way through steps that have different owners or change for different reasons.
- You design an import, an export, a message flow, media processing or a report that runs in the background.
- One step needs its own capacity, hardware or permissions.
- Items vanish, arrive twice or get stuck, and nobody can say in which step.
- A job without a design passes records from step to step, and you have to work out what it promises.

## Don't use it when

- **Somebody waits for one answer that several steps decide together.** Use a request and a reply. A pipeline can still do the work that nobody waits for.
- **Several steps have to commit or fail together,** as in "the last seat is never sold twice". No transaction spans the filters. Keep that rule in one guarded operation.
- **Items wait for days, with timers, replies or people in between.** Every wait becomes one more table and one more scheduled selection. A workflow engine or a coordinator does that better. One action at one due time is still fine here.
- **The job is small, its steps always change together, and nobody needs them apart.** One routine is easier to read, and one transaction can cover it all. Written as a chain of named pure functions, it keeps most of the benefit at almost no cost.
- **Every step needs so much context that passing it on costs too much,** or loading it again in each step would overload the store.

If the project has locked `processing` to this style and one of these is true, say it once, with the reason. The owner decides.

## Ask first

Most of these answers belong to the owner, or to whoever owns the rule. Ask about results, not about filters and queues.

| Ask | What the answer decides |
| --- | --- |
| Who uses the result, when, and what do we promise them? | The sink, and whether the result appears as a whole or piece by piece |
| What should people see when tonight's input can't be used? | Whether the last result stays, how it is marked as old, and who is told by when |
| How do we know that the input is complete? | The check before anything is published: a row count, a checksum or a last line with a number. A file that was cut off looks like a normal short one |
| Who decides each rule, and when does it change? | Where one filter ends and the next one starts |
| When one item is bad, which others make no sense without it? | How much stops: the item, its group or the whole run |
| When is an item too late to be of use, and who deals with it then? | The cut-off, and where late items go |
| If nobody can tell whether a message or a payment went out, which is worse: twice, or not at all? | What the next run does with an unknown outcome |
| Can the sender wait, or send again? | Whether the pipeline may slow it down, or has to store first |
| Does the order matter: not at all, for each customer, or for everything? | Whether a step can run in copies |
| Must a rerun give the same answer, or use today's data? | Whether reference data is read from a fixed snapshot |
| Which data is protected, and who may read it? | Where it is looked up, and whether that step needs its own process |
| How many items come, how many at the peak, and by when must they be done? | Whether size is a reason at all. A few hundred items a day need no queue |

## What it costs

- Every pipe is a contract to keep compatible, a place to wait, and a place where items get lost, repeated or out of order.
- No transaction spans the filters. Every failure needs its own way back, and sometimes a new action that makes up for an earlier one (compensation).
- Order, waiting and recovery only show in tests of the whole pipeline.
- Somebody has to look after set-aside items, reruns and stuck queues.
- In one process, the style is cheap. The filters share resources and credentials, and when the process fails, they all stop.
- Hosted apart, each filter adds a durable queue, a deployment, credentials, copies of the data and monitoring. Don't give that to a team where nobody can look after a stuck queue at night.

In return, a change to one rule touches one filter, each rule is tested on its own, and every failure is visible for each item.

## How it shapes the parts

**The words.** Items come from the source and end at the sink. A filter is any step in between, even one that never drops anything. Call a step that drops items a select. The error lane is the pipe for items that can't go on.

**Where it lives.** One pipeline belongs to one part. It reads other parts only through their public interface. With ports and adapters, the source and the sink are adapters, and the filters know neither the database nor the provider.

**Where to cut.** Cut where a rule has a different owner, or changes for a different reason. Keep steps together that always change together, or that would each load the same data again. Another pipeline can use the same filter when its behavior and its records fit there. Each pipeline then keeps its own results.

**Kinds of filter.** The kind says how many items come out, and what the filter needs.

| Kind | Out for one in | Needs |
| --- | --- | --- |
| Transform | One | Only the item |
| Select (Message Filter) | None or one | A rule, and a count of what it drops |
| Split | None or more | Only the item |
| Route (Message Router) | One, on one of several pipes. A parser that sends bad rows to the error lane is a route | A rule for each way out |
| Aggregate | One for many | A memory of its own, and a sign that the input has ended. In a stream, that sign is the end of a window |

**Memory and effects.**
- Keep most filters pure: no memory between items, no effects, and the same answer for the same input. They are the easiest to test, move and run again.
- A filter with a memory owns it alone, and has to get it back after a crash.
- A filter that looks up reference data isn't pure, even without a memory. The data can change before a rerun. If the rerun has to give the same answer, read a fixed snapshot and record which one it was.
- Put effects at the sink.

**Which pipe.** Take the lightest one that does the job.

| Pipe | Take it when | What comes with it |
| --- | --- | --- |
| Function call or generator | One process and one run are enough | Keeps the order. Nothing waits in it, and nothing survives a crash |
| Queue in memory, with a limit | One step is slow, such as a call to a provider | Keeps the order with one reader. A crash loses what waits in it, so the source must be able to give those items again |
| File or table | A whole batch is handed over, a costly result must not be made twice, or a sender can't wait | Survives a crash. Old versions need cleaning up |
| Durable queue | The filters run in separate processes | Survives a crash within the product's guarantees. The order depends on the product and the number of readers. Check its size limits |

Store a large item once and pass a reference to it (claim check). That store needs cleaning up too.

**Together or apart.** Start in one process. Move a filter out only for a named reason: another load, other hardware, another owner or release cycle, or a permission that the other filters must not have. Filters in one process share one set of rights. Move only the filter that has the reason. When just one step may read protected data, for example, it gets its own process, its own identity and a durable queue in front of it. The others stay together.

## Rules

The developer has the same rules, with the same numbers and the same words.

**What makes it pipes and filters.** A design that breaks one of these four is something else, whatever the diagram says.

1. **Filters share nothing but the records they pass.** Otherwise no filter can be moved, replaced or run in copies on its own. Three things are fine: reference data that has its own owner and is named in the contract, a source that reads the record of finished items when a run starts, and an error lane that filters only add to and that is read only at its end.
2. **A filter depends on the record it receives, not on the filter that produced it.** Otherwise a change to one filter breaks its neighbor. What must already be true of the record belongs in the contract.
3. **Every filter has a written contract: its input, its output, what it does with input it can't handle, its state and its effects.** The same record types don't make two filters interchangeable. One may expect checked input, or write to a database.
4. **A pipe carries records and never changes what they mean.** A queue that converts a time zone or drops duplicates is a filter that nobody knows about.

**What keeps it whole.** Without these, it is still the style, but it breaks easily.

5. **Every item ends in exactly one counted outcome.** The most common silent failure is an item that vanishes, and only the totals show it. In a stream, everything received equals the finished items, by outcome, plus those waiting and those in progress.
6. **Every buffer has a limit, and a written policy for when it is full.** Otherwise one slow filter fills the memory or the disk. Filters joined by function calls have no buffer.
7. **Effects come after every filter that stops bad items, and are idempotent or guarded by a key.** Otherwise a bad item has an effect, or a retry has it twice. Idempotent means that doing it again changes nothing. The key is the item's identity (rule 18).
8. **The order that the reader needs is written down: none, per key or global.** Otherwise copies and retries break it, and nobody notices. Per key means, for example, for each customer.
9. **Every item carries a tracking identifier that every filter logs.** Otherwise nobody can tell where an item failed. It must say nothing about the person. For a file, its name and the line number are enough.

**When filters move.** Adding a filter is a move too.

10. **Two pipelines are equal only when they give the same accepted output, the same rejections with the same reasons, and the same effects.** A shared interface makes a move possible, not right. A test with clean items checks only the first of the three.
11. **Two pure selects can swap.** An item has to pass both anyway. Put the cheaper or the stricter one first. A select and a validation can't swap: the output stays the same, but bad items show up as "not selected", and nobody hears that they are bad.
12. **A filter that reads a field comes after the filter that produces it.** Shared interfaces hide this, because the types still fit.
13. **Sort by the key before you group neighbors.** Otherwise a key that comes back later gets a second group. A sort has to read all its input first, so a stream needs a window for it.
14. **Keep values typed until the sink, and format them for people only there.** Text sorts by character, so "10:15" comes before "9:00".
15. **Read protected data as late and as narrowly as you can, in the same filter as its access log.** An early read touches the data of items that get dropped. In one filter, no read can happen without its log entry.

**When something goes wrong.**

16. **A bad record is data: it goes to the error lane with a reason. A failure of the pipeline itself stops the run.** Stopping for every bad row turns a routine problem into a stopped job. Carrying on after everything turns a defect into missing data. A defect, a lost database and an incomplete file are failures of the pipeline. So is a broken structure: the input as a whole can't be trusted, so it's refused. A wrong value in its right place concerns only that item, and goes to the error lane.
17. **A checkpoint moves only after the work it covers has a durable result.** A checkpoint is the stored record of how far the job got. If it moves first, a crash loses the work without a trace. With copies, it stops at the first item that isn't done, even when later ones are.
18. **An item's identity includes whatever makes a change a new fact.** That can be a version, or the day that a notice announces. Without it, a real change looks like a repeat and gets dropped.
19. **A batch is published as a whole: write it aside, check it, and switch in one step.** Otherwise a failure halfway leaves half of the new result and half of the old. When each item is useful on its own, publish item by item.
20. **Every input declares its format version, and an unknown version is refused.** A field can keep its name and change its unit. A filter that guesses from the values reads it wrong, and nothing complains.

Everything else is free: one process or several, the kind of pipe, push or pull, batch or stream, the number of copies, and whether filters are reused.

## Steps

1. **Name the result, its readers and its promise.** Start at the sink, not at the steps of today. Write what must never happen, and what stays in place when a run fails.
2. **List every outcome that an item can have.** Do it before you choose filters, and take only the ones that this job needs.

| Outcome | Means |
| --- | --- |
| Accepted | It is in the result |
| Not selected | It is valid, but this job doesn't need it. Count it apart from "rejected", so that a rise in bad items can't hide among the skipped ones |
| Rejected | It can't be used. The reason is recorded |
| Set aside | It was refused, came too late or kept failing. A person takes over |
| Not applied | It was held back with its group or its run, or an outage ended the run and it is still due |
| Unsettled | Nobody knows yet whether the effect happened. A later run has to settle it |

3. **Work from both ends toward the middle.** Forward from the source: what is the first typed record? Backward from the sink: what is the last record before formatting? The filters turn the one into the other.
4. **Cut the filters and write their contracts.** Name the record at every pipe. Then everybody knows what a filter may assume, and which filters break when a record changes.
5. **Put them in order** with rules 7 and 10 to 15.
6. **Choose batch or stream.** A batch has an end and a stream doesn't.
   - A slow batch finishes late. A slow stream falls further behind every hour.
   - Totals, sorts and duplicate checks need the end of the input. In a stream, they need a window.
   - For a job that runs every hour, select what is due and not yet done, not what falls into the last hour. An item that turns up between two runs slips through such slices. The same selection also catches up after an outage. The price is a record of finished items, and a decision about items that turn up late.
   - The other way is a stream of events, where every booking, change and cancellation plans or cancels its item. It reacts at once, but it has to handle events that are repeated, late or out of order.
7. **Decide what happens to bad items.** Tell the kinds of trouble apart first.

| Trouble | Does trying again help? | What to do |
| --- | --- | --- |
| Valid, but not needed | It is no error | Count it as not selected |
| Invalid | No | Reject it, with a reason |
| Fails for now | Probably, after a pause | Try again, with a delay and a limit |
| Refused for good | No | Set it aside, with the reason |
| Outage: every item fails | Not soon | Pause the sink, keep the work due, tell somebody (circuit breaker) |
| Defect in a filter | Not before it is fixed | Stop, report, fix |
| Nobody knows whether it worked | Only if a repeat is safe | Find out, or follow the owner's answer in step 9 |

   Then choose how much stops with a bad item, and who is told by when:
   - **The item,** when items don't depend on each other.
   - **The group,** when its items only make sense together. The group keeps its last result, and its other items count as not applied.
   - **The run,** when the input as a whole can't be trusted. Everything keeps its last result.
8. **Decide what happens to late items.**
   - Say which time counts: when it happened (event time) or when the pipeline saw it (processing time). A sale on Monday that arrives on Tuesday is a Monday sale only in event time.
   - Say when the items of a window are expected to be in, so that the answer can go out (the watermark). That follows from when the reader needs it and how late items usually come.
   - Say how long a late item still changes the answer (allowed lateness). That follows from how long a correction is of use. After that, a person decides.
   - Agree how a correction arrives: it replaces the old number, it is added to it, or the number waits until it is final. A reader who adds up every report counts items twice.
   - For an effect with a deadline, set a cut-off, and say who gets the items past it. Sort them out before the step that waits for a provider. Otherwise they wait for the provider too.
9. **Decide what happens to repeated items.** Expect them: a filter can hand on its result and fail before it says so.
   - Name the identity of an item (rule 18). A rerun of the same input has to change nothing.
   - For an effect that can't be undone, the order is: record a claim, act, record the result. A claim without a result is unsettled. Ask the provider. If it can't say, the owner's answer counts. For example, a second notice is a small nuisance, so it goes out again. A second refund isn't, so it is held until somebody knows.
   - Store "set aside" as a final result, like "sent". Otherwise every later run finds the item and sets it aside again.
   - A wrong result that is out stays out. Going back to the old code only stops new damage. The correction is a new business action, so make the affected items findable by run and tracking identifier.
10. **Decide what happens to waiting items.** For every buffer, write its limit, what counts toward it, what happens when it is full, and what is watched.
    - Set the limit to at most the completion rate times the longest wait that the reader accepts. A bigger buffer only fills later.
    - Say whether the limit counts waiting items only, or also those in progress.
    - Watch the waiting items, the age of the oldest one, the items in progress and the completion rate. An empty queue doesn't prove that the work was done.
    - If the source can wait, let it wait. If it can't, choose one of these:

| When the source can't wait | Only if |
| --- | --- |
| Store first, process later | You also say at which number or age somebody is told, well before the wait is too long. Storing adds no capacity |
| Refuse, with "try again later" | The sender's contract promises to send again |
| Keep only the newest for each key | The reader needs the latest state, not every change |
| Drop, and report how many | The owner has agreed to it |

11. **Decide whether a step runs in copies.** Copies help only when the work divides, everything they share can take the load, and no items have to run one after the other. Two senders under one account limit send no faster. Then choose by the order that the reader needs:

| The reader needs | Structure | What can still go wrong |
| --- | --- | --- |
| No order | Copies that read from one queue (Competing Consumers) | More items are in progress at once |
| Every change of one key, in order | All items of a key go to the same copy (partition by key) | A missing change stops that key. A busy key is as slow as one copy |
| The latest state of each item | The sink takes only a newer version | A second writer ignores that check. Steps in between are skipped, so it is no good for a history |
| An effect that fits the state of this moment | A check of the current state just before the effect | A short gap stays between the check and the effect |
| Everything in one order | One instance. Or copies, and a step that puts items back in order (Resequencer) | One slow item holds back all the others. Say how long it waits, how much it holds, and what fills the gap after a failure |

12. **Choose the pipes and the hosting:** the lightest that keep all of this.
13. **Take the choices to the owner,** with the plain routine beside them. Then write the design.

**To recover the design of a job that has none:** look for chains of iterators, queues named after steps, saved tables with a switch, and step names in the logs. Then check that the steps pass records to each other.
1. Find the source and the sink.
2. List each step with the record it reads and the record it gives out.
3. Look for state that steps share outside the pipes.
4. List the outcomes, and check whether they add up.
5. Find every buffer and its limit.
6. Find every effect, and what it does with a repeat.

The gaps are your findings. Ask the owner what was meant.

**To change a record that several filters read:**
1. Write the record before and after, and name every filter that reads it.
2. Let the pipeline accept both versions first, each with its own decoder. Then switch the senders.
3. Remove the old version only when no waiting item and no rerun can still need it.
4. Make sure that the previous release refuses the new version. Otherwise a rollback reads it wrong. What was already published stays published.
5. Name the checks before anybody builds it: an old and a new file with the same items give the same result, and an unknown version stops the run.

## What to write in the design

In the SDD of the part, or in the HLD when there is none:
- A diagram with the source, the filters, the sink and the error lane. The arrows show data, not calls.
- The contract and the kind of every filter.
- The record at every pipe, with its format version.
- The outcomes, and the totals that have to add up.
- What happens to incomplete input and to bad, late and repeated items, to unknown outcomes, and who is told by when.
- Every buffer, with its limit, what counts toward it, what happens when it is full, and what is watched.
- The order that the reader needs, and how it is kept.
- The decision: why this style and this hosting, what was turned down, and what would open it again. That can be a permission, hardware, an outside owner or a hundred times the volume.

In the design entry, say that the part uses pipes and filters, so that the developer opens the coding version. Say where the contracts, the outcomes and the limits are, because the developer works from this entry. Then write only what must stay true. For example:
- "Every row ends as accepted, not selected, rejected or not applied. The four add up to the rows in the file."
- "A supplier's prices change all together or not at all."
- "A customer gets no second notice for the same arrival day, unless nobody knows whether the first one went out."
- "Only the send step reads addresses, and every read is logged."

## What to look for in a plan

- **Where does a bad item go in each step?** "Skip it" and "log it and go on" are no answers.
- **Which numbers add up to which total,** and what happens when they don't? The run has to fail.
- **What can grow?** Every queue, list and table between steps needs its limit from the design.
- **Does a filter move, or does a new one come in?** Ask where it reads its fields, what it drops or changes, and what it does outside. Then go through rules 10 to 15.
- **Does a filter get replaced?** The new one keeps the whole contract, with its outcomes, its reasons and what it does with repeats. A provider that quietly drops what it takes for duplicates has another contract, even when the code fits.
- **Does a shared filter change for one pipeline?** It must not change what it promises to the others.
- **What is the key of each effect,** and what does the next run do after a crash between the act and its record?
- **Can two runs overlap?** A run starts only after the last one has finished. Otherwise both pick up the same open items.
- **Does a step get copies?** Look for the order that the design names, and for the limit of what the copies share.
- **Does a queue or a separate host turn up without a named reason?** Send it back.
- **Is there one test item for every outcome,** sent through the whole pipeline?

## Watch for

- **A pipeline in name only.** One loop calls helpers that all change the same object. Its steps can't be moved, because each one depends on what the others did to that object.
- **An outage handled as many bad items.** Each one lands on the set-aside list, and somebody has to send them all again.
- **A healthy pipeline that stalls behind its own errors.** The error lane is a pipe too. Give it a limit and a reader, and say what happens when it can't be written. Usually the run stops, because a rejection that isn't stored is an item that vanished.
- **Protected data in reasons and logs.** They get copied into dashboards, alerts and tickets. Name the field and the rule, never the value.
- **"We'll size the queue later."** Without a limit, nothing slows the source down.
- **Back-pressure (a signal to send less) on a sender that can't wait.** It has to reach something that can slow down. Otherwise, store first.
- **Arrows that show calls.** With generators, the sink calls toward the source while the data flows toward the sink. Copied into a drawing of the data, the calls turn the pipeline around.
- **Small changes that each pass their own test.** A saved lookup, a quick queue, a caught error, a faster order. The drift only shows when somebody holds the whole pipeline against the design.

## Example

**A shop loads the prices of twelve suppliers from one file every night.** It has about 2,000 rows.

- **Promise:** the shop's prices match the file for every supplier whose rows are all valid. No product in an open order loses its price unless somebody decides it. If the file can't be used, last night's prices stay, and the buyer knows it before the shop opens.

```text
price file -> read rows -> parse -> validate -> keep our range -> switch prices
                 |           |         |              |                 |
              run stops   rejected  rejected     not selected      not applied:
              (cut off)   (reason)  (reason)     (counted)         supplier held back
```

- **Cuts:** the file format belongs to whoever makes the file. Allowed prices and the shop's range belong to the buyer. The switch belongs to the team.
- **Complete:** the last line gives the number of rows. If it is missing or wrong, the run stops.
- **Bad row:** the whole supplier keeps last night's prices. A set is priced from its parts, so half an update could sell it below cost.
- **Repeat:** the new prices are written aside under the name of the file. A rerun of the same file changes nothing.
- **Pipes:** function calls. The job takes seconds, so a queue would solve nothing.
- **Report:** "2,000 rows: 1,700 accepted, 180 not selected, 1 rejected, 119 not applied (supplier 7 held back)".

**The same shop tells customers that a parcel arrives tomorrow.**

- **Selection:** every hour, the parcels that arrive within 24 hours and have no final result for that arrival day. A parcel that is booked late still gets found.
- **Repeat:** the identity is the parcel and the arrival day. A new day is a new fact, so it gets a new notice.
- **Late:** an hour before the parcel arrives, a notice is no use anymore. It is set aside before the send step, and the help desk gets the list.
- **Unknown outcome:** the notice goes out again. The owner finds two notices better than none.
- **Outage:** when every send fails, sending stops and the notices stay due. One trial send every few minutes shows when the provider is back.
- **Protected data:** the address is read just before the send, after canceled parcels are out.

## Done when

- The promise, its readers and what stays in place after a failure are agreed with the owner.
- Every item has exactly one outcome, "not selected" included, and the totals are named.
- Every filter has its contract, and every pipe has a named record.
- The owner has decided how much stops with a bad item, the cut-off, and "twice or not at all".
- Every buffer has a limit, what counts toward it, and a policy for when it is full.
- The order that the reader needs is written down, even when it is "none".
- Every filter outside the main process has a named reason.
- The owner has seen the plain routine, and the reason against it is written down.

## Then open

- `cache/processing/which_one_fits_processing_and_coordination.md` when items wait for people, timers or replies, or the style isn't settled
- `cache/failure/resilience.md` to decide on retries, outages and unknown outcomes with a provider
- `cache/failure/integration.md` when the pipes are queues between systems
- `cache/communication/event_driven_architecture.md` when the source is a stream of events
- `cache/data/schema_evolution.md` when a record changes while old ones are still around
- `cache/concurrency/structured_concurrency.md` when filters run at the same time in one process
- `cache/describing/decision_records.md` to write down why this style and this hosting
- `subjects/rules_that_must_never_break.md` for a rule that must hold at every moment
