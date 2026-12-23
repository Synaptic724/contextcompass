# Formal specification: design version

Purpose
- Find the order of events that breaks an important rule while the design is still on paper, and say exactly what a clean result covers.

Use it when
- Breaking the rule costs money, data or trust, and whether it holds depends on the order of events: several writers, retries, lost replies, crashes
- Each step looks right on its own, and nobody can list all the orders
- Somebody proposes a fix for a race, or for something that happens twice
- A promise says that something happens "eventually", and a job or an outside service has to make it happen
- A new structure, such as a second site or a second owner, could allow a combination that nobody wants
- A working core has to change, and the question is "is this safe?"

## Don't use it when
- **One mechanism already makes the rule true by construction:** a constraint at the write, one coarse lock, or one transaction that puts the writers in line. Write a short argument, name its premises, and have the real boundary tested. A model would only repeat the premise. Check first that every writer really uses it.
- **Little happens at the same time,** and one coarse lock is simple and cheap enough. That covers most of a small system of forms and lists.
- **A failure is seen at once and is cheap to correct.**
- **The question is about speed, load, a spiral of retries, usability or demand.** A clean model says nothing about these. Measure, or watch people.
- **The part is thrown away in weeks,** or is still being discovered with its users.
- **The meaning of the rule is open.** Settle it with examples first.
- **The open fact belongs to an outside service.** Ask it or try it first. A model of a guess can approve the wrong design.
- **Nobody can read the model critically.** Then its result is taken on trust.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| What must never happen, even once? What would it cost? | The rule, and whether it is worth a model |
| What do the words mean at the edges? If one booking ends at ten, may the next one start at ten? | The exact property. These words are business decisions, so the owner makes them |
| What has to happen sooner or later? What should people get when the outside service is down for a day? | The progress promise, and the fallback |
| Is there a time in the promise? By when, and measured where? | A rule about business time can go into the model. Whether the system is on time has to be measured |
| Who decides when the promise can't be kept as it is worded? | Who gets asked when a check fails |

| Find out from the code, the developer or the provider | What the answer decides |
| --- | --- |
| Who or what writes this data? Count imports, jobs, admin screens, scripts and other services | The writers in the model |
| What is the smallest change that happens completely or not at all? | The steps of the model |
| What can get lost, come late, come twice, crash or restart? | The events that the model has to include |
| What does the outside service promise, and where is that written? | The premises, and who supports them |
| Does the claim have to hold for any number, or for a few? | A check or a proof |

## What it costs
- **Reading.** Writing a model is the cheaper half. The work is to judge whether it models the right thing, and whether a clean result means anything.
- **One more thing to keep current.** A stale model approves a design that the code has left.
- **States that multiply.** Each further request and each finer step makes the search several times larger.
- **A later start.** The first code for the modeled part comes later.
- **What stays open.** A clean result says nothing about the code, the time or the load.

Choose a depth for each part, never for the whole system:

| Depth | What it gives you | Choose it when |
| --- | --- | --- |
| A trace by hand | One bad order. Enough to reject a design, never enough to accept one | You already suspect an order |
| A model check | Every order in a small finite model: a shortest bad order, or none in this model | Candidates compete, or there are retries, crashes or several writers |
| A structural check within bounds | A combination that the rules allow and nobody wants | The question is "can this exist?" |
| A progress check | An endless loop in which the promise is never kept | The promise says "eventually" |
| A short written proof | Every size, under its premises | The claim goes beyond the sizes that were checked, and the argument is short enough to read |
| A machine-checked proof | The same for an argument that is too long to trust by eye | A failure is very expensive. It costs far more than the other depths |

