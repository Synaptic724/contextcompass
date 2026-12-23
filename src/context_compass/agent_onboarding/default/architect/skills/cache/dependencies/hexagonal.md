# Hexagonal architecture (ports and adapters): design version

Purpose
- Decide which outside needs get a port (an interface that the application defines), and write down what each port promises.

Use it when
- Several channels need the same rules, or an outside system is likely to change or to fail.
- A rule can only be tested with the database or a web request running.
- An outage at a provider stops an operation that doesn't need that provider.
- Sensitive data has to go along known, logged paths.
- The `dependencies` setting is locked to hexagonal, or the owner asks for ports and adapters.
- A plan adds, changes or removes a port, or a developer says that one doesn't fit.

## Don't use it when

Each of these speaks for the plain way. Weigh them against the rules and the channels that the part really has.

- The part only stores, lists and edits records, and has few rules. Plain framework screens are enough, with constraints in the database as the backstop.
- There is one user interface, one database and no other system.
- The software is a prototype, a demonstration or a one-off script.
- Most of the value comes from the framework's own features, such as admin screens and generic views. They write records without going through the application.
- Nobody on the team knows the style, and the deadline is fixed. Start with the plain way, and keep the rules free of web and database code. They can become the inside later.
- The part is a small package that wraps one outside API. The package is an adapter (code that translates between a port and one technology), so it gets no ports. Each application that uses it owns its own port. One exception: a package that offers one service over several interchangeable providers. There, the public interface is a real port.

Decide this for each part. A core with rules can be hexagonal while its reference data stays on plain screens.

**Put the plain way beside it.** Every channel calls one service module. No screen touches the protected tables directly. A guard in the database keeps the rule when two requests arrive at once. Messages go through an outbox (a record of what still has to be sent, saved together with the change) and a thin wrapper around the provider. This already handles the two worst failures: a rule broken by simultaneous requests, and messages that vanish in an outage. The case for the hexagon grows with the number of channels, outside systems and shared rules. It shrinks with them, too.

**There is a step in between.** Put one port at the one boundary that hurts, and leave the rest plain. If that solves the problem, stop there.

**If the setting is locked and the style fits badly,** say so once, with the reason. The owner decides.

**Signs that the answer has changed:**
- A second channel needs the rules, a test of a rule needs the database, or an integration gets replaced. Add ports.
- A port has had one pass-through adapter for a long time, and no test replaces it. Remove the port.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Who or what starts something here? People, other programs, a timer, a file that arrives, a provider that calls back? | The driving side. Several channels for the same rules speak for this style. They don't decide it alone, because one service module can serve them, too |
| Which other systems do you need? Which one do you expect to replace, and which one has failed before? | The driven side, and which port comes first |
| When that system is down, does the user's work stop, wait or go on without it? | The failure policy, and whether the call can leave the request |
| Does the user need the result at once, or is "it's on its way" enough? | A call inside the use case, or a record that a job works off later |
| For each effect outside, such as a message or a payment: may it happen twice? | How strong the port's promise has to be |
| If nobody can tell whether it happened, what may the user hear, and who finds out? | The outcome "unknown", and who settles it |
| What has to hold even when two requests arrive at the same moment? | The promise of the storage port |
| For each "no": what does the user hear, and what can they do next? | The outcomes of the driving ports |
| A file arrives with a row that nobody can read, or with one that a rule refuses. What happens to the rest? | The policy of the import. An unreadable row can mean that the whole file is wrong, unless its rows are independent, as in a price list. A refused row only says something about itself |
| Which facts must never go out, or never come in? | What the port has no field for |
| Which data has no rule to protect? | What stays on plain screens |

## What it costs

