# Object-oriented analysis and design: design version

Purpose
- Settle what keeps its identity, how it may change during its life, and who owns each decision, so that every path into the system gets the same answer.

Use it when
- One thing lives on across many requests, takes commands from several entry points, and shares hard limits with other things.
- People disagree about identity: is a moved delivery still the same delivery, does an answer to the old message still count, is a canceled place free again?
- The same rule was fixed more than once, in different update paths.
- Several changes are coming, and they all touch the same few business things.
- The owner asks for object-oriented analysis and design (OOAD) by name.

## Don't use it when
- The operations mostly edit separate records, with simple checks. One procedure for each operation (a transaction script) is enough.
- One short write sees every fact that the decision needs, and the policy seldom changes.
- Every rule is already easy to find and to change in one place. More objects don't pay for themselves.
- The pressure is on the storage, such as writers that wait for each other or a heavy import. More classes don't change that. Change how the limit is enforced, and measure.
- Nobody who knows the work can check the model. Then model only the promises that are in dispute, and keep the rest small. An unchecked model makes a guess look settled.
- If the settings lock this method and one of these signs fits, say so once, with the reason. The owner decides.

## Ask first

| Ask | What the answer decides |
| --- | --- |
| When it is moved or changed, is it still the same one? What may change around it? | What keeps its identity, and what is only a detail |
| A change fails. What does the person still have? | Whether the old place is kept until the new one is saved. Releasing it first helps the next person in line, and can leave this one with nothing |
| What must two people never both get? Name every shared thing | The shared limits. Each shared thing needs its own check: two deliveries with different drivers can still want the same van |
| What may a person do after "yes"? After "received"? After no reply? | What each reply promises |
| An answer arrives after the thing was moved. What does it mean now? | Whether an answer has to name the version that it answers |
| Does an offer hold the place until it expires? | An offer that holds a place is one more kind of claim. It changes the limit and the life |
| What may happen to it at each moment, and who may do that? | The states, the events and the guards (what has to be true before an event may happen) |
| What counts as proof: what was sent, what someone said, or what someone saw? | Which facts have to stay apart |
| Which fixes keep coming back, and where do they land? | Several update paths speak for this method. Changes to screens don't |
| Who can walk a painful case through with us? | With nobody, settle the promises that are known, and list the rest as open |

- To an owner without design training, show one made-up case before and after the change. Ask which version is right.
- With an owner who names the method, agree on how far it goes. OOAD by itself commits the team to four things:
  - State the goals, and the differences in the business that matter.
  - Give the responsibilities to cooperating objects.
  - Work out the interactions and the state changes that decide the critical outcome.
  - Keep the model in step with the code.
- UML notation and the Unified Process are separate promises. Ask about each one. The language, the storage, the names and the number of diagrams may vary.

## What it costs
- Compare it with the plain way at its best: procedures with the same promises, one shared function for each rule, and one write step that all of them share. They pass the same races, recover the same lost replies and keep the old place when a move fails. So never sell this method as the safer one. It buys a home for each rule. That pays when many paths use the rule and it keeps changing.
- Both fit into one system: this method where long lives and shared limits meet, procedures for the screens that edit details.
- When it's close, have a developer make a week of typical changes in both. First check that neither one breaks a limit. If the procedures keep each rule in one place and cost less to change, keep the procedures.

| | This method | Procedures, done well |
| --- | --- | --- |
| Changing a rule | Each state change and each shared decision has a home | One path is easy to follow. A rule that several paths share scatters, unless someone keeps it together |
| Tests | The rules of a single thing run in memory. Races need the real store | Shared functions are easy to test alone. The rest needs the store early |
| Speed | A wide view of the shared facts can be slow to load. Narrow the read before you change the model | Direct reads and writes |
| Many writers | One lock for everyone is simple, and unrelated writers wait for each other | The same choice, at the same price |
| Private data | The model can limit who sees it. Each extra collaborator is one more place to check | Few entry points to check. Any other writer needs the same check |
| Upkeep | The views, the objects and the storage have to stay in step | Less to draw and to map |
| Time | An early model can settle a disputed promise. Elaborate diagrams delay the first useful result | Quick when the promises are clear. Slower later, if copies of a policy drift apart |

