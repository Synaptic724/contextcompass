# Design models and patches: design version

Purpose
- Keep the intended design as the reference for every change, and change it only by a decision, before the code changes.

Use it when
- A change to the design reaches several parts, or can't be taken back. For a few lines, `working/change_a_design.md` is enough.
- The code and the design disagree, and it's the design that has to change. While nobody knows which one is wrong, `cache/judging/conformance.md` comes first.
- A developer shows with proof that the design doesn't fit.
- You start a design, and have to decide how much of it to write down.
- A promise was broken in use, and the quick fix is done or under way.

The **design model** is what the system is meant to be: the HLD, the SDDs and the design entries. The **implementation model** is what the code does at one commit: the context docs. A **design change** is a proposed change to the design model, decided before the code changes. It has a ticket of its own, and its text stands in a **design patch** until it's built. The design engineer's **docs patch** is something else: it says what the context docs will say after a change.

## Don't use it when

**No design change, when every sentence in the design stays true:**
- a refactoring that keeps every promise
- a bug fix that restores a promise the design already makes
- performance work inside the quality goals
- a new version of a package behind the same interface
- new wording for a message that carries no promise
- code that moves around inside one part

A developer who can't tell names the sentence that might become false, and asks you. That costs less than a silent change.

**No separate design at all, when the code and its tests are enough:**
- The code will be thrown away. Write down the question that it answers. If it survives, write the design before it grows.
- Nobody knows yet what is wanted. Write down guesses and experiments. A design of a guess is a guess with upkeep.
- One person makes a short-lived tool. Whoever holds the intent also changes the code.
- Nobody will own the design. A stale one misleads more than none.
- A formal model generates the code. That model is the design, and a second description would only repeat it.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Which of these behaviors did you promise, and which just happen to be so? | What goes into the design. The code can't tell the two apart |
| What do you leave out on purpose? | The non-goals. They stop the scope from growing in small steps |
| How good is good enough, and who may change that number? | The measure of a quality goal. If nobody may change it, nobody has set it |
| Which rules hold across several parts? Is there personal data, money, or danger to someone? Does a regulator ask for evidence? | The least that has to be written down. See the levels below |
| Will the next one who changes this know why it is built this way? | Whether the code alone is enough |
| For a change: what happens to what already exists, and from which day does it apply? | The start date in the design change, and which orders, bookings or accounts keep the old terms |
| When we can't tell whether it worked: rather twice, or rather not at all? | What to promise when an outside system can't recognize a repeat |

## What it costs

| Level | What you keep | What makes it the least you can do | Upkeep |
| --- | --- | --- | --- |
| **Code as the design** | The code and its tests. A README: what it is for, how to run it, how the code is laid out. Records only for the few decisions that a newcomer would undo | No rule spans parts, and no data is regulated | Almost nothing beyond good code and tests |
| **Light** | A few pages: purpose, scope, non-goals, who cares about what, three to six quality goals, context and containers, parts with their responsibilities and allowed calls, the key invariants and contracts, short decision records, a glossary. One or two automatic checks | A rule spans several parts | A few lines for each design change |
| **Medium** | Adds a view for each sharp concern, such as privacy. Runtime and deployment views, lifecycles, ranked quality goals, fuller records where several options were credible, checks that also watch the running system, a regular read-through | Regulated data, or money that depends on a rule across parts | Regular time for review |
| **Heavy** | Adds a design for each team, under one system design that owns the promises between them. Formal viewpoints, formal evaluations, links from requirements to tests, and a standing group of owners for changes that cross teams | Safety, or a regulator who asks for evidence | People whose job includes the record |

Pick the level in this order:
1. The third column sets the floor.
2. Above the floor, take the lowest level that the other facts allow: how many people change it, how often its promises change, how many parts and outside systems it has, how long it will live. Write down what would move you up, such as a second team, an audit, or an incident caused by a missing rule.
3. Ask whether the next one who changes it will remember why it is built this way. If not, go from code as the design up to light. When agents do the work, the answer is usually no. This question alone never justifies more than light. It also lifts nothing that can be read from end to end in about an hour, because there the README and the code are record enough.

