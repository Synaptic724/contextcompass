# Integration patterns: design version

Purpose
- Decide where messages earn their cost, and say honestly which promises change when two parts talk through them.

Use it when
- Two parts or two systems have to exchange work or news, and one of them changes, fails or is released on its own.
- A part has to keep working while the one that it sends to is down.
- A call goes out, and the answer comes back later, as a callback, a text or a file. These patterns apply then, even if nobody installs a message broker.
- An owner or a plan names a queue, an event, a webhook, a broker, an outbox or a service bus.
- A plan that you check sends, receives, routes, translates or retries messages.

## Don't use it when
- One team owns one application with one model, releases everything together, and its parts are always up together. Let them call each other directly, inside one transaction. With messages the team would have to deal with repeats, lost order and replies to match, for an independence that it doesn't need.
- Someone has to wait for the answer anyway. Use a call.
- The volume is low and steady, and both sides are always up together. Direct calls handle that.
- The data is a batch, and it may be stale until the next run. Use a file.
- The data is regulated, and nobody can justify the extra copies that channels, stores and failure channels keep.

## Ask first
Ask the owner:

| Question | What the answer decides |
| --- | --- |
| What must keep working while the other side is down? | Nothing: a call is usually enough. Something: messaging, for this connection |
| Who owns the other side, and when does it change? | The same team, in the same release: a call. Someone else, on their own schedule: an adapter, translators and format versions |
| How late is this still worth doing? | The expiry, and the threshold of the alert |
| What does one missed message cost? | Which subscribers are durable, and which channels are stored |
| What is worse: that it happens twice, or not at all? | What to do when an outcome stays unknown |
| What should people see while an outcome is unknown, or a batch is incomplete? | The states that the design needs |
| Who acts on a failed message, and during which hours? | The owner of each failure channel |
| Which of this data is protected, and who may see it? | What a message may carry |

Look these up in the provider's documentation. The owner can't decide them:

| Question | What the answer decides |
| --- | --- |
| Does it recognize a repeated request, and for how long? Can it say what became of one? | Whether you can promise "only once" |
| Does it link its answers to your requests? | What ties an answer to its request |
| How long does it repeat a callback? | How long to remember what was processed |

When nobody has checked, write the question down as open. Don't build a promise on it.

## What it costs
Choose a style for each connection. One application can use several.

| Style | Fits when | What it costs |
| --- | --- | --- |
| **Remote Procedure Invocation**, a remote call | The caller needs an answer now, and the other side keeps its data private | It is slower and less reliable than a local call, and the caller depends on the other side being up |
| **File Transfer** | Batches, where being stale between runs is fine | Agreeing on format, names, cleanup and locking, so that nobody reads half a file |
| **Shared Database** | Consistency comes first, and all applications can live with one schema | One schema is very hard to agree on, bought applications insist on their own, and the database can become the bottleneck |
| **Messaging** | The sender must not wait, the sides change on their own schedules, or bursts have to be absorbed | It is the hardest style to build, test and debug. There is a lag, and data has to be translated |

Messaging, next to direct calls between the same parts:

| Quality | Better | Worse |
| --- | --- | --- |
| Maintainability | Both sides change on their own. Routing and translation have a named place | The overall flow is harder to see |
| Testability | Each endpoint, router and translator can be tested alone | Tests of the whole flow are harder. Results come later, and in a varying order |
| Performance | The sender doesn't block | Every message adds latency |
| Scalability | Workers can be added, and channels absorb bursts | Order limits how far related messages can be spread |
| Security | Access can be controlled for each channel | Channels, stores and failure channels are more places where data sits |
| Cost and time | A new subscriber or outside system is faster to add later | More tables, workers or products, more monitoring, and a slower start |

## How it shapes the parts
- Each outside system gets one adapter with its translators, at the edge. The core never sees an outside format.
- The border between two parts is the natural place for a channel.
- Say where routing and translation live. They can live in a middle layer, such as a Message Broker or a service bus, or in the endpoints, with channels that only carry messages. Both ways solve the same problems. One application with one team has no middle layer, so they live in its own code.
- A channel can be a table. A broker is one more thing to run and secure, so name the need that it meets.

One entry for each pattern. Transformation and watching change no promise to users when they are done right. The others do, so tell the owner what changes. Put the name of each skill that a part needs in its design entry. The project manager copies it to the design ticket, and that opens it for the developer:

| Pattern | What it changes in the design | Which promise it changes | What it costs | Ask of a plan |
| --- | --- | --- | --- | --- |
| **Messages and channels** `cache/failure/messages_and_channels.md` | Every handoff gets a named, one-way channel for one type of message | "Done" becomes "accepted, and it will be done". Guaranteed Delivery adds "a crash doesn't lose it", though a failed or full disk still can | Memory for each channel. Disk and speed for a stored one | What does each channel carry, who reads it, and does it survive a crash? |
| **Commands, documents and events** `cache/failure/commands_documents_events.md` | Every message has an intent, a format version and, if it can be too late, an expiry | A command obliges one receiver. An event promises only that something happened, not that anyone reacts. An expiry says when work is given up | A catalog of messages to keep true. Details in an event make it bigger. A notice that receivers follow up needs more channels and messages | Does any "event" need one receiver to act? When does each message stop being useful? |
| **Publish and subscribe** `cache/failure/publish_and_subscribe.md` | The publisher no longer knows who listens, and new listeners don't change it | A durable subscriber hears everything, even after a restart. Any other can miss messages. No order is promised | Storage until every durable subscriber has its copy, and a copy of the data at each one | What does a missed message cost each subscriber? What does each one do with a late event? |
| **Request and reply** `cache/failure/request_and_reply.md` | One exchange needs two channels, a stored request and a third outcome | The answer comes later, or never. "Unknown" stands beside "done" and "failed" | A record of every open request, and a job that finds the overdue ones | Which identifier ties a reply to its request? What happens when none comes? |
| **Routing** `cache/failure/routing.md` | The rule for who gets what lives in one place. Work can be split and joined again | An Aggregator, which joins related messages into one, promises a result by a deadline: complete, or what is missing. A Process Manager, which leads a flow step by step, can't roll a finished step back. It promises a compensation, a later step that reverses it | Latency for every step. A Process Manager is a hub, and can become the bottleneck | Where does a message go that no rule matches? When is a set complete, and what happens at the deadline? |
| **Transformation** `cache/failure/transformation.md` | Outside formats stop at the edge. A message carries only what its receiver needs | None, as long as every distinction survives that a rule needs. A Claim Check sends a key, and keeps the data itself in one place. Sending then depends on that place | A translator for each outside system | Which fields does each message carry, and who needs each one? |
| **Endpoints** `cache/failure/endpoints.md` | Business code calls a gateway with business verbs, and knows no channel | "A crash loses nothing, and a repeat does no harm." This holds inside your own database. Outside, it holds only as far as the provider promises it. Several workers on one channel give up the order | A record of processed messages, kept and pruned | Which effects must not happen twice, and what prevents it? |
| **Dead letters and invalid messages** `cache/failure/dead_letters.md` | Two failure channels, each with an owner | "No failed message vanishes." The work in it is still not done until someone acts | An alert, a runbook and someone's time | Who gets the alert, and what do they do first? When is it safe to move a message back? |
| **Watching and changing** `cache/failure/watching_and_changing.md` | Each flow has a point where it starts and one where it ends, and both are measured | None for users. It shows whether the other promises hold. During a change, old messages stay readable | Copies of key fields, an alert, a Test Message with a known answer, and old formats that are kept for a while | Which symptom raises the alert, and after how long? Are receivers released before senders? |

In code that has no design, the names are rarely there. Look for the shapes:

| In the code | What it is |
| --- | --- |
| A "processed" or "seen" table, keyed by message identifier | Idempotent Receiver |
| A loop that picks pending rows, works on them, and marks or deletes them | Polling Consumer. It is a Transactional Client only if it commits once |
| A callback handler that stores the request in a table, and answers at once | Channel Adapter in front of a channel |
| A mapping from a type or a preference to a destination | Content-Based Router |
| A loop that turns one file into many rows, and a job that later counts the results | Splitter and Aggregator |
| A class with business verbs that builds requests to a provider | Messaging Gateway |
| A function that renames another system's fields | Message Translator |

## Rules
A design that claims these patterns keeps all of these rules. The developer's skills use the same words.

