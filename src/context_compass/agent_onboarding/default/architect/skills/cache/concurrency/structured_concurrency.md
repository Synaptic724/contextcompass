# Structured concurrency and demand: design version

Purpose
- Helps you decide which work may overlap, what an operation promises when it says "finished", and where work goes when there's more of it than we can handle.

Use it when
- A design or a plan does several things side by side, in the background, or "later".
- A job reports success, and something turns out to be missing or still running.
- One provider's outage holds up work that has nothing to do with it, or fills the memory.
- The owner says that something has to be ready by a certain time.

## Don't use it when
- One thing at a time makes the deadline. A loop with a saved status for each item, and a deadline on each outside call, answers what really causes incidents: did the provider take it, and did the save go through? It's easier to read, and for modest volumes it's enough.
- The steps have to happen in order, or there's only one thing to wait for.
- The work computes instead of waiting. Overlapping it on one event loop gains nothing. For threads that really compute side by side, open `cache/concurrency/python_without_the_gil.md`.
- The volume is only expected. Don't design a pipeline for it.

Once work does overlap, the rules below aren't extras. A scope, a stop that gets passed on, a deadline on each outside call and a bound on each queue cost about a line each.

## Ask first

Ask the owner:

| Question | What the answer settles |
| --- | --- |
| "When does it have to be ready, and what should people see when it isn't?" | Whether one at a time is fast enough. And what the deadline means: keep the old version, show a part, or say so |
| "When one part fails, is the rest still worth something?" | All or nothing, or a result for each part |
| "Does anybody still need this when the person has left the page?" | Whether the work ends with the request, or becomes saved work with a status |
| "What do we say when we don't know whether it went through?" | The third answer next to yes and no, and who follows it up |
| "When there's too much, who waits, who gets refused, and what may we drop?" | What happens when a limit is reached. Work that we accepted never just disappears |
| "Does the order matter for one customer, or for everything?" | Splitting the work by customer, or one writer for all of it |

Find out yourself:
- How long does it take one at a time? Hold that against the deadline.
- How many calls at once does each provider allow? Does it accept a key, and can we ask it about that key afterward?
- What do the branches really share: connections, a provider, a table?
- Does the project's language have a scope that can be relied on? Without one, somebody writes each scope by hand and has to get every failure path right. Then one at a time is worth more.

## What it costs

| | One at a time | Overlapping, with these patterns |
| --- | --- | --- |
| Reading | One path | More states (canceled, unknown, shut down) and more paths (failure, timeout, drain) |
| Testing | Easy | Fakes that fail on command, and a test for each way to fail |
| Speed | The waits add up | The waits overlap. An error arrives only after the others have cleaned up |
| Load | One thing at a time | As fast as the slowest stage. A bound keeps the memory from growing |
| Team | The least | Cleanup that survives a stop has to be learned |
| First delivery | Fastest | Slower, mostly because of the failure tests |

- None of it settles an outside effect. Whether the provider took the message, and whether the save went through, stay open questions with their own answers.
- It can give false confidence. "The scope has closed" looks like "it's done".

## How it shapes the parts
Two questions, and each needs its own answer. **Lifetime:** who waits for the work until it has ended? **Demand:** how much of it may pile up? A scope with three members doesn't say how much waits behind them. A bound of five doesn't say whether anything has ended.

In these skills, the **parent** is the code that opens a scope and waits for it. "The owner" is always the person that the software is for.

| Pattern | Does it change a promise? | What it costs |
| --- | --- | --- |
| Task scope | Yes. It settles what "finished" means, and what one failure does to the rest | Waiting for the slowest member and its cleanup |
| Cancellation and timeouts | Yes. "Unknown" becomes a possible answer | Somebody has to settle each unknown |
| Bounded queue | Not while the sender can wait. Yes when it may refuse | A second copy of the work, and a way to shut it down |
| Batches on request | No | Almost nothing, when the items already sit in a table |
| Demand protocol | Only between the two parts at that boundary | A protocol, and a bridge wherever it ends |
| Rate limiting, load shedding | Yes. "Received" instead of "done", or "busy" | A place to store the work, or customers who are refused |

