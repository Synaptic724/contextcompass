# Which one fits: How should parts of a system exchange decisions and data?

Purpose
- Choose the connection for each job between two parts: a direct call, a request to a remote part, an event, or a shared database

Use it when
- One part needs a decision, data or a reaction from another part, and the design doesn't say how it gets it
- An operation gets another call every time somebody wants to react to it
- A part that is slow or down takes other parts with it
- Several parts use the same tables, and a change for one of them breaks another
- `communication` is `open` or `choose`. With `choose`, offer only what is on the list

The options
- **Direct call** (the plain way): call the part that owns the decision or the data, inside the same application. Use one transaction for what has to hold together. A known job that can wait is a row in a work table, written in that same transaction, and one worker does it
- **Request and response**: ask a known part that runs somewhere else, and get a result that belongs to your request. You wait for it, or it comes later
- **Events**: record a fact that has already happened. Other parts react at their own pace, and each one keeps its own progress
- **Shared database**: several parts read or write common tables, views or stored operations. That schema is their contract. Parts that use the same database server but keep their tables private aren't connected this way

Choose for each connection, not for the whole system. Most systems mix them. Keep three kinds of message apart:
- A **command** asks a known part to do something. That part can refuse
- A **query** asks for information and changes nothing
- An **event** says what has already happened. Others can only react to it

Ask first

Settle what "done" means to the person who waits: the request arrived, the decision was made, the result can be looked up, the result is on the screen, or the effect outside happened. Each of these needs its own proof. Then ask the first three questions. Go on only while an answer could still change the choice.

| Question | If the answer is | It points to |
| --- | --- | --- |
| 1. What must the caller know before this ends, and whose decision is it? | The final result | The part that decides: a direct call in the same application, a request when it runs elsewhere. A write that can't be split stays with that part |
| | "We're working on it" is fine | A work row or a queued command, with a status to look up or a later reply that is tied to the request |
| 2. Who has to catch up after an outage, and on what? | One known job | A work table and one worker |
| | A reader that needs only the latest state | A read of the current state from the part that owns it. Check how fresh the result really is |
| | Several parts, each in its own time, or every step in between | Events that are kept, or a history that can be queried. Keep them long enough for the outage and the catching up |
| 3. Who may read and write the data, and who can change what it means? | One team can name and test every reader, writer and version | A shared schema is possible, where a join or a common transaction pays for it |
| | Parts release on their own, or direct access would skip a required access log | An operation or an event with a version |
| 4. Which changes have to succeed or fail together? | They are one decision | One transaction in one part. The news can follow |
| | Each can fail without the others | One recorded fact, and separate progress and recovery for each reaction |
| 5. May the receiver keep the data? | It may look, but not keep | A small event and a logged lookup, or a narrow read |
| | It has to go on while the other part is down, and a copy is allowed | An event that carries the data. Show how old the copy is, and plan corrections and deletion |
| 6. What if the other side takes the work and then disappears? | It may have happened | A key for each request, a way to ask for the result, and a job that settles open cases. Say "refused" only when you know it |
| | It can't be asked, and a repeat isn't safe | The owner chooses between the risk of twice and the risk of never. If neither is acceptable, find another provider before you promise anything |
| 7. Is there a hard deadline? | Yes | Agree on what starts the clock, and which failures it includes. Then measure the whole path to the result that counts, with finding the fault, the restart and the catching up in it. A result after the deadline is late, even when it was recovered |
| 8. Can bursts or outages break what was agreed? | One worker or one read keeps up, at the peak and while catching up | Keep the simple way |
| | The backlog grows while new work comes in, or one consumer's recovery holds up the others | Measure the rate that the worker can sustain and the rate that the other side allows. Give something its own path only where that clears the backlog |

Then follow three failures as far as what a person sees: the receiver stops, the reply gets lost, an old version of the data survives. The option you offer needs an answer to all three. Silence is the same problem in every option: a job that never ran tells nobody. Something has to check the result itself by a certain time.

Where each one works best

| Option | Works best when | Doesn't fit when |
| --- | --- | --- |
| Direct call | One team, one release, and one part that holds the data. The caller needs the answer now. Or one known job follows later, and the application can look after a worker | Every new independent reaction puts another branch into the caller. Or the thing you need is outside anyway: a local interface doesn't make a provider local |
| Request and response | Somebody else runs the capability, and the caller needs its current answer for its own work | The caller could go on with "pending". Or the calls form a chain, where each one adds its delay and its outages to all those before it |
| Events | Several independent parts react to the same committed fact, or recover at their own pace. Or single steps have to survive missed deliveries | A rule has to hold at once, or somebody waits for every step. One reader needs only the latest state. There is only one known job |
| Shared database | The parts give the data the same meaning, need joins or a common transaction, and change together | They release separately. Reads have to be logged, and direct access skips the access log. Locks or blocked schema changes hurt parts that have nothing to do with each other |

What each one costs

Compare them on the same promise: the same result, deadline, waiting, data and recovery. When two of them keep it, take the one that the team can build and run with less effort.