The project's `required_before_code` says which parts need a design before there is code. The level says how deep that design goes.

- You pay with writing, with upkeep, and with changes of a promise that have to wait for a decision.
- You get one place that says where a change belongs, an owner who can decide without reading code, and a reference that shows when the code has left the design. Code that is compared only with itself always agrees.
- The plain way wins with a small, stable team, strong tests, a short life, few rules across parts and no regulation.
- Nobody has measured whether a separate design pays. Recommend it as your judgment, and say so.

## How it shapes the parts

- Every responsibility has exactly one home. A rule that lives in two places gets changed in one of them.
- Each important piece of data has one part that writes it. With two writers, each one assumes that the other checks the rules.
- Each part has a list of the parts that it may use. Nothing outside the list is allowed, and no cycles.
- Mark each dependency as permitted or required. A permitted one that the code never uses is harmless. A required one that is missing, such as the call to the access log, is a finding.
- An outside system sits behind an adapter that one part owns. Only that part may import the outside system's package.
- When a value will change, such as an amount or a limit, make it configuration. A new value then needs no design change. If it changes a promise, the owner still decides it, and it still gets recorded.
- Write the contracts and the invariants early. They carry the main promises.

## Rules

1. **The design changes by decision. The context docs change by observation.** The design is wrong when it no longer says what the owner means. The context docs are wrong when they don't match the code.
2. **Never edit the design to match the code without a decision by whoever owns that part.** The edit would approve whatever was built, accidents included. Afterward nothing shows the difference.
3. **Never undo code that carries out an approved decision just because the design lags behind.** Take it to whoever approved it. They confirm it or withdraw it.
4. **Decide a change of intent before the code makes it.** The one exception is an emergency that restores a promise. Then write the decision down afterward, with the time when it was really made.
5. **A design change that is still open changes nothing.** The current version stays in force, and no code that depends on it gets merged. A throwaway prototype is fine, because it changes no intent.
6. **The owner decides what is promised. You decide how it is built.** A contract, a boundary or a lifecycle rule that is already in use takes the owner's yes, too. Two agents who agree don't add up to the owner's yes. Finished code isn't a yes either. It only shows what was built.
7. **Name the evidence before the code is written.** It has to show that the code follows the new design, not only that the code runs.
8. **Never rewrite an accepted decision.** Write a new one that replaces it, for its whole scope or for a part of it, and keep the old one. The old one still explains why the system behaved as it did.
9. **Keep what was rejected, with the reason and what would reopen it.** The same idea comes back otherwise. A rejection changes nothing in the design, so it needs no design change.
10. **Don't leave a mechanism open when only some of the choices are safe.** "A constraint or a lock" lets someone build a lock that covers nothing. Say what a lock has to cover, or name the one mechanism.
11. **Show every check a known break before you trust it.** A check that has never failed may be unable to fail.
12. **Records made under the old design keep their old meaning.** Say what happens to them. Don't rewrite yesterday.
13. **Never invent records to fill a gap.** Report the gap, with its dates and numbers.

## Steps

**Write the design**
1. Write the purpose, the scope and the non-goals with the owner.
2. List who cares, and about what.
3. Turn the concerns that will shape the design into quality goals. The owner sets each measure.
4. Draw the context, choose what runs and where the data is, and record that choice.
5. Split the system into parts by responsibility. Check that every responsibility has exactly one home.
6. Write the contracts and the invariants, then the lifecycles, then the flows that cross parts.
7. Record the significant decisions.
8. Write the glossary, and let the owner correct it. One word with two meanings hides here.
9. Hold the views against each other. When the owner accepts the whole, it becomes version 1.0.

**Judge a disagreement between the code and the design**

Neither side wins by default. The code shows what the system does, not what it should do. The design shows what was meant, not what was built. The history decides, so answer these in order.

