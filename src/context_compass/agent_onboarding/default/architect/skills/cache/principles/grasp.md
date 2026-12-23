# GRASP: design version

Purpose
- Decide which part does which job, and give every choice a reason that a developer can check.

Use it when
- More than one request needs the same rule, and the design has to say which part holds it.
- The same request arrives from several places: a web page, a counter, another system, a timer.
- Several developers or agents change the same code, and each needs the same answer to "where does this go?"
- Changes come often, and some of the next ones are already known.
- A duty must never be skipped, such as logging every read of personal data.
- Existing code has a rule in two places, a part that every change touches, or a provider's codes in the middle of the business rules.

## Don't use it when

- **The system mostly moves data between forms and tables.** With few and simple rules, one procedure for each request (Transaction Script) is shorter. All of it fits on one screen, and nobody has to learn where things live.
- **The tool is small and one person keeps it, or the code is written once.** More pieces cost reading time, and no later change pays it back.
- **A rule is tiny and has one user.** Leave it where it is used.
- **The requests aren't known yet.** GRASP doesn't find requirements. The requests and the words of the business come first.
- **You need the guarantee itself.** GRASP says where a promise such as "never refunded twice" belongs. It doesn't keep that promise.

The plain way and GRASP can share one system:
- Leave a report or a simple list as a plain procedure. Give a rule its own home only when several requests share it.
- The plain way stops being enough when a second request needs a rule that sits inside the first one.
- Moving that rule into a shared function helps. But every procedure can still read and write the data directly, so nothing makes the function the only way in. A part that holds both the rule and the data does.

## Ask first

Ask in the owner's words. What the answer means for the design is your work.

| Question | What the answer points to |
| --- | --- |
| Which of these rules does more than one request need? | None: plain procedures. Some: each of those rules gets one home, and the rest stays plain. |
| Where can this request come from? Does another system or a timer ask for it too? | One place and one part to call: no controller yet. Several places: one controller behind all of them. |
| Can two people do this at the same moment? What must never happen then? | That promise goes to the store with the one true record. A check anywhere else is only a quick answer. |
| Can the same request arrive twice, through a double click or a retry? | If a repeat would do harm, the request needs an identifier, and a repeat gets the first answer. |
| Who decides this rule, and will they change it? | Keep it as data, with that person's name beside it. If nobody has decided it, get the decision before a developer plans. |
| What should happen when the outside party doesn't answer, or says something new? | What "unknown" means and what follows. The owner decides that, never the code that talks to the provider. |
| Does this vary today, or might it vary one day? | Today, or outside our control: protect it. One day: write down that it isn't protected. |
| Do the kinds do different things, or do they only have different numbers? | Numbers: a table. Different things, in several places: a version for each kind. |
| Who asks for changes here, and for what reasons? | Different people with different reasons: separate parts. |
| Is there a duty that no request may skip? | One home for the duty, which every controller calls. When one skipped call would do harm, the part that keeps the data calls it instead, so that there is no way around it. |

## What it costs

| You get | You pay |
| --- | --- |
| Each shared rule in one place, so a change stays small | More and smaller pieces to find your way through |
| Rules that can be tested without a database or a provider | Extra tests for the wiring between the pieces |
| One home for a duty, such as logging every read | False safety, when people believe that a way around it is covered too |
| Words for a review: "this belongs with its facts" | Arguments between two designs that are both fine |
| Cheaper changes from the second or third one on | A slower first release, when too much is protected or invented |

- Tell the owner that the payback is a judgment about this project. Don't promise a number.
- Speed is usually not affected. Look out for one request that makes many small reads or reaches many receivers. There, keep the rule in its home, and let one query load everything it needs. Ask for a measurement before you flatten anything.

## How it shapes the parts

- A **responsibility** is something that a part has to know or to do. It isn't a function. One responsibility can take several functions.
- The **home** of a rule is the part that holds it. "The owner" is always the person that the software is for.
- GRASP (General Responsibility Assignment Software Patterns) is nine principles for handing out responsibilities. You need them in about this order:

| Principle | What it says | When it gives way |
| --- | --- | --- |
| **Controller** | One part behind the screens takes the request and coordinates the work. | One place asks, and there is one part to call. |
| **Information Expert** | The part that has the facts does the job. When the facts are spread, each part answers for its own. | The job would tie that part to a database or a provider, or give it an unrelated reason to change. Or the answer must hold for everyone who acts at once. |
| **Creator** | The part that contains a thing creates it. Next best is a part that records it, uses it closely, or has the data to start it. | Creating it is complicated or depends on its kind: a factory, which is a separate part that only creates. It is a plain value: make it where it is used. |
| **Low Coupling** | Of two choices, take the one where less depends on things that change. | The other side is stable and in the same hands. Or one rule would be split over several parts. |
| **High Cohesion** | Of two choices, take the one where the jobs of a part change for the same reason. | The code is small and rarely changes. Or one call over a network has to carry several jobs. |
| **Polymorphism** | When kinds behave differently, each kind has its own version behind one operation. | There is one condition in one place. Or the kinds differ only in numbers. Or nobody has asked for the second kind. |
| **Pure Fabrication** | When nothing from the business is a good home for a job, invent a part for it. | It would take a rule away from its data. Or it has one caller and one short job. |
| **Indirection** | Put a part between two others, so that neither knows the other. | It would only forward. |
| **Protected Variations** | Put a stable promise around what varies or isn't under your control. | The change is only a guess. |

- Low Coupling and High Cohesion never propose a home. They choose between homes that another principle proposed, so don't start from them.
- Protected Variations is the goal behind several of the others.

**The shape that comes out**
- On the outside are the channels: screens, messages from other systems, timers. Each one turns its own input into the same request.
- Behind them is the controller. It coordinates and decides nothing.
- In the middle are the parts from the business. They hold the facts and the rules. They know nothing about databases, providers or frameworks.
- At the edges are the invented parts: a store for the one true record, a gateway that talks to one outside party, one home for each duty.

**One controller or several**
- One for the whole system (a facade controller) fits few requests that share most of their coordination.
- One for each use case (use-case controllers) fits many requests, or requests that change for different reasons while several people work on them.

**When two principles disagree**

| The clash | What settles it |
| --- | --- |
| The facts point to a part, but the job needs a provider or a database. | Split the job. The part says what has to happen and when. An invented part does it. |
| One dependency less, but a rule would be split. | Keep the rule whole. Parts that always change together belong together. |
| A change may come one day. | Compare the cost of protecting it now with the cost of adding it later. In code that is easy to change, later is usually cheaper. Keeping numbers in a table costs nothing, so do that now. |
| Both choices keep all the rules in the next section. | Ask what may change, and what else has to be edited and tested then. Take the shorter answer. If they are equal, pick one, write the reason, and stop. |

## Rules

The developer's version has the same rules in the same words, with the reason for each. Use the numbers when you argue.

1. **One way in** (Controller). Every request from outside has one controller, the first part behind the screens. Every channel goes through it. It coordinates the work and decides nothing itself. With one channel and one part to call, leave the controller out until a second channel appears.
   - In the design: say which controller takes which request, or why none is needed.
2. **A rule lives with its facts** (Information Expert). The part that has the facts for a rule holds the rule, and no other code repeats it. When the facts are spread, each part answers for its own facts, and the controller puts the answers together. A tiny rule with one user can stay where it is used.
   - In the design: name one home for each rule, and add "no other part decides this".
3. **Some jobs don't follow the facts** (Pure Fabrication). A part with business rules doesn't get a job that would tie it to a database, a provider or a framework, or that would give it an unrelated reason to change. It says what has to happen and when. Another part does it.
   - In the design: list what the part must never depend on.
4. **Only the one true record can promise "once".** When several people can act at the same moment, the store that holds the one true record makes the promise. It checks and saves in one step, so that no other writer gets in between. A check in memory may stay, for a quick and helpful answer. Everything in memory is a proposal until the store accepts it.
   - In the design: give the promise to the store, and call every other check a quick answer.
