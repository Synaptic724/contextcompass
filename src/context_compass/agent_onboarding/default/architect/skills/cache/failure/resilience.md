# Resilience patterns: design version

Purpose
- Decide which failures the design has to answer, pick the smallest pattern for each, and see when a pattern changes what people were promised

Use it when
- A part depends on something that can be slow, gone, or silent about what it did
- Two systems have to agree, but can't save their changes in one transaction
- Slow or less important work takes what the important work needs
- The owner says "it must never get lost", "never twice", or "it has to stay up"
- A plan adds a timeout, a retry, a queue, an outbox, a breaker or a saga that the design doesn't name

## Don't use it when
- All the changes fit in one short transaction of one database. That is the strongest promise for the least work.
- The work can wait for the next run of a scheduled job, and that run comes soon enough. One safe attempt in each run often does the work of retries, a breaker and a queue.
- Nobody can name the failure that the pattern answers. A broker or a workflow engine "for later" is one more thing to run and to recover.

One thing never waits for later: the guard on a rule that has to hold. The first order needs the check against selling the same item twice. The first refund needs the check against paying it twice.

## Ask first
Ask the owner:

| Question | What the answer decides |
| --- | --- |
| What has to keep working when that other system is down? | What gets a share of its own, and what is saved now and done later |
| How late is too late, for each kind of work? | The time budgets, and whether waiting in a line is an answer at all |
| What should people see while nobody knows if it worked? | What "unknown" means, who settles it, and by when |
| Which is worse here, missing it or doing it twice? | Whether an unknown result may be repeated, or goes to a person |
| When there is too much work, who gets less? | What may be left out or refused |
| When it stops halfway, what do people get back, and when does a person step in? | The states of a saga and its compensation |

Look in the other system's contract, before you promise anything that depends on it:
- Does it recognize a repeat? For which operations, for how long, and for two requests at once?
- Can it say what became of an earlier request? Does "nothing found" also mean that nothing can still arrive?
- What does "accepted" prove? Often only that the work now waits over there.
- What is its allowance? Which unit, over what time, shared by whom?

## What it costs
These costs come with the whole family. Each entry below adds its own.
- **Testing.** Races, leases and restarts need tests against the real store. A fake that never loses a reply proves little.
- **Running.** Every queue, store and mode is one more thing to watch and to recover.
- **Delay.** Backoff and waiting lines make background work later.
- **Idle capacity.** Reserved shares stand still when the load is uneven.
- **Change.** A new rule about an outcome or a deadline touches every adapter that translates it.
- **Data in more places.** Messages, logs and set-aside work can hold references to people.

You get bounded waits, answers that don't wait for a provider, and an honest record of what is still open.

## How it shapes the parts
Start with who can prove what. A caller can only prove that its own wait has ended. The part that owns the record can prove what was saved. A provider can prove what it accepted, which isn't always what it finished. Where the evidence is missing, the result is unknown. That is a state of its own, and the design has to give it a meaning.

Then look for what is held. A slow system keeps workers and connections busy. Callers wait longer and try again. That can stop a part that has no more traffic than usual, so shared resources belong in the design.

Load shedding and sagas always change a promise. A key, an outbox and a bulkhead add one or reword one. The other patterns change one only when people notice the wait, the refusal or the repeat.

### Timeouts
- Answers: one slow call keeps a worker, a connection and a person waiting.
- In the design: a time budget for each operation, counted from the moment the caller starts to wait. A latest useful time for the work. An "unknown" result in every contract with another system.
- Promise: the numbers may change in the code while every promise still holds. How late is too late, and what people see after "unknown", are promises.
- Costs: too short makes false failures and extra requests. Too long keeps people and workers waiting. Plain way: one deadline for the whole call.
- Rules:
  - Give the whole operation one time budget. Cap each phase and each attempt by the time that is left.
  - When time runs out after the request may have left, the result is unknown. Never record it as failed.
- Ask of a plan: Where does the budget start? Does it cover the wait for a connection? What is recorded when the reply comes too late?

