# What happens when it fails: design version

Purpose
- Decide, for every step that can go quiet, who knows what really happened, who may try again, what people see meanwhile, and what is still owed.

Use it when
- A step depends on something that can be slow, silent or down.
- You're working out the shape, and only have the path that goes right.
- You're writing the design entry for a part that calls another system or hands over work for later.
- The design says "retry on failure" or "exactly once".
- Two systems have to finish one job together, such as a seat and its payment.

Don't use it when
- Everything that changes is in one store, and the caller can't lose the answer. One transaction is enough.
- A person waits for the answer anyway, and nothing has to go on without it. A direct call with a time limit is enough. Still write down what a lost reply means.

Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What has to keep working while this is down? | What is split off, and what may wait |
| How long may someone wait for an answer? | The time budget for the whole operation |
| What may people see while nobody knows yet? | The states between, and their words |
| Which is worse: missing it, or doing it twice? | What happens to one that stays unknown |
| Until when is it still useful? | When it expires, and who is told |
| Can it be undone, and what stays behind? | Which effect goes first |
| What is set up elsewhere for it, and who ends that? | What a change owes |
| When does a person step in, and what may they do? | The way out when nothing else settles it |

Look these up in the other system's contract. Don't assume them:
- Does it recognize a repeat by a key (an idempotency key)? For which operation, for how long, and also when two arrive at once?
- Can you ask what became of one request? Does "not found" also mean that it can't still happen?
- What does "accepted" mean? Often it's "we have it", not "it's done".

What it costs
- Doing work later needs a state that people see, an alert when it's late, and someone who settles the rest.
- Every queue, store, alert and retry is one more thing to recover.
- Messages make the whole flow harder to see and test.

How it shapes the parts
- Give each fact to the part that can prove it. A caller can only prove that it stopped waiting. The part that saves a change knows whether it was saved. The other system knows whether it accepted.
- Put each rule where the write happens. A check in one place and a write in another let two callers through.
- What has to keep working doesn't wait for what is down. It saves the owed work, and goes on. It also needs its own share of what runs out, such as workers or connections (a bulkhead). Two queues for one group of workers aren't separate.

Take the smallest shape that still recovers:
- **Work that can happen later:** save a row with the change, and let a job do the work (a transactional outbox). A message broker is worth it when another team owns the receiving side, or when measured load or isolation demands it.
- **Two systems that finish one job:** save each state, give each step a way back (compensation), and let one job settle the rest (a saga). Add a coordinator (orchestration) when many steps and deadlines have to be seen in one place. Let the parts react to events (choreography) when the sequence is short and the systems are independent.
- **One part that has to act** gets a command. **Several parts that want to know** get an event. A part that can't afford to miss it gets its own saved copy (a durable subscriber).

Rules

The developer has these in the same words:
- **Every remote call has a time limit, inside one budget for the whole operation.** Background jobs too. Without a limit, waiting calls end up holding every worker.
- **A lost reply means unknown, not failed.** The other side may have done the work, or may still do it. Only a request that provably never left counts as not sent.
- **One place retries an operation, up to a limit.** Layers multiply: three layers that each try twice make eight attempts.
- **Repeat only when a repeat can't do the work twice.** Either the receiver is known to recognize the same key. Or the first attempt did nothing, can't still arrive, and nobody else is sending.
- **Save a change and the work that it owes in one transaction.** Do the work after that. A crash between two saves loses the work, or starts work for a change that was never saved.
- **When a record changes, taking back what was set up outside for it, such as a payment link, is owed work.** "Canceled here" isn't "closed there" yet.
- **A late answer never overwrites a newer one.** Messages and stopped workers come back in any order. A message is a reason to act, not the current state. Ask the part that owns the fact, or compare versions in the same write.
- **Promised work stays visible until it is settled.** Work that came too late to be useful is closed with a reason. Under pressure, refuse new work, not promised work.
- **Undo with a new change, never by putting the old value back.** Others have used or changed it since.
- **What can't be read goes to its own place, with an alert and someone to look at it.** A request that can be read but is wrong gets a normal refusal instead.
- **Numbers inside the budget belong to the developer. Promises belong to the design.** Time limits, polling and worker counts can change while every promise holds. What unknown means, which part owns a rule, what people see and whether owed work survives a restart change only with the design.

