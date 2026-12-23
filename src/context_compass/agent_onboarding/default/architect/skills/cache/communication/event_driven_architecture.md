# Event-driven architecture: design version

Purpose
- Decide for each connection whether a reaction follows an event or a call, and design the events so that nothing gets lost, doubled or forgotten

Use it when
- Several parts react to the same decision, and the list of reactions grows
- A reaction fails after the decision was saved. Then the caller either reports a failure for something that worked, or hides the error
- Parts react to the same facts, but have to change, fail and catch up separately
- The owner, the setting or a design entry names event-driven
- You find events in the code, and no design says who reacts to them

## Don't use it when

- **A rule has to hold at the moment of the decision.** Keep it in the decision's own transaction. An event reports a decision. It can't protect it
- **Somebody waits for the result.** Use a call, or a command with a reply
- **The reactions are few and stable, and one small team changes both sides together.** A transaction with a few direct calls, or a table of jobs written in the same transaction, gives the same result with less to build and to learn
- **One known job has to happen later.** A work row and one worker are enough
- **A reader needs only the latest state, and the part that has it can bear the reads.** Let it ask. It is never further behind than one read, but it misses every change between two reads
- **The team can't handle silent failures yet.** Repeats, wrong order, old versions and watching for what didn't happen come with the first event

When `communication` is locked to event-driven, decisions and answers still go by call. That is how the style is done properly. Where an event fits badly, say so once, with the reason, and the owner decides.

## Ask first

Ask the owner about one decision at a time:

| Ask | What the answer decides |
| --- | --- |
| What has to be true the moment we say "done"? | That stays inside the decision. Only the rest can become a reaction |
| How late may each of the others be? What should people see while it is late, and when it failed? | The delay that the consumer has to keep, and the words on the screen. If no delay is acceptable, it isn't a reaction |
| If it never happened, who would notice, and what would it cost? | Whether it needs somebody who can see its state: a mediator, or a person with a list |
| What else may react to this later on? | Whether events pay. The cost comes first, and the gain comes with each new reaction |
| Which of this data may only some people see? Does it have to be recorded who looked at it? Must it be deletable? | What never travels in an event |
| When an outside service gives no answer, which is worse: twice, or not at all? | What happens when that service can't recognize a repeat and can't be asked |
| How long can a part be down and still have to catch up? | How long events are kept |

Ask yourself about each message: **would the producer be wrong, or have to do something, if nobody reacted?** If yes, it is a command. Name its receiver, and handle the answer.

When the owner asks for "event-driven" by name, find out which of the four choices below they mean. The name covers all four, and mixing them up causes much of the trouble with this style.

## What it costs

| What you get | What you pay for it |
| --- | --- |
| A new reaction doesn't change the part that decides | No program shows the whole flow. The list of events becomes required reading |
| The decision answers without waiting for the reactions | For a while, parts disagree. Screens and people have to be ready for that |
| One consumer can be down while the decision and the others go on | The channel is a new thing to depend on, and a consumer that stops raises no error |
| A stopped consumer catches up, as far back as events are kept | Every consumer has to cope with repeats, wrong order and old versions |
| Each consumer can be tested alone | The whole path from the decision to the effect is harder to test and to trace |
| Later reactions arrive faster | The first release is slower, because safe publishing and catching up have to be built first |

- It doesn't protect a rule, make delivery reliable by itself, or make a reaction happen sooner. Consumers still depend on the producer: on what its events mean
- It needs no broker (a product that receives events and passes them on) and no separate services. The small form is parts of one application, an outbox table for new events and a table that keeps them, all in one database
- Take a broker when the parts become separate services, several teams own the consumers, or the volume grows many times over

## How it shapes the parts