1. **Is the evidence sound?** Check the commit, the extraction and the mapping of code to parts. A wrong mapping looks just like a real break.
2. **Which design version applies, and what exactly does it say?** Quote the sentence and the decision. A vague rule can't be broken precisely.
3. **What does the history show?** Look at the commit that brought it in, then the decision records and design changes, rejected ones too, then the ticket, then ask the people. Chat comes last. It can show that something was discussed, not that it was decided.
4. **What does the difference put at risk, and what has it already done?** Name the promise.
5. **Who decides?** Take it to whoever owns that part.

| Finding | How you know | What happens |
| --- | --- | --- |
| **Implementation defect** | The design is current and right. The code left it, and nobody chose that: a mistake, a rule that nobody knew, a side effect | The code gets fixed, and a check gets built so that it can't come back. No design change |
| **Design flaw** | The design is current, but wrong, too loose, or silent where it matters. It can't keep one of its own promises, even when the code follows it | You write a design change. If the code broke a promise too, it gets fixed as well |
| **Design out of date** | Someone with the right to decide approved the change, that is on record, and only the design lags | You write a small catch-up change that cites the approval. Use it to check what nobody checked back then |
| **Unrecorded decision** | The departure is deliberate, but nobody with the right to decide did, or it left no record | Whoever owns the part decides now. Accepted: record it, and change the design. Rejected: record that, and the code gets fixed |
| **Evidence error** | The check misread the code: a wrong mapping, a bad extraction, a false match | The check gets repaired and run again |
| **Below the design's level** | Nothing that the design promises is touched | Nothing. Refine the mapping if it keeps coming up |
| **Hold** | The evidence or the right to decide is missing, and no promise is being harmed | Both sides stay as they are. Write down the next question, who answers it, and when |

- A departure is **deliberate** only when someone knew that the design said otherwise, and chose differently for a reason that they could state. Writing the code on purpose isn't enough.
- When nobody can find the history, the design is the intent. Restore it if a promise is being harmed. Otherwise put the finding on hold, with a name and a date. If the history turns up later, classify it again.
- When an approval is on record but the change does harm, don't quietly undo it, and don't quietly write it into the design. Take it back with the evidence. While the harm goes on, whoever approved it may have the design's rule restored at once.
- One finding can be two. The code broke a promise, and the design allowed a mechanism that can't keep it. If only the code gets fixed, the loose sentence waits for the next one who builds there.

**Answer a pushback**
1. Ask which sentence doesn't hold, and for the proof. "It might be slow" is a guess. A measurement is proof.
2. Check the premise against the real load, not only against the argument.
3. If the design can't keep one of its own promises, it is a design flaw. Write down the flaw, the options and the impact, then the design change.
4. If the design holds, explain why, with the decision behind it. Record what you turned down, and what would reopen it.
5. If you still disagree after trying it out, the owner decides.

**Change the design**
1. Find out whether it takes a design change. One yes is enough:
   - After the change, would any sentence in the design be false?
   - Would someone who knows the design be surprised by the code?
   - Would undoing it take coordinated work, or touch people outside the team?
2. List every sentence that the change would make false: promises, invariants, contracts, responsibilities, boundaries, allowed dependencies, quality goals, constraints, non-goals, decisions. That list is the start of the design change.
3. Get a list of every path in the code that does the thing, such as every way to cancel an order. The impact is only as complete as that list.
4. Write the options, with "do nothing" and the smallest change that could work among them.
5. Write the impact on every part, with "no change" where there is none.
6. Write concrete examples with real times and amounts. They bring out rules that collide.
7. Review it against the design. Look for these five:
   - two rules about time that collide, such as a message that arrives just when the right that it explains runs out
   - a new status that an existing rule, constraint or check doesn't know
   - something that arrives late, after the state has moved on
   - the same message arriving twice
   - protected data inside something that goes to an outside system, such as a payment description
8. Give every open question to someone who can answer it.
9. The owner and you each decide your own part. What gets accepted is the revised text, not the first draft.
10. On acceptance, before the code, the patch says "signed off", and the HLD and its records get the change and a new version number. The design docs follow when it's built (`working/work_in_a_design_patch.md`).
11. After the build, check the evidence that the design change named, before you work its patch in. If it fails, the code gets fixed, or the design changes again. The patch is finished when the evidence holds and the context docs are current. The ticket of the design change closed earlier, with the sign-off.

