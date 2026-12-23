# Which one fits: When should a change trigger events or directed requests?

Purpose
- Choose, for each interaction, between asking a known part to act and announcing a fact that other parts react to.

Use it when
- One change has to set off work somewhere else, and nobody has settled who decides what happens next.
- Every new reaction to a change means another edit to the part that makes the change.
- A caller waits for slow follow-up work before it gets its answer.
- Someone proposes a broker, a queue or an event bus, but can't name the interaction that needs it.
- Follow-up work gets stuck, and nobody can say who owes the next step.

The options
- **Directed requests (the plain way).** The caller names the responsible part and gets a definite answer: done, or refused with a reason. Follow-up work that can wait is saved as a named job in the same commit as the change. A worker does it later.
- **Event-driven reactions.** The part that owns a fact, such as "Order canceled", records it, and publishes it after the commit. Each consumer (a part that receives the event) decides for itself what to do.
- **A mix, chosen for each interaction.** Requests where someone needs a decision or an answer. Events where several reactions can go ahead on their own. A small application can do both with its own database and one worker.

These three things are separate decisions:
- What carries the message. A request can travel through a queue and get its answer later. It still has one named recipient and a reply.
- How you explore the work. A timeline of events, or a workshop that makes one, helps with either design.
- What the stored record is. A design can store the current state and publish facts about it. Storing the events themselves as the record (event sourcing) is another choice.

Ask first

Decide each interaction by itself. The first three questions settle most cases.

| Ask | If the answer is... | It points to... |
| --- | --- | --- |
| 1. What must the caller be able to say before the conversation ends, and what can finish later? | "It's done", or "it was refused, because..." | A directed command to the part that can decide. It returns the committed result or the refusal |
| | "We have your request. You can check on it here" | A saved job, and a later result that names the request. Keep "recorded" and "decided" apart |
| 2. After the decision, who may add or change a reaction without asking the first team to change its code? | Nobody has to. One team owns a stable list and one release | Known recipients, or named jobs |
| | Different teams, which add, release and recover their own reactions | A versioned fact and subscriptions. Check who keeps the versions compatible, and who recovers each consumer after an outage |
| 3. If a follow-up stalls, comes in the wrong order or ends in doubt, who owes the next step? | One part owes one result by a deadline | One coordinator that tracks the open work and can recover it |
| | Nobody owes the whole. Each reaction can be late, cope with repeats and check its own result | Independent reactions to an event |
| 4. Must the follow-up be finished when the change is confirmed? | No. People only need to see how it's going | Put it off, in either design, and keep its outcome visible |
| | Yes. Someone must know that an outside provider took it before they call it done | A directed request that stays open until the provider's answer to it arrives. Agree on what happens when the provider can't be reached |
| 5. Which information may be a little old? | The status of follow-up work, within a known limit | A derived list for the status. The decision still comes from the owner of the data |
| | None. Everything on the screen supports a decision right now | Read from the owner of the data, or update the view together with the decision |
| 6. What should people do when a provider doesn't answer? | Wait, and settle it later | Record the attempt. Then ask the provider, or repeat it if the provider makes repeats safe |
| | They can't go on without a definite result | A provider contract that gives the result in time, or an agreed "blocked" outcome. Neither option can read an answer out of silence |
| 7. Who needs old facts? | One reader keeps every fact. Another needs only the current state | A separate rule for each of them |
| | Nobody. Only the current state matters | The current state, and the job records that recovery needs. A general feed adds little |
| 8. What data crosses the line, and who may see it? | Several readers can work from a reference or a few shared fields | Publish only those fields, to authorized subscribers. Protected details are looked up, and the lookup is logged |
| | Only one named recipient may see a field that it needs | A restricted route, or a lookup, for that field |
| 9. Who can find and fix stuck work? | We can see and retry one named job, but can't trace several consumers | The smaller design, if it meets the obligation |
| | Each consumer has an owner who can watch the delay, replay, and check the result | Events can be run here. Now ask whether the independence is worth its cost |

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| Directed requests | Someone must know now whether the change was accepted. Two writers compete for the same thing, so everything that must succeed together sits in one protected write. One small team owns a short, stable sequence with a known next step. Only a few readers may see the fact. The team has little experience with deployment and support | The part that makes the change keeps being edited for follow-up work whose rules belong somewhere else |
| Events | Several consumers decide for themselves from the same committed fact, change at their own pace, and can learn of it later. Each one has an owner who can keep it healthy | One result is owed by a deadline. A late view would decide about something scarce. Only a narrow audience may see the fact |
| A mix | The decision must be definite and immediate, and two or more reactions have to change on their own | One durable worker does the job. A small team would pay for two ways of tracing a change |
| One coordinator, inside any of these | One result is owed across steps that can stop partway, such as a payment for goods on hold. The coordinator owns the open steps and the deadlines | All the required work fits in one local transaction |

