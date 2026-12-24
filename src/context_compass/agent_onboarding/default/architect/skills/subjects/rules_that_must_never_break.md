# Rules that must never break: design version

Purpose
- Turn "that must never happen" into a rule that holds in any order of events, whoever makes the change.

Use it when
- The owner says what must never happen, or two things can change the same data.
- A repeat, a crash or a late answer could do something twice.
- Data behind a rule that must never break gets a new writer, such as an import or an admin screen.
- A plan checks something first and saves it later.

Don't use it when
- The rule may catch up (eventual consistency). Write down how late is fine, and who notices when it takes longer. A guard, which stops a save that's based on old facts, would only make people wait for each other.
- The mistake shows at once, and the owner is fine with putting it right.

Ask first

| Ask the owner | What the answer changes |
| --- | --- |
| What must never happen, even once? What does it cost if it does? | Each answer is a rule of its own. Keeping one says nothing about the next |
| Not even for a few seconds? | "Never" makes it an invariant, and that needs a guard. "A few minutes is fine" lets it catch up |
| What counts? Do two bookings clash when one ends as the other starts? Does a canceled one count? | The meaning is the owner's decision. The code follows it exactly |
| What else changes this data? An import, an admin screen, a nightly job, someone who fixes things by hand? | Each one is a writer, and the rule has to hold for it too. The owner may not know them all, so look in the code too |
| Two people want the last one. What does the second one see, and what can they do next? | The second answer, and what it offers: `cache/storage/two_changes_at_once.md` |
| The connection drops after they press the button. How do they find out what happened? | Whether the system has to recognize a repeat |
| Is the data right today? | A rule only stays true if it starts true. Plan a check of old and imported data |

What it costs
- The plain way is often enough: one database, one guard that every writer uses, and tests that run two at once. It stops being enough when repeats, outside services or separate saves get around the guard.
- Each kind of guard has its price. With a lock, everyone else waits. With a version, the loser decides again. A constraint only catches what the database can express.
- The wider the guard, the more often people get in each other's way. If many save at once, have it measured.
- A key that recognizes a repeat has to be kept as long as anyone may retry. After that, an old retry counts as new.

How it shapes the parts
- One part decides, and it saves what it decided. It sees every fact that the rule reads, and no more. Domain-driven design calls it an aggregate.
- Pick the narrowest guard that sees the whole rule. At a parcel depot, a pickup needs a driver and a van, and the drivers share the vans:

| One guard for each | Does the rule hold? |
| --- | --- |
| Pickup | No, it can't see the other pickups. A constraint can still refuse the clash, if the database can express it |
| Driver's day | Half. Two drivers can still get the same van |
| Depot's day | Yes. Changes to the same day can collide, and then one waits or tries again |

- Before you widen a guard, look for a missing idea. If each driver gets a van for the whole shift, the shift plan settles the vans, and a guard for each driver's day is enough. Only the owner knows if it works that way.
- When no part can see everything, there are three ways: a wider guard, one transaction for both parts if they share a database, or settling clashes afterward. The last one needs an owner who accepts the delay.
- A move takes the new place before it gives up the old one. A refused move leaves the old one alone.
- An outside service, such as payments, is beyond your guard. Find out if it recognizes a repeat, for how long, and what its lookup proves. "Nothing found" doesn't rule out a request that's still on its way. If it can't tell, let a person settle the unclear cases. If the owner can't live with that, hold the feature back.
- A place without a connection can't reach the guard either. Ask the owner who may really decide there, and on which facts. Everybody else only proposes, and people see "pending", unless the right to decide was handed out before, such as two slots for each driver. Show how old the facts are. Say how the place catches up (`cache/data/copies_that_meet_again.md`), and try that on the real connection.