## How it shapes the parts

| Kind | What it knows | What it decides | What it never does |
| --- | --- | --- | --- |
| **Something with an identity** (an entity) | Its own facts, its state, and its revision (a number that goes up with each move) | Whether its own life allows this change now | Answer for what others hold |
| **A value**, such as a time window | One description, valid from the moment it is made | Nothing. It answers questions about itself, such as "do we overlap?" | Change. It is replaced |
| **The owner of the shared facts** | Who holds what right now | Whether one more fits | Overrule the state of a single thing |
| **The coordinator** of an operation (the Controller in GRASP) | The request | In which order to ask. No business rule | Say "done" before the save |
| **The shared write step** | The current facts, read after its turn has come | Nothing about the business | Let a writer in by another way |
| **Followers**, such as messages, offers and displays | What was saved, with its revision | Their own work | Write into this part. They come back with a new request |

- The entity and the owner of the shared facts are the heart of it. One knows a single life. The other sees everything that competes. When you want to give one of them both jobs, ask what else it would have to know.
- Whether this caller may ask, and whether the request can succeed now, are two questions with two owners. Both have to pass.
- Hold only a reference to what another system owns. Don't copy a whole customer record because the customer appears in the picture.
- Let a commitment keep the type and the size that were agreed. A later change to the definitions must not rewrite it.
- Keep history apart from what is held now. A canceled delivery still knows its last place, and holds nothing.

## Rules
- These twelve rules have the same words in the developer's version, so that you can argue about the same sentence. Under each one is the condition.

1. **Each decision has one owner.** Everyone else asks that owner and acts on the answer. Nobody repeats the check.
   - Holds for every rule that more than one path can reach. A screen may show what looks free. That is a hint, not a promise.
2. **Only an object changes its own state,** through an operation that first checks whether its life allows the change. Nobody sets another object's state.
   - Holds for everything that has states. A record without a life can simply be edited.
3. **An object's own life and a limit that it shares are two decisions with two owners.** Both have to say yes, and neither one answers for the other.
   - When a rule needs the facts of only one thing, one owner is enough.
4. **A shared limit is checked and saved in one step.** Every writer goes through that step, and it reads the facts after the step has begun.
   - Holds when two requests can want the same thing. Don't leave the clash to a later event. By then both have been told yes.
5. **A replacement and the release of what it replaces are saved together.** When the replacement fails, the old state stands. If the two are in different aggregates (groups that are each saved as a whole), and the owner accepts that both are held for a moment, take the new one first, and then release the old one.
   - Holds when the owner wants people to keep the old place. If the owner wants it released first, write down that promise instead.
6. **A refusal changes nothing,** apart from the record of the refusal.
   - Always holds. The record is needed only where rule 9 asks for it.
7. **"Done" is said only after the save.** "Received" and "no reply" mean something else, and they get their own words.
   - Always holds. When work has to wait in a queue, add a reply such as "pending" and a way to look up the result.
8. **An answer from outside names the revision that it answers.** When the thing has changed since then, the answer is refused.
   - Holds when the thing can change between the question and the answer.
9. **The same request gets the same answer.** A refusal is stored when a repeat is promised the same answer. Otherwise a refused request is decided again. The same key with other details is refused.
   - Holds when a caller can lose the reply and ask again. The key is a name that the caller gives to one request. A new choice is a new request with a new key. Write down whether a repeat is promised the same no.
10. **A value is replaced whole.** It is never edited in place.
    - Holds when two equal copies mean the same thing. If it matters which copy you have, it has an identity and isn't a value.
11. **A subtype needs different behavior, not just different facts,** and it keeps every promise of the general type.
    - When only one step differs, such as the proof of delivery, give that step to a collaborator instead.
