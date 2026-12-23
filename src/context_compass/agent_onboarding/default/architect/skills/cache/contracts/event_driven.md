# Event-driven design: design version

Purpose
- Decide which facts the parts announce, who owns each fact, and who answers for work that takes several parts.

Use it when
- Several parts react to the same fact, each for its own reasons, and more reactions are coming.
- A slow or failing part, such as an outside provider, must not hold up the main work.
- Every new reaction means another edit to the part that makes the change.
- A system publishes events, and nobody can say what happens after one of them.
- The owner or the config names event-driven design, EventStorming or Event Modeling.

## Don't use it when
- Several changes must be true together at every moment. One transaction is a stronger promise than any event.
- One small team owns a short, stable flow. The plain way is one function: check, save, save a row for any later work, commit. It reads from top to bottom, and an error goes straight back to the caller.
- The only goal is to get slow work off the caller's path. That saved row, and a job that works through the rows, already does it.
- The sender needs an answer now. That's a query or a command.
- Nobody on the project can look after handlers that survive repeats, and contracts that have versions.

Choose it for one interaction at a time, never for a whole system. Most real designs mix: commands and queries for decisions and answers, events for reactions, and one coordinator where somebody owes a result. If the project has locked this method, commands and queries still belong to it, so not everything becomes an event. When it fits badly, say so once, with the reason. The owner decides.

## Ask first
"Event-driven" covers five separate choices. Two people who use the word can mean different things, so settle each choice by itself.

| Choice | The options | Settle it |
| --- | --- | --- |
| What an event carries | A key and little else (notification), or the data that consumers need (carried state) | For each consumer |
| Where it goes | It stays inside its own part (domain event), or it goes to other parts after the commit (integration event) | For each event |
| Who coordinates | Each part reacts on its own (choreography), or one part directs the others (orchestration) | For each process with several steps |
| What the stored record is | The current state, with events about it, or the events themselves (event sourcing) | As a decision of its own. This method works without event sourcing |
| What delivers it | A function call, a queue, a log or a broker | Last. A broker can't decide what an event means |

Then ask the owner, in the words of the business.

| Ask | What the answer decides |
| --- | --- |
| When this happens, who has to know, and may each of them find out a moment later? | "A moment later is fine" allows an event. "It has to be true at the same moment" keeps it in the same transaction |
| Who can say no to this? | That part handles the command and checks the rule |
| Does this part owe somebody a result, or only an accurate fact? | For a result, send a command and wait for the reply. For a fact, publish an event |
| Will more reactions be added, and by whom? | If there won't be any, the plain way may be enough |
| Do people mean different things by this word? | Two facts get two names. "Confirmed" by the shop isn't "confirmed" by the customer |
| If this was recorded by mistake, what happens? | A correcting event, such as "Return withdrawn" |
| When this changes, will anyone want to know what it was before? | An update overwrites the old value. If someone needs it, a consumer can keep every fact as a history. That isn't event sourcing |
| If this fails, does somebody have to act? | If so, the failure is an event too, such as "Notice failed" |
| Does anyone need to ask "where is this case now?" | If so, one part has to hold the state of the whole process |
| Which of these details are protected? | They stay out of the event |
| If we can't tell whether a message went out, which is worse: twice, or not at all? | The rule for that outside effect. Only the owner can choose it |

## What it costs
- **Nobody can read the flow in one place.** You pay with a catalog of events, and someone has to keep it true.
- **Parts are a moment behind.** Every consumer (a part that receives the event) has to cope with old data, and the owner has to accept that.
- **Repeats, wrong order and old versions never go away.** They are permanent work.
- **Failures show up far from their cause.** Finding them takes tracing.
- **Many parts can see an event,** even parts that it isn't meant for.
- **The start is slower.** Saved events, delivery, records of handled events and version changes come before the first gain. Later reactions can be quicker to add.