Rules
- The developer has these rules in the same words.
- **Check and save in one step, where the data is saved.** Between a check and a later save, someone else can change the facts.
- **The guard covers every fact that the rule reads and that can still change.** It only notices changes to what it covers.
- **Every writer of those facts goes through the guard.** One that skips it is enough to break the rule. Count imports, jobs, scripts and admin screens. Count what changes the facts behind the rule too, such as a shift planner.
- **One key for each intention, when a repeat would do harm.** The caller makes it before the first try, and a repeat gets the first answer (idempotency key). The key only stops one caller's repeats. The guard stops everyone else.
- **Save a message together with the change it's about, when losing it would do harm.** A crash between the two leaves one without the other (transactional outbox). It can still arrive twice, so its receiver has to spot a repeat.
- **A lost reply means that nobody knows. Ask, don't redo.** The change may have been saved, so give the caller a way to ask.
- **Whoever comes second gets a true answer, in the words of the design.** "That time has just gone", not "conflict".
- **A late answer counts only for the offer it belongs to.** Otherwise a yes to an old offer takes the place from whoever has it now.
- **Judge the rule by what was saved or paid, not by what was reported.** One confirmation can go out while two pickups share a van.

Steps
1. Write each rule as things that must never be saved together, or must never follow each other, such as "a canceled pickup is never driven".
2. Sort them with the owner: true at every moment, or may catch up.
3. List every fact that a rule reads, and everything that changes one of them.
4. Choose the part that decides, and how wide its guard is.
5. Walk through the bad orders: two at once, a repeat, a crash halfway, a late answer, an import in between, a move. Treat the check and the save as two steps, or you won't see the problem.
6. Choose the proof by what's in doubt, not by how bad the damage would be:

| In doubt | What settles it |
| --- | --- |
| Whether one guard is enough | A short argument: the data starts out right, and every writer's save keeps the rule, so it always holds. Then tests that attack both halves |
| More orders than you can list | Simplify the design first. Model what's left (formal specification) |
| What a word means, such as "in time" | Examples that the owner agrees with |
| What an outside service does | Ask it, or try it. A model can't tell you |
| "Within five minutes", or "fast enough" | Measuring the real thing |

What to write in the design
- The rule, with its edge cases settled. Write the promise, not the mechanism. "A van never has two pickups at once" survives a redesign, and "takes the day's lock" doesn't.
- The part that decides, and why its guard is that wide.
- Every writer by name, and what happens when it's refused.
- The answers: yes, no with a reason, and the first answer again for a repeat. Say if a no is remembered too. If it isn't, the same request gets a new chance later.
- What may catch up, how late, and who notices.
- What proves the rule, and what reopens it: a new writer, a second site, an outside service, many more changes at once.

What to look for in a plan
- A guard table: one row for each fact that the decision relies on, and what protects it at the save. An empty cell is a hole.
- Every writer from the design. If the plan found one that the design doesn't name, bring it in or promise less.
- For each rule, a test that runs two at once on the real database, and compares both answers with what was saved. That one can pass by luck, so another one forces the bad order, and fails when the guard is taken out.
- A test where a request that fits gets through. A part that refuses everything keeps the rule too.
- A limit on trying again, and what people see then.

Watch for
- A rule that can't fail. "Every pickup has a van" is also true for a double-booked van. Name the bad case. If you can't, the rule protects nothing.
- Two limits in one sentence. "No double bookings" hides that drivers and vans each need protection.
- A count that looks right. The second save can overwrite the first, and then two people heard yes. Check who holds the place.
- "Tested" or "proved", without the orders, the writers and the database that it covers.

Example
- A design entry for the depot's day plan:
- **Never:** two pickups at overlapping times for one driver, or for one van. One may start as the last one ends. Canceled pickups don't count.
- **Decides:** the day plan. The web shop, the dispatcher's screen, the partner's import and the shift planner all ask it.
- **Second one:** sees "That time has just gone", with the next free times. The import gives the dispatcher a list of what didn't fit. The shift planner can't remove a shift that still has pickups.
- **May catch up:** the text to the customer, within five minutes. The dispatcher sees the late ones.
- **Proof:** two requests for the last van, then two for one driver with vans to spare. Each time one yes and one no, and the saved pickup belongs to the yes.

Done when
- For each rule, you can name an order of events that would break it, and what stops it.
- The design names every writer, and the answer that the second one gets.
- The owner settled what the words mean and what may catch up, and accepts what's still unproven.

Then open
- `cache/risk/which_one_fits_critical_correctness.md`: when you can't tell how much proof is enough
- `cache/risk/formal_specification.md`: when there are too many orders to list
- `cache/domain/domain_driven.md`: to find the parts that protect the rules
- `cache/people/behavior_driven.md`: when the owner's words need examples
- `subjects/what_happens_when_it_fails.md`: for repeats, lost replies and outside services