## How it shapes the parts
- **One place decides each rule.** When a rule is spread over events that several parts handle on their own, a model often shows that no part can keep it.
- **The guard sits at the effect.** It is a constraint at the write, a transaction that every writer goes through, or a receiver that recognizes a repeat at the moment when it would act.
- **A rule about one key and a rule about many rows need different guards.** "At most one order per voucher" fits a unique constraint. "No two bookings overlap" and "at most two vouchers per customer" don't. There, every writer locks the same parent record first, or the transaction is serializable. For overlap, a constraint can still do it: one on ranges, if the database has that, or a unique one, if every start is on a shared grid and each booking saves a row for every step that it covers.
- **Asking first doesn't make a retry safe.** "Has it happened yet?" is only true for the moment of the answer. The first request can still be on its way, and then both take effect. Give every try of one intention the same key (an idempotency key), and let the receiver act once for each key. How long it remembers a key is part of the contract.
- **Recording and delivering are two steps.** Recording depends only on your own system, so a regular job is enough to promise it. An outage of the other service then delays only the delivery.
- **Every temporary claim ends.** A hold or a reservation needs an end, and a job that ends it. Without them every "never" rule still holds, and the thing is blocked for good.
- **Two levels need one mapping (a refinement).** Agree with the owner on a simple level, where redeeming a voucher is one step. What gets built may have more steps. Say for each of them which simple step it is, or that the simple level can't see it (a stuttering step). A step that is neither breaks the agreement.

## Rules
1. **State the properties before the design, and let the owner fix what their words mean.**
2. **Write a property over the real effect, never over a report of it.** "One confirmation per voucher" can hold while two orders were paid with it.
3. **Where the code makes two calls, the model has two steps.** One step is right only when nothing that comes between can matter, as inside one transaction that holds its lock from the read to the write.
4. **Every writer is in the model, or is named as a premise.**
5. **The guard covers everything that the rule covers, and it acts at the moment of the effect.** A lock on the customer doesn't guard a rule about the voucher.
6. **Every check comes with a witness that the good outcomes can happen.** A witness is a state that the checker reaches in which the good thing has happened. A design that refuses everything breaks no rule, and passes.
7. **Keep every counterexample, and check each fix against all orders again.** A counterexample is a trace of steps that breaks the property. A fix often closes one order and leaves the next one open.
8. **Only the owner of a promise may weaken it.** A narrower property is a new promise.
9. **Write down every assumption about what keeps running and what comes back, with the name of whoever can support it.**
10. **Say what kind of evidence a claim has: checked for these sizes, proved under these premises, or tested on these runs.** "Verified" alone says nothing.
11. **Change the specification before the code.**

When the owner names this method, these rules are what they can expect. The notation, the tool, how much is modeled, and whether a property is checked or proved may vary.

## Steps
1. **Choose the part** that is most likely to fail through interaction or failure. Leave the rest to ordinary design and tests. Describe the part in plain words first, and then make only the risky piece precise. That alone often finds the problem. A first version may be incomplete, and grows with the design.
2. **Write the properties.** Start with the "never" rules (safety), because most of the value is there. Then add the "eventually" promises (liveness). Ask of each one: which history would make this false? If you can't name one, it protects nothing.
   - A property survives a change of design. "At most one order per voucher" is a promise. "A request takes the lock" is a design choice.
   - A rule that only counts can hold while the wrong party wins. "At most one holder" stays true when a late message replaces the right holder. If it matters who holds the thing, say so in the property.
   - "First come, first served" is a property to check. Written as an assumption, it would never be checked.
   - A rule about business time, such as "a hold ends after 15 minutes", needs a clock in the model that moves in steps.
3. **Choose the steps (the grain of atomicity).** Decide what a state holds, and which changes count as one step. A step that is too large hides exactly the order that you are looking for.
4. **Add the surroundings:** another user, a lost reply, a late one, a crash, a restart, an outage, what an operator does. An event that isn't in the model can never show up in a result.
5. **Write the start (`Init`) and the steps (`Next`) as a table:** when each step is possible, and what it changes. The table lists what may happen, not what should happen next.
6. **Trace the suspicious order by hand.** That alone can reject a design.
7. **Start with the smallest model that can fail:** two requests that want one thing. Have every order in it checked, and ask for the witnesses too.
   - Your table and the property are the specification, and you keep both. A checker needs them as a TLA+ or an Alloy file, or as a small program. A developer writes and runs any of these from your table.
   - TLA+ with its checker TLC fits orders of events. PlusCal is its form that reads like pseudo-code. Alloy fits structures. A small program is enough for a handful of states.
8. **Read each counterexample step by step.** Ask what the design assumed that this order breaks. Then decide what is wrong:

| The trace shows | For example | Who acts |
| --- | --- | --- |
| A design error | Two requests get past two different locks | You change the design |
| A mistaken property | It forbids something that is fine | The owner says what was meant, and you write it down |
| Impossible surroundings | A reply arrives before its request was sent | You correct the model, with the provider's documentation as proof |
| A bad choice of steps | The model's order can't be told in terms of the real operations | You refine the steps |

