# Data modeling: design version

Purpose
- Settle which facts a system keeps, what identifies each thing, how things relate and which rules always hold, before the tables of the first screen settle it by accident.

Use it when
- Several programs, jobs or reports use the same facts, and a wrong or lost fact does real harm.
- The complaint is a broken data rule: something is booked twice, two values both claim to be current, or one word means three things.
- The data outlives the code, or has to be kept for years.
- The data is protected, or somebody will ask who saw or changed it.
- Changes are coming that alter what identifies a thing, how many there may be, or what a word means.
- The design entry or the design ticket names data modeling, or the `data` setting locks it.

## Don't use it when
- One program owns the data, and the data is small, short-lived and unregulated. Let the tables follow the code. Still declare the keys, the references and the few rules that matter.
- The work is a short-lived import, or a few stable facts with one owner and few rules. A keyed schema and a short, checked operation do the same job.
- Nobody who knows what the facts mean has time to answer. Keep a short record with open questions. A model that only looks finished gets trusted.
- The difficulty is a slow read, or a file whose groups and order don't match the result. Open `cache/data/which_one_fits_designing_around_data.md`.

A `data` setting that locks data modeling comes before this list. Then use it, say once, with the reason, where it fits badly, and let the owner decide.

Take the smallest depth that covers the need:

| Depth | Enough when | What gets written |
| --- | --- | --- |
| The tables follow the code | One program owns the data, and mistakes can be repaired by hand | Keys, references and the few rules, in the schema and the tests |
| A short record of facts and rules | Several operations share a few stable facts | One page: the things, what identifies each, the rules, who owns each meaning |
| A full model | Several programs share the facts, the data is protected or audited, rules span several records, or known changes alter a key, a bound (how many there may be) or a meaning | Everything under "What to write in the design" |
| History for single facts | Somebody will ask what was true then, or what the system believed then | A time policy for each fact. Most stay "current only" |

## Ask first

To decide whether to model, and how deeply:

| Ask the owner | What the answer changes |
| --- | --- |
| How many programs, teams or reports will use these facts, now and in two years? | One: the tables can follow the code. Several: write the model down |
| How long must the data be kept, and who audits it? | Years, or an audit: a full model, a time policy and an access log. Weeks: keep it light |
| Which broken rule would do real harm? Is it about two records that clash, a stretch of time, or the past? | Keys can't hold those rules. Settle them first, because they decide which facts have to live together |
| Which changes do you already expect? | A second site or a new kind of thing often alters a key or a bound. Write it down as what reopens the decision. Don't build it yet |
| Who can say what each word means, and how much of their time do we get? | Little: a short record, and a name beside each open question |
| What would it cost to add the model once the data has grown? | Much: model now. Little, because it can be repaired by hand: wait |

While you model, about each thing and each fact:

| Ask | What the answer changes |
| --- | --- |
| What is still the same one after it moves, changes or is corrected? | People follow it: an identity that the change doesn't touch. Nobody does: the key that the list needs is enough |
| Can it ever have two? Can it have none? Give me an example that's allowed and one that isn't | The maximum and the minimum. "Not now, but later" is a coming change. Write it down |
| Is every combination allowed, or only some? | Every: store the pairs. Some: the three-way fact stays whole |
| When the price or the rule changes, what happens to what was already agreed? | It stays: the value belongs to the agreement. It changes too: compute it |
| Will anybody ask what was true then? Or why the system did what it did? | The first needs valid time. The second needs recorded time. Neither: current only |
| Who is right when two places disagree? | That one is the authority. The other holds a copy, or nothing |
| What does it mean when this is empty? | One meaning. Two meanings are two facts |
| What happens today when this rule is broken, and who notices? | How strictly it has to hold, and what a check should look for |
| Who may see this? (`cache/access/roles_and_rights.md`) | Protected facts get a home of their own, and every access is logged |