**Three roles**
- The **producer** makes a decision and publishes the fact. Nothing in it names a consumer
- The **channel** carries the events. Publish-subscribe hands each event to the current subscribers. An event log (event streaming) keeps the events, and each consumer reads on from its own position, so it can catch up and replay. Keep events when a missed one costs something. Read what a product promises about keeping and delivering. Its label doesn't tell you
- Each **consumer** has its own subscription, its own data, its own progress, and its own answer to failures

**Four separate choices.** Make each one on its own. None of them requires another.

| Choice | Option | Take it when | What it costs |
| --- | --- | --- | --- |
| What an event carries, for each consumer | **Event notification**: which record changed. The consumer asks for the rest | It has to act on what is true now, or the data is protected | The producer has to be up when the consumer asks. Without an answer, the consumer tries again later. It never guesses |
| | **Event-carried state transfer**: the data itself | It has to go on while the producer is slow or down, and an older copy does no harm | Copies to correct, and a contract that is harder to change |
| Who runs the flow, for each flow | **Broker topology** (choreography): each consumer reacts on its own | No outcome depends on all of them finishing | Nobody knows the state of the whole |
| | **Mediator topology** (orchestration): one part keeps the state of the process, sends commands, and handles errors and restarts | Steps in an order, money, or a failure that a person has to see | It knows every part that it commands, and it can become a bottleneck |
| Where the truth is | **Current state**: events are copies of decisions | The rules check what is true now, and you need little history | You have only the history that you keep on purpose |
| | **Event sourcing**: the events are the record, and state is worked out from them | Looking back at earlier states is routine, or a ledger needs every movement in order | Rules across many records get harder, old schema versions stay for good, and personal data is harder to delete |
| One model or two | **One model** for changing and reading | It serves both well | It gets complicated when the two need different shapes |
| | **CQRS**: a separate model for reading | Reads far outnumber writes, or one model has become too complicated for both | Two models to keep in step |

- One event can serve both kinds of consumer. One copies the data that it carries. The other takes it as a signal and asks
- **A copy can be shown. It never decides.** Only the part that owns the fact decides (it is the system of record). A copy may always be a little behind
- A model for reading can be written in the producer's own transaction. It is never behind, but the producer then serves the reader. Or events feed it. It is a little behind, and the reader can rebuild it
- Events that are deleted after some weeks are there to be passed on. They aren't the truth, even when an event log keeps them

**The key decides what stays in order.** Events with the same key stay in order for one consumer, as long as it handles them one by one. Everything else can come in any order. Choose the key by what has to stay in order, such as the history of one record. A wider key keeps more in order, and leaves less that can be done in parallel. No key gives you order between two producers. When work crosses keys, let the consumer ask the part that decides.

**A decision that needs an effect outside**, such as a payment while ordering, can't share a transaction with it. Design four steps:
1. Save the attempt with its own idempotency key: a value that stays the same on every try, so that the service can recognize a repeat. It isn't the key that decides the order
2. Call the outside service with that key
3. Save the decision and its event in one transaction, and check the rules again
4. Let a job settle every attempt that didn't finish. Without it, a crash leaves money taken, and nobody knows

**A mediator** needs its state in a table, a limit on attempts, and a state "needs attention" that a person sees on a list. A second trigger for the same process changes nothing. What it doesn't expect goes to "needs attention" and moves no money. When a later step fails, it runs a compensating step. That is a new action, not an undo.

## Rules