5. **A repeat changes nothing.** When a request can arrive twice and a repeat would do harm, it carries an identifier, and the store saves that identifier in the same transaction as the change. A repeat gets the first answer, and nothing else happens.
   - In the design: say where the identifier comes from, such as the provider's message number or a one-time value in the form.
6. **Having the facts is not the right to decide.** When a rule is somebody's policy, the code applies it the way that person decided it, and never fills a gap with a guess. The policy is kept as data or in one small place, and the design names the person.
   - In the design: write the name beside the policy, and take every gap to the owner.
7. **The part that keeps a thing creates it** (Creator). The part that contains or records a thing creates it, and refuses one that would break its rules. When creating it is complicated or depends on its kind, a factory does it. A plain value is made where it is used.
   - In the design: say what the creator refuses.
8. **Different behavior gets its own version, different numbers get a table** (Polymorphism). When kinds need different code in several places, each kind has its own version behind one operation with one promise, and one place chooses the version. When kinds differ only in values, they are rows in a table. One condition in one place stays a condition.
   - In the design: list the kinds. For each difference, say whether it is behavior or a number.
9. **An invented part has one job and takes no rule with it** (Pure Fabrication). A part that doesn't come from the business, such as a store or a gateway, has one job that fits in one sentence. It never reads another part's data to decide something for that part.
   - In the design: write that one sentence.
10. **Unknown stays unknown** (Indirection). A gateway turns an outside party's answers into our own words. No answer, or an answer it has never seen, becomes "unknown". It never becomes a success, and it never becomes a refusal.
    - In the design: define every answer, and say what follows from "unknown".
11. **Protect what varies now** (Protected Variations). Put a stable promise around what varies today, and around what isn't under our control. The promise includes what each failure means. Leave a change that is only a guess unprotected, unless preparing for it costs almost nothing now and a lot later.
    - In the design: list what isn't protected, with the sign that brings it back.
12. **Keep a rule whole** (Low Coupling, High Cohesion). Cut a dependency on something that changes for outside reasons. Accept a dependency on something that is stable and in the same hands. Never split one rule over parts that would then always have to change together.
    - In the design: before you divide a part, check that each of its rules stays in one piece.
13. **Structure earns its place.** Take out a layer that only forwards. Take out an interface that has one version, no stand-in in any test, nothing outside our control behind it, and no other team on the other side.
    - In the design: say for each layer which dependency it removes.
14. **When the facts move, the rule moves with them.** A part that has to fetch most of its facts from other parts is no longer the right home for the rule.
    - In the design: write "look at this again when", with the facts that could move.

## Steps

Take one request at a time.

1. **List the requests.** Write who or what asks, and for what. Other systems and timers ask too. Two inputs that mean the same thing, such as a reply by text and a click on a link, are one request.
2. **Write the contract of the request.** It says what has to be true before, what has changed after a success, and every refusal.
   - Could a correct caller still run into this case, because someone else changed the facts in the meantime? Then it is a refusal, and the request has to check it.
   - Can only a broken caller cause it? Then it is a precondition, and breaking it is an error.
   - Can the request arrive twice? Then add one line: a repeat returns the first answer and creates nothing.
3. **Choose the controller.**
4. **Find a home for every line of the contract.** Write the job as one sentence: "decide whether this item can still come back". List the facts that it needs, and which part has each one.
   - Look among the things of the business first.
   - Every new thing needs a creator.
   - Every link needs a part that knows both ends.
   - Every refusal needs a part that has the facts behind it.
5. **Hold each choice against Low Coupling and High Cohesion.** Ask what may change, and what else has to be edited and tested then. A part that relies on an order, on timing, or on what another part's answer means depends on that part too. No diagram shows it, and it often costs the most.
6. **Fill the gaps.** Where nothing from the business fits, use Polymorphism, Pure Fabrication, Indirection or Protected Variations.
7. **Follow one success and one refusal through the parts.** Every line of the contract needs a home and a message. Every message is a dependency, so ask whether it is needed.
8. **Sort the known changes.** Some vary today (variation points). Some are guesses (evolution points). Write down both, and protect the first.
9. **Take every open policy to the owner.** The parts have the facts. The owner says what should follow from them.
10. **Write it down,** with the reason for each home.