12. **What was agreed, what someone said, what was sent and what someone saw are separate facts.** They never share one status.
    - Holds when they come from different people or at different moments. A customer who said "I'll be home" can still be out.

## Steps
1. **Pick the paths that can hurt.** Take the goal that matters most, and the case that threatens its promise, such as two people who take the last place. Leave the rest for a later round.
2. **Name the subject,** which is the part that you design, and who acts on it from outside. A smaller subject has other actors: for the delivery part, the website is a caller.
3. **Write each promise as a use case.** Say what the person wants, what you assume at the start, what is true after success, what is kept when it fails, and what can change on the way. For each reply, write what the person may do next. Include the reply that never arrives.
4. **Sort the things.** A noun is only a candidate. Decide for each one: it keeps an identity, it is a value, it is a reference to something that another system owns, or it is only a word.
5. **Check with two snapshots.** Make up one case, and write it down before and after the most important change. Then try to add a second thing that fits every count and still breaks a rule. What you find is a limit. Write it as a sentence, because lines between boxes can't say it.
6. **Write one life at a time.** For each thing with states, list the event, the guard, the effect and the reply. Everything that isn't listed is refused.
7. **Give each decision an owner.** Start with whoever already has the facts.
8. **Walk a failing case through,** as shown below. Move the decisions until nobody has to know more than its own part.
9. **Write a contract for each operation that matters:** what the caller brings, what is checked inside the step, what is true after yes, what is true after no.
10. **Check the lives against the walk-throughs, in both directions.** Every event in a walk-through is a row in a life. Every row in a life has a case.
11. **Take the open choices to the owner,** with the plain way beside them. Then write the design down.
12. **Come back after each finished piece.** Working software shows which promise was misunderstood. One misplaced decision can change the owners and the walk-through. One changed promise can change the use case, the life and the old data.

**How to walk a case through**
- Take an order of events, not a feature: two requests for the last place, a cancellation just before a move, an answer to the old message, a reply that gets lost.
- Let the owners speak one after the other. Each one uses only its own facts and what the message carries.
- Ask at each step: does it have this fact now, and who could have changed it since?
- "I'd look that up" is a gap. Close it with another owner, a missing responsibility, or one more fact in the message.
- Stop as soon as somebody says no. Nobody is asked after that.
- Swap the order of events and walk it again. Both orders need a result that the owner accepts.
- A walk-through finds a missing owner. It can't show that every order is safe. That takes a test at the real store.

**Which view to draw**

| The doubt | The smallest view that shows it | In UML, when the owner asks for it |
| --- | --- | --- |
| What does "yes" promise? | The use case, and the contract of the operation | System sequence diagram |
| Which things are there, and how many belong together? | The domain model | Class diagram |
| Is it still the same thing after the change? | Two snapshots | Two object diagrams |
| May this event act on its own? | The life, and the walk-through | State machine and sequence diagram |
| Can two requests both win? | The order of the reads and the writes, and a test at the real store | No diagram settles it |
| Must it hold in every possible order? | A formal specification | No diagram settles it |

- When a drawing has answered its question, keep the decision and drop the drawing. Keep up only the views that describe a standing promise.

**When the code has no design yet**
1. Start with something that people rely on, such as the word "booked". Follow it back to the save.
2. List every place that writes the same facts: screens, imports, reply handlers, admin edits.
3. List each state that the code sets, from where, and behind which condition. Read what the code does. Good class names prove nothing.
4. Where two places disagree, ask the owner which one was meant. Don't pick the one that looks cleaner.

**When the design changes later**
1. Decide which it is. The code broke a promise: repair the code, and the design stays. The promise itself changes: change the design first, then the code.
2. Walk the new case through the things, the counts, the limits, the lives, the messages and the old readers together. A new kind of thing is seldom only a new field.
3. Make the rule depend on the kind, and check the combination where the value is made. Keep what still holds: a delivery without a van still needs its driver.
4. Find every reader that was promised the old shape. Teach the readers first. Then let the new kind in.
5. Plan the way back. Stop new ones first, and keep serving the ones that exist. Never turn one kind into the other in silence. A replacement is agreed with the customer, and the old one is canceled in the same step.