### Retries
- Answers: a short fault that another attempt gets past.
- In the design: one owner of repeats on each path. Which results may be repeated. What is left when the attempts are spent.
- Promise: changes when a repeat can have a second effect, or when work arrives later than before.
- Costs: delay, and more load just when the other system is weak. Plain way: a scheduled job with one safe attempt in each run.
- Rules:
  - Decide whether another attempt is safe before you decide how long to wait.
  - Give repeats one owner, a finite number of attempts and an overall deadline.
  - A later refusal does not settle an earlier attempt whose result is unknown.
- Ask of a plan: Counting every layer, how many requests can one item cause? What makes a repeat safe here? Does the key survive a restart?

### Circuit breakers
- Answers: a long fault with steady traffic, where every call ties up a worker or slows the recovery.
- In the design: which route it covers, and what callers do with a refusal. They put the work off, show less, or say no.
- Promise: changes as soon as people notice a refusal. It can also refuse useful work after the other system has recovered.
- Costs: states to test, and values to tune for each operation. Plain way: a short timeout, few repeats and an even pace. On a quiet background path that can be just as good.
- Rules:
  - Count only failures that say this dependency can't serve this operation.
  - Keep one breaker for each route that can fail on its own.
  - A call that the breaker refused never reached the other side. Earlier calls keep their own uncertainty.
- Ask of a plan: Which answers count as failures? Does the trial use the real operation, one at a time? Can the retry loop tell a refusal from a timeout?

### Bulkheads
- Answers: slow or heavy work takes what the important work needs.
- In the design: the kinds of work, which one is protected, and what happens when a share is full.
- Promise: a stronger one for the protected work. A weaker one for the rest, which now waits. That a share exists is a promise. Its size isn't.
- Costs: idle capacity, and more to run. Plain way: a cap on the background work in one shared pool, or a quiet hour for it. A process of its own holds back crashes too. A service of its own pays only for faults that a process would still share.
- Rules:
  - Split the resource that really runs out, at the place where it is used up.
  - All shares together have to fit inside the limit that they share.
  - Take the cheapest split that still keeps the capacity that the important work needs.
- Ask of a plan: Which resource ran out, and who measured it? Do all shares, over all processes, fit into the real limit? Which test fills one share and then uses the other?

### Rate limiting
- Answers: someone allows only so much work in a period.
- In the design: the unit, the period and the scope. Who owns the gate. What waits, where, and how late it may get.
- Promise: changes when you limit your own callers, because some of them get a no. A limit on what you send makes work later.
- Costs: delay, and allowance that goes unused when it is split. A shared gate is one more thing that has to be up. Plain way: one sender at a fixed pace.
- Rules:
  - Say which work is counted, over what time, and whose work shares the allowance.
  - Every start that uses the allowance passes the same gate: first attempts, retries, replays and sends by hand.
  - A rate limits what starts over time. A concurrency limit caps what is in progress. Neither replaces the other.
- Ask of a plan: Who else sends under this account? What happens when more arrives than the allowance lets through? How old can the oldest waiting item get?

### Load shedding
- Answers: more work than the system can finish, so everything gets slower for everybody.
- In the design: which work matters most, what may be left out, what a refusal looks like, and what is never dropped.
- Promise: always changes one. Somebody gets less, and the owner decides who.
- Costs: paths that rarely run, so nobody notices when they break. Rules that always hit the same people. Plain way: a fixed cap, when the work is similar in cost and importance. More capacity, when the shortage is known and cheap to fix.
- Rules:
  - Refuse work before it takes the resource that needs protection.
  - Leave out only what people can safely do without, and show that it was left out.
  - Never shed what was already promised. Committed work and unknown results stay, with their identity.
- Ask of a plan: What has a refused request used already? How does the mode end? Which test shows the important work finishing under overload?

### Idempotency keys
- Answers: the same request can arrive twice, and the caller needs the first answer.
- In the design: for each contract, who makes the key, its scope, what a repeat and a conflict get, and for how long.
- Promise: adds one. The same key gets the same answer, for a stated time. Say whether that covers refusals.
- Costs: storage, a rule for deleting old keys, and saved answers that must not reach another caller. Plain way: a write that can be repeated as it is, or an ID that the caller chooses and a write that says "create once".
- Rules:
  - One key names one intended operation, in the scope of one caller and one kind of operation. When several channels can bring the same request, such as a website and a phone desk, the key counts for the person that the request is for, not for the channel or the employee.
  - Commit the key together with the effect, or together with a lasting record of the work that is still to do.
  - The same key with a different request is a conflict. It never gets the earlier answer.
