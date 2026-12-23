# CQRS: design version

Purpose
- Decide which parts get one model for changes and separate ones for reading, and how old each answer may be, so that a plan can be checked against it.

Use it when
- The rules and the screens need different shapes of the same data, and a change to one keeps forcing a change to the other.
- Some readers may not see everything, such as a public page beside a staff list.
- Code that only reads repeats part of a rule, such as checking for overlaps again to work out what is free.
- One object has grown a version for each screen, code picks fields by who is asking, or lists load whole objects to show a few fields.
- Measurements show that reads slow down changes, even with an index and a narrower query.
- Somebody proposes a stored list, a search store or a read replica. For a cache, open `cache/storage/stored_answers.md`.
- The owner names CQRS, or a part already has it and you have to check it, change it or take it out.

## Don't use it when

CQRS (Command Query Responsibility Segregation) uses one model to decide changes, and one or more others to answer questions. The plain way is one model that does both. It is enough for most systems: few rules, and screens that show what people edit.

A sign from "Use it when" is weak on its own. Several together are strong. Something that a reader may not see is the exception: one such screen is enough.

| What you see | Do this first |
| --- | --- |
| One slow query | An index, or a narrower query with only the fields it needs |
| One screen needs its own shape | One function or view that builds it from the same tables. That is CQRS in its cheapest form, and it needs nothing else |
| Reads load the main database, and a small delay is fine | A read replica, or a cache with a short expiry (`cache/storage/stored_answers.md`). A replica is not a read model: it copies the tables as they are |
| One class mixes questions and changes | Separate the methods. A question changes nothing, and a change reports only its own outcome. That costs almost nothing, and makes a later split easier |
| A screen needs data from several parts | One query that joins them, inside one program |
| More screens are expected | Wait for the third screen that needs its own shape, or the first one with a privacy need |
| Reading and changing have the same shape, such as a list of branches | One model, even when the part beside it uses CQRS |

CQRS doesn't need a second database, a message broker or event sourcing. Each of those is its own decision, with its own reason.

## Ask first

| Ask the owner | What the answer points to |
| --- | --- |
| "Who looks at this, and what does each of them need to see?" | The same things: one model. Different things: a read model for each group |
| "Is there something that some of them may not see? Does every look have to be logged?" | A read model that doesn't hold it at all, and an access log on those that do |
| "Which of your rules have to hold at every moment?" | The write model checks those when it makes the change. Never offer a delay on them |
| "How old may this answer be before it does harm?" Ask it for each screen | "It has to be right": the read model stays on the same tables. "A minute is fine": a copy is allowed, but it still needs a reason |
| "When something becomes free and the list doesn't show it yet, what does that cost you?" | Nobody gets an error when that happens, so it is easy to forget. When it costs something, the limit is tight, even if no wrong change is possible |
| "What should people see when the answer is older than that? Who gets it working again?" | The fallback, and who is responsible. No copy without both |
| "Did anybody measure that reading slows down changes? What did an index or a narrower query do?" | No measurement, no copy, unless a firm requirement asks for one (see Rules) |
| "When a price or a term has changed since somebody looked, what should happen?" | Ask them to confirm the new one. If the old one is honored for a while, it gets its own record with an end time, and the write model checks that |
| "Does anything else write this data: an import, a spreadsheet, an admin screen, a script?" | It goes through commands, or this part stays out of CQRS |
| "Do apps read this that can't all be updated on one day?" | Then that read model is a published contract. Add fields, and remove none until the old versions are gone |

When the owner asks for CQRS by name, find out which design they mean: where the read models live, when they are updated, whether the write side stores the current state or a history of events, and which parts use it.

## What it costs

Two decisions hide in the word. Take them apart.

- **Separate models** is about who is responsible for what. It is cheap, and it brings most of the benefit.
- **A stored copy, or a second store,** is about load, availability and isolation. That is where the cost and the risk are.