## What to write in the design

- Name the parts in the words of the business. Leave out files, classes and functions. They can change while the design stays true.
- Name GRASP in the design entry. The project manager copies it to the design ticket, and that opens the coding version for the developer.

| Where | What |
| --- | --- |
| HLD | The requests and who makes them. The controllers and what each one takes. The outside parties, and the part in front of each. The changes that are deliberately not protected. |
| SDD | For each request: its contract, the table of jobs (job, home, reason), and the path of one success and one refusal. |
| Design entry | What must stay true for this part: what it decides and why it can, what it refuses, what a repeat gets, what its answers mean, what it must never depend on, and the sign to look at it again. Its line "Details" says where the contracts and the table of jobs are, because the developer builds from them. |
| Your answer to a plan | The home of every rule that the change touches. A developer who isn't told is likely to put a rule where they are already working. |

Sentences that a developer can check:
- "The order decides whether an item can still come back, because it has the delivery date and the earlier returns. No other part decides this."
- "'Paid' means that the provider accepted the refund. It is never used for 'sent, no answer yet'."
- "Not protected: a second card provider. Look at this again when one is planned."

When the design changes later, write these first:
- What is promised today, and what will be promised.
- Which jobs move, and which facts moved to cause it.
- What stays the same.
- Whether a guess has become a plan. If it has, add its protection now, with the meaning of each answer.
- How it is proved: which old tests stay unchanged, and which new cases there are.

## What to look for in a plan

Check for too little and for too much. If you only look for missing structure, every plan grows layers.

**Too little**

| In the plan | Say |
| --- | --- |
| A rule sits in a screen, a message handler or the controller | Which part has the facts? The rule goes there (rules 1 and 2). |
| One part reads another part's fields to decide something | Ask that part the question instead (rule 2). |
| A part with rules calls a provider, a database or a framework | It says what has to happen. Another part does it (rule 3). |
| "Check that it isn't taken, then save" | Two people can both pass the check. The store has to refuse (rule 4). |
| Nothing about a repeat, a timeout or an answer that nobody knows | Each one needs an answer in the plan (rules 5 and 10). |
| A gap in a policy is filled with something sensible | The owner decides it (rule 6). |
| A new kind adds the same condition in several places | One operation, and a version for each kind (rule 8). |

**Too much**

| In the plan | Say |
| --- | --- |
| A "rules service" reads a part's data and decides for it | The rule goes back to the part with the facts (rule 9). |
| A class for each kind only returns another number | A table (rule 8). |
| A new layer has the same operations as the part behind it, and only forwards | Take it out (rule 13). |
| An interface has one version, no stand-in in the tests, nothing outside behind it and no other team | Use the part directly (rule 13). |
| Something protects a change that the design lists as not protected | Leave it out until the change is planned (rule 11). |

**When the plan gives a job to another part than the design does**
- Ask which facts the job needs, and which part has each of them now. If most are elsewhere, the developer is right. Change the design first, then the plan goes on.
- If both choices keep all the rules, the design stands. Say why you chose it.

**Leave to the developer where the design is silent:** classes or functions, names, helpers, and the mechanism that protects a change. Another choice here isn't a mistake.

## Watch for

- **A check in memory that is taken for a promise.** Every request can work on its own copy, and both copies say "free".
- **A home that has to fetch its facts.** The facts have moved, and the rule stayed behind.
- **The central thing of the business.** An order or a customer attracts every new feature. Give it a new job only when that job changes for the same reason as the others.
- **Cohesion measured by size.** Twenty operations with one purpose belong together. Three with three purposes don't. Count the reasons for change.
- **One reasonable addition at a time.** A part loses its focus slowly. Look at it again when a new kind of person starts to ask for changes in it.
- **A part named Manager, Helper or Scheduler.** If one sentence can't say what it does, it does several jobs.
- **A duty with a way around it.** One path skips the access log, and people still believe that every read is in it. Write down which paths it covers.
- **An interface on the wrong side.** The part that your team changes every week is wrapped, and the provider's calls are spread through the code. Protect what you don't control first.
- **The word "controller".** Here it is the first part behind the screens. In Model-View-Controller it belongs to the screen. In responsibility-driven design it makes decisions. Say which one you mean.
- **Structure that nobody takes out.** When a kind, a provider or a planned change is gone, its layer goes too.
- **A design that quietly follows the code.** When the two differ, the code gets fixed, or somebody decides to change the design and writes the reason down.

