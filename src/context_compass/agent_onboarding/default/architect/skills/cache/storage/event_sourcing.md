# Event sourcing: design version

Purpose
- Helps you decide which parts keep their history as the record of truth, and design them so that the history stays complete, readable, and deletable where it has to be.

Use it when
- People keep asking how things stood at a past moment, and a missing answer costs money or loses a dispute.
- The data is a list of movements that add up, such as money, stock, points or entitlements.
- An audit, a regulation or a dispute needs a complete history, even after someone repaired data by hand.
- A balance and its movements disagree, and a nightly job reconciles them.
- The third history table or the third "as of" report appears for the same records.
- Code asks again and again what a status was before, to spot corrections that the model can't express.
- Code without a design stores events, and you have to find out what they decide.

## Don't use it when

- The questions are about now, and sometimes about who changed what. A **strict audit log** answers those: one shared function writes the change and its audit row in one transaction, and a test fails every path that goes around it. This is the plain way, and event sourcing has to beat it at its best.
- Nobody can name a real question that the strict audit log leaves open. "We may need the history later" isn't one. Still build the log from the first release. History that nobody recorded can't be recovered, and a well-kept log can become events later.
- The records are edited in place, such as profiles and settings, or their shape changes often.
- Much of the data is personal and can't stay out of the events, and it has to be deleted everywhere, perhaps within hours.
- Ordinary commands have to change many streams together.
- The goal is speed or scale. Event sourcing isn't a performance technique.
- The people who will build and run it have no time to learn it.

Decide for each part. One ledger that needs it is no reason to store the whole system as events.

**When a strict audit log isn't enough.** At least one of these has to matter to the owner, with a real case:

1. How did many records look together at a past moment? The log has to rebuild every row, and it can do that only if each change was logged in full.
2. Can we answer a question that nobody thought of at the start? The log can only if it happened to record what the question needs. A new view over all events can, for the whole past.
3. Is the history complete? The test doesn't see a hand-run fix, a bulk import or a new script that writes to the table. In an event-sourced part, a change that skips the events changes nothing.

Two questions sound like reasons and aren't: "Who changed this, from what to what?" and "How did this one record look on Monday?" The log answers both. It can even show what a statement said and what it should have said, if it stores when each change took effect and when it was recorded, and keeps corrections as new rows.

Some needs have a smaller answer:

| Need | Smaller way |
| --- | --- |
| Tell other parts about a change | An outbox (messages that are stored with the change and sent later), written from current-state tables |
| Recover from a bad release | Backups, point-in-time recovery and the audit log |
| Keep a money balance right | A table of movements that only grows, beside the balance and checked against it |

## Ask first

| Ask the owner | What the answer settles |
| --- | --- |
| When did someone last need to know how things were, and couldn't find out? Who asked? How often does it happen? | Whether there is a need at all |
| The balance and the movements disagree. Which one do you believe? | Whether the movements can be the record of truth |
| What may never happen, not even for a second? What do you have to look at to prevent it? | The streams |
| How often do two people change the same thing at the same moment? | How big a stream can be |
| You find out a month later that a report was wrong. Do you need the old report, the corrected one, or both? | The two clocks, and whether to keep the report itself |
| Which facts are about a person? What has to be deleted, and when? Who can say that for sure? | The deletion plan. You don't decide what a law accepts. Write down who did |
| What happens outside because of this: a payment, an email, a delivery? What does it cost when it happens twice, or never? Until when is a late one still worth sending? | The outbox, and how careful each effect has to be |
| Who decides about money that was paid by mistake? Who looks at a payment that nobody can confirm? | Names for the cases that code can't settle |
| Does old data come in from another system? Should anything be sent because of it? | The import |
| Who will rebuild a view, restore a backup, and ask the provider what was paid? | Whether the part can be run |

## What it costs

- **A changed event takes two releases.** First the code that reads both forms, then the code that writes the new one. A table takes one migration. This is the everyday price.
- **Old reading code stays** for as long as the old events do. And the events stay for as long as someone may ask. Archive them, and their answers go too.
- **Repairs are safer and slower.** A wrong value needs a correction event, a broken view needs a rebuild, and an event that can't be read needs new code.
- **Work grows with the history.** Every load replays a stream, and every fix of a view replays everything.
- **Every view and every snapshot is one more copy** that personal data has to be deleted from.
- **A busy stream makes its writers retry.**
- **A restore takes more checks:** every stream for gaps, every view against the store, and open outside work against the provider.
- **Everyone who works on the part has to learn it.** The first delivery is slower.
- **Leaving is a migration,** once other code relies on the views.