- **More code at the start.** Ports, adapters, mapping between the outside's data and yours, one place that connects everything, and contract tests (one suite for each port, run against every adapter). The first release is slower. Later changes to integrations can get cheaper, but only if such changes really come.
- **More ideas to learn.** A reader has to jump from an interface to the code behind it.
- **Lost framework features.** Admin screens, model forms and generic views go around the application. Give them up for data that a rule protects. Keep them for data that no rule protects.
- **Slow lists, if you're careless.** A repository (it stores and finds one kind of object) that loads objects one by one makes a list screen slow. A screen that needs its own view gets a read-only query port: one question, one query, plain results. That is one more port.
- **The database isn't really hidden.** A promise may rest on a feature of one database. Another database needs another mechanism and a new proof. Don't sell the style as "we can swap the database".
- **The fast tests don't replace the slow ones.** Without tests against the real technology, the team only has fast tests of its stand-ins (the replacements that tests use).

What you get for it:
- The rules exist once, and every channel uses them. The build can catch a channel that goes around them to the database, so this doesn't rest on discipline alone.
- A test can produce every outside failure, so the hard policies get tested, too.
- A provider's change stays in one adapter. An upgrade of a framework doesn't touch the rules.
- Sensitive data goes along narrow, named paths, and the log sits in one place.

What it doesn't do:
- It doesn't keep the system running when something that a use case needs is down.
- It doesn't keep a promise by itself. It gives the promise a home, which is the port's contract. An adapter has to keep it, and a test against the real technology has to show it.
- It doesn't choose what happens in a failure. The owner does.
- It doesn't replace monitoring. A timer that never fires produces no error at all.
- It doesn't decide what runs separately. Ports are interfaces in the code, not network calls.

## How it shapes the parts

**Inside and outside.** Inside are the rules and the use cases. Outside is everything else: screens, jobs, tests, the database, providers and the clock. The inside names nothing outside.

**Which side is it on?** Whoever starts the conversation decides that. The direction of the data doesn't.
- Driving means that they call the application: people at a screen, other programs, an import job, a timer, a test.
- Driven means that the application calls them: the database, another system, a provider, the clock, the access log.
- A timer is driving, because the application never wakes itself up. Name who starts each use case that depends on time.
- One system can be on both sides. A payment provider is driven when you ask it for a refund. It's driving when it reports a payment. Those are two ports and two adapters.

**Does this need get a port?**

| The need | Port? |
| --- | --- |
| It reaches outside the program: storage, another system, a provider | Yes |
| The time, when a rule depends on it | Yes, a clock. A test has to be able to say what "now" is |
| Several changes have to be kept together | Yes, a unit of work. The use case says what belongs together, and the adapter keeps that promise |
| One screen needs its own view of stored data | A read-only query port |
| A calculation, or a decision on facts that you already have | No, a plain function |
| Data that no rule protects | No, plain screens outside the hexagon |
| An interface that only repeats one function, and that no test replaces | No. Wait for a second technology or a real test need |

**How much goes into one port?**
- Put use cases into one driving port when they serve one purpose, have the same kind of actor and change for the same reasons.
- Make one driven port for each role that the outside plays, such as "keeps the stock" or "sends a message".
- Avoid the extremes: one port for everything, one for each method, one for each table.
- Give each channel only the ports that it needs. Then a bug in the public site can't reach the staff's operations.

**What does a port promise?** Its contract has five parts:
1. What is asked, in the application's words.
2. What crosses, and what never does. A fact that the port has no field for can't get through. This turns a privacy rule into structure.
3. Every outcome, including the failures that the caller has to handle.
4. The guarantee, including what holds when two requests arrive at once.
5. What the caller has to do next, above all after "unknown".

| Outcome | It means | The design says |
| --- | --- | --- |
| Refused | A rule says no | What the user hears, and what they can do next |
| Not now | Nothing happened, or a repeat does no harm. A later try may work | Who tries again, for how long, and what comes after that |
| Never | It can't work for this case | Who takes over |
| Unknown | It may have happened | What the user hears, and who finds out. It's never called "failed" |

**Who decides about permission?** Each channel finds out who is asking. What that person may do is a rule, so the inside decides it, once, and the log sits next to it.

**How strong is the guarantee?** Follow the cost of breaking it. A second confirmation message is a nuisance, so that port may send twice. A second refund costs money, so that port has to recognize a repeat. For that, the caller sends a request key (an idempotency key): a unique value that stays the same for every try.