- Ask of a plan: Where is the key made? Is it committed with the effect? Who has tested that the provider really recognizes it?

### Transactional outbox
- Answers: a crash between saving a change and telling another system about it.
- In the design: which change owes which duty, and that both are saved together. The ordering that is promised for each item, and how late a message may get.
- Promise: turns "sent when you order" into "sent later, and maybe more than once". That a saved duty survives a restart is a promise too.
- Costs: a backlog to run, watch and recover, and receivers that can take a repeat. Plain way: a due row that one worker reads directly. Or a due field, when the duty can always be worked out from the saved state.
- Rules:
  - Commit the business change and its obligation in the same local transaction.
  - The same message can arrive more than once, so every receiver has to recognize a repeat.
  - Watch the age of the oldest due work. A relay can be alive and still get nothing done.
- Ask of a plan: What happens after a crash between the handoff and the record of it? Does every path that makes the change save the duty too? What happens to a row that always fails?

### Orchestrated sagas
- Answers: steps in several systems that belong together and can't share a transaction. A coordinator saves the progress and tells each part what to do next.
- In the design: each step, what it commits and what undoes it. The states in between. The deadline, and whose clock decides. Who gets the open cases.
- Promise: always changes one. "Done in one go" becomes "held, and then confirmed or given back".
- Costs: every part depends on the coordinator's recovery, and it attracts rules that belong elsewhere. Plain way: one transaction. If that can't be, a saved state and a scheduled job in the same application. A workflow engine only for what it adds, such as timers or replay.
- Rules:
  - Give each state in between an owner, a meaning that people can see, and a way out.
  - Compensate only after a verified business refusal. After silence, ask first.
  - Compensation amends the one effect it belongs to, and leaves alone what others changed in the meantime.
  - An empty lookup is not permission to send. Either the receiver prevents duplicates, or only one sender can act and nothing earlier can still arrive.
- Ask of a plan: What happens if the process dies after each commit? What if the reply to a confirmation gets lost? What stops a second refund?

### Choreographed sagas
- Answers: the same problem, without a coordinator. Each part reacts to the facts that the others publish.
- In the design: a map of each fact, who has to react, and who decides. Who settles facts that contradict each other.
- Promise: the same as with a coordinator. Compare the two only under the same deadlines, refunds and visible states.
- Costs: no single place shows where it is stuck, and one change of policy can touch several handlers. It fits a few parts with different owners, stable facts and a short chain. Take a coordinator when someone has to see and time the whole process.
- Rules, on top of those for every saga:
  - Write down who reacts to each fact, and who owns each required decision.
  - Save the receipt, the local outcome and the next fact in one commit.
  - While facts contradict each other, start no new compensation until the owner of the decision has answered.
- Ask of a plan: Does the code match the map? Is each handler one commit? How do you notice that a subscriber is down?

## Rules
- **Put each promise in the part that can enforce it.** The check against selling twice belongs in the write of the part that owns the stock. A look before the write loses the race.
- **Save the duty with the change, and call the other system afterward.** With the call inside the transaction, your promise depends on that system.
- **A waiting line absorbs a burst. It doesn't add capacity.** When more keeps arriving than gets finished, the line turns a shortage into late work.
- **Compare each pattern with the plain way, under the same deadlines, effects and failures.** Take the plain way if it holds.
- **Values may change in the code. Promises change in the design first.** The size of a share, a polling interval and a timeout inside the agreed budget are values. A deadline for people, the meaning of "unknown", the owner of a rule, and whether a saved duty survives a restart are promises. A green test on a new path doesn't change that.
- **Recover inside the normal limits.** Old work drains at the normal pace and keeps its identity. Nobody resets it or gives it new keys to make things easier.