What you get for it: a history that can't fall out of step with the state, answers to questions that nobody had thought of, views that can always be repaired, and tests that are plain lists of events.

## How it shapes the parts

**The words.** A **command** asks for a change and can be refused. An **event** is a fact that was accepted, named in the past tense. A **stream** holds the ordered events of one thing whose rules are checked together, often called an aggregate. **Decide** takes the state and a command, checks the rules, and returns events or a refusal. **Evolve** takes the state and one event, and returns the next state. A **replay** runs evolve over the events in order. A **projection** is a view that is built from events. A **snapshot** is a saved state that makes a replay shorter. An **upcaster** reads an old event in today's form. A **request key**, or idempotency key, marks one request and all its retries.

**What the part promises**
- It changes only through commands. Admin screens, spreadsheet imports and repair scripts use them too.
- Its history is complete for what it accepted, and for nothing else. Refused commands, and who read what, need a log of their own.
- Nobody else reads its events or its views. Other parts get separate events that were designed for them, sent through the outbox, or a view whose shape is a promise. Otherwise every change inside breaks someone outside.
- Each view says how far behind it is. A view that may never be behind is written in the same transaction as the events. A slow or broken view then slows or stops the commands too.

**Drawing the streams**

The store protects one stream at a time. So write down the rule that must never break, list the events that it takes to check it, and put them all in one stream. Take the smallest stream that can check the whole rule. An example: a parcel service has the rule "no driver and no van is on two trips at the same time".

| Stream | Can it check the rule? | What it costs |
| --- | --- | --- |
| One for each trip | No. Two trips with the same van don't see each other | Hardly any conflicts, but the rule needs another guard |
| One for each driver and day | Half of it. The van can be in another driver's stream | Few conflicts. The vans need another guard |
| One for each depot and day | Yes, as long as a trip stays within one depot and one day | All changes for that day meet in one stream and conflict more often |
| One for the whole company | Yes | Everything conflicts with everything, and the stream never stops growing |

When no stream of a sensible size can hold the whole rule, name one of these guards in the design:

| Guard | Works when | Its price |
| --- | --- | --- |
| A bigger stream | Writers seldom meet | More conflicts and retries |
| A claim table with a unique key, such as van and hour, written in the same transaction as the events | Both are in one database | Part of the rule lives outside the events. If the claims are built from the events, repair them from the events before they guard anything again |
| An append to two streams in one transaction, each at its own version | One fact belongs to both, such as a transfer, and both are in one database | It conflicts when either stream moves |
| A check afterward, with a follow-up decision | The owner accepts the break for a stated time | Someone can meet the break first, such as two drivers at one van |

Version numbers say nothing about which of two streams came first. When a design needs one order for everything, the store has to give each event a global position, and the design has to say what that position guarantees.

For a stream that lives for years, take one stream for each period, if no rule needs the events of two periods. Or close it with a closing event, and open the next one with a balance that names the stream and version it came from. Do this when loading has become measurably slow, or when the rule itself belongs to a period.

**Designing the events**
- Name the business fact, not the change to a row: `CardRedeemed`, not `CardUpdated` or `StatusChanged`. A row change can't tell a correction from a normal step.
- Name a correction for what it is, with its reason and who approved it.
- Store what the decision used: the price, the rate, the cutoff, the answer from outside. Otherwise a replay next year uses next year's price list.
- Store only what this part can vouch for. "We owe this refund" is our decision. "The refund was paid" needs the provider's word. Make them two events.
- Leave out what the rules of the stream don't need.
- When the fact itself changes, add a new event type. Never give an old name a new meaning.

**Two clocks.** The **occurrence time** is when something happened or takes effect. The **recording time** is when the store accepted it. Store both when news can arrive late. Then each of these questions has its answer, and both answers are right:

| Question | Answer |
| --- | --- |
| What did the statement of 1 April say? What did we know then? | **As known then:** only events that were recorded by 1 April |
| What do we now know about March? | **As now understood:** every event recorded so far, selected by its occurrence time |

Say for each report which of the two it is. When a report has to be reproduced exactly, keep the report itself, or keep the code that made it so that it can still run. A rebuild with today's code answers a different question.

A report over many streams takes both sides of a transfer or neither. That needs one consistent read of the store, or a global position that follows the order of the commits.