If what the owner wants and what you can build collide, the design change stays in review, with both positions and their reasons in it. Look for an option that fits both, or leave the disputed part for a later one. If neither works, say so once, with the reason, and the owner decides.

**In an emergency**, restore the promise first. That needs no design change. If the fix also picks a mechanism or narrows a rule, record that decision as soon as the emergency is over, and follow it with a design change.

**When code has no design**
1. Let the design engineer write down what the code does now.
2. List the behaviors that look like promises. Ask the owner about each one: meant, or an accident?
3. Put into the design only what the owner confirms. Keep the rest as open questions. Its code is there already, so it goes into the design docs right after the yes.
4. Don't adopt the recovered picture as the design. It would move with the code, and the two could never disagree.

**Keep it alive**
- At every release, the design engineer compares the code with the current version.
- After every incident, ask whether the design's promises held. If not, was it the code, the design or both?
- Before a large change, read the sections that it touches again.
- From time to time, go through the design with the owner. Does each section still say what they mean? Take out what is dead. The old versions keep the history.

## What to write in the design

| Part | The question it settles | Who decides | Where |
| --- | --- | --- | --- |
| Header | Which version is this, who decides what, and how does it change? | You | HLD |
| Purpose, scope, non-goals | What is it for, what is inside, and what is left out on purpose? | The owner | HLD |
| People and concerns | Who cares, and about what? | The owner | HLD |
| Quality goals | How good is good enough, in a form that can be checked? | The owner sets each measure | HLD |
| Constraints | Which limits were given, not chosen? | The owner | HLD |
| Context and containers | Whom does it deal with, what runs, and where is the data? | You | HLD |
| Parts | Which part does what, and which parts may it use? | You | HLD, and each part's design entry |
| Contracts | What does each part promise its callers? | You | SDD. The promise itself goes in the design entry |
| Data and invariants | Who alone writes what, and what is always true? | You. The owner, for business rules | Design entry, with the depth in the SDD |
| Behavior | What can happen, and in what order? | You. The owner, for the rules in it | SDD |
| Decisions | Why this way, and what was ruled out? | You. The owner, where a promise or something they agreed to is at stake | HLD |
| Glossary | What do the words mean here? | Both | HLD, or a document next to it |

What goes in an SDD goes in the HLD when the part has none. The line "Details" in the design entry says where, because the developer builds from it.

You decide what the HLD says about how it's built. The owner agrees to each new version of it.

**A quality goal says six things**: who or what causes the event, what happens, under which conditions, which part has to respond, what has to be seen then, and the measure. Name the part that responds, never a mechanism such as "the lock". That would pick the solution before anyone compared the options. When two goals pull against each other, write down which one wins.

**An invariant answers five questions.** Which records does it cover? What exactly is forbidden? What happens at the edge: does a slot that ends at 9:15 overlap one that starts at 9:15? Whose writes have to respect it: every channel, every process? Where is it enforced? The last answer is the one that is usually too loose.

**A lifecycle is a table**: from, trigger, to, rule, event. Every state can be reached. Every trigger has an answer in every state: a change, a repeat that does nothing, or a refusal. Nothing leaves a final state. For every trigger you know who or what causes it.

**A contract says four things**: what has to be true before the call, what is true after it, what can go wrong and what is left behind then, and what a second identical call does. Write down what it doesn't promise, too. "Accepted by the provider" is not "delivered". If the promise rests on an outside system, write what that system has to guarantee, and what you choose when it can't.

**A flow that crosses parts** is a list of numbered steps, with its promises about order in words beside it: what is saved together, what is shown only after the save, what starts from the event and never from the screen. Say what stops two requests that both passed the same check. At the default setting of a database such as PostgreSQL, a transaction alone doesn't.

**A status says what the system has recorded, not what happened in the world.** "Sent" means that the provider took it. Put that in the glossary, so that nobody builds a promise on it.