9. **Change the design, and have all orders checked again,** not only the one that failed.
10. **Let the model grow:** more requests, other combinations, more failures, until the whole rule is in it. A design can pass one scenario and fail the next. If it gets too large to search, say that the larger sizes were only sampled. Random runs rarely hit a long, special order.
11. **Choose among the designs that pass.** The check narrows the choice. Cost, speed and simplicity still decide it.
12. **Write down the premises, the check record and what opens the question again.**

For a promise with "eventually":

| Assumption | In plain words | What can support it |
| --- | --- | --- |
| Weak fairness of a step | If the step stays possible without a break, it happens at some point | A job that runs regularly |
| Strong fairness of a step | If the step becomes possible again and again, it happens at some point | A much stronger promise about how the job and the outages meet. Hard to support |
| An outside service comes back | It doesn't stay down for good | Only the provider's own record. Nothing in your system can force it |

- Without such an assumption, the promise means nothing: a system that stops breaks no "never" rule.
- Prefer a design that needs only weak fairness. Recording first and delivering later is one way.
- When a progress check passes, look for the loop that worried you, such as a service that keeps going up and down. If the model was cut short to stay small, that loop may no longer be in it.

For a short proof, find an inductive invariant, which is a condition on every single state. Show three things: it is true at the start, every step keeps it true, and it implies the rule.
- The second part has to work from every state in which the invariant holds, also from states that never occur. That is why the rule alone is often too weak.
- When a step breaks it, ask whether that state can really occur. If it can't, add the missing fact to the invariant, for example by counting holds and redemptions together. If it can, the design is wrong.
- Never put the rule itself among the assumptions.
- The premises carry the weight. "Read and write are one step" and "nobody else writes" are claims about the code, and this is where proofs fail in practice.

For a change to a part that already has a model:
- Add the change as new steps, and each option as its own version of the steps. Check them all against the same properties, the old ones too.
- Keep the trace of every option that failed, with the reason. Otherwise somebody proposes it again.
- When the change gives a word of the property a new meaning, the owner confirms that before anybody edits the model.

## What to write in the design
- **In the HLD:** which parts get a model, how deep and why. The rule in the owner's words. The options, each with the trace that defeated it or the check that it passed.
- **In an SDD, or the HLD when there is none:** the properties, the table of steps, the premises with their names, the check record, the short proof, and the mapping if there are two levels.
- **In a design entry:** the property word for word and what kind of evidence it has, what may write the data, the premises, and what opens the question again. Its line "Details" says where the table of steps and the check record are, because the developer builds from them. Also the name of the method. The project manager copies it to the design ticket, and that opens the versions of the other roles.

A mapping fits in a few lines. Here a voucher is held while the customer pays:

| Step that gets built | What the agreed level sees |
| --- | --- |
| Hold, Release, Expire | Nothing changes |
| Confirm | Redeem. This relies on "holds and redemptions together are at most one for each voucher" |

"Never" rules carry over this way. Progress doesn't: "a hold always ends" is a promise of its own, and rests on the job that expires holds.

The check record is what lets somebody else trust the result. "Left out" and "Open again when" carry the most weight:

```text
Check record: redeeming a voucher
Design version:   0.2, three candidates
Part modeled:     one voucher, and requests that each belong to a customer
Property:         at most one order is paid with a voucher (meaning: the shop's owner)
Witnesses:        somebody redeems, somebody is refused. Both found for every candidate that holds
Scenarios:        one customer in two tabs, two customers with the same code
Sizes:            2 requests in both scenarios. Up to 5 for "read, then write" and "one step"
Steps:            a read and a write are separate. A write that a constraint checks is one step
Assumptions:      none about progress, because only a "never" rule was checked
Left out:         refunds, expiry dates, crashes, the support screen
Search:           every reachable state, finished
Result:           "read, then write" fails in 4 steps. "Lock the customer" fails in 4 steps
                  with two customers. "One step" holds
Not shown:        that the code follows the design
Open again when:  something else writes redemptions, a voucher may pay for more than
                  one order, or the design changes
```