**The border with a current-state part.** Messages cross it through the outbox, and neither side reads the other's tables.
- A message can come twice. Its ID is the request key of the command that it causes, so the second one changes nothing.
- A message can come late. It carries the time when the thing happened, and a cutoff is compared with that time. Otherwise a slow queue punishes a customer who was in time.
- A message can come too early. When a later one only makes sense after an earlier one, deliver them in the order they were written, one at a time. One that can't be delivered then holds up the rest. One that was refused doesn't. It goes on a list that a person looks at.
- Money can come when the thing is gone. Let the part that owns the thing record an attempt first, with the thing's identity. Completing the attempt and closing it are both one conditional change, allowed only while the attempt is open. So a late payment gives the thing or an amount owed back, never both. A job closes attempts that took too long, asks the provider about payments without an answer, and settles the ones that were paid.

**Personal data.** Decide how it gets deleted before the first event is stored. Afterward only a rewrite of the store can fix it.

| Way | Use it when | Its limit |
| --- | --- | --- |
| Keep it out. Events carry a neutral identifier, and the details live in a table that can be deleted | Always first | The identifier must mean nothing by itself, so never an email address or a card number. Next to a name in an export or a backup, it still points at the person |
| Seal it with a key for each person, and destroy the key to forget them (crypto-shredding) | The personal detail is part of the fact | Lose the keys, and everyone is forgotten. A backup of the keys still holds the destroyed ones. What was unsealed and copied stays readable |
| Rewrite the store without it | It's the last resort, and the design says who approves it | A full migration each time, and the promise that events never change is gone |

Then write down:
- Every copy, with its own way to delete: views, snapshots, outbox rows, providers' logs, backups, your own logs and exports.
- What happens to the record of who read what. It isn't deleted with the person by default, because it shows that the access was proper. Whoever answers the legal question decides.
- That a restore repeats the deletions made since the backup.
- What a replay still shows after a deletion: what happened, but no longer to whom or why.

**After a restore.** A restore brings back your records, never the provider's. The design says that:
1. Each stream is checked from version 1 for gaps. A view that is ahead of the store has seen events that are lost, so it gets rebuilt.
2. Outside work that was open at the backup counts as possibly done, because its marks may be gone. Work that was decided later has no row at all, so the provider's records are checked for the whole gap.
3. The workers wait until that is settled. The owner can let cheap messages, such as reminders, go sooner.
4. Nobody turns a snapshot or a view into events. Lost facts come back from independent records, as new events with the time they happened, entered by someone who may do that.

## Rules

The developer's version has the same rules under the same numbers, with the code and the reasons.

| Rule | What you settle |
| --- | --- |
| 1. **The events are the record of truth. Every other copy of this part's state can be deleted and rebuilt from them.** | Which copies there are. One that can't be rebuilt has become a second record of truth |
| 2. **Events are appended, never edited or deleted. A mistake gets a correction event. The only exceptions are the ones that the design names.** | Each exception, such as a rewrite to remove personal data, and who approves it |
| 3. **Rules are checked when a command is decided, never when events are replayed.** | The rules, as conditions on commands. Old streams may break a new rule, and they still have to load |
| 4. **Replaying the same events always gives the same state. Everything that the replay needs is in the events.** | What each event stores at the moment of the decision |
| 5. **Every rule that must never break is checked inside one stream, or by a guard across streams that the design names.** | The stream for each rule, or the guard. For a check afterward, the delay that the owner accepts |
| 6. **Every append names the version that it was decided on, and the store refuses a stale one.** | What people see after a conflict: a business answer, never "conflict". Also whether a caller sends the version its screen showed. That is only right when the choice depended on the whole screen |
| 7. **Every command that can be repeated carries a request key, tied to what it asked for, and stored in the same transaction as its events.** | Where each key comes from, whether a refusal is remembered, and how long keys are kept: at least as long as any caller may retry |
| 8. **Outside effects come only from outbox rows that were written with the decision. Replaying sends nothing.** | The effects, and until when a late one is still sent. "With the decision" means in its transaction. If the store can't do that, the design names a work scanner: a process that reads new events once and records the work |
| 9. **Every claim of "exactly once" names its boundary.** | The five points of the statement below |
| 10. **Every view says how far it has got, and every snapshot proves what it holds.** | How far behind each view may be. No snapshot before a load is measurably slow |
| 11. **Every schema that is still in the store can be read. An unknown one is set aside and reported, never guessed.** | The fact that makes each upcaster true, such as "before the web shop, every sale was at a till". When an old field could mean two things, someone decides with the records of that time |
| 12. **Personal data has a deletion plan for every copy before the first event is stored.** | The plan, and who answered the legal question |