**What has to happen together?** All changes that must succeed or fail as one belong to one unit of work. One operation of a port can also save everything that belongs together, with the answer to the request and the messages. Then that call is the commit, and the adapter runs one transaction for it. An effect outside your database can't join it. Ask whether the caller needs the effect's result at once.
- It can wait: save the intention together with the change, and let a job carry it out (an outbox). After a crash the job may do it twice, so the port has to tolerate a repeat or recognize it.
- It's needed at once, such as a refund that the screen has to confirm: save the decision, then call, then save the outcome. A job settles what stays open. It asks the provider before it acts. Name that job, and who starts it.

**One hexagon or several?** One is enough for a small application. When it gets crowded, split it by business capability first. Each module gets its own inside and its own adapters. Modules talk through each other's ports, never through each other's tables.

**What the style leaves open.** You choose how the inside is built and how many ports there are. The developer chooses how an interface is written, whether an outcome is an exception or a value, how the wiring is done and how the folders look. Don't reject a plan for one of these.

## Rules

They hold for each part that the design calls hexagonal. The coding version has the same words.

1. **The inside depends on nothing outside.** It imports no framework, driver, client library, adapter, settings or wiring. Why: a change of technology must not reach a rule, and a rule must be testable alone.
2. **Every conversation with the outside goes through a port.** Why: a path around the application also goes around its rules, its permission checks and its log.
3. **The application owns every port: its operations, its data types and its outcomes.** Why: the technology has to fit the need. The other way around, each change of the technology reaches the rules.
4. **A port is named and shaped by its purpose, never by a technology.** Why: a port that mirrors a table or a provider's API carries their changes inside.
5. **A driving adapter only translates.** It checks format and identity, calls a port and maps every outcome. Why: a rule that sits in one channel is missing in the others, and the tests of the application don't cover it.
6. **A driven adapter only implements.** It makes no business decision that its port's contract doesn't state. Why: nobody finds a rule that hides in a query, and the tests of the application don't cover it.
7. **Only the application's own data crosses a port.** No row, request, response or object of a database mapper crosses, and nothing that still needs an open connection. Why: whoever receives it depends on the technology, even when no import shows it.
8. **The adapter that sees a technology's error translates it.** "Not now", "never" and "unknown" stay different outcomes. Why: the use case acts differently on each, and "failed" instead of "unknown" invites a second payment.
9. **Adapters are chosen and connected in one place outside the application, once, at startup.** Why: scattered wiring hides the whole, and a choice for each request is a path that nobody reviews.
10. **Every use case can run with no real adapter at all.** Why: only then can a test produce every outside failure on demand.
11. **Adapters that stand in for one another pass the same contract tests.** Why: a test with a stand-in proves something only if the stand-in behaves like the real thing.
12. **One use case is one unit of work, and only the use case commits it.** Two exceptions: an outside effect whose result the caller needs at once has one unit of work before the call and one after it, and a job that works off many items has one for each item. Why: only the use case knows what belongs together.
13. **No transaction stays open during a call to another system.** Why: the call can take seconds while the transaction holds a connection and locks, and its effect can't be rolled back anyway.
14. **A promise about simultaneous requests is kept at the moment of the write.** Why: two requests can both check, both find nothing wrong and both write.

## Steps

**A new part**
1. Write each use case at the application's boundary: who asks, the goal, the rules and every outcome. Leave out screens, tables and providers. Check it: would the text survive a new screen, a new channel and a new database?
2. List everyone and everything that takes part. Sort them by who starts.
3. Group the use cases into driving ports.
4. Walk through each use case. Stop each time it needs something from outside, and write the need in the application's words. Each need becomes an operation on a driven port.
5. Write each port's contract. Take every "no", every "not now" and every "unknown" to the owner.
6. For each outside system, decide what people notice when it fails, what the application does, who decided that, and how the team finds out.
7. Decide what one unit of work covers, and which promises have to hold against simultaneous requests.
8. Name the parts that stay outside the hexagon, with the reason.
9. Show the owner this design. Set the plain way beside it, with the cost of each, unless the config locks the choice. Record the choice, the reason and what would change it.