| Where a read model lives | How current | What it buys | What it costs |
| --- | --- | --- | --- |
| **One model** (not CQRS): screens use the write model's own objects | Current | The least code, and the fastest to deliver | Rules and screens pull at one model. Every screen sees everything |
| **Same tables**: it has its own shape, computed from the write side's tables when somebody asks | Current | Rules and screens change apart. A page can't leak what its read model doesn't hold. A new question is only a new query | Two shapes to keep in step. Reads and changes share the database, and a heavy query runs every time |
| **Same transaction**: a stored table that each command updates together with its change | Current | The answer is ready, without a delay | Every command does more. A fault in the read table can refuse a change that the rules allow |
| **After the commit**: a stored table in the same database, updated a moment later or rebuilt on a schedule | Behind | Heavy reads stop slowing down changes | A delay to explain, failures to handle, rebuilds to run |
| **Second store**: another database, a search index or a cache, updated after the commit | Behind | Reads no longer touch the write database. They can use another kind of store, such as full-text search | Everything in the row above, and a second system to run, secure, back up, pay for and include in the access logs |

- Most of the cost is in the copy, not in the second model. A process keeps the copy up to date, and it can crash, skip, repeat or misread.
- A copy brings lasting work: watching delays, rebuilds and repairs. Tell the project manager before you choose one.
- A stored read model only answers from what it holds. A new question needs a change to the code that fills it and a rebuild, or a query back to the write side.
- It is hard to take out again, because screens come to depend on it.
- One database doesn't make an answer current by itself. A read that began before the commit, a connection that reuses an older snapshot, and a read from a replica can all return old rows.

## How it shapes the parts

The **write side** is the commands, the write model and its tables. The **read side** is the queries and the read models.

| Part | What it is | What it promises |
| --- | --- | --- |
| **Command** | A request to change something, named after what the sender wants, such as `BookDoor` | It names the thing that it changes. It can be refused |
| **Write model** | The model that decides. It holds what the rules need, and nothing for screens | Every rule holds whenever a change is committed |
| **Outcome** | What a command reports about itself | Done, with an identity, or refused, with a reason |
| **Read model** | Data in the shape of one kind of question, for one group of readers | Only what they may see, and no older than agreed |
| **Projection** | How a read model is derived from the write side's data. It runs when somebody asks, or stores its result ahead of time | It can make the read model again at any time |
| **Recorded change** (an outbox row) | What the write side saves together with a change, for whatever has to act after the commit | It is never lost. It can arrive twice |

**Dependencies**

- The write side never depends on the read side.
- The read side may read the write side's tables. It never uses the rules or the objects behind them, and it never changes those tables.
- No read model uses another one's shape.
- There is one exception. When a read model is updated in the same transaction, the command calls its projection.

**Reactions to a change**, such as an offer to the next in line, or a text message

- The recorded change starts a reaction, or the clock does. A read model that can be behind never does.
- A reaction decides nothing. It sends a command, and the write model checks again. For that reason it may use a read model to choose what to propose.
- It can see the same change twice. Its command names the change that it reacts to, and the write model accepts one result for each.
- Messages to people leave from the recorded change, never from the command itself. When the message provider is down, the messages wait and the changes go on.

**What goes with it.** Each one is a separate decision.

| With | How they meet |
| --- | --- |
| Event sourcing | It needs read models in practice, because a history is awkward to query. CQRS doesn't need event sourcing. An outbox is not a history: the tables stay the truth, and delivered rows can be deleted |
| Domain-driven design | Aggregates (things that change as one unit, so that their rules hold at every commit) make a natural write model. Read models sit outside them, and can combine several |
| Hexagonal architecture | Commands and queries are the ports that the outside calls. Each store sits behind a port too, so a read model can move without a change to the rules |
| Vertical slices | Each command and each query becomes a slice. Separate models are a further step |
| Event-driven parts | Events that carry their data can feed a read model in another part. Its answers lag |
| Modules or services | Each one owns its write model. A read model over several of them is a common reason for a copy that lags |

**What it clashes with**

- Tools that change tables directly: generated admin screens, spreadsheet imports, repair scripts. Send them through commands, or keep them out of this part.
- "Every answer has to be current", together with a copy that is updated after the commit. Both can't hold. Move that read model back to the same tables or the same transaction, or let the owner relax it for that one read model.
- A cache in front of a read model that already lags. The delays add up, and the promise covers the whole way to the reader.
- One class for each table, used everywhere. It pulls the read side back onto the write model.

## Rules

**For the design**