## Steps

**To design it**
1. Collect the questions about the past, with who asks them and how often. Try the strict audit log on each one.
2. Take the smallest part whose questions are still open. Show the owner both ways for it, with what each one costs. Everything else stays in current-state tables.
3. Write down the rules that must never break, and draw the streams around them.
4. List the events in the words of the business, and the commands with the conditions for accepting them.
5. For each command, settle what happens when it comes twice. For each outside effect, settle what happens when the answer is lost.
6. Settle the deletion plan.
7. Name the views, and the clock that each report uses.
8. Plan the import, the first change of an event, and a restore. Imported events say that they were imported. Nothing is sent because of them, unless the design says for which ones.
9. Write what would reverse the decision, and check it once a year.
10. Agree on the result with the owner.

**To change it,** go through the same things in this order: the event list, the commands and their rules, the upcasters, the two releases, the views to rebuild, the tests. A new event form usually touches all of them.

**To take it out** when nobody questions the past any more:
1. Choose the table that will decide. It's usually the view that most code reads.
2. Write that view in the same transaction as each append, so that it's never behind.
3. Switch the writers to the table, with an audit row in the same transaction. From here on, the table decides.
4. Keep the events as a read-only archive, with the code that reads them, for as long as the history has to be kept.
5. Remove the views, snapshots and replay jobs that nobody reads.
6. Keep the outbox. Outside effects still need it.

**When code comes without a design,** ask one thing. If every current-state table were deleted, could it be rebuilt from the events? If not, the events are an outbox, an audit log, published copies or activity data, and the tables are the record of truth. Signs that the answer may be yes: a table with stream, version, type and data, and a unique key on the first two. Functions named apply, evolve or replay. Types named in the past tense. Jobs that rebuild views.

## What to write in the design

**In the HLD:** which parts are event-sourced and which aren't, the questions about the past, why the strict audit log isn't enough, and what would reverse the decision.

**In the SDD of the part:**

| Section | What it says |
| --- | --- |
| Streams | What each one is about, the rule it protects, when it ends, and any guard across streams |
| Event list | For each event: its name, what it means, its data, its schema number. The list is part of the design. A change that adds an event or a schema without it isn't finished |
| Commands | Who sends it, when it's accepted, which events it appends, where its request key comes from |
| Outside effects | The exactly-once statement, who settles an unknown result, and who may approve getting money back |
| Views and reports | The question each one answers, how far behind it may be, and which clock it uses |
| Changing an event | The schema numbers, the fact behind each upcaster, and the two releases |
| Personal data | What is in the events, how each copy is deleted, what a replay still shows, and who answered the legal question |
| Restore and import | What is checked, what is held back, and who asks the provider. What old data comes in, and what is sent because of it |
| Proof | What the tests have to show: two writers at once, a repeat, a lost answer, a late message, a report after a correction, a restore |

**In the design entry:** only what must stay true, such as:

```text
Gift-card ledger (event-sourced)
- Every balance and every view of this part can be rebuilt from its events.
- A card never goes below zero. The card's own stream checks it.
- A payout counts as paid only after the provider has confirmed it.
- No event holds a name, an address or a gift message.
- Rebuilding a view sends nothing.
```

Name event sourcing there. The project manager copies it to the design ticket, and that opens the versions of the other roles. The entry's line "Details" says where the event list and the other sections are, because the developer builds from them.

**An exactly-once statement** names five things: the effect and its key, where a repeat is caught, for how long, what a repeat has to match, and how the work gets finished. For example:

> Each payout has one key. Our table holds one row for each key, and the provider makes one payment for each key. The provider remembers a key for 24 hours, and a repeat has to have the same amount and account. The row stays open until the provider confirms the payment or a person closes it. After 24 hours, we ask the provider about the key before we try again.

Choose what the key names. When something may happen only once for good, such as the one refund of a deposit, name that thing. A second decision then meets the same key. When each decision has its own effect, such as a reminder, name the decision.

Take the hours from the provider's contract. Until then, the statement is a draft. When a provider keeps no keys and can't look one up, nothing on your side makes a payment happen exactly once. Then the design doesn't retry an unknown result. It goes on a list, and the owner names who looks at it.

## What to look for in a plan