| # | Rule | Why |
| --- | --- | --- |
| 1 | An event reports a fact that has already happened. Exactly one part owns each kind of event and publishes it | Consumers can react to a fact, but they can't refuse it. One part answers for what it means |
| 2 | The producer is never wrong because of what a consumer does or doesn't do. If it would be, the message is a command | The producer doesn't know who reacts, or whether anybody does |
| 3 | A rule that must hold at the moment of a decision is enforced inside that decision, never by a consumer afterward | The consumer comes later. Until then, the broken state is real |
| 4 | An event is published if, and only if, the change it reports commits | Otherwise parts react to a change that never happened, or never hear of one that did |
| 5 | Every consumer is idempotent: a repeated event leaves the same result as one | A crash, a second sending and a replay all bring events back |
| 6 | Every consumer states the order it needs, and copes with any order that the channel doesn't promise | Order holds only among events with the same key, and only while a consumer handles them one by one and sets none aside |
| 7 | Every event carries its schema version. An incompatible change gets a new version, and the readers move before the writer, unless the writer keeps publishing the old version beside it | Producer and consumers never change at the same moment, and kept events are older than the code |
| 8 | Every event carries an identifier and a correlation identifier. Every consumer reports how late it is, and the outcome it is responsible for is measured | A consumer that stops raises no error, and one that has read everything can still fail at its real work. Adding this later is much harder |
| 9 | Each destination has its own subscription. Copies of one consumer share it. Different consumers never do | In a shared one, each event reaches only one of them |
| 10 | An event carries only what its consumers need. Data whose reads have to be limited or logged doesn't travel | Every subscriber and every place that keeps events gets a copy, and no copy records who reads it |
| 11 | Every process of several steps whose outcome matters has an owner who can see its state: a mediator, or a named person with a list | With reactions alone, nobody can say what is still open |
| 12 | The event catalog, the contracts and the subscription table match the code. A difference is settled by a decision, never by a quiet edit | They are the only place where the flow is written down |

These are free in each place: what an event carries, who runs a flow, which channel it is, whether the parts ship together, event sourcing and CQRS.

## Steps

1. List the decisions, and the part that owns each one
2. List what follows from each decision. Mark each consequence as *inside* or *later*, with the reason. Write the delay that the owner accepts for each *later*
3. Put the plain way beside it, unless the config locks the choice: direct calls, and a table of jobs. Keep events only for the connections where they win, and say what they win
4. Name one event for each fact that other parts react to, in the past tense. Commands, questions and an event for each changed field don't belong on the list
5. Choose for each consumer what the event carries. Take out what must not travel
6. Choose the topology for each flow. Give each process whose outcome matters an owner
7. Write the contract for each event, and a row for each consumer. The developer who builds a consumer may propose how it copes with repeats, order and old versions. An empty cell is an open question. Don't leave it to the code
8. Follow each flow through four failures, as far as what people see: the consumer is down, the same event comes twice, an older event comes last, an outside service takes the request and never answers
9. Look for events that could fail to appear. A job that never ran publishes nothing. Design a check that expects the event by a certain time
10. Write down the decision, and what would reverse it

When the code has events and no design, have a developer bring you the lists first:
- Collect the event types, where each one is published, and which handlers are registered for it
- Look for tables of outgoing events, handled identifiers and positions, for group names, and for schema files
- The code shows the four choices. Identifiers only, with calls back to the producer, is notification. Full records in the consumers' tables is state transfer. State that is rebuilt from events that are never deleted is event sourcing. One table with the state of a process and commands going out is a mediator
- Then ask the owner which of these flows was meant, and how late each may be

## What to write in the design

- **HLD:** the event catalog, the topology of each flow, what must never travel, and the decision with its price
- **SDD of a part, or the HLD when there is none:** the contracts of the events it owns, its rows in the subscription table, and the states of its mediator
- **Design entry:** the facts that the part owns, the facts it reacts to, what must stay true, how late it may be, and that it uses `communication/event_driven_architecture`. That isn't `contracts/event_driven`, which is about what an event means and promises. Say where the catalog, the contracts and the subscription table are, because the developer works from this entry. Write it for the producer and for each consumer, without the names of tables or classes

When only the part being changed has to be designed before code, that includes the rows of everybody who reacts to its events.

**Event catalog,** one row for each event: name, producer, what has happened, key, consumers.

**Contract,** one for each event:

| Part | What to write |
| --- | --- |
| Meaning | What has happened, and what the event doesn't say. "The delivery is canceled, and its place on the van is free. This doesn't say who gets the place" |
| Producer | The one part that publishes it |
| Envelope | Identifier, type, origin, time and schema version. CloudEvents is a common standard for these. Add a correlation identifier (shared by all messages of one piece of work) and the message that caused it |
| Payload | The fields and their types. For an event about one record, also the record version (its revision): the producer counts the changes to that record, so that a consumer can tell an older event from a newer one |
| Never in it | Protected data by name, and free text. When protected data changes, an event with only the identifier is enough |
| Key and order | Which events stay in order, and that nothing else does |
| Delivery | At least once: the same event can come twice |
| Kept for | How long, and what deletes it |
| Schema version | The current one, and which older ones can still be in the event log |

**Subscription table,** one row for each consumer: its events, its reaction, what it does with a repeat, the order it needs, what it does with an unknown schema version, how late it may be, and what people see when it is later than that.

**What is measured,** one line for each flow: the result that people would miss, the number at which somebody is told, who that is, and what they check first.

**The design changes before the code** for a new event or a new consumer, a new schema version or meaning, a new optional field that a consumer will rely on, a new delay, a change in what people see while something is late, another topology or another channel. It doesn't change when a consumer gets the protection that the design already asks for, or when a handler is rewritten with the same reaction. Write in each change which consumers rely on what, in which order the parts move, and which result will show that it worked. For example: "Nobody can book a delivery from the second depot until every reader has read the new version in production for a week, with nothing set aside."

**What usually reverses the choice:** one of the reasons for a broker comes true. Then expect repeats on the way into it, because sending an event and marking it as sent are two writes. Or the failures turn out too hard to trace. Then write the reader's table in the producer's transaction, and keep events only where outside services are involved.

## What to look for in a plan

| In the plan | The problem | Ask for |
| --- | --- | --- |
| The change is saved, and then the event is published | A crash in between loses the event. The other way around, it announces a change that never happened | The event saved in the same transaction |
| An event is called `SendReceipt` or `NotifyBilling`, or the producer checks what a consumer did | It is a command, and nobody handles the case that it isn't done | The fact behind it, or a command with a reply |
| A handler corrects or undoes another part's decision | The rule is enforced too late | The rule inside the decision |
| A handler adds or sends something, and the plan doesn't mention repeats | A doubled effect | A receipt (the identifier saved with the work), a version guard (only newer events count) or an idempotency key |
| "Exactly once" for a text or a payment | Only the outside service can promise that | What happens after a crash between the call and its record |
| An outside call before anything about it is saved | A crash leaves an effect that nobody recorded | The attempt saved first, and a job that settles open ones |
| A consumer decides from its own copy | The copy may be behind | A question to the part that decides |
| A new optional field, called compatible | Old readers can parse it and still be wrong | What each consumer does when it ignores the field |
| The writer goes first, and the old version stops | Readers fail, or set aside what they can't read | Readers, then the writer, then the new behavior |
| Several handlers pass events along, and the last one moves money | Nobody can say what is still open | An owner with a table of states |
| A handler that the subscription table doesn't list | The flow is no longer written down anywhere | A design change first |
| Tests that send each event once and in order | They skip every case that breaks | A repeat, a late older event, an unknown version, a crash |
| Success is "published" or "nothing waiting" | A consumer can read everything while its real work fails | The outcome: texts accepted, refunds made |

## Watch for

- A message that sounds like a fact and is a request. "I want to cancel" from a customer isn't an event. The event comes when the deciding part has accepted it
- Too many events: one for each changed field, or events that nobody reacts to. Too few: consumers have to dig through each payload to see whether it concerns them
- A law that requires a record of each access. Write that record inside the access. As an event, it could get lost and leave an access that nobody logged
- Free text in a payload. It can carry private data, and no check of field names finds it
- Order that today's channel happens to keep. Don't let a consumer depend on it, because a later channel may not
- A delay that is shorter than the channel allows. When consumers poll, the time between two polls is part of every delay
- A promise to keep events for 30 days. Some job has to delete them, and when it stops, nothing fails. Have it watched
- Things that look like this style: callbacks inside one program, a queue of tasks for workers (those are commands), and a copied database. A webhook does belong to it. It can repeat, come out of order and change its shape