What each one costs

Compare them fairly. Assume one deployment, one database, one release and the same provider, and give the directed option its worker. Then slow work leaves the caller's path in both. That alone is no reason to choose events.

| | Directed requests and named jobs | Event-driven reactions | A mix |
| --- | --- | --- | --- |
| Changing it | The sequence is readable in one place. A new reaction means editing it or its jobs | Consumers change without touching the producer, as long as the event keeps its meaning. Seeing the whole flow takes a catalog and a trace | The core rules stay readable. Two styles need a clear record of who does what |
| Testing | One call covers accepted and refused. Jobs still need tests for interruption, restart and retry | Each consumer can be tested alone. The flow needs tests for contracts, old data, repeats and wrong order | Test the answer and the follow-up apart, plus one real path from commit to handler |
| Speed | Local calls and one commit are cheap. A provider on the call path makes its delay part of the answer, so give that work to the worker | The producer returns early. Saving, sending and processing add time to every follow-up | The answer is quick. Measure the delay that people see in the follow-ups |
| Scaling | A worker scales for its own job. A shared queue can tie unrelated work together | Consumers scale and catch up on their own, if storage, isolation and monitoring are in place | Scale the busy part. Keep the decision in one place |
| Exposure of data | It goes to one known part. Job records and error logs still hold it | Copies, replays and stored messages all have to be governed | Publish references. Look up contact details at the moment of sending |
| Running it | Few moving parts, and someone who owns the jobs and their recovery | Contracts, publishing, the progress of each consumer, recovery and tracing | One worker when that's enough. More only for a real need |
| Time to build | Usually shorter for a known flow. It grows with each new consumer | Longer at first. A later reaction can be quicker to add | The direct operation first. An event once two or more duties have to change on their own |

Independent release is a further step. It needs compatible versions of the event, its own release and recovery checks, and someone who watches the backlog. Count that cost only when the project needs the independence.

What combines, and what clashes

Combines:
- The part that owns the data decides by request. Its committed fact then informs the other parts. When one of them wants something back, such as "accept this offer", it sends a command, and the owning part can still refuse.
- A coordinator can use both. It sends requests for the steps that it owes, and takes in the facts that others publish.

Clashes:
- One piece of work that's started by a command and also by an event. It runs twice, unless both routes carry the same identity for that work.
- An answer that promises a finished outside action, in a design that only publishes. Promise less, or name the part that waits and checks.
- A late copy that decides about something scarce.

Neither option solves these. Plan for them in both:
- **Two callers want the last item.** Only the protected write can settle that. An event comes after the commit, so it can't guard it.
- **The program stops after the commit.** The saved job or the saved event is still there after a restart. Either one has to survive being handled twice.
- **The follow-up is out of date.** Before an effect that can't be taken back, such as a text to a customer, read the current state from the part that owns it. If that part can't be reached, put the send off and show it as open. Spotting repeats and old events doesn't help against a cancellation that hasn't arrived yet.
- **The change lands while the message is on its way, or the provider's answer gets lost.** Record the attempt. Then ask the provider, or repeat it if the provider makes repeats safe. Keep four things apart: the intended work, the attempt, the provider's answer and the delivery.

What would change the answer
- **To directed requests:** no consumer needs to subscribe on its own, or you can name one recipient and one outcome for each action. The same goes when a shared release and shared recovery become acceptable again.
- **To events:** the part that makes the change keeps being edited for readers that it has nothing to do with. The case is stronger when one small, stable contract covers those readers, and each of them can show that it recovers and that its delay is acceptable.
- **To one coordinator:** a reaction that used to be independent becomes a required step. It now has a deadline, something that depends on it, or a refund when it fails.
- **Away from an event flow:** late views decide about something scarce, privacy needs a narrower audience, or nobody can say which consumer is stuck and what would close its work. The fact can stay in the design while its delivery changes.

Then open
- `cache/contracts/event_driven.md` - events, by themselves or in a mix
- `cache/domain/object_oriented.md` - directed requests, when the parts' responsibilities and lifecycles still have to be worked out
- `subjects/contracts_between_parts.md` - directed requests that only need a clear promise on each side
- `subjects/work_in_the_background.md` - named jobs and the worker that does them
- `cache/failure/integration.md` for the architect, `cache/failure/request_and_reply.md` for the developer - requests that travel as messages and get a later reply
- `cache/failure/resilience.md` for the architect, `cache/failure/orchestrated_sagas.md` for the developer - one coordinator for steps that can stop partway
- `cache/storage/which_one_fits_history_or_current_state.md` - when someone wants the events to be the stored record