## What to write in the design
- **In the HLD:** which parts use this method, which use procedures, why, and what would change that answer.
- **In the SDD of the part:**
  - The use cases with their promises.
  - Each thing and each value, with a meaning in one sentence.
  - One life table for each thing with states.
  - The owner of each decision, and the contracts of the operations.
  - The failing cases with their results.
- **In the design entry:** only what must stay true. What keeps its identity, what the part decides, its states, its limits, what its replies mean, and what it doesn't decide. Leave out files, classes and tables. Its line "Details" says where the life tables and the contracts are, because the developer builds from them.
- **For each shared limit:** the limit as a sentence, and every writer that goes through the step. Add what you need from the storage, such as "all writers of one van run take turns, and each one reads after its turn has come". The developer chooses the mechanism and shows that it does this.
- **Beside each rule:** its reason, the option that you turned down, and what would open it again.
- **The walk-through that led to an owner.** Without it, the next reader sees two parts where one seems to be enough.
- **Two models, kept apart.** The domain model shows the things and rules of the business. The design model shows who offers which operation. A box in the first is not automatically a class or a table.
- **What is still open,** and who can answer it.

## What to look for in a plan
- **Half a decision.** "Check whether there is room, then save" leaves the decision with the caller. Ask which owner does both.
- **A missing writer.** Ask for the imports, the reply handlers, the nightly jobs, the admin screens and the repair scripts. One direct update undoes the protection.
- **An early reading.** The lock comes first, then the reading. An all-or-nothing save can still save an old decision.
- **A check that is too narrow.** "Unique on van and start time" misses two windows that start at different times and overlap. A check on the van misses the driver.
- **A version check in the wrong place.** It protects one object against two editors. Two new deliveries that want the last place never meet in it.
- **The wrong exception for a move.** Only the old claim of this very delivery is left out of the check, and it is kept until the save.
- **"Done" too early.** A queue that accepted the request has saved nothing yet.
- **A timeout that counts as "no".** The result is unknown until someone looks it up.
- **A new status or flag.** Ask which fact it holds, and who knows that fact.
- **A new subtype.** Ask which behavior differs.
- **An outside record under the wrong key.** It belongs to the delivery and its revision. Filed under the place, the next customer on that place gets the last one's access code.
- **An import that quietly drops commitments.** It has to report the clash and leave the commitment in place.
- **Tests that stay on one side.** Ask for a race between two different entry points, for each shared thing on its own, and for both orders of "answer" and "move".
- **A changed promise.** A plan that changes what a reply means, or what is kept after a failure, changes the design. It comes back to you before any code.

## Watch for
- **One word for two things.** "Available" can mean that the driver works then, or that nobody has the place. Use two words.
- **A flag on each single thing for a shared limit.** The time slots of two drivers both say "free", and both want the same van.
- **Counts that look like rules.** "A delivery has one place" says nothing about two deliveries that want the same one.
- **A made-up value that keeps an old shape.** A van called "none", for parcels that are picked up at the counter, makes all of those parcels compete for it.
- **One class for each use case.** Two use cases need the same rule, and each one gets its own copy.
- **One family of classes for every part.** "Customer" means one thing to delivery and another to billing. A shared parent spreads the wrong meaning and the wrong data.
- **A quarrel about classes that is really about the business.** If each driver has a fixed van for the day, the van is no longer a limit for a single delivery. Only the owner can change that policy. Splitting a class changes no promise.
- **An owner that is too small.** One object for each day looks neat, until a move from one day to another needs both days in one step.
- **A correction treated as a new event.** A cancellation changes what happens from now on. A correction says that an earlier record was wrong. Keep the first record, the correction, when it was true, and when it was learned.
- **Agreement that proves nothing.** Three diagrams made from the same assumption repeat that assumption. Check a view against the code, a trace or the owner.