## Example

A parcel service lets customers move or cancel a delivery. The part Deliveries owns the plan, and the rule that no van is loaded beyond its limit.

| What follows | Inside or later | Why |
| --- | --- | --- |
| No van is loaded beyond its limit | Inside | A later check would let an overloaded van exist for a while |
| The customer learns whether the new day is possible | Inside, as the reply | The customer is waiting |
| The recipient gets a text with the new day | Later, within 10 minutes | The text service is down at times, and that must not stop a change |
| The depot board shows the new load | Later, within 2 minutes | The depot can work with that, as long as the board says when it is behind |
| A canceled delivery is refunded | Later, with an owner | Money moves once, and somebody has to see it when it doesn't |

Two events come out of it, `DeliveryMoved` and `DeliveryCancelled`. The depot board also needs `DeliveryPlanned`, or its load would miss every delivery that nobody moves. Deliveries publishes all three, and the key is the delivery number. They carry the record version, the day, the time slot, the van and the weight. The phone number doesn't travel. Messages looks it up right before it sends, and that read is logged.

| Consumer | Events | Reaction | Repeats | Order it needs | Unknown schema version | May lag by | When it is later |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Depot board | All three | Keeps its own copy of each day's load | It stores the latest version of each delivery, so a repeat changes nothing | The latest for each delivery. It drops older ones | Set aside, and an alert | 2 minutes | The board says since when it may be out of date |
| Messages | `DeliveryMoved`, `DeliveryCancelled` | Plans one text for each change | A receipt for each event, and one idempotency key for each text | The latest for each delivery | Set aside, and an alert | 10 minutes | The front office gets a list of people to call |
| Refunds (mediator) | `DeliveryCancelled` | Sees each refund through | One process for each delivery. A repeat changes nothing | The steps of its own process | Set aside, and an alert | 1 hour | The bookkeeper sees it on the list of open refunds |

Refunds has four states: *requested*, *refunded* (the payment service confirmed), *done* (the customer was told) and *needs attention* (five failed tries, or anything unexpected). Every try uses the same key.

For Messages, the measure is texts that are due and not accepted. The front office is told when one is 10 minutes overdue. "Every event was read" would show nothing here, because Messages reads on while the text service is down.

No broker, no event sourcing. With the text as the only reaction, a work table and one worker would do. With the board alone, it could read today's plan from Deliveries every minute. Events win here because three reactions fail in their own ways, and more are coming.

## Done when

- Every consequence is marked as inside or later, and the owner agreed to each delay and to what people see meanwhile
- The design alone tells who reacts to each event, how late they may be, and what happens when they don't
- No event would be a command when you ask whether the producer needs a reaction
- No cell in the subscription table is empty
- Every process whose outcome matters has an owner, and a person sees what is stuck
- The plain way stands beside the choice for each connection, or the config locked the choice. What would reverse it is written down

## Then open

- `cache/communication/which_one_fits_integrating_parts_of_a_system.md` when a call, an event and shared data are all still possible
- `cache/contracts/event_driven.md` to work out what each event means and promises
- `cache/contracts/which_one_fits_events_or_directed_requests.md` when one message could be an event or a command
- `cache/processing/which_one_fits_processing_and_coordination.md` when a process needs an owner, and `cache/describing/state_machines.md` for its states
- `cache/failure/resilience.md` when an outside service is part of a decision or a reaction
- `cache/failure/integration.md` when messages cross to other systems and need channels, routing or translation
- `cache/storage/which_one_fits_history_or_current_state.md` when event sourcing is a real option, and `cache/storage/which_one_fits_separate_reads_and_writes.md` when CQRS is
- `cache/describing/decision_records.md` to record the choice