## Steps
1. Follow one important request from end to end. At each boundary, write down who can prove what, and what is held while someone waits.
2. List the failures that matter: slow, gone, reply lost, arrived twice, crashed between two commits, too much work.
3. Ask the owner the questions above, and read the contracts.
4. For each failure, write the plain way first. Take a pattern only where the plain way misses a deadline, an effect or a recovery that the owner needs.
5. Put every changed promise to the owner in plain words: what people see, what can be late, what is given back.
6. Name one owner for the repeats on each path, for the gate of each allowance, for the sum of the shares, and for each state in between.
7. Write down what is fixed, what the developer may choose, and which failure tests a plan needs.
8. For a system that already runs, add the new states and records first. Then open the new path for a small part of the work. Open work goes on under its old terms. If you turn back, stop the new work only, and finish what is open.

## What to write in the design
- In the HLD or the SDD, as a decision: the situation, the choice, the plain way under the same requirements, the consequences, and what would reopen it. Work that gets later than agreed or a new provider contract can reopen it.
- In the design entry, what must stay true:
  - "An order and the duty to pack it are saved together."
  - "Placing an order doesn't need the courier to be up."
  - "The checkout keeps its own share of the database connections."
  - "A payment that comes after the end of a hold is refunded once. The stock stays with its new owner."
- In the design entry, the name of each pattern that the part uses. The project manager copies it to the design ticket, and that opens the developer's skill, such as `cache/failure/retries.md`.
- What the "In the design" line of each pattern asks for, such as the budgets, the latest useful times, and what people see for "pending", "unknown" and "refused". Put it in the design entry, or point from there to the place in the HLD or the SDD, because the developer builds from the entry.

## What to look for in a plan
Ask the questions in the entry of each pattern that the plan uses. Then look at the whole:
- A pattern that the design doesn't name. Ask which failure it answers. If it's right, the design has to say so.
- "Make it resilient", without a budget, an owner or a failure. Ask for all three. A hidden second retry layer then stands out.
- Two outcomes where three are needed: worked, didn't work, unknown.
- Numbers without a reason. A time limit comes from measured calls, a share from the resource that ran out, and a pace from the contract.
- A remote call inside the business transaction.
- Patterns that don't fit together. They fit when the retry stands outside the breaker, every attempt passes the rate gate, and one budget covers all of it.
- A fake that is kinder than the real provider. Ask for a contract test that loses the first reply on purpose.
- Tests in which nothing fails. Ask for a reply lost after the commit, two writers at the last item, a command that comes again after a crash, and the important work while the other share is full.

## Watch for
- A green health check and a short line, while one item is hours late.
- Response times that improve during an outage. Quick errors are counted in.
- "Not found" in a delayed copy, read as "it didn't happen".
- More traffic as a reason to split everything. Find the resource that runs out, and change that one.
- A second channel as a fallback while the first result is unknown. It can do the work twice, so the owner decides.
- Code that already does something else than the design says. Record the difference first. Then decide which of the two has to change.

## Example
A shop has one application, one database and a courier. The owner says that orders have to work when the courier is down. A pickup that is booked an hour late is fine. One that is booked twice costs money.
- The order and the duty to book a pickup are saved together. One worker reads the due rows. There is no broker, because there is only one receiver.
- The worker makes one attempt in each run, inside one time budget. A lost reply becomes "unknown", and the next run asks the courier about that same pickup. The courier's contract says that it recognizes the shop's key, so a repeat is safe.
- The worker has a cap on its database connections. The checkout keeps the rest.
- There is no circuit breaker. With a few pickups an hour, a short timeout and an even pace waste just as little.
- Later, the shop wants to hold stock while people pay. "Ordered" becomes "held until you have paid". That is a new promise, so the design changes first, and the owner decides what happens to a late payment.

## Done when
- Every failure that matters has an answer, and the plain way was considered for each pattern
- The owner has agreed to each promise that changes, in words about people and time
- "Unknown", "pending" and "refused" each have a meaning, an owner and a way out
- The design says what is fixed, what the developer may choose, and which failure tests a plan needs

## Then open
- `subjects/what_happens_when_it_fails.md` for the questions behind all of this
- `cache/failure/integration.md` when messages between systems carry the work
- `cache/describing/state_machines.md` to write down the states of a saga
- `cache/judging/quality_scenarios.md` to turn "it has to stay up" into something that can be checked
- `cache/describing/decision_records.md` for the choice and what would reopen it
- `cache/describing/design_models_and_patches.md` when an existing promise changes