| Look at | Send it back when |
| --- | --- |
| The stream for each command | A rule needs events from a second stream, and the design names no guard. Or the version is compared in code, and the store doesn't refuse it |
| Where the rules are | Evolve gets a rule, a clock or a lookup |
| Repeats | A retry makes a new key. Or a refusal is reported without looking up the key again, so a caller can be told "no" about its own success |
| Outside effects | A provider is called in the command itself, or by code that reads events. Or a message ID is made from the content |
| Payments | The plan doesn't say what happens when the answer is lost. Or it doesn't save the attempt before the call. Or it withdraws work that may already have been sent |
| A new or changed event | It isn't in the event list, one release both reads and writes the new form, or a rollback would meet events that it can't read |
| Views | A rebuild replaces the live view while people read it, or nothing tests the rebuild |
| Snapshots | There is one, and no measurement |
| New fields | A personal detail that the deletion plan doesn't cover |
| Scripts and tools | Anything that writes to the event table or to a view directly |

These can vary without breaking the pattern, so they are no reason to send a plan back: which product stores the events, whether a view is written with the events or later (within the delay that you promised), and whether a broker carries the messages.

When a developer proves that a stream is too busy, or that it can't hold the whole rule, go back to the guards and choose another one. The rule stays.

## Watch for

- You hear "history" or "audit", and event sourcing feels like the answer, because it's the pattern that goes with those words. Try the strict audit log on the real questions first.
- It comes as a package with CQRS and a message broker. Each is its own decision. One table of events in an ordinary database is enough, and nothing about it has to be asynchronous. Trouble with asynchronous messages can end up being blamed on event sourcing.
- An event such as `CustomerForgotten` in the deletion plan. It only tells readers to stop showing the data.
- Two rebuilds that agree, taken as proof. They show that the code agrees with itself, not that everything was recorded. Gaps show up when you compare with independent records.
- A refund that "the system undoes". No event takes back money. It takes a new outside action, with its own key, its own confirmation, and someone who approves it. The mistake stays in the history.
- A provider's contract that changed after the statement was written.

## Example

A shop sells gift cards. Orders and stock are questions about now, so they stay in current-state tables with a strict audit log. The cards are money that the shop owes. The accountant asks every month what all cards together were worth on a past date, and support rebuilds old balances by hand. New questions keep coming. So the card ledger becomes event-sourced, and nothing else does.

- **Streams.** One for each card, because "a card never goes below zero" needs only that card's events. Moving money to another card appends to both streams in one transaction.
- **Events.** `CardIssued` stores the amount and the end date, so a new policy doesn't touch old cards. `CardRedeemed` stores the amount and the order. `RedemptionReversed` stores the reason and who approved it. `PayoutDue` is the shop's decision. `PayoutConfirmed` waits for the provider.
- **Kept out.** The buyer's name, the email address and the gift message. They live in a table that can be deleted.
- **Two clocks.** On 6 April the shop finds out that a payment on 30 March was taken from a card twice. The correction is recorded on 6 April and takes effect on 30 March. The March statement as sent still shows the lower total. March as now understood shows the right one.
- **Would be reversed when** gift cards end, or a year passes and nobody asks the ledger anything that an audit log couldn't answer.

## Done when

- The owner has named real questions about the past, and the design says why the strict audit log can't answer them.
- Every rule that must never break has one stream or a named guard.
- Every event has a business name, a meaning, its data and a schema number.
- Every outside effect says what happens when it comes twice and when its answer is lost.
- Every report names its clock.
- Every copy of personal data has a way to be deleted, and the legal question has an answer from someone who may give it.
- The restore has steps, and a named person who carries them out.
- The design says what would reverse it.
- The design entry names event sourcing.

## Then open

- `cache/storage/which_one_fits_history_or_current_state.md` - first, when the choice is still open
- `cache/storage/enterprise.md` - for the parts that keep current state
- `cache/storage/cqrs.md` - for the views. An event-sourced part almost always needs its own
- `cache/domain/domain_driven.md` - when the rules are rich. Aggregates make natural streams, and domain events give the names
- `cache/storage/functional_core.md` - to keep decide and evolve free of storage, clocks and providers
- `cache/failure/integration.md` - for messages across the border
- `cache/failure/resilience.md` - for a provider that fails or is slow
- `cache/data/schema_evolution.md` - for the ordinary tables beside the events, or a move back to current state. It doesn't cover changed events
- `cache/communication/event_driven_architecture.md` - when other parts have to hear about changes. That is a separate choice
- `subjects/record_a_decision.md` - to write down the choice and its reversal