| | Direct call and work table | Request and response | Events | Shared database |
| --- | --- | --- | --- | --- |
| A new reaction | A change in the caller | A change on the caller's path | The producer stays as it is. The flow has to be written down, because no program shows it | One more reader or writer in every schema change |
| The other side is down | Later jobs wait in the table. Without the database, nothing works | The caller fails, or doesn't know what happened | The producer goes on. The consumer catches up as far back as events are kept, and people may see old data until then | It reaches everybody who uses the store |
| What you can count on, and when | The result, when the call returns | Only what the receiver says it has saved | Later. The delay needs a limit | Everything inside the transaction, at once |
| Speed and load | No network. Keep slow extras out of the commit | You wait for the network and the receiver. Retries can overload the weakest receiver | A quick answer, and consumers take bursts at their own pace. Measure the time to the final result too | No extra hop. Joins, polling, locks and connections can make the store the bottleneck |
| What to test | The operation on the real store and from the real entry points, and a job that restarts | The contract at both ends, an expired wait, a saved result whose reply was lost | Repeats, old versions, wrong order, and the whole path to what people see | Competing writers, permissions, old and new schema side by side |
| Private data | One place checks and logs. Keep the worker's access narrow | The service checks and logs, as long as everybody uses its operation | Copies multiply: subscribers, the store of events, traces, failed messages | A broad login can reach everything and skip the application's access log |
| What the team takes on | One code path and one job to recover | Time limits, retries, authentication, versions, being on call | Safe publishing, keeping events, recovery, versions, watching the results | Shared capacity, and schema changes that everybody makes together |
| The first release | Small: one operation and one work table | Quicker than building it yourself, when a proven service exists. A new one needs its contract and its failure cases | Slower. Later reactions are quicker | Quick when everybody releases together. Slow when several parties have to agree on one schema |

What combines, and what clashes

These combine:
- **A request for the decision, events for what follows.** The part that decides commits or refuses. The reactions hear of it afterward
- **The duty saved with the change, and a separate sender** (a transactional outbox). It works for one worker and for events. The sender can send twice, so give the work a fixed identity and let the receiver ignore a repeat. Let the worker claim the job under the same guard that a cancellation uses, and call outside after that transaction has closed. Nothing local can take back an effect that has gone out
- **An event as the signal, then a question to the part that decides.** The consumer acts on what is true now, not on what was true when the event was written
- **Events in the same database as the business tables.** This is fine while consumers read only the events and keep their own position. Once they read each other's tables, it is a shared database
- **A shared store with roles.** Readers get a view with limited fields. Writers go through guarded operations, and the database stops competing writes. When reads have to be logged, reports and background jobs take the logged path too. A common place for proposals (a blackboard) works as long as one part still makes the real decision

These clash:
- **A request dressed up as an event.** One part has to act, and nobody notices when it doesn't. Send a command and handle the answer
- **Replaying events and effects outside.** Rebuild a view with no sender attached. Repeat an effect outside only with its first key
- **Separate releases on one schema.** Everybody who uses it is part of every change: add the new form, move readers and writers, and remove the old form after queued work and a rollback are covered. Requests and events need the same care, but only for their own readers
- **Reading the latest state, and needing every step.** A read of the current row misses a change that came and went between two reads. If each step matters, keep events or a history

Don't mix these up:
- A correlation identifier matches a reply to its request. An idempotency key keeps a repeated request from acting twice. One doesn't replace the other
- Publishing events is no reason to store state as events (event sourcing) or to split reading from writing (CQRS)
- One shared meaning of the data isn't one shared database. The same model can live in several stores
- How two parts connect isn't where a worker runs. A worker that is always on, a scheduled run over the work table and a queue consumer can all do the same job, if each keeps the promise about late work

What would change the answer
- **From a direct call to a request:** somebody else now runs the capability, and the user needs its current answer. Check the response time first, and tell "received" from "decided"
- **From waiting to later:** people accept "pending", and an outage on the other side must stop affecting the immediate answer. The decision itself stays with the part that owns it
- **From one worker or one read to kept events:** several parts have to go on or catch up separately, or a read of the current state is no longer fresh enough
- **From a view that events feed back to a plain read:** only the current state matters, and the part that owns it can serve it at the peak and while others recover
- **Toward a shared database:** one schema makes an important join or a common transaction possible, and everybody who uses it can change together. **Away from it:** an access rule it can't keep, schema changes that keep getting blocked, or locks. Before you copy sensitive data into a new store, try a narrow read or operation
- **From events in your own database to a broker or a mediator:** consumers need their own capacity, events have to cross a network or be kept longer, or somebody has to answer for a process of several steps. Show first that the simple way fails under the real load or in a real failure

Then open
- Direct call: `cache/deployment/modular_monolith.md` for parts with clear operations in one application, and `subjects/work_in_the_background.md` (architect, developer) for the work table and its worker
- Request and response: `cache/contracts/service_oriented.md` for what the other part promises, `cache/contracts/api_design.md` for the interface, and `cache/failure/request_and_reply.md` (developer) to build it
- Events: `cache/communication/event_driven_architecture.md`
- Shared database: `cache/data/data_modeling.md` for what the data means, and `cache/data/schema_evolution.md` for changing it while others use it
- One message that could be an event or a command: `cache/contracts/which_one_fits_events_or_directed_requests.md`
- A process of several steps that somebody has to answer for: `cache/processing/which_one_fits_processing_and_coordination.md`
- Lost replies and outside services: `subjects/what_happens_when_it_fails.md` (architect, developer)
- Where a worker runs: `cache/deployment/serverless.md`
- One report that needs all of them: `cache/data/which_one_fits_one_report_from_several_systems.md`