**A decision gets a record** when others build on it, when undoing it takes coordinated work, when it shapes a quality goal, a boundary, a responsibility or what an outside party expects, or when it touches one of those and its reasons are easy to lose. The size of the code change says nothing. One line can change a rule that every channel relies on. Give the record a scope and two dates: accepted on, and effective from. Whoever reads only the newest record gets the wrong rule for an older order. Keep one copy of each record. Two copies drift apart, and nobody knows which one counts.

**A promise that matters names its check**, and the check has to be able to see that kind of break. A check on imports doesn't see a write to another part's table. Naming a check isn't building it, so ask for the check as part of the work.

**Leave out** classes, user stories, screen layouts and deployment scripts, until a reader needs one to judge a change. Files and classes never go into a design entry. For each description, name a wrong design that it would expose. If you can't, leave it out.

**A design change has these parts.** Size it by the reach of the promise and the cost of getting it wrong. A small one has a line for each part, and gets a quick answer. Otherwise everything waits for you.
1. Header: title, status, the version that it changes, who proposed it, who decides which part
2. The change: before and after, in the design's own words
3. Why: the evidence, and where it came from
4. Options: also doing nothing, and the smallest change
5. Impact: parts, contracts, data, lifecycles, quality goals, dependencies inside and outside, people and their work, existing data, new risks
6. Decision: who decided what, when, and who disagreed
7. Acceptance: the evidence, named before the code
8. Updates: the sections, records and words that change, and the new version number
9. Effective from: the day, and what happens to existing data and to work under way
10. Open questions, each with a name, and what would reopen the decision
11. History: the dated steps. Proposed, in review, signed off, built, verified, worked in, closed. Or rejected or withdrawn, and kept

**On the design ticket**, the developer needs from you:
- the design version, with the entries and decisions to build on
- what may change, and what must not
- the rules that apply, in the design's words
- the proof expected
- what has to come back: the commit, the test results with the failures met on the way, and the open questions
- when to stop and ask. Write the assumptions here that the design rests on, such as "the provider recognizes a repeated request". This item matters most. Without it, a developer who meets a wrong assumption has to invent a contract.

## What to look for in a plan

If the design doesn't already allow what you find, and no accepted design change covers it, stop and raise it. Either the plan changes, or a design change comes first.

1. Does it add a dependency between parts? Is it allowed?
2. Does it write data that another part owns?
3. Does it change a public interface, or what a contract says about before, after, errors or repeats?
4. Does it add, remove or reorder a state or a step in a lifecycle?
5. Does it read or store protected data? Is every access logged?
6. Could it change how a quality goal is met, or its measure?
7. Does it rest on a decision that no record explains?

Look for these as well:
- It goes around a part that refuses a call. Ask why the part refuses. The real cause is usually on the caller's side, and the detour skips every rule that the part keeps.
- It copies nearby code that the design forbids. That code is a finding, not a pattern.
- A bug fix needs a new operation on another part's public interface. That takes a small design change, although no promise changes.
- Its tests would also pass if the promise were broken. Ask which test fails then.
- It names no design version.

## Watch for

| Sign | What is going on |
| --- | --- |
| The design's history shows edits with no design change or record behind them | Someone made the design match the code |
| The design lists classes and tables as they are, and has no non-goals | It describes the code, so the two can never disagree |
| "We'll update the design later" | It won't happen. The patch is written before the acceptance, and worked in with the last turn of the piece |
| More and more catch-up changes | Changes get approved without a look at the design |
| Every decision says "accepted" and none was ever replaced, though the system has clearly changed | The design has gone stale |
| A record names a check, and nobody can show it | The check was planned and never built |
| A weak point was found in a review, and nothing followed | A finding protects nothing until there is a check |
| A quality goal without a test or a measure | Customers will find the failure first |
| A signed design patch that lies in `active/`, and no piece is planned for it | It was never built, or never worked in. Half a feature may be waiting behind a switch |
| Nobody can say who decides about a part | Findings there can't be settled. Name someone now |
| Agents read only half of the design | It is too long. Use short sections with clear names, and name the ones to read on the ticket |