## What it costs
- The cost comes first: the owner's time and a slower first release. The benefit comes with the second program and the first change of meaning.
- The model needs upkeep. A stale model is worse than none, because people trust it.
- Reads need joins. A deliberate copy wins the speed back, and then the copy needs a guard or a refresh.
- History makes every query and every reference harder. One simple join can grow to 25 lines of SQL.
- A permission that has been used can't be deleted, because kept records point at it. Withdrawing it becomes a fact of its own, such as a date.
- What it doesn't buy: a fully normalized model still accepts two bookings that overlap. Normal forms cover one kind of rule only.

## How it shapes the parts
- Give each fact to one part. That part stores it and decides when it changes. The others ask for it, or keep a copy with a source, a refresh and an owner.
- Keep the facts that one rule compares in the same part. The rule needs one protected write: a check at the commit that every writer goes through, whether it's a screen, an import or a job. Split the facts, and no constraint sees both sides.
- One model doesn't need one database. It can be spread over several stores, each owned by one part. A reference to another part's thing is then an identifier, and no database checks it.
- When one shared database becomes the place where all parts meet, every change to it gets harder. The method doesn't ask for that.
- An import is a writer like any other. It checks its delivery first, and then goes live through the same protected write as everybody else.
- Day lists, free places and reports are computed. They can be thrown away and rebuilt, and they never decide a write.
- Events that a part publishes are facts with times. A view that another part builds from them is a copy, with a source, a refresh and an owner.
- What a part promises: its identities, its bounds, its rules, what stays fixed and how old a copy may get. How it stores them isn't a promise. Storage may change speed, cost and access, but never what a fact means.

## Rules
The developer works with the same rules, in the same words and under the same numbers.

1. **Say what one of each thing stands for before you list its facts.** Is a "delivery" one parcel, one trip or one try? When two answers fit, you have two things.
2. **Each fact has one home and one authority. A second copy needs a guard, or a source, a refresh and an owner.** The home is the one place that stores it. The authority is the person or the system whose word counts. A guard is a declared reference that keeps a copy equal to its original. When another system is the authority, link to it by its identifier. Don't copy its data for convenience.
3. **A key comes from a rule that holds at every moment, never from the rows you have today.** Write the rule beside the key. Without a rule it isn't a key.
4. **A generated key adds an identity. It doesn't replace the natural one. Where a natural key exists, declare both.** Which of them is the primary key is the developer's choice.
5. **When people follow a thing through a change, its identity can't depend on what changes.** A parcel that moves to another trip is still the same parcel.
6. **Decide each end of a relationship on its own, with a minimum and a maximum.** Together these are its bounds. "One-to-many" only names the maximums, and the minimums often matter most. Write (0, 1), (1, 1), (0, n) or (1, n) at both ends. When a maximum depends on another fact, such as a capacity, write "n" and put the bound in the rule list.
7. **Keep a three-way fact whole when only some combinations are allowed. Store the pairs when every combination is allowed.** Only the owner can say which it is.
8. **Bring the logical model to third normal form at least. Go on to Boyce-Codd normal form, unless the split leaves a rule that no key can hold. Then stay in third normal form and guard the copy.** Third normal form: every column is a fact about the key, the whole key and nothing but the key. Boyce-Codd: whatever determines another column is itself a key. Judge this on the logical model, before anybody thinks about a product. A physical table that carries a deliberate copy is an exception. Record it with its reason and its guard.
9. **Every rule names what enforces it and what checks it. Use a declared constraint wherever one can say the rule.** Overlaps, values in two tables that must fit, "at least one", "at most N" and rules about the past are out of reach for ordinary keys. Say for each how strictly it has to hold.
10. **A check in code holds only when no other writer can change what it read before it commits. A transaction alone doesn't promise that.** So name every writer of those facts in the design.
11. **Compute what can be computed. Store it only when a measured read misses its target, or when a constraint needs the value in the same row.** Generated isn't computed. A trip made from the timetable is a thing of its own once a parcel is planned on it or somebody changes it.
12. **Every fact has a time policy: current only, valid time, recorded time, or both. Keep history only where somebody will ask about the past.** Valid time is when a fact is true in the world. Recorded time, also called transaction time, is when the system held it. "Which price applied in May?" needs the first. "Why did we accept this?" needs the second.
13. **When a later change must not reach back, store the value with what happened, and never recompute it.** It looks like a copy and isn't one. Normal forms can't decide this. The owner can.
14. **A reference to something with history names the version that it means.** Decide as well what happens to whatever points at a version that gets corrected: who is told, and who moves it.
15. **A period includes its start and excludes its end.** One trip can end at 10:00 and the next one start at 10:00. On the day that a price changes, exactly one price applies.
16. **An empty value has one written meaning.** Never both "we don't know" and "doesn't apply".
17. **A new kind of thing, a new copy of a fact, or a changed relationship, bound, key, meaning, rule or time policy is a design change. Agree on it before the schema changes.** An index, a view, or a constraint for a rule that is already written is ordinary work.
18. **Fill existing rows only with what was already true. Hold what can't be matched, and compare by key, not by count.** What the old data never recorded stays empty, and the design says that this is what empty means.
19. **One legal example disproves a key, a bound or a dependency. No number of rows proves one.** A dependency says that one fact determines another, such as service and day determine price.
20. **A constraint keeps the data consistent. It can't make it true.** "Message sent" doesn't prove that it arrived. Only the provider's own delivery report does, stored as a fact of its own.