**Code that exists already**
1. Follow each entry point to the place where objects get created. Is there one place that builds the adapters and passes them in?
2. Find a rule that you know. See what the code around it imports.
3. Look for interfaces that live next to the rules, with the technology's code elsewhere. Read what crosses them.
4. Look for tests that run the use cases with stand-ins, and for contract tests. Names and folders prove nothing.
5. Say exactly what you found: "hexagonal, with these exceptions". Then ask the owner what was meant.

**When it breaks several rules, repair in this order:**
1. Fix what can hurt someone now: a broken promise, an error that lies, a path around the rules or the log. When it does harm today, it's an incident (`team/incident_loop.md`).
2. Stop new breaks. Record today's, each with an owner and a reason.
3. Remove what leaked into the innermost code.
4. Put the riskiest outside systems behind ports: money first, then the providers that fail.
5. Move rules out of the adapters.
6. Reshape a badly cut port when you touch it, and drop ports that protect nothing.

## What to write in the design

- **HLD:** which parts are hexagonal, which aren't, and why. The list of ports with side and purpose. The failure table from step 6. Each exception to the rules, with an owner and a review date.
- **SDD of a part, or the HLD when it has none:** the full contract of each port. What one unit of work covers. Where each promise is kept. Each rule that sits in two places on purpose, such as in the code and in a database constraint. Write that down, or somebody will "simplify" one of them away.
- **Design entry:** what must stay true, in words. Each port's promise, what never crosses it, and the rules that belong to this part. Say where the contracts stand, because the developer works from the entry. No files and no classes. Write the promise there, not the mechanism that keeps it. Name hexagonal as what the part uses. The project manager copies it to the design ticket, and that opens the versions of the other roles.

A contract in words looks like this:
- **Refunds** (driven). Gives back all or part of a payment. Also says what became of a request key: done, still working or no record.
- Crosses: a request key, the payment's reference, the amount. Never the customer's name or what they bought.
- Outcomes: done. Not now, which means that certainly nothing happened. Unknown, which means that money may have moved.
- Guarantee: the same request key never pays back twice.
- Caller: after "unknown", never report a failure. Record it. Ask for the status before any new try, and use the same key again.
- Shown by: contract tests with a repeated key, against the stand-in and the provider's test mode.

A row of the failure table looks like this:
- **The mail provider is down.** Customers get their confirmation late, and orders go on. The application keeps each message as due and tries again. After four hours a clerk gets the list. The owner chose the four hours. An alert reports when the oldest waiting message is late.

**What counts as a design change:**
- A port's contract changes, or a port is added or removed.
- A rule moves across the boundary.
- A rule about who may depend on whom changes, or one of its exceptions.
- A new or replaced adapter behind an unchanged contract isn't one. A new channel isn't one either, as long as the existing operations are enough for it.
- When a change overturns an earlier decision, quote the old sentence and write the new one. Otherwise the next reader trusts the wrong one.

## What to look for in a plan

- Each outside need has its port. A new or changed port in the plan is a design change. Decide that first.
- Each new outcome is handled in every channel that uses the port. Ask for the list of channels.
- Names, parameters and outcomes use the application's words. Stop at rows, generic dictionaries, query objects, provider codes and web types.
- Policy stays inside. Stop at a screen, an import job or a query that decides something.
- Each promise has a mechanism that keeps it and a test that can show it. "Check first, then write" doesn't keep a promise about simultaneous requests. A test that makes one call at a time doesn't show it.
- No call to another system happens inside a unit of work.
- "Unknown" never reaches the user as "failed".
- The stand-in and the real adapter run the same contract tests.
- One thin path through the real entry point to the real storage comes first.
- Nothing is empty: no methods that only forward, no interface that no test replaces.
- The import check (a build step that fails when code imports in the wrong direction) gets no new exception. A new exception is a design change.

**When a developer says that it doesn't fit:**