- **Make each channel one-way, give it one type of message, and name it for what it carries.** Receivers know what they get, and senders don't need to know who reads.
- **Put work that exactly one receiver must do on a Point-to-Point Channel. Put announcements on a Publish-Subscribe Channel.** The first gives each message to one receiver, and the second gives every subscriber a copy. Mixed up, work is done twice, or not at all.
- **Give every message an identifier, an intent and a format version in its header. Give a time-sensitive message an expiry.** Then repeats can be found, replies matched, formats changed and stale work dropped.
- **Say for each channel whether its messages survive a crash.** Nobody should count on a message that is gone.
- **When a channel is a table in the system's own database, write the message in the same transaction as the change that causes it.** Then both exist, or neither does.
- **Make a subscriber durable when missing a message costs something. Leave it non-durable when it can rebuild from the part that owns the fact.** Every release disconnects a subscriber.
- **Treat an event as a reason to act, not as the current state. Check with the part that owns the fact before acting.** Neither the moment nor the order of delivery is promised.
- **Restrict who can subscribe, and keep protected data out of what is published.** Everyone who subscribes gets a copy.
- **Give every reply a Correlation Identifier that names the request, not the person.** One person can have several requests open.
- **Treat a missing reply as unknown, not as failed. Find out what happened before sending again.** The work may be done, and only the report lost.
- **Give every router a route for messages that match no rule.** Otherwise they vanish.
- **Route on facts in the message. Leave business decisions with the part that owns them.** That part has the rule and the current state.
- **Give every Aggregator a correlation key, a completeness condition and a timeout.** One lost message stalls a set that waits for all.
- **Use a Process Manager only for a sequence with state, waits or branches. Give each state a timeout, and say what happens then.** It can solve almost any routing problem, so it is tempting everywhere.
- **Translate at the edge of each connection.** Otherwise every outside change reaches into the core.
- **Carry a reference in place of protected data, and fetch the data at the last step that needs it.** A message is copied into channels, stores and failure channels, and nobody guards those copies.
- **Add a Canonical Data Model only when many applications exchange data directly with each other.** It is one shared format for all of them. When everything passes through one system, it saves no translator.
- **Acknowledge or delete a message only after its effect commits.** Until then, only the message remembers the work.
- **Make every receiver idempotent, or record the processed message in the same transaction as the effect.** Idempotent means that a second run changes nothing. Repeats come even when the sender sent once.
- **Where the provider honors idempotency keys, send one key for each logical request, and the same key with every retry.** The provider recognizes a repeat by the key. No transaction of yours covers the provider.
- **Keep dead letters, invalid messages and application errors apart.** A dead letter was never delivered. An invalid message was delivered, but its receiver can't process it. An application error is a valid message that asks for something wrong.
- **Give every failure channel an owner, an alert and a first action.** It only helps when someone looks.
- **Move a failed message back only when its cause is fixed, it is still useful, and processing it out of order does no harm.** A late "accepted" can undo a "canceled".
- **Alert on the symptom that users feel, not only on the health of each component.** Every component can be up while the work isn't done.
- **Keep only key fields in a Message Store, never protected data.** It holds copies for watching the flow. Full copies would be a second store that nobody guards.
- **Change a format in this order: receivers learn the new one, senders switch, and the old one goes once no message in it remains.** Old messages are still on their way.
- **Use each pattern name for what it means.** A renamed pattern misleads every reader.

## Steps
Put the effort into identifiers, repeats, expiries and the owners of failures. Translators, routers and gateways are the easy part, and the developer's plan can settle how they are built.

1. List the connections, and choose a style for each. Start with the plain call.
2. Decide the channels, and which must survive a crash.
3. Decide the messages: intent, expiry and format.
4. Decide who hears each announcement, and who must not miss one.
5. Design each exchange that needs an answer: the identifier, the wait, and what follows "unknown".
6. Decide the routes, the splits and the joins, with a default route and a deadline.
7. Decide the translations, and what each message may carry.
8. Decide which effects must not happen twice, and which provider promises you need for that.
9. Name the failure channels and their owners.
10. Name the symptom to watch, and how late is too late.
11. Check the result against the rules, and tell the owner which promises changed.

## What to write in the design
In the design entry, name the skills that the part needs. Its line "Details" says where the inventory and the catalog below are, because the developer builds from them. Apart from that, write only what must stay true, in words that a test can check:

- "A delivery notice is never sent after its delivery window has started."
- "Route planning learns of every canceled pickup, even after a restart."
- "A customer's answer changes a parcel only when it is clear which parcel is meant."

In the HLD or the SDD:

| Item | What to write |
| --- | --- |
| Scope | The connections to other systems, and the handoffs between parts |
| Styles | One for each connection, with the reason |
| Broker or tables | The choice, the need behind it, and where routing and translation live |
| Channels | An inventory: kind, what it carries, sender, receiver, and whether it survives a crash |
| Messages | A catalog: intent, channel, fields, expiry and format |
| Correlation | The identifier for each exchange, the rule for answers that carry none, the wait, and what follows "unknown" |
| Routes | For each router, the rule and the default route. For each Aggregator, when its set is complete, the deadline and who gets the report. For each Process Manager, the states and their timeouts |
| Repeats | What makes each receiver safe, and which provider promises that needs |
| Failures | The failure channels, with owner, alert and first action |
| Protected data | What no message, store or failure channel may hold |
| Watching | The symptom, the threshold and the hours of its alert, the Test Message, and the report for each batch |
| Revisit when | Systems start to exchange data directly with each other. A second team takes over a part. The volume outgrows the tables. A flow gets several steps |

## What to look for in a plan
| In the plan | What is wrong | Ask for |
| --- | --- | --- |
| An "event" that one receiver has to act on | It is a command. Nobody notices when the receiver is missing | A command on a Point-to-Point Channel |
| A reply that is matched by phone number, email address or customer | It can hit the wrong request | An identifier for the request, or action only when exactly one request is open |
| "Exactly once", or no word about repeats for a charge, a refund or a text | Repeats will come | What makes a repeat harmless, inside the database and at the provider |
| "Receive, acknowledge, process" | A crash loses the message | The acknowledgment after the commit |
| One "events" channel | Every reader has to sort the types | One channel for each type |
| No failure channel, or one without an owner | Failures vanish | An owner, an alert and a first action |
| Time-sensitive work without an expiry | It is done when it only confuses people | The owner's limit |
| A router or a broker that decides about refunds or permissions | The rule has left the part that owns it | A route on facts, and a decision by that part |
| A central "workflow" that every message passes through | A hub for flows that have no state | A Process Manager only where a flow waits or branches |
| An outside field name in a core part | The translation isn't at the edge | A translator in the adapter |
| Contact details in an event, a store or a failure channel | Protected data in places that nobody guards | A reference |
| A handler that writes another part's data directly | The rules of that part don't run, and nobody hears of the change | A call to that part |

Ask for three checks in the build. They hold better than a sentence in a document: no message type has a protected field, every consumer records what it processed or is safe to repeat, and every router has a default route.

Don't reject a plan for these, unless the design fixed them: a table or a product as the channel, polling or callbacks, waiting or not waiting for a reply, and details in the event or a notice that receivers follow up.

## Watch for
- A plan for the common case only. A handler finds the parcel by phone number, hides its errors and writes the table itself. It works until two parcels share a number.
- A remote call that is treated like a local one. That hides its latency, its failures and its versions.
- Two systems that share a format and still mean different things by it.
- Systems that also write into each other's databases. That undoes the independence that the channels pay for.
- A platform that keeps order only within a partition, such as Kafka. Related messages then need the same key.

## Example
A parcel service has one application and one team. Customers can cancel a pickup.

- **At first** only route planning has to know. Pickups calls it directly, inside one transaction. No message is needed.
- **Later** the depot screens and the refunds have to know too, and refunds go through a payment provider. Pickups now publishes "pickup canceled".
- Route planning and refunds are durable, because a miss costs a wasted trip or a customer's money. The screens aren't. They read the day's list when they open.
- Refunds decides whether money is owed. The payment itself is a command, because exactly one receiver must make it.
- There is no broker. At a few hundred messages a day, tables carry the channels, inside the transactions that exist already.
- **Two promises changed.** "The route is updated with the cancellation" became "shortly after it, even if a restart comes in between". "The refund is paid" became "paid, or marked as unknown and followed up". The owner agreed to both, and said how long "shortly" may be.

## Done when
- Every connection has a style and a reason, and the plain call was considered first.
- Every promise that changed is in a design entry, and the owner has agreed to it.
- Every item for the HLD or the SDD has an answer, or says "none" on purpose.
- Every fact about a provider is checked, or marked as open.

## Then open
- `cache/communication/which_one_fits_integrating_parts_of_a_system.md`: when the style of a connection is still open.
- `cache/contracts/which_one_fits_events_or_directed_requests.md`: when you hesitate between an event and a command.
- `cache/communication/event_driven_architecture.md`: when events become the main structure of the system.
- `cache/failure/resilience.md`: for what happens when a call or a provider fails, and for the outbox, idempotency keys and sagas.
- `cache/contracts/api_design.md`: for what a caller may count on, such as a safe retry.
- `cache/describing/state_machines.md`: for the states of a Process Manager.
- `subjects/work_in_the_background.md`: when the work only has to run later, inside one application.