In return, new reactions don't touch working code. A slow provider can't hold up the core. Side effects get a name. The facts form a history that overwritten rows would lose.

## How it shapes the parts
**Each part takes commands, answers queries and announces events.**

| | Command | Event | Query |
| --- | --- | --- | --- |
| It says | "Cancel the order" | "Order canceled" | "Is this in stock?" |
| Who decides | The part that handles it. It may refuse | The part that owns the fact already has | Nobody. Nothing changes |
| Handled by | One part, once | Any number of parts, or none | One part |
| What the sender knows afterward | Only that it asked, until the reply comes | That the fact is recorded and announced. Nothing about what others did with it | What was true at that moment. Only a command decides |

To tell a command from an event, ask whether anybody can still refuse it. A customer texts "cancel it": that's a command. The customer texts "got it, thanks": that's a fact.

A command carries an identity that the sender picks before the first try and keeps on every resend. The receiver can then recognize a resend, and a sender that lost the reply has something to ask about.

A refusal is a reply to the sender. It's an event only if the business wants to know that fact for its own sake, such as how often an item was sold out.

**The owner of a fact is the part with the authority to make it true.** Behind it stands a person or a role. The screen where somebody types it in doesn't own it.

**Decide for each consumer what the event carries.** Carried state lets a consumer go on working while the owner is down, and it costs copies. An event with only keys leaves the data in one place, and costs a query each time. Then sort each value:

| The value is... | So... |
| --- | --- |
| Part of what the owner decided, such as the ship date | It goes in the event. A later edit elsewhere must not change it |
| Current data that another part owns, such as a phone number | The consumer reads it from that owner at the moment of use |
| Part of the fact, but protected | It stays out. The event names the order, and the consumer reads the value from the owner, which keeps it as it was decided |
| A difference, such as "one day later" | Send the new value instead (a snapshot). A consumer that missed the event before can't apply a difference |
| Something that the change set free, such as the old delivery window | Name it in the event. A consumer can then use it without knowing the earlier state |

**An event needs three kinds of identity, each in its own field.**

| The question | What answers it |
| --- | --- |
| Is this the same message again? | The event's `source` and `id` together |
| Is this the same business fact, maybe in another version? Which of two facts is newer? | The subject, such as the order, and its revision |
| Which piece of work does this belong to? | The correlation ID, shared by all the commands and events of that work |

A revision is the owner's counter for one subject. It goes up by one with every change that the owner accepts. Another part can record facts about the same subject, such as "Ship date confirmed by the customer". That fact carries the revision that it refers to, and doesn't move the counter. If the order changes afterward, the confirmation is visibly about the older revision. Nobody has to work out what came last. If that other part records several facts and their order matters, it counts them in a sequence of its own.

**Say which clock each time field uses.** The moment when the fact became true isn't the business time that it's about. A notice that's due a day before the ship date is wrong if it counts from the other one.

**Decide when each reaction runs.** Can the business live with a moment when the change is saved and the reaction hasn't happened? If it can, the reaction follows the commit. If it can't, the reaction belongs in the same transaction. That means the same database, and usually the same part. A rule is never a reaction. It's checked before the event exists.

**Decide who coordinates each process with several steps.**

| Each part reacts on its own (choreography) when | One part directs the others (orchestration) when |
| --- | --- |
| The reactions don't depend on each other | All steps must succeed, or the finished ones must be undone |
| The owner of the event owes an accurate fact and nothing more | Somebody owes a result, and must know when it's there |
| A failed reaction can be tried again by itself | A failure or a silence needs a decision about the whole case |
| New reactions should come without changing anyone | The order of the steps is a policy that people read and change |
| Nobody asks where a case stands | People need to see the state of each case |

The two combine. One part directs the steps that somebody owes. When they're done, the owner records an ordinary event, and independent reactions follow it. A coordinator only puts the steps in order. Each part still checks its own rules on the commands that it receives.

## Rules
The coding version has the same rules under the same numbers.