For the design:
- **Every state between belongs to one part, and has words that people see and a way out.** Others see it and act on it while it's open.
- **Every deadline names its clock, and the part that decides.** The payment, the news of it and the decision happen at three different times.
- **Work by hand never becomes a second list.** People take requests, and confirm nothing.

Steps
1. Mark every step on the good path that can be slow, silent or down. Include messages that come in, and work that is done later.
2. Walk each one through four histories. It never arrived. It was refused, and the answer got lost. It's still running. It was done, and the answer got lost. The caller sees the same silence each time.
3. Name who can prove which one it was, and how the others find out.
4. Look up the contract, and ask the owner.
5. Decide who may try again, and why a repeat is safe. If it can't be made safe, leave it unknown, and name the person who settles it.
6. Ask what else stops when this is down. Split off what has to go on.

What to write in the design

In the HLD or the SDD, one table for each step that can go quiet. This one is for a shop's refund through a payment provider:

| Write down | Example |
| --- | --- |
| Who knows what happened | The provider. The shop only knows that it stopped waiting |
| Who may try again, and why that's safe | Only the refund job, always with the refund's own key. The provider honors a key for 30 days |
| How long it may take | Nobody waits. Each run of the job gets one minute |
| What people see | "Refund on its way", until the provider confirms it |
| What is owed, and until when | One refund for this order, until it's confirmed |
| When a person steps in | After two days. The shop manager asks the provider |
| What goes on, and what waits | Orders and returns go on. Refunds wait |
| What shows that it's stuck | The age of the oldest open refund |

In the design entry, write only what must stay true: "An order gets at most one refund. A refund that is owed survives a restart. Nobody sees 'refunded' before the provider confirms it." Point to the table there, because the developer builds from it.

What to look for in a plan
- One named place that retries. Ask for the retry settings of the client, the proxy and the job runner too.
- A key that is saved before the first attempt, and the provider's own words that it honors the key. The team's fake proves nothing.
- "Unknown" and owed work as saved states, not in memory. Each leads somewhere.
- A test that loses the request, and one that loses the reply after the work was done.
- A test that blocks the slow part, and then does what has to go on.

Watch for
- **A second route as the answer to silence.** An email doesn't tell you what became of the text message. People may get both. Ask the owner first.
- **"Not found" as permission to send.** Two workers can both find nothing, and both send.
- **An event with one receiver that has to act.** That's a command. As an event it's done twice, or not at all.
- **A way back that doesn't exist.** A refund doesn't unsend a letter. Change which effect goes first. If a rule has to hold at every moment, redraw the boundary so that one part owns it.
- **A green system with stuck work.** The worker is alive and the queue is short, but one job is hours late. Watch the oldest open work.
- **Personal details in messages, logs and failure stores.** Each is one more copy. Keep only a reference there.

Example

A school holds a trip seat for 30 minutes while a parent pays on a provider's page.
- 10:29: the provider takes the money. Its message is delayed.
- 10:30: the hold ends, and the seat goes to the next child.
- 10:34: the message arrives, twice.
- Both records are right. The payment was on time, and the seat is gone. The trip office decides, by its own clock.
- The second child keeps the seat. The school owes one refund. The second message finds that same refund.
- The parent sees "We're checking your payment", and then "The seat was gone. Your refund is on its way."

Done when
- Every step that can go quiet has its table. No "retry" is left without who does it and why it's safe.
- The owner has agreed to what people see, how late is too late, and which mistake is worse.
- For each outside system, the design says what goes on without it.

Then open
- `cache/failure/resilience.md` to choose between retries, breakers, bulkheads, load shedding and sagas
- `cache/failure/integration.md` when applications exchange files, calls or messages
- `subjects/contracts_between_parts.md` to write what a part promises when it can't answer
- `subjects/work_in_the_background.md` when work is handed over for later
- `cache/contracts/which_one_fits_events_or_directed_requests.md` to choose between a coordinator and events