**Task scope** (a nursery, a task group). Work starts inside one block, and the block doesn't close until all of it has ended.
- In the design: each piece of overlapping work gets a parent and an end. Shared connections and files stay open until that end. Scopes nest, such as one for each region inside one for the night. A service can have a scope that lives as long as it does.
- Ask of a plan: Who is the parent, and what must not happen before the scope has closed? Which failures stop everything, and which are a result of one branch?

**Cancellation and timeouts.** A stop is a request. The work cleans up, and then it ends. A timeout is a stop at a deadline.
- In the design: every call that leaves the process gets a deadline. Each deadline has three times: when stopping starts, how long cleanup may take, and when the caller gets an answer.
- Ask of a plan: What is the caller told at the deadline? What's saved before the call, and what after it? How does an unknown result get settled without sending again?

**Bounded queue.** A fast stage hands work to a slower one. The queue holds a fixed number of items, and the fast stage waits when it's full.
- In the design: the most that can wait is now a number with a reason. The lasting record of each item lives somewhere else.
- Ask of a plan: Why isn't a batch on request enough? What happens when it's full, when a worker fails, and when somebody stops the run?

**Batches on request.** There's no queue. Each worker reads its next few items from the table when it's ready for them.
- In the design: the table is the queue, and each item has a status. Take this first when the items already live in a table.
- Ask of a plan: What happens to the items that a worker had taken when it crashed?

**Demand protocol** (back-pressure, such as `request(n)` in Reactive Streams). The receiver says how many items it's ready for, and the sender never sends more.
- In the design: it's a contract at one boundary, between components that run at different speeds, and where the platform already has the protocol. It counts items on one subscription, not bytes and not finished work. After a cancellation, items that are on their way may still arrive.
- Ask of a plan: Why isn't a bounded queue or a batch on request enough? At the boundary, what decides when the other side may produce, how does a failure get across, and where do items stay when the receiver stops?

**When the sender can't wait.** A bound helps only when the sender can wait. Customers' messages and web requests can't.
- In the design: save the work as it arrives and work it off at a steady pace (rate limiting), when it can wait. Refuse fast and visibly (load shedding), when somebody needs an answer now. Neither one creates capacity, and the owner has to agree to either.
- Ask of a plan: What does the person see? Which work gets refused first?

## Rules
The developer's versions have the same rules, with their reasons in code.

1. **Every task has a parent that waits for it.** Work starts through a scope. Where that's impossible, a named piece of code keeps the handle and awaits it.
2. **A parent reports nothing until its scope has closed.**
3. **A member's failure stops its siblings and reaches the parent.** This applies when the results are worth something only together. An expected failure that leaves the other results useful is a result of its own branch.
4. **Cancellation always propagates.** Code may catch it to clean up or to record something, and then passes it on.
5. **Every call that leaves the process has a deadline.** A local, fast step needs none.
6. **A stop is not an outcome.** After a cancellation or a timeout, the result of an outside call is "unknown" until somebody has checked.
7. **Every place where work waits has a stated bound, or a stated reason why it needs none.** A small, fixed set is such a reason.
8. **A producer never sends more than the receiver allowed.**
9. **Each item's lasting record lives outside memory.** The queue holds working copies. A table or a file holds what's still owed.

What may vary without breaking the design: how many members a scope has, how deeply scopes nest, the size of each bound, and whether a run drains its queue or drops it, as long as rule 9 holds.

## Steps
1. Time the work one at a time, or estimate it from the calls. If it makes the deadline, write that down and stop here.
2. Group what overlaps by who needs the result. Each group gets a parent and an end.
3. For each branch, sort the failures into results and stops.
4. Work back from the owner's time. Take off the cleanup, and what's left is the deadline.
5. For each place where work waits, choose the lightest thing that does it: nothing, batches on request, a bounded queue, a protocol.
6. For each outside effect, say what's saved before the call, and who settles an unknown result.
7. Take every changed promise to the owner: "unknown", "received" and "busy" are answers that customers will see.

## What to write in the design
In the HLD or the SDD, three tables:

| Table | One row for each | Columns |
| --- | --- | --- |
| Scopes | Piece of overlapping work | Parent. Members. What they hold. What must not happen before they've ended |
| Deadlines | Operation that can be stopped | When stopping starts. Time for cleanup. What the caller is told. Where an unknown result goes |
| Boundaries | Place where work waits | Bound. What happens when it's full. Where the lasting record lives. What happens after a crash |