1. **An event is a fact.** Name it in the past tense, in the words of the business. Never edit it once it's published. Correct it with a new event that names the one it corrects. Why: consumers have already acted on it.
2. **Every event has one owner: the part with the authority to make it true.** Only the owner publishes it. Why: two publishers of one fact end up disagreeing about it.
3. **A rule is checked where the command is handled, before the event exists.** Why: nobody can refuse an event. A consumer that sees the clash afterward can only report it.
4. **A part that owes a result sends a command and waits for a reply that names the same piece of work.** A part that owes only an accurate fact publishes an event. Why: an event that was published, or even delivered, doesn't show that anyone kept a promise.
5. **An event that goes to other parts is saved in the same transaction as its change, and sent only after the commit.** Why: two separate writes lose facts or invent them.
6. **Every consumer that reacts after the commit copes with events that come twice, late or in the wrong order.** Why: delivery repeats, and errors change the order.
7. **A published field never changes its meaning.** A new optional field is fine, as long as the contract says what a missing value means. To remove a field, make it optional or change its meaning, publish a new type. It goes out beside the old one until no consumer reads the old one. Or the consumers move first, and then it can replace the old one at once. The design says which. Why: consumers change at different times, and stored events are read long afterward.
8. **Every event that goes to other parts has a contract, and the catalog lists every consumer.** Why: nothing else shows what sets off what.
9. **Protected data stays out of events that go to other parts.** Such an event carries only the fields that its contract names. Why: assume that every part can see every event.
10. **Every process with several steps has a recorded decision: whether one part coordinates it, who holds the state, and what happens on failure and on silence.** Why: otherwise nobody owns a stuck case.
11. **Silence means unknown, not failed.** Ask what happened to that request before you send it again or undo anything. If the receiver recognizes repeats, you may send it again under the same identity instead. Why: a lost reply and a failed action look the same to the sender.

These can vary without leaving the method: what delivers the events, the envelope, event sourcing or not, how you found the events, how much an event carries, who coordinates, and the language.

## Steps
1. List the changes that set off other work. For each one, choose between a request and an event, and write down why.
2. Have the people who do the work tell one case from beginning to end, with the ways it can go differently.
3. Keep only the facts, in the past tense. Set aside questions ("looked for a size"), requests ("wants to cancel"), steps on a screen and changes to a table.
4. Put the facts in order, and write out every branch.
5. Name the owner of each fact, and the moment when it becomes true.
6. Decide what each fact carries, who reacts, and how.
7. Give each open question to a person who can answer it. Policy questions go to the owner, not to whoever wrote the timeline.
8. Trace every field that a person gets to see back to the fact or the owner that it comes from. A field that comes from nowhere is a gap. Closing it is a design decision: a new event, or a read from the owner at the moment of use.
9. Specify each command: given these facts, when this command comes, then this event or this refusal. Specify each view: given these facts, then it shows this. "Given" lists facts. It doesn't mean that the events have to be stored.
10. Decide who coordinates each process with several steps.
11. Choose the delivery last. Inside one application, events saved in the one database and a loop for each consumer are enough. Separate programs with separate teams can earn more than that.

When the owner names a method for finding events, do it properly:

| Method | What it's for | What has to be in it |
| --- | --- | --- |
| EventStorming | A domain that isn't understood yet, or that people disagree about | The people who do the work. Events first, then their order. Every question and conflict marked on the spot (a hotspot), and given to someone who can answer it. Then commands, policies ("whenever this happens, do that") and read models (the information that a decision needs). An event that marks a change of phase (a pivotal event) hints at a boundary. The result is a candidate, not a specification |
| Event Modeling | Specifying what to build, once the domain is understood | Events in order, with sketches of the screens above them. A lane for each kind of user, and one for each owner of events. Four patterns connect them: command (from a screen to an event), view (from events to a screen), translation (outside information becomes a local event) and automation (waiting work leads to an outside request, and the reply becomes a local event). Every command and every view has its own specification. The completeness check traces every field from where it starts to where it's shown |

