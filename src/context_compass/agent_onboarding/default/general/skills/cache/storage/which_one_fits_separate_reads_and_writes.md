# Which one fits: Should the application separate the models it reads and writes?

Purpose
- Choose between one model for everything and separate read models, and settle where a read model is kept and how current it has to be.

Use it when
- Screens and business rules want different shapes, and a change to one keeps changing the other.
- A list or a search is slow, and somebody proposes a second model, a read table or a search store.
- Somebody proposes CQRS (Command Query Responsibility Segregation): one model for changes, and others for answers.
- The code has conditions about who is looking, many variants of one object, or list screens that load whole objects.
- Some readers could live with an older answer, and others must never get one.

## The options
There are two separate decisions. The first is the shape: does a reader need a model of its own? The second is place and timing: where is that model kept, and how current is it?

1. **One model with focused queries.** The plain way. One model holds the rules and answers the questions, and a query returns only the permitted fields.
2. **Read model, computed on request.** Each reader has its own shape, computed from the same tables when somebody asks.
3. **Read table, updated in the same transaction.** The answer is stored, and saved together with every change that affects it.
4. **Read table, updated after the commit, in the same database.** A job or process brings it up to date. It can lag.
5. **Separate read store.** Another database or a search index holds the read model, with its own access, capacity and recovery. It can lag.

Options 2 to 5 are all CQRS. In each of them, only the write side decides about changes. None of them needs messages or a stored history of events.

One model is enough for most systems. Split only the part where screens and rules pull against each other. A shape of its own costs little. Timing or storage of its own is permanent work, so each read model needs its own reason for it.

These look like a separate read model, but aren't:
- Picking or renaming a few fields for a screen. That is option 1.
- A read replica, which is a copy of the same database. It moves load, but the model stays shared. It can lag too.
- An answer that is kept for a while, and used again (`cache/storage/stored_answers.md`). That's the smaller step, before any of the options here.
- Methods that either answer or change something, inside one model. That is cheap and worth doing early, because it keeps every option open.

## Ask first
First strike out every option that breaks a hard rule about freshness, privacy or correctness. Weigh costs only among the ones that are left. No number of users or requests decides this, so measure your own case.

1. **What does a user want to see, and which facts does a write need? Where do the two change apart?**
   - The same records and words, with a few fields picked: option 1.
   - The screen has a meaning of its own, and changes on its own: option 2 first.
2. **What do people do with the answer?**
   - They act on the current state, such as handing over a parcel: a fresh read from the write side, with access checked.
   - They want to know if their own request went through: the stored result of that request. It doesn't show the current state.
   - They look for something to try, and the write decides later: an older answer can do.
3. **How long may a page still offer what is taken? How long may it hide what has become free?**
   - One of the two can't wait: option 1, 2 or 3.
   - Both can, within a stated limit: options 4 and 5 are possible.
4. **Where is the time lost, with reading and writing going on together?**
   - A missing index, too many columns, or one query for each row: repair the query, and measure again.
   - The same costly calculation, and the answer has to be current: option 3, if every write can afford the extra update.
   - The same costly calculation, and the answer may lag: option 4, if the database has room for the refresh.
   - Reads still hold up writes after the cheaper steps, or a special search engine is needed: option 5, for that one read.
5. **Who may see which fields, counts and filters?**
   - The public needs a few harmless fields: give it only those. Option 1 can do that. Take option 2 when the page must never be able to show more, because its shape doesn't hold the rest.
   - A binding rule keeps searchable data away from the protected store: option 5, as small as possible. Check the isolation that it really gives.
6. **What does the page say when the read model is late or down?**
   - The last good answer with its age, then a narrow lookup or "not available": options 3 to 5 stay possible, if somebody checks the age that people really get.
7. **Who restores the read model after a bad change or a lost store?**
   - Nobody can: option 1 or 2. If isolation is a must, the repair work is part of the price.

A lagging answer fails in two ways, so ask about both:
- **It offers what is taken.** People ask for it, and get refused.
- **It hides what is free.** People leave without asking. Nobody complains, and the number of refusals doesn't show it.

Measure lag where people see it: from the commit of a change to the moment when the page shows it. That includes the wait for the next refresh, caches and failed runs. The time printed on a page only says when the page was made.

Write the agreed age down for every read model, also when it is "always current". Then nobody can loosen it unnoticed.

## Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| 1. One model | People mostly show and edit the same records, and screens and rules change together | A change to a screen keeps changing the classes that accept writes, or internal data leaks into a public view |
| 2. Computed on request | Search, staff screens and rules use different concepts, new answers have to be current, and the database has room | The separate shape has no meaning of its own, or its calculation is too heavy for the shared database |
| 3. Same transaction | A costly calculation keeps coming back, the answer has to be current, and the extra write is affordable | A broken read table must not stop a valid change, or some writers, such as imports, don't keep the table up |
| 4. After the commit | The answer may lag, and it is enough to take the calculation out of the write | The refresh competes with the writes, or people act on the answer at once |
| 5. Separate store | Reads still hold up writes after better queries and indexes, a special engine is needed, or isolation is a binding rule. The read may lag | Nobody can watch it, repair it and rebuild it |