When the owner locks data modeling, or names it and expects it done properly:
- This has to be there: a model that the owner can read, one home and one authority for each fact, declared keys and references, third normal form or better with its exceptions listed, an entry for every rule, a time policy for every fact, and agreement before a change of meaning.
- This may vary: the notation, the product, natural or generated primary keys, how many facts keep history, and one store or several.
- Use the standard names. A thing is an entity and its facts are attributes. What one of it stands for is the grain. The maximum is the cardinality and the minimum is the participation. A generated key is a surrogate key. "This determines that" is a functional dependency.

## Steps

| Level | What it says | Whose it is |
| --- | --- | --- |
| Conceptual model | Which things and relationships exist, and what they mean: a drawing, a catalog and a rule list | You write it, and the owner accepts it |
| Logical model | The same facts as tables with keys and references, without a product | Yours |
| Physical design | Those tables in one product, with constraints, indexes and deliberate copies | The developer's plan. It never changes the meaning |

1. Collect the questions that the data has to answer, from everybody who will ask them. Add the lists and documents in use today. They show the words, and also the mistakes that you shouldn't copy.
2. Mark each question: can the answer be computed, or does it have to be recorded? What can't be computed later, such as who looked at an address, is recorded when it happens.
3. Test every noun. Can two of them be told apart? Does the system need facts about it on its own? Does it have a life of its own? Can it be computed from other facts? Keep the rejected words, with the reason.
4. Write the catalog: what one of each stands for, what identifies it, who is the authority, what is protected, how long it's kept, and the time policy of each fact.
5. Relate the things. Write both directions, with a minimum and a maximum and with who said so. Ask for an allowed and a forbidden example for each. When a relationship has facts and a life of its own, such as a date and a status, make it a thing. When a thing relates to its own kind, name both roles.
6. Draw it, without storage detail such as `customer_id` columns, and without time. Read each line to the owner as two sentences, one in each direction. Beside the drawing, list the rules that it can't show: overlaps, values that must fit together, order, "at most N".
7. Turn things and relationships into tables with keys and references. A many-to-many relationship gets a table of its own. "Every service is sold in at least one zone" can't be declared, so it goes on the rule list.
8. List what determines what, from the rules and not from the rows. Then normalize (rule 8). When this turns up a thing that the model lacks, add it to the model, not only to the tables. Don't split facts that depend on the same key, except to keep protected ones apart.
9. Say for each rule how strictly it has to hold: at every commit and for every writer, or until the next check and then repaired by a named person. The developer's plan adds the constraint or the code.
10. Write it down, and have the owner accept the meaning. The owner agrees to sentences, not to a picture that looks complete.

When the data already exists and the model doesn't, start from its keys, references and constraints, and read them as candidates. Duplicates, lists inside a value, numbered columns and missing references show where nobody decided. The rows can disprove a rule. Only the owner can say what was meant.

## What to write in the design