- **Start with read models on the same tables.** Move one of them further when a measurement or a firm requirement takes it there. Choose for each read model, never once for the whole system.
- **The owner sets how old each answer may be.** Write it down for every read model, "current" included. When somebody proposes a copy later, the design shows which promise changes, and the owner has to agree first.
- **A second store needs a measurement first, and so does any copy that can lag.** It shows that reads slow down changes, after an index and a narrower query. Only a firm requirement can take its place, such as a kind of search that the database doesn't have, or public data that has to be kept physically apart from sensitive data. The team also has to be able to run it: the rebuilds, the alerts and the repairs.
- **Requirements come before preferences.** A design that breaks a rule, shows something to the wrong people or misses a promise is out, however cheap it is. From the rest, take the one that costs least, is ready soonest, adds least work and leaves most room for new questions. Don't add up scores.

**For the code.** The developer has these rules in the same words, with the reason for each.

Always:

1. **Every change to business data goes through a command.** Imports, admin screens and repair scripts too. In the design: they are on the list of commands.
2. **The write model decides from its own data, checked inside the transaction that makes the change. It never asks a read model.** In the design: a list is advice. No rule may start with "if the list shows it".
3. **A query changes no business data.** It may write to an access log, and nothing else. In the design: holding something while a person looks at it is a command of its own.
4. **Each read model has one shape for one group of readers, and holds nothing that they may not see.** In the design: privacy comes from the shape, not only from a check in front of it.
5. **Each read model says how old its answer may be.**
6. **A command reports the outcome of its own action: done, with an identity, or refused, with a reason.** It returns no query results.
7. **A command that changes an existing thing names it by its identity, and is refused when that thing is no longer in the state it needs.** In the design: a message that people can answer carries that identity, so that a late reply can't hit something else.
8. **A retry keeps its request key.** The same key with the same request gets the original outcome, if that request was accepted. The same key with a different request is refused. In the design: the sender chooses the key, and one key leads to at most one result. A refused request that comes again is decided again, unless the design says that refusals are saved too.

When people act on terms that can change, such as a price:

9. **The command carries the terms that the person agreed to, and the write model checks them when it commits.** In the design: "The fee is now 25. Please confirm." Whoever has already booked keeps the terms that they agreed to, so those are saved with the booking.

When something has to happen after a change:

10. **Whatever has to happen after a change is recorded in the same transaction as the change.**

When a read model is stored:

11. **Only its projection writes a stored read model, and it can be rebuilt from the write side's data at any time.** In the design: say what it is rebuilt from.

When it is updated after the commit. A position is a number that grows with every committed change. The projector is the process that applies the recorded changes, and the checkpoint is the last position that it has applied.

12. **A read model that can lag says how far behind it is, by the position it includes and not by a clock.**
13. **A failed read is never an empty result.** The last good version stays in use, with its honest position.
14. **The checkpoint is saved in the same transaction as the data.**
15. **A change that was already applied is skipped, and a missing change stops the projector.** The checkpoint never moves past a change that was not applied.
16. **A rebuild reads the data and its position at one moment, and never replaces newer data with older data.**

## Steps

1. List the commands from what people do. The owner confirms that somebody really asks for each one.
2. Write down the rules that each command protects, and which of them have to hold at every moment.
3. List the questions, one group of readers at a time: what they need to see, and what they may not.
4. Give each group a read model with only that in it. Where reading and changing turn out to have the same shape, stay with one model.
5. Put every read model on the same tables.
6. Get the owner's promise for each one: how old, what people see past that, and who restores it.
7. Write down what has to act after a commit: messages, reactions, stored read models.
8. Write the decision, with what would reverse it.

**When one read model has to move further,** because of a measurement or a firm requirement:

1. When the answer may not lag at all, only "same transaction" is left, and every command does more. Otherwise compare two kinds of copy. A **scheduled rebuild** makes the whole read model again from a snapshot, which is the data as it stood at one moment. It needs no recorded changes and no order between them, only a position that every command raises. So it is the cheaper one. A **projector** applies each recorded change in order. It is faster, and it costs more.
2. Add up the **lag budget**, the longest time that a change can take to reach a reader. For a scheduled rebuild, that is almost one whole period, plus the build, plus the switch. Each failed run adds a period, and a cache adds its expiry. For a projector, measure the delay under load.
3. Count the age from the moment when the data was read, not from when the copy was ready. The page says "as of" with that first moment. It is proof only because the position was read with it.
4. Set the budget against the promise. A copy that misses it is out.
5. When nothing is left, go back to the owner: relax the promise, or pay for enough capacity to stay on the same tables.