## Example

A shop takes items back. Customers ask on the web page, and employees ask at the counter. The owner says: "Thirty days, two days for food. The money goes back to the card, or they get store credit. And last month we refunded one lamp at two counters."

**The contract of "return an item"**
- Before: the order is known, and the item is in it.
- After: the item counts as returned, and one refund was started.
- Refusals: too late, and already returned. "Already returned" isn't a precondition, because another counter can take the item back while this screen is open.
- A repeat returns the first answer and starts no second refund.

| Job | Home | Reason |
| --- | --- | --- |
| Take the request from the web page and the counter | The returns controller | Two channels, one request |
| Know how many days each kind of item has | The return policy, a table that the shop manager decides | The kinds differ only in numbers |
| Decide whether an item can still come back | The order | It has the delivery date, the items and the earlier returns |
| Create the return | The order | It records its returns |
| Make sure that an item comes back only once | The return record | Two counters can ask at the same moment |
| Refund to the card, or give store credit | Two versions of one "refund" | They need different code for the payment and for the receipt, and both exist today |
| Talk to the card provider | The card gateway | Outside our control. Its answers become paid, declined or unknown |

**The path of one refusal**
1. The counter sends the request to the returns controller.
2. The order says that the lamp can still come back, and proposes a return. Its copy is a minute old.
3. The return record refuses, because the web page was faster.
4. The controller starts no refund, and the counter shows "already returned".

**The design entry of the order**
- Decides whether an item can still come back, because it has the delivery date, the items and the earlier returns. No other part decides this.
- Applies the return policy. A kind of item without a number of days is an error, not thirty days.
- A return is a proposal until the return record accepts it.
- Knows nothing about the database, the card provider or the screens.
- Look at this again when items can come back without an order.

**The rest of the design**
- Not protected: a second card provider, and returns by mail. Nobody has asked for them. Look at this again when one of them is planned.
- For the owner: what happens when the card provider doesn't answer? The item is back, and nobody knows whether the money is.
- Left plain: the monthly list of returns. It is one procedure, and no other request needs its rules.

## Done when

An owner who asked for GRASP by name can check these too.

- Every request has one controller, or a reason why it needs none.
- Every line of every contract has one home, and a reason that fits in one sentence.
- No rule has two homes. The only double is a quick check in memory in front of the store's promise.
- Parts with business rules depend on no database, provider or framework.
- Every answer from outside has a meaning, "unknown" included, and the owner has decided what follows.
- Every policy has a name beside it.
- Every request says what happens when two people ask at once, and when it arrives twice.
- Every invented part has one job that fits in one sentence.
- The changes that aren't protected are on a list, each with the sign that brings it back.
- No design entry mentions a file, a class or a function.

## Then open

- `cache/domain/which_one_fits_structuring_business_logic.md`: when you still have to choose between plain procedures and parts that hold their own rules.
- `cache/domain/object_oriented.md`: when the requests and the words of the business aren't worked out yet.
- `cache/domain/responsibility_driven.md`: when roles and who works with whom should lead the design.
- `cache/principles/information_hiding.md`: when the question is what a part hides and what its interface says.
- `cache/principles/which_one_fits_duplication_and_coupling.md`: when two parts compute the same thing and you have to decide whether they share it.
- `subjects/rules_that_must_never_break.md`: when a rule has to hold while several people act at once.
- `subjects/what_happens_when_it_fails.md`: when an outside party can fail or not answer.
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: when a part seems to need a Strategy.
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md`: when a part seems to need an Adapter.
- `cache/objects/which_one_fits_creating_objects.md`: when a part seems to need a factory.
- `cache/dependencies/hexagonal.md`: when the whole application has to be kept apart from its outside parties.
- `cache/storage/functional_core.md`: when rules should work on values that were loaded before.