| The developer shows | Answer |
| --- | --- |
| The port has one adapter, passes values straight through, and no test replaces it | Agree. Drop the port and use a plain function |
| A list loads its objects one by one | Keep the boundary. Add a read-only query port for that screen |
| The real technology can't keep the promise | Change the promise or the technology. What the business promises is the owner's decision |
| Something happens that no outcome covers, such as a lost reply | Add the outcome, and what each channel says about it |
| The rule has to sit in the database | Agree, if the contract states the rule and a test shows that the adapter keeps it |
| "It's only a read-only report" | Ask what else the direct path skips, such as permission or the log. Then add a port, or a written exception with an owner and a review date that keeps the log |
| Every service method only forwards | See whether the rules sit in the adapters. If there are none, take the hexagon away from this part |

## Watch for

- **A catch-all port.** The name doesn't tell what the application offers or needs. Split it by purpose.
- **A port for each method.** If they always change together, they are one port.
- **A port for each table.** The use case then decides which rows to touch, and a change to the tables changes the rules.
- **A name with a technology in it,** or an outcome that is a web status. The technology is on the wrong side.
- **A contract that changes under a channel that ships later,** such as a mobile app. Plan the old and the new form side by side, and say when the old one goes.
- **An adapter as a network service** "to do it properly". Splitting needs a reason of its own, such as separate scaling or ownership.
- **Another program in the same tables.** It goes around every port, every rule and the log.
- **Small steps away.** Each one looks reasonable: one framework import, one direct report, one rule in an import job, one more exception. Have the code compared with the design at each release.
- **A design edited to match the code.** Fix the code, or decide on a new design. Don't rewrite the old intention.
- **A green import check taken as proof.** It doesn't see rules in adapters, rows in generic dictionaries, a broken promise or wrong wiring.
- **Structure without content.** An agent can fill in forwarding services and single-use interfaces because the pattern seems to ask for them. Ask what each one protects.

## Example

A shop sells online and at the counter. The owner says: "We sometimes sell the last lamp twice. And when the mail provider is down, nobody can order."

**The use case at the boundary:** "Place an order. A customer, or a clerk for them, orders items. The shop accepts the order if everything is free. Otherwise it says what is sold out. A confirmation follows." It names no button, no table and no provider.

| Port | Side | At the other end | Promise |
| --- | --- | --- | --- |
| Placing orders | Driving | Web shop, counter screen | Accepts an order only if everything is free. Otherwise names what is sold out |
| Sending due messages | Driving | A timer | Works off the messages that are due |
| Recording payments | Driving | The payment provider's callback | The same report can come twice and counts once |
| Stock | Driven | The database | Never reserves more than is free, even when two orders ask at the same moment |
| Messages | Driven | The mail provider | Keeps "not now" and "never" apart. May send twice |
| Refunds | Driven | The payment provider | The same request key never pays back twice |

- **Ports that the table leaves out:** the unit of work, a clock, the storage of the orders, and a driving port through which a timer settles the refunds that are still open.
- **No port:** the total of an order is a plain function. The list of store addresses stays on a plain screen.
- **What changes for the owner:** an order only records that a message is due. A mail outage delays messages and stops no order. The last lamp is guarded at the write.
- **The plain way** fixes both complaints, too. What tips it here is two channels now, more of them planned, and refunds whose failures have to be tested without moving money.

## Done when

- Every use case reads without naming a technology.
- Every outside need has a port, or the design says why it has none.
- Every port has its outcomes, its guarantee and the caller's next step. The owner has decided every "no", every failure and every "unknown".
- Every promise about simultaneous requests stands in a port's contract.
- Every use case that depends on time has somebody who starts it.
- The design names the parts that aren't hexagonal.
- The plain way stood beside it when the owner chose, or the config locked the choice.

## Then open

- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` when you aren't sure that this is the right structure.
- `subjects/contracts_between_parts.md` to write the contracts, and `subjects/rules_that_must_never_break.md` for the promises under simultaneous requests.
- `subjects/what_happens_when_it_fails.md` for the failure table.
- `cache/domain/domain_driven.md` to shape the rules inside, or `cache/storage/functional_core.md` when the inside is mostly calculation.
- `cache/dependencies/clean.md` or `cache/dependencies/onion.md` when the inside needs more structure of its own.
- `cache/deployment/modular_monolith.md` when one hexagon becomes several modules.
- `subjects/changing_what_exists.md` to bring this into code that runs already.
- `subjects/record_a_decision.md` for the decision and its exceptions.