## Example
- A parcel service lets customers move a home delivery to another day. Each van run has a fixed number of places. The day before, the customer gets a message and can answer it.
- The owner says: "If Thursday is full, they keep Tuesday. And an answer to Tuesday's message is about Tuesday."

| Step | Who speaks | What it can say from its own facts | What that shows |
| --- | --- | --- | --- |
| 1 | The delivery, asked to move to Thursday | "I'm planned, I'm at revision 1, and my van hasn't left. I can be moved" | It knows its own life |
| 2 | The delivery, asked for a place on Thursday | "I don't know who else wants that run" | A gap. Nobody sees all the claims. Dispatch becomes the owner |
| 3 | Dispatch | "One place is left. It's yours" | It has to save in the same step. Otherwise the next customer hears the same |
| 4 | Dispatch, asked by a second customer | "Thursday is full" | The second customer keeps Tuesday |
| 5 | Again, but the first delivery was canceled a moment ago | Dispatch: "There is room." The delivery: "I'm canceled" | Dispatch can't overrule the delivery |
| 6 | "Leave it at the door" arrives for Tuesday | "That answers revision 1. I'm at revision 2" | Refused. Before the move, it would have counted, and the move would have cleared it |

The life of a delivery:

| From | Event and guard | Effect |
| --- | --- | --- |
| Planned | Move, for the current revision, before the old and the new van leave, with a place on the new run | The same delivery, a new place, revision plus one, the old answer cleared |
| Planned | Answer, for the current revision, before the van leaves | The answer is kept. The same answer twice changes nothing |
| Planned | Cancel, for the current revision, before the van leaves | Canceled. The place is released, and the record of it stays |
| Any | A repeat of a request that already has an answer | The saved answer. Nothing runs again |
| Any | Anything else | Refused. Nothing changes |

The contract of a move:

| | Move a delivery |
| --- | --- |
| The caller brings | The delivery, the revision that the customer saw, the new run, and a key for this request |
| Checked inside the step | This caller may act for this delivery. Its life allows the move. The new run has a place |
| True after yes | The new place is taken and the old one is free. The answer and the notice for others are saved with it |
| True after no | The old place, the revision and the customer's answer are as before. The reason is saved, because a repeat is promised the same answer |
| No reply | Unknown. The same request brings the saved answer |

The design entries:
- **Delivery.** Stays the same delivery when its day, van or driver changes. Decides whether it can still be moved, answered or canceled. Doesn't decide whether a run has room.
- **Dispatch.** Knows which delivery holds which place. It alone decides whether one more fits, and it checks and saves in one step. The website, the call center, the message replies and the nightly import all go through that step.

## Done when
- One sentence says what stays the same for each thing with an identity.
- Every state has its events, guards and replies, and everything else is refused.
- Every decision has one owner, and that owner has the facts.
- Every shared limit is a sentence, with its step and all of its writers.
- At least one failing case was walked in both orders, and each gap is closed or on the open list.
- Every reply says what the person may do next, and so does no reply.
- The owner has agreed on what people keep when a change fails.
- The plain way was compared with the same promises.

## Then open
- `cache/domain/which_one_fits_structuring_business_logic.md` when you still choose between this method and procedures.
- `cache/describing/state_machines.md` when a life has more states than a short table can hold.
- `cache/principles/grasp.md` when two owners look equally good.
- `cache/domain/responsibility_driven.md` when the hard question is who should coordinate and who should decide.
- `cache/domain/domain_driven.md` when the same word means different things in different parts.
- `cache/people/use_case_driven.md` when the goals and the paths still have to be found.
- `subjects/rules_that_must_never_break.md` for the shared limits.
- `subjects/changing_what_exists.md` before a new kind of thing reaches old readers.
- `cache/risk/formal_specification.md` when a limit has to hold in every possible order.