## What each one costs

| | 1. One model | 2. On request | 3. Same transaction | 4. After the commit | 5. Separate store |
| --- | --- | --- | --- | --- | --- |
| Changing it | One set of words. Screens and rules that drift apart cause changes in the same code | Each reader owns its shape. The queries follow the tables | Every writer has to keep the table up | The refresh changes apart from the writes | As 4, plus the contract for moving the data |
| Testing | Permissions, queries and guarded writes | Plus each read against the same stored facts | Plus: a failed update takes both back | Plus lag, repeats, gaps, a broken rebuild, an old version that arrives late | Plus the connection, and an outage of the store |
| Reading | One narrow query with an index can be enough | Exactly what is needed, calculated every time | Skips the calculation | Skips the calculation | Its own capacity or engine |
| Effect on writes | Heavy reads can slow them down | The same | Each write does more before it commits | The write stays short. The refresh still uses the same database | Less load, but feeding and rebuilding the store still cost some |
| Freshness | Current | Current | Current | Lags | Lags |
| Privacy | A narrow query protects the fields. A whole editable object on a public path exposes them | The public shape never holds private fields | The same. Also check who writes it, and how long it is kept | Removed data and withdrawn access arrive late | Real isolation is possible. One more access, data life cycle and audit to manage |
| When it breaks | One authority, easy to inspect. An outage stops reads and writes | An outage stops both. A bad query breaks only its own view | A broken view can stop a valid change | The write succeeds while the view is wrong or missing | Search can fail while writes go on |
| Upkeep | The least | One more contract with its tests | Coordination whenever the tables change | An owner, alerts for lag, practiced rebuilds | All of that, and another store to run |

"Current" means a new read on the write side. An old transaction, a replica or a cache can still show an older state.

## What combines, and what clashes

It combines:
- **Different options for different reads.** One application can edit its price list with one model, compute the staff screens on request, and let only the public search lag.
- **Any way to organize the rules.** A Transaction Script or a Domain Model can own the write side. That choice depends on the rules, not on the reads.
- **A Service Layer.** The website and the staff change things through the same operations in every option.
- **An outbox, for options 4 and 5.** It is a record of outgoing work, saved in the same transaction as the change. The work can arrive twice. The refresh skips what it already has, and stops at a gap.
- **Event sourcing.** It makes the history of events the record of truth. That is a separate decision, and choosing both brings the duties of both. An outbox isn't an event history.

It clashes:
- **A write that decides from a read model.** "Free" in a search result is a reason to ask. The write side decides on its own current facts.
- **"Always current" with an update after the commit.** The two can't both be promised.
- **Tools that edit tables directly, with a read table that every writer has to keep up.**
- **The same classes on both sides.** Then the shapes can't change apart, and the split gives nothing.
- **Facts from different moments in one answer.** Each fact was true, and the combination never was. Read them from one snapshot.
- **A failed refresh that shows up as "nothing found".** Keep the last good version, and show its age.
- **Every search on the write database when the read store is down.** Keep the fallback narrow, so that writes keep their capacity.

## What would change the answer

| You have | What would change it | Then |
| --- | --- | --- |
| 1. One model | New screens keep changing the classes that accept writes, or a protected view needs a contract of its own | Compare a direct query with option 2, on the same data and permissions. Don't start with a new store |
| 2. Computed on request | Reads still hold up writes after better queries and indexes | Measure option 3 if the answer has to be current. Try option 4 if it may lag |
| 2. Computed on request | The screen and the rules have grown together again | Go back to one model, with the same permissions and the same visible answers |
| 3. Same transaction | It slows the writes down, or a broken view blocks them | Option 2, or option 4 where lag is allowed. Move only the readers whose promise still holds |
| 4. After the commit | The refresh still competes with the writes, or a special index is needed | Option 5 for that read, if it solves what you measured |
| 4. After the commit | The answer has to be more current than the refresh can make it | Bring that query back to the write side |
| 5. Separate store | The bottleneck is gone, the data can be protected without it, or an older answer isn't good enough any more | Build the replacement, and compare its answers on the same state, with empty and incomplete cases. Load it together with writes, and move the readers in groups. Retire the store last |

## Then open
- `cache/storage/cqrs.md`: options 2 to 5, for the architect and the developer.
- `cache/storage/which_one_fits_choosing_a_database.md`: option 5, and nobody has said which kind of store.
- `cache/domain/which_one_fits_structuring_business_logic.md`: one model fits, and the hard part is the rules.
- `cache/storage/enterprise.md`: one model fits, and the architect decides where rules and storage work belong.
- `cache/storage/lazy_load.md`: a list sends one query for each row, for the developer.
- `cache/failure/transactional_outbox.md`: changes feed option 4 or 5, for the developer.
- `cache/storage/which_one_fits_history_or_current_state.md`: somebody wants the history of events to be the record of truth.
- `cache/data/which_one_fits_one_report_from_several_systems.md`: the numbers are in several systems.