They can follow each other. The first finds the questions, and the second specifies the answers. Neither one needs stored events. Do it again when the business changes.

## What to write in the design
- **In the HLD:** the choice for each interaction with its reason, the catalog, and the decision about each process with several steps.
- **In the SDD of a part:** the contracts of the events that it owns, and the specifications of its commands and views.
- **In the design entry of a part:** the events that it owns and when each becomes true, the commands that it accepts and why it refuses one, the events that it reacts to, how late it may be, and what it promises. Say where the catalog and the contracts are, because the developer and the design engineer work from the design entry. Name this method there. The project manager copies it to the design ticket, and that opens the versions of the other roles.

The catalog has one row for each event: its meaning, the moment when it becomes true, its owner, its fields, and each consumer with what it does. A search is a query, so it has no row. The log of who saw protected data has none either. It's a security record, not a fact that others react to.

An event that goes to other parts also needs a contract. A schema is only one part of that:

| Part of the contract | Example: "Order placed", version 1 |
| --- | --- |
| Owner and meaning | Orders. It accepted the order, and the items are set aside from `time` on |
| `type` | `com.example.shop.order.placed.v1`. The version of the data is in the type |
| `source` and `id` | `/shop/orders`, and one `id` for each event that Orders saves. A resend keeps its `id` |
| Subject and revision | `order/` and the order number. The revision is 1 |
| `time` | When Orders committed it, in UTC |
| Data | `order_id`, `revision`, `customer_id`, `items`, `ship_on` (a date in the shop's time zone), `placed_by` (customer or clerk) |
| Never in it | Name, address, phone number, email, payment details |
| Delivery and order | After the commit and at least once, so it can come twice. The revision orders the facts about one order. Nothing orders the facts about different orders |
| Consumers | Packing, Notices, Sales report |
| How it may change | A new optional field keeps the type. Any other change to a field gets a new type |

`id`, `source`, `type`, `subject` and `time` are the names from CloudEvents, a common envelope (the data about the event itself). Its `specversion` is the version of the envelope, not of your data.

Write a handling rule for each consumer: what counts as a repeat, what it does with an older revision, what it keeps after a removal, and for how long.

When a published event has to change, write down what changes and why, every consumer that it touches, the options that you turned down, what it does to protected data, the order in which the consumers move, and the new specifications. A change that isn't just a new optional field is a parallel change, in one of two orders. Publish both versions (expand), move the consumers (migrate), then stop the old version (contract). One fact comes twice in the meantime. Or move the consumers first. Then the new version can replace the old one at once. Say which of the two the change takes. Agree on all of it before the code changes.

## What to look for in a plan
- The rule is checked in the command's handler, in the same transaction as the change.
- The event is saved in that transaction. A publish call before the commit breaks rule 5. So does one after the commit without a saved record.
- Each new consumer has its handling rule. "It skips duplicates" isn't enough. The plan names the key, says what happens to an older revision, and keeps a marker when something is removed.
- Each new event and each new consumer comes with its row in the catalog.
- A change to an event is either a new optional field or a new type, and the plan says which. For a new type, it says who moves when, and when the old type stops. A consumer that reads both types knows a fact by its subject and revision, not by the `id`.
- The payload is built from the fields in the contract, not from the whole record.
- No part waits for one particular event. If it does, it owes a result and needs a command.
- Each outside call has an identity of its own, and an answer for "no reply".
- The tests deliver repeats, wrong order, and an event that the consumer can't handle. They check what a person would see, not which messages went out.
- The alarm watches the promise, such as "orders due and not shipped". A healthy queue doesn't show that anyone was served.

## Watch for
- **A wish in the past tense.** "Refund requested", and then a wait for "Refund issued". The name hides who owes the refund. Send a command.
- **A consumer that says no.** "Order rejected" after "Order placed". Move the check to the command.
- **A question made of two events.** "Price requested" and "Price provided", with a timeout between them. Use a query.
- **"Order updated".** A new ship date, a changed item and a canceled line are different facts, and different consumers care about each.
- **Names from the screen or the database,** such as "Submit pressed" or "Row inserted".
- **Events that are too fine or too coarse.** One for every changed field floods the consumers. One for everything makes each of them dig through the data.
- **A chain that nobody can explain.** If "what happens after a cancellation?" means searching the code, write the chain down. If somebody owes its result, give it a coordinator.
- **A coordinator that does everyone's job.** It starts to decide things that are another part's rules.
- **A timeline taken for the design.** What people said in one session still needs owners and decisions. If every question on it came from the technical side, the people who do the work weren't heard.
- **A broker taken for the design.** Commands over a queue are still requests. Look at what the messages mean, not at what carries them.
- **A table of events taken for event sourcing.** It can be a list of events to send, a history for people, or the stored record. Ask which one is authoritative before anyone changes it.

When you work out what an existing system promises, a sign isn't proof:

| You find | It doesn't show |
| --- | --- |
| Names in the past tense, such as `OrderPlaced` | That the events go out only after the commit |
| A table of events to send, and a loop that sends them | That the consumers cope with the repeats that it makes |
| A table of handled events | That an older event can't undo a newer one |
| Event types with versions | That no field quietly got a new meaning |
| Correlation IDs in the logs | That somebody owns a stuck case |

## Example
A shop has one small team and one database. Orders accepts orders and sets the items aside.

| Interaction | Choice | Why |
| --- | --- | --- |
| Place, change or cancel an order | A command and its reply. The stock rule is checked in the same transaction | The customer needs an answer now, and the last item can't be sold twice |
| What Packing, Notices and Sales report do with it | Events, and each part reacts on its own | They don't depend on each other, the text provider is slow, and more reactions are planned |
| The stock shown on the page | A query | Asking changes nothing |
| An order that's paid in advance | One process in Orders directs the steps | An order without its payment is wrong, and so is a payment without its order |
| What delivers the events | Events saved in the shop's database, and a loop for each consumer | One team, one database, a small budget |

The decision for the prepaid order:
- **Steps:** hold the item, ask for the payment, confirm the order. "Order placed" is recorded only at the end.
- **The hold is refused:** tell the customer. No payment was asked for, so there's nothing to undo.
- **The payment fails:** release the hold.
- **No reply by the deadline:** ask the provider about that payment request. If it can't say, keep the hold and hand the case to a person.
- **Canceled in time:** refund. The refund is a request of its own, with its own identity.

With one developer and only one follow-up, a saved row and a scheduled job would do as well. With several shops and a messaging service that has its own team, events between separate programs would earn more of their cost.

## Done when
- Every interaction that sets off other work has a choice and a reason.
- Every event has a meaning, an owner, a moment, its fields and its consumers.
- Every rule sits with a command.
- Every field that a person sees traces back to a fact or an owner.
- Every process with several steps has an answer for failure and for silence.
- The owner has agreed how late each reaction may be, and which risk to take where a repeat can't be made safe.
- Every open question has a name beside it.

## Then open
- `cache/contracts/which_one_fits_events_or_directed_requests.md` - when the choice between an event and a request is still open
- `cache/communication/event_driven_architecture.md` - when producers, channels and consumers will run as separate programs
- `cache/contracts/contract_first.md` - when both sides will be built from an agreed event contract
- `cache/domain/domain_driven.md` - when the words and the boundaries are the hard part
- `cache/storage/event_sourcing.md` - when someone wants the events to be the stored record
- `cache/storage/cqrs.md` - when views get their own read models
- `cache/failure/integration.md` - when messages cross between applications
- `cache/describing/design_models_and_patches.md` - when a published event has to change