**When its reason has gone,** because the load is handled in another way, or the read models have come to look like the write model:

1. Build the new way to read beside the old one, with the same shape and the same access rules.
2. Compare both answers for the same positions. Include empty results, and times when the copy was behind.
3. Check the promise, and a realistic load at the busiest hour.
4. Move the readers in groups. Watch the errors, and how long changes take.
5. Stop the old one when nobody reads it anymore. Keep its data and logs for as long as the retention rules ask.

Three things stay: the request keys, because a retry can still arrive the next day; the shapes that kept private data off a page; and the "as of" and "unavailable" answers that older clients rely on. Commands and their outcomes don't change.

**When a part already has CQRS and several things are wrong,** fix them in this order: commands that decide from a read model or from an earlier count, failed reads and lost messages that make read models silently wrong, data shown to the wrong people, missing promises and positions, and last the places where CQRS adds nothing.

## What to write in the design

| What | Where |
| --- | --- |
| Why this part uses CQRS, what it costs, which parts keep one model, and what would reverse it | HLD |
| Every command: who sends it, what it checks, what it can report | SDD |
| Every read model: its fields, and where it lives | SDD |
| What is recorded with each change, and who reads it | SDD |
| What the tests have to prove, with a load check on realistic data | SDD |
| The rules that hold at every commit | Design entry |
| For every read model: who may see it, how old it may be, and how to rebuild it | Design entry |
| That the write side never depends on the read side | Design entry |

- Name CQRS in the design entry. The project manager copies it to the design ticket, and that opens the versions of the other roles. The entry's line "Details" says where the commands and the read models are, because the developer builds from them.
- Write the reversal both ways. Further: "searches slow down bookings at the busiest hour, after an index and a narrower query". Back: "the read models stay as simple as the write model".
- A promise for a copy has four parts: the limit in normal running, the limit past which the page changes, what it does then, and who restores it. The two limits can be the same.
- The design engineer compares the code with the entry, so write each line so that a break can be seen.

An entry on the same tables:

> **Free times.** Anyone may see it. It holds no carrier, no driver and no phone number. It is current: a new search sees every committed booking and cancellation. Nothing is stored, so there is nothing to rebuild.

The same one as a copy:

> **Free times.** Anyone may see it. It holds no carrier, no driver and no phone number. In normal running, a booking or a cancellation shows within 2 minutes. When it is further behind, the page says so, and reads the free times of the one door that the carrier chose from the bookings. The team on call restores it. It is rebuilt from the opening hours and the bookings, read at one moment.

**When the design changes later,** go through all of it: commands, rules, read models, promises, recorded changes, tests, the decision. Write "unchanged" where that is so. A change to one command often touches every read model that shows the same data, and this is how none is forgotten.

## What to look for in a plan

- **Where does each command get the data that it decides from?** "If it is in the list of free times, book it" is wrong, even when that list is current today.
- **What refuses two requests at the same instant?** A key or a constraint in the database is the last guard. "Count the rows, then insert" lets both through.
- **Does it add a table, a cache, a replica or a store that the design doesn't have?** Then an answer can get older than promised. Stop it until the owner agrees.
- **Does a read model get a new field?** Check who may see it.
- **What happens when an input can't be read?** "Go on with an empty list" offers everything that is taken, and the job reports success. No other fault here does more damage.
- **Are the position and the data saved together, and read together for a rebuild?** In two steps, a change gets lost or repeated.
- **What can the sender hear?** Done, refused with a reason, or not decided yet. A timeout is none of these: the outcome is unknown.
- **Which test shows it?** Look for two requests at once on the real database engine, a change that arrives twice, an input that fails, and a check for fields that a reader may not see.

CQRS itself leaves these open, so object only when the plan differs from the design: one database or several, an update in the transaction or after it, state or events on the write side, messages or none, the number of read models.

**When the developer pushes back**