In the HLD, or in the SDD of the part that owns the data:
- The questions that the data must answer, and what is left out.
- The words, each one as a thing, a fact or something computed.
- The catalog, the relationships with both bounds, and the rule list with how strictly each rule holds.
- The tables with their keys, the rule behind each key, and their references. Keep a key that only holds in some status (a scoped key) apart from the others, with its condition: "unique among open claims".
- The exceptions: each table that stays in third normal form and each copy, with its reason, and with its guard or its source, refresh and owner.
- The decisions, what was rejected and why, and what would reopen each.
- The open questions, each with the person who can answer it.
- Who accepts what: the owner accepts meanings, bounds, rules and time policies. You and the developer settle structure that keeps the meaning.

In the design entry:
- Only what must stay true: which facts the part is the home of, the identities, the bounds, the rules and who else writes those facts, what stays fixed, what has to be kept, and how old a copy may be.
- That the part uses data modeling, and which facts keep history.
- No tables, columns or constraints. "A van is never on two trips that overlap" is a promise. The constraint is one way to keep it.
- In its line "Details", where the catalog, the rule list and the tables are, because the developer builds from them.

On the ticket for a design change:
- Which promise changes, and why.
- The options, the chosen one, and why the others lost. Put the smallest change among them.
- What it does to keys, rules, copies, time policies and protected facts.
- What existing rows get, and why that was already true.
- Allowed and forbidden examples. They become the tests.

## What to look for in a plan
- Every rule has something that enforces it and something that checks it. An empty cell is a rule that nobody enforces.
- A rule in code names the other writers of those facts, and says what stops two of them from looking at the same moment and both writing. "It's in one transaction" isn't an answer.
- Each new column is a fact about the key, the whole key and nothing but the key. If it isn't, it's a copy that needs its guard, or it belongs in another table.
- No design change hides in the plan (rule 17).
- References are declared, and the plan says what happens on delete. Nothing cascades into records that must be kept.
- A scoped key is declared with its condition. Over all rows, it refuses legal work.
- Moves and corrections are guarded like new records.
- Protected facts stay apart, and access is logged where it happens.
- A changed key lists everything that it reaches: every table that points at it, every program that looks it up, and every rule that compares it.
- The migration fills only what was already true, holds what it can't match and compares by key. It names the programs that still use the old form, and the point from which there is no way back.

When the developer says that the design doesn't fit:

| They bring | Answer |
| --- | --- |
| An example that a key or a bound refuses | One is enough. Ask the owner whether it's legal. If it is, change the design |
| "All the rows we have fit" | That proves nothing. Ask for the rule |
| "The code checks it" | Ask which writers go through that code, and what two of them do at the same moment |
| A copy for speed | Ask what was measured, and whether an index or a view was tried. Then ask for the source, the refresh and the owner |
| A rule that a split made impossible to enforce | They may be right. Stay in third normal form and guard the copy |
| History that makes every query hard | Name the question that needs it. When there's none, drop the history |

## Watch for
- **A word that became a thing without a test.** "Free space" is what's left after the bookings. Stored, it has to be rebuilt with every change. The exception is a fixed set of identical places, such as the boxes of a locker. Then one record for each box is the stronger design, because "at most N" rests on keys.
- **A job that rebuilds records that others point at.** It breaks the references, or it undoes changes that people made. A job that generates records may add and correct them, and never rebuild them.
- **An observation written down as a rule.** "Every customer has an email address" is true today. The sign is a bound with nobody's name beside it.
- **A pretend value that satisfies a rule,** such as a van called "customer picks it up". It stores a false fact, and other rules trip over it: two pickups at the same time clash. Make that end optional, and write down when it may be empty.
- **A type for every kind.** Make one only when the kinds differ in their facts or relationships. When a new kind differs in one or two facts, keep one thing, make those facts optional and write the rule that ties them to the kind. Split it when the kind gains several facts of its own.
- **History that was normalized away.** The address on a sent label is a fact about that label, not an old copy of the customer's address.
- **Fully normalized and still wrong:** a column for each weekday, or a table for each month. Every new period then changes the schema. Make the day or the month a value.
- **One time for two moments.** The scanner reports at 9:20 what happened at 9:01. "Delivered by 9:10" needs the first moment. "What did we know at 9:10?" needs the second. Keep both.
- **A drawing read the wrong way around.** A (min, max) pair beside a thing says how often that thing takes part. A crow's foot beside a thing says how many of it go with one at the other end. The same rule sits at opposite ends. Say which one you use.
- **A drawing full of `customer_id` columns, or with everything in it.** The owner ends up reviewing storage, or the layout. Leave storage out, and split a big drawing by area.
- **Another system's number as identity.** Ask its owner whether it can change, for example when two records are merged.
- **A meaning that you and the developer agreed on without the owner.** Two agents who agree still don't have the owner's word.