- List the work that stays one at a time as well, with the reason. Otherwise somebody will "improve" it.
- Write down what would change the choice, such as a second site that turns local reads into remote calls.

In the design entry, say what must stay true. For example:
- "When the import reports that it's finished, nothing that it started is still running."
- "Either all price lists are published, or the old prices stay."
- "An outage at the text provider never delays an email."
- "The price page answers within three seconds, and says when a carrier didn't answer."
- "We never record 'not sent' for a message that may have been sent."
- "Work that we've accepted survives a restart."

Name each pattern in the entry, by the name of the developer's skill: `task_scopes`, `cancellation_and_timeouts`, `bounded_queues`, `rate_limiting` or `load_shedding`. The project manager copies the names to the design ticket, and that opens the skills. The entry's line "Details" says where the three tables are, because the developer builds from them.

## What to look for in a plan
- **A reason for overlapping.** A measured or estimated time, next to the deadline.
- **A parent for every task.** "In the background" and "fire and forget" have none.
- **One stated answer for failures.** Is it all or nothing, or a result for each branch?
- **Nothing published from inside a scope.** The check and the publishing come after the join.
- **A limit on the number of tasks,** when the number of items is open. A scope doesn't limit anything.
- **A deadline on each outside call,** with an inquiry behind it. "Retry on timeout" sends twice.
- **A record outside memory** for each item that's owed.
- **Tests for the ways to fail:** one member fails, a stop in the middle of a call, a full queue, a shutdown. Tests of the good path show little here.

## Watch for
- **Four questions that get one answer.** Keep them apart:

| Question | What answers it |
| --- | --- |
| Has our own work ended? | The scope has closed |
| Is every item accounted for in the queue? | Its count is zero |
| What happened to each item? | Its saved status |
| Did the provider or the other system really do it? | Its reply, or an inquiry by key |

- **An expected outage as a failure of the whole.** Then one provider's bad day stops everybody's work. Make it a result of its branch.
- **Two queues on one pool.** Separate queues don't separate anything when both use the same connections.
- **Concurrent reads taken for a consistent picture.** Several inputs that were read at the same time can still belong to different versions. Check that they fit together before publishing.
- **A future that waits for a person.** An answer that comes days later needs a saved record, not a waiting task.
- **A scope whose reason has gone.** One member left, or work that computes: go back to a plain loop. If the overlap ever returns, it returns through a scope.

## Example
A parcel service asks four carriers for a price while the customer waits. The owner wants the page to answer within three seconds.

- **Does it need to overlap?** Yes. A carrier often takes a second, and four in a row take four.
- **Scope:** the page request is the parent, with one member for each carrier. Nobody needs the prices after the page has gone, so nothing outlives the request.
- **Failures:** each price is useful alone. A carrier that's down is a result, "no answer". Only an unexpected error stops everything.
- **Deadline:** on each call, not on the scope, so that a slow carrier is a result too. Stopping starts after 2.5 seconds, which leaves half a second to close the connections.
- **What the customer sees:** the prices that came, and "one carrier didn't answer". Never "this carrier doesn't deliver there", because we don't know that.
- **Booking with one carrier** is different. It's one call, so it needs no scope. It has an outside effect, so "attempting" is saved first. After a timeout it's "unknown", and we ask the carrier by the booking's key. We don't book again.
- **Limit:** four carriers are a small, fixed set. It needs no queue, and the design says so.

## Done when
- Everything that overlaps has a time that justifies it, a parent, and an end.
- The three tables are filled in, and the work that stays one at a time is on the list too.
- Every outside effect can end as done, not done or unknown, and somebody settles the unknown ones.
- The owner has agreed to every "unknown", "received" and "busy" that a person can see.
- The design entry says what must stay true, and names each pattern.

## Then open
- `cache/concurrency/which_one_fits_concurrency_and_lifetimes.md`: you're still weighing it against one at a time or callbacks
- `cache/failure/resilience.md`: outages, retries, circuit breakers, bulkheads and overload
- `cache/failure/integration.md`: the work crosses to another system through messages
- `cache/processing/pipes_and_filters.md`: the stages themselves are the structure of the part
- `subjects/work_in_the_background.md`: work that's still owed after the request
- `subjects/what_happens_when_it_fails.md`: the failures of the whole part