- "The query is slow" is not enough for a copy. Ask for the numbers, with an index and with a narrower query.
- "The read models look just like the write model" is a good reason to go back to one model.
- "The promise can't be kept" goes to the owner, with the lag budget. Don't relax it yourself.
- "The list was wrong, so let the command look at the list too" is never right. The list gets repaired.

## Watch for

- **The quiet failure.** When a list shows what is gone, somebody gets a refusal and complains. When it hides what has become free, nobody sees an error, and people go elsewhere. A design that only counts refusals never finds this.
- **"Nothing gets booked twice, so the search is fine."** The write side can be right all day while the search breaks its promise. The promise decides.
- **A rule that became "eventually" true.** A rule that always has to hold, checked against a copy, is how two people get the same thing.
- **"A command returns nothing."** Taken strictly, it makes callers ask first and act afterward. Two of them ask, both hear "free", and both act. Let the command check, change and report.
- **CQRS everywhere.** Agents write commands and queries quickly, so nothing slows this down. Name the parts that keep one model.
- **CQRS in name only.** There are folders for commands and queries, and the same objects behind both. The test is whether the read side has its own shape that the rules never depend on. One model can be the right answer. Then don't call it CQRS.
- **A clock time as proof.** "Updated at 8:30" can be a rebuild that started at 8:30 and read older data.
- **A fallback for everybody.** Those reads moved away because they were too heavy. Keep the fallback narrow: one item and one day, limited in rate, and commands go first.
- **"None" instead of "can't answer".** When the read store is down, the page says so. Commands go on, because they never needed it.
- **A button that is switched off because the list says "full".** Then a few seconds of delay lose a booking. The list is advice, and the command decides.
- **A half-finished import.** Read models can't repair it. The import runs again as a command, and then the copies are rebuilt.

## Example

A parcel depot lets carriers book a loading door.

**The first design.** A door can't be booked twice for the same time. Carriers look for free times, and may not see who holds the others. The gate needs today's list, with drivers and phone numbers. The manager wants a monthly count of late arrivals. The rules and the three readers need different shapes, and one reader may not see everything. So there is one write model, with three read models on the same tables. The owner wants all three current. The list of depots keeps one model, because people edit just what they see.

**A year later.** Searches slow down bookings on Monday mornings. That has been measured, also with an index and a narrower query. The owner adds a requirement: bookings stay fast at the busiest hour. Their promise for the search is that a freed door shows within 2 minutes in normal running.

| Where the search lives | Bookings stay fast | Within 2 minutes | Within 10 seconds |
| --- | --- | --- | --- |
| Same tables | No, as measured | Yes | Yes |
| Rebuilt every minute, with 8 seconds to build and 2 to switch | Yes | Yes, at most about 70 seconds | No |
| A projector | Yes | Yes | Only if the measured delay stays within it |

With 2 minutes, both copies are left, and the rebuild is cheaper. Take it. After one failed run it can be about 130 seconds behind, so the page says that and uses its fallback. With 10 seconds, the rebuild is out, and its price no longer matters. When the load problem goes away, the same tables win again. The gate's list never moves, because people act on it at the door.

## Done when

- Every part that uses CQRS has a reason in the design, and the parts that keep one model are named.
- Every command has its rules and its outcomes.
- Every read model says who may see it, how old it may be, and how to rebuild it.
- The owner has agreed to every promise, "current" included. Each one that can lag has a fallback, and somebody who restores it.
- No rule that always has to hold rests on a read model.
- Every copy has a measurement or a firm requirement behind it. Each one that can lag has a lag budget that fits its promise.
- The design says what would reverse the decision, in both directions.

## Then open

- `cache/storage/which_one_fits_separate_reads_and_writes.md`: you aren't sure that the split is worth it
- `cache/storage/event_sourcing.md`: somebody wants the write side to keep a history
- `cache/domain/domain_driven.md`: the rules interact, and the write model needs aggregates
- `cache/dependencies/hexagonal.md`: a read model may have to move to another store later
- `cache/communication/event_driven_architecture.md`: a read model gets its data from other parts
- `subjects/rules_that_must_never_break.md`: to sort the rules that the write model protects
- `subjects/what_happens_when_it_fails.md`: a copy or a message provider can fail
- `subjects/record_a_decision.md`: to write the decision and what would reverse it