## Example

**One finding, three histories.** Payments writes "paid" into the orders table itself, although the design says that only Orders writes orders. The code is the same each time.

| What the history shows | The finding is | What happens |
| --- | --- | --- |
| The commit says "make the failing payment callback work". Nobody mentions the rule | An implementation defect | The callback gets fixed, so that it calls Orders. The check for writers gets built. Someone lists the orders that were touched |
| The developer knew the rule, and feared that Orders was too slow for the evening peak. The chat says "fine for now" | An unrecorded decision | You check the fear with a measurement. Then you decide, and record it either way |
| You approved the plan on the ticket, and nobody changed the design | A design out of date | Nobody undoes it quietly. You confirm it with a catch-up change that checks what nobody checked then, or you withdraw it on record, and the code gets fixed |

**An open design change.**

```text
Design change: schools pay after delivery
Status: IN REVIEW. Design 1.4 stays in force until it is decided.
Base: design 1.4. Proposed by: a developer.
Decides: the owner (who may pay later, and up to how much); the architect (parts, contracts, records)

The change
  Invariant 2, before: "No order ships before it is paid."
  Invariant 2, after: "No order ships before it is paid, except an order on account. An order on
    account ships only if the school's unpaid total, this order included, stays within its limit.
    That holds for every channel, however many orders arrive at once. Accounts decides it, one
    order at a time for each school."
  Non-goals, before: "No credit." After: "No credit, except for schools."
  Parts: adds Accounts, the only writer of limits and unpaid totals. Orders and Refunds are
    required to use it.
  Order lifecycle: adds placed -> on account -> shipped.
Why
  Nine schools asked for invoices last quarter, and two left (the owner's sales notes).
Options
  a. Do nothing. Rejected by the owner: it loses customers.
  b. The smallest change: mark the order as paid by hand. Rejected: "paid" would mean two things,
     and refunds rely on it.
  c. A new status, and a part that keeps the limits. Preferred.
Impact
  Orders: the new status, and a question to Accounts before shipping. Refunds: a returned order on
  account lowers the unpaid total, and no money goes back. Payments, Stock: no change.
  New risk: two orders at the same moment could each fit the limit, but not together.
Decision
  Open.
Acceptance
  - Two orders sent at once, each within the limit, but over it together: exactly one is taken.
  - An order from a private customer still waits for its payment.
  - The check for writers knows the new rule: only Accounts writes limits and unpaid totals.
Updates
  HLD: scope, non-goals, parts, glossary ("on account"). Design entries: Orders, Refunds, Accounts (new).
  Decision 4, "pay first", is replaced for schools only.
Effective from
  The day the owner switches it on. Orders placed before that keep the old rule.
Open questions
  - What happens when a school goes over its limit while an order is being packed? The owner.
  - Reopen if a school doesn't pay, or if private customers ask for the same.
History
  Monday: proposed. Wednesday: first review, one question sent to the owner.
```

## Done when

- The design has a version, and every part of it has someone who decides.
- Every invariant says where it is enforced, and every contract says what a failure and a repeat do.
- Every finding is classified, and the classification is written down with the history behind it.
- Every change of intent was accepted as a design change before the code, or has an emergency record with the real dates.
- Every accepted design change has its evidence, and the evidence was checked before its patch was worked in.
- No sentence in the design was changed only because the code says otherwise.

## Then open

- `cache/describing/decision_records.md`: to write or replace a decision
- `cache/describing/architecture_description.md`: when different readers need their own views of the design
- `cache/describing/c4.md`: to draw the context and the containers
- `cache/describing/state_machines.md`: for a lifecycle with many states or guards
- `cache/judging/quality_scenarios.md`: to give a quality goal a measure
- `cache/judging/conformance.md`: to choose the checks that show when the code leaves the design
- `cache/risk/which_one_fits_how_much_design.md`: when the level is in doubt
- `subjects/rules_that_must_never_break.md`: when an invariant has to hold across parts or requests