## Example
A parcel service takes in parcels on its website and at the desk. A nightly import brings the trips from the timetable, and dispatchers change them during the day. A claims team works on the same parcels.

| Thing | One of it is | Identified by | Authority | Time policy |
| --- | --- | --- | --- | --- |
| Parcel | One box with one label | Parcel number. Also the number of the request that made it, so a repeated request makes no second parcel | Website and desk | Current, plus a record of each move to another trip |
| Trip | One van that goes out and comes back once | Van and departure | Import, then dispatcher | Valid and recorded time |
| Price | What one service costs during one period | Service and first day | Owner | Valid time |
| Attempt | One try to hand over one parcel | Parcel and time | The driver's scanner | Records are only added |
| Claim | One complaint about one parcel | Claim number. At most one open claim for each parcel | Claims team | Current only |

- Rejected words: "delivery", because people meant the trip or the attempt. "Free space", because it's computed.
- Bounds: a trip has (1, 1) van and (1, 1) driver, and carries (0, n) parcels. A parcel is on (0, 1) trip, because it's accepted before it's planned.
- The owner's answers: a new price doesn't touch parcels that were accepted before. A trip with another van is another trip, and its parcels are moved to it.
- Rules at every commit, for every writer: a van and a driver are each on one trip at a time. A parcel is only accepted for a service that is sold in its zone. Chilled cargo only goes on a chilled van.
- A rule until the next check: every parcel points at a version of its trip that still holds. The dispatcher moves the others before the first van leaves.
- Why trips keep both times: one night the import failed, and the website promised a delivery with a trip that wasn't planned anymore. "Was the van going?" and "Why did we promise it?" have different answers, and both are right.
- A decision: free space is computed. Rejected: numbered places in each van, because parcels differ in size and every changed trip would rebuild them. Reopen when vans get fixed boxes of one size.

The design entry for trips:

> Trips is the home of every trip. A van is never on two trips that overlap in time, and neither is a driver. This holds at every commit, for the dispatcher, the import and every job. A trip that ends at 10:00 and one that starts at 10:00 don't overlap. A canceled trip blocks nothing. Chilled cargo only goes on a chilled van. The import adds and corrects trips, and never rebuilds one that has parcels. What the plan said when a delivery was promised can still be looked up. Uses data modeling, with history for trips.

## Done when
- The owner has heard every relationship as two sentences, and gave an allowed and a forbidden example for each bound.
- Every fact has a home, an authority and a time policy.
- Every key has its rule beside it, and every bound has the name of whoever said so.
- Every rule says how strictly it holds and for which writers.
- Every copy and every exception is written down, with its guard or its source, refresh and owner.
- Every open question has a person.
- You can say in one sentence why a keyed schema without a model isn't enough here.

## Then open
- `cache/data/schema_evolution.md` when stored data has to survive the change, or old and new programs run side by side.
- `cache/people/use_case_driven.md` when nobody knows yet which questions people will ask of the data.
- `cache/domain/domain_driven.md` when one word means different things in different parts. Use the same words in both.
- `cache/storage/which_one_fits_history_or_current_state.md` when most facts need their past.
- `cache/data/data_oriented.md` when a read still misses its target after an index and a view.
- `cache/communication/which_one_fits_integrating_parts_of_a_system.md` when several parts want to share one database.
- `subjects/rules_that_must_never_break.md` for a rule that two writers can break together.