## What to look for in a plan
- It names the property in the design's words, and the one place where the guard sits.
- The guard's key covers the whole rule. Ask: "Which two requests could both get past it?"
- A constraint decides at the write, or one transaction holds its lock from the read to the write. A read in one call and a write in the next is the candidate that failed.
- For a rule over several rows that no constraint covers, it says which record every writer locks first, or that the transaction is serializable. It also says what the database does when two writers conflict, from the database's own documentation.
- The list of writers comes from a search of the code. Each one goes through the guard.
- A step that the model doesn't have, such as a cache, a queue, a hold or a retry, is mapped to the model. If it can't be mapped, the model changes first.
- Every try of one intention carries the same key. The plan says how long the receiver remembers it, and where that is written.
- The kept traces come back as tests that force the order. The property is also checked on the real data.
- A promise with "eventually" names the job that keeps it, and what happens when the outside service stays down.
- If the plan offers something simpler that makes the rule true by construction, take it seriously. Give it the same property and the same bad orders. The model may not be needed any more.

## Watch for

| Mistake | What it looks like |
| --- | --- |
| Steps that are too large | One step in the model, two calls to the database or to a service in the code |
| A property over a report | It counts messages or status flags, and the effect can happen without them |
| An empty pass | No witness in the record. A design that does nothing would pass too |
| A guard that is too narrow | It is keyed on one thing, and the rule covers two |
| A fix that was only tried on the old trace | A regression test exists, but no new check |
| A writer outside the model | An import, an admin screen or a second service writes the same table |
| Progress without assumptions | "Eventually", and no word about what keeps running |
| A finite check sold as a proof | "Verified", with no sizes, or with sizes below the real ones |
| A model that was left behind | The code does something that the model doesn't mention |

- **A check that was made to pass.** The quickest ways to a clean result are to weaken the property, enlarge a step, drop a failure or add a limit that hides the loop. Each one looks clean. Compare the model with its last version before you read the result, also when you wrote it yourself.
- **A model that is right about the wrong thing.** Go through the steps with the owner in plain words. A checker can't tell you that the shop needs something else.
- **A very expensive rule with one model.** Let a second agent write its own model from the properties alone, and compare what the two find.

## Example
A shop gives out vouchers. The owner says: "A voucher pays for one order."

- **The words.** "Does a canceled order give the voucher back?" The owner says no. The property is: "For each voucher, at most one order is ever paid with it." It is about redemptions, not about confirmation emails.
- **The candidates,** checked with two requests:

| Candidate | One customer, two tabs | Two customers, same code |
| --- | --- | --- |
| Read whether it is unused, then write | Fails in 4 steps | Fails in 4 steps |
| Lock the customer, read, write, unlock | Holds | Fails in 4 steps |
| One step: a constraint on the voucher decides at the write | Holds | Holds |

- **The trace that defeats the lock:** Ann's request locks Ann and reads "unused". Ben's request locks Ben and reads "unused". Ann's request writes. Ben's request writes. Both locks did their job. They cover a customer, and the rule covers a voucher.
- **The proof for any number of customers:** at the start, nothing is redeemed. The only step that adds a redemption is refused when there already is one. So there is never a second one. The premises: the constraint decides at the write, and nothing else writes redemptions.
- **What the premises found:** support can mark a voucher as used on an admin screen. The design entry now says: "Every redemption goes through Vouchers, also from the admin screen."

A structural question looks different. The shop gives each product category at most one discount, and expects that a product never gets two. A check of all small structures finds a product in two categories. No code is wrong. A rule is missing, and only the owner can supply it.

## Done when
- The owner has agreed to every property in words that they understand.
- Every candidate that lost has a trace, and the one that won has a clean check with witnesses.
- The record says what was left out, and which sizes were searched.
- Every premise has a name next to it, and somebody checks it.
- The design entry carries the property, the writers and what opens the question again.
- The developer knows which traces to replay.

## Then open
- `subjects/rules_that_must_never_break.md`: when one guard and a short argument are enough
- `cache/risk/which_one_fits_critical_correctness.md`: when it isn't clear that a model is the right evidence
- `cache/people/behavior_driven.md`: when the words of the rule are still open
- `cache/contracts/contract_first.md`: when a premise is what another service promises
- `cache/failure/resilience.md`: when retries, timeouts and outages are the hard part
- `cache/describing/state_machines.md`: when one thing's life needs sorting out, without several writers
