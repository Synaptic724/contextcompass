# Component-based design: design version

Purpose
- Divide a system into components that state what they offer and what they need, so that each one can be assembled, checked and replaced without touching the rest.

Use it when
- A part will change or fail on its own schedule, such as a bought service or a provider that needs a backup, and the rest has to keep working.
- A rule has to hold in one place and be tested there, such as "every access is logged".
- Somebody asks whether one part can replace another, and nobody can answer without reading code.
- A part has to be replaced while it still holds unfinished work.
- The owner or the config names component-based design.

## Don't use it when
- There is one database, nothing outside, and one or two people or agents know all the code. Modules that import and call each other directly are the plain way. They are enough.
- The part will be the same part for the life of the system. An interface with one provider that never changes is one more hop for every reader.
- It is a prototype or a one-off tool.
- Nobody will keep the contracts and their tests. A contract that nobody tests turns into fiction, and it still looks official.

How far to go
- Use it for one part when only one part needs it. Give the shaky outside service an interface and a contract, and let the rest use direct calls.
- Go by the strongest sign, not by the number of signs. One service with a history of outages is reason enough for its own component.
- Add a component runtime (software that connects and swaps components while the system runs) only when swapping parts while it runs is a requirement. A possibility isn't enough.

## Ask first
Ask the owner, in plain words:

| Ask | What the answer decides |
| --- | --- |
| Which outside services do we use? Which one has failed or changed on us before? | Each service gets its own gateway component |
| What do you expect to change? What changes when somebody else decides it? | The list of likely changes. Each one should stay inside one component |
| When this service is down, what must still work? | Which requirements are optional, and which chains have to be cut |
| Is there a quiet time, or does a swap have to happen in the middle of work? | With a quiet time, a part can simply be swapped. Without one, it has to be able to finish its work first |
| When we can't tell whether something was sent or charged, which is worse: twice, or not at all? | The rule for uncertain work. Only the owner can decide it |
| Which rules must hold, whoever is calling? | Promises that one component enforces and a test proves |
| Will another system use this part, or another team release it? | Whether the part needs its own package and its own version history. When people outside install it: `cache/contracts/a_package_for_others.md` |

Ask the owner about promises and policies. Which component owns a rule is your decision, so don't hand that one over.

When the method is named or locked, ask one thing more: does every component have to be deployable by itself? The strict definition asks for that, and a system that ships as one unit doesn't meet it. The wider definition leaves it open.

## What it costs

| | Direct calls between modules | Components, assembled by hand | Components with a runtime |
| --- | --- | --- | --- |
| First release | Fastest | A little slower | Slowest |
| A provider changes | The change spreads to every caller | The change stays in one component | The same |
| Testing a part | Needs patched modules or the real thing | Takes stand-ins through its constructor | Also needs tests for swapping at run time, and those are harder to write |
| Speed | Direct | Almost the same. The extra call is nothing next to a database query | Extra work at startup and at each swap |
| A rule such as "log every access" | Everybody has to remember it | One component enforces it and a test proves it. You still need a check for code that goes around it | The same, with a bigger platform to trust |
| One part fails | It can stop everything that imports it | You decide what stops | A new provider can step in without a restart, if the parts keep their promises about stopping |
| Moving a part to its own process | Untangle the calls first | Keep the interface, and handle network failures | Depends on the product |
| Load on the team | Low at first. It grows with the hidden dependencies | Steady. Every interface change is a design change | Highest. Problems with swapping are among the hardest to find |

What the owner should hear: a slightly slower start, faster changes inside one part, and no surprise about what stops when a service fails.

## How it shapes the parts

What a component is
- Others use it only through its interfaces. It states what it needs. It is built, assembled and replaced as a whole.
- A provided interface is what it offers. A required interface is what it needs from somebody else. Plain modular code leaves out the second one.
- It isn't a class, a folder, a process or a release. One component can hold many classes. Several can ship in one release. One can run as several instances at the same time.

Where to cut
- Give each component one responsibility, and put each likely change inside one component.
- Test a cut with the list of likely changes. For each change, ask which components have to change, and which tests have to run again.
- Count the interfaces too. Every cut adds some, and it has to earn them.
- Stop when a cut hides nothing new. Two gateways for one provider only copy its details.

Who owns the data
- One component writes each set of stored data. The others ask that component.
- A report over several components reads views that the owners publish. A view is part of its owner's interface, and it changes like one.
- In one shared database, let each component write only its own schema. A wrong write then fails at once, and nobody has to notice it in a review.

What every component has in common
- Give all components the same small interface for starting and stopping. Only the startup and stop code of a process calls it. No component starts or stops another one.
- When a component works in the background, it accepts the work, returns, and reports the outcome later to a receiver that the caller hands in. One slow call then doesn't hold up the rest. The caller writes the outcome into its own data. The worker never does that for it.

How many providers a requirement takes (its cardinality)

| Write | It means | Choose it when |
| --- | --- | --- |
| `1..1` | Exactly one | The component can't keep its contract without it |
| `0..1` | One or none | The component keeps its main promise without it, and says what is missing |
| `0..n` | Any number, also none | Others want to hear something from this component, and it has to work when nobody listens |
| `1..n` | At least one | It must never run without one. Look for a cycle first |

What one failure stops
- Start at the part that fails. Follow the mandatory requirements to everything that needs it: each `1..1`, and each `1..n` that has no other provider left. All of that stops too.
- When the chain reaches something that has to stay up, make one requirement on the way optional. Write down what the component still does without it, and what it shows instead.

Cycles
- Two components that each must have the other can't start. Choose a repair:

| Repair | Right when |
| --- | --- |
| Make one side optional, and let the late part catch up when it starts | What it missed can still be found, because it can ask for it |
| The sender saves what happened, and each listener reads it when it is ready | Nothing may be missed. Somebody has to keep track of what each listener has read |
| Turn the requirement around | Rarely. The flow gets slower and more complicated |

The big choices

| Choice | Start with | Go further only when |
| --- | --- | --- |
| Shipping | All components in one release | A second system uses a part, or separate teams have to release their own parts. Old and new versions of an interface then run side by side |
| Assembling | By hand, in one startup function for each process | Parts are swapped during working hours as a routine. Every part that holds work then needs a way to drain |
| Running | In one process | A part has to be placed, scaled or restarted by itself. Every call to it can then fail partway |
| Binding (connecting a requirement to one provider) | At startup | A provider has to change without a restart. The later the binding, the more a part has to promise about unfinished work |
| Goal | Your own parts, easy to replace | You mostly assemble parts that already exist. Choosing and checking them is then the main work |

Replacing a part that holds work
- "Stopped" can mean five things: somebody asked it to stop, it takes no new work, it has drained, nobody calls it anymore, or it has let go of everything. Write down which of the five each call establishes.
- "Drained" means that everything it accepted has an outcome, and that each outcome is recorded.
- Then choose how to swap:

| Way | Fits when | What it costs |
| --- | --- | --- |
| Swap at a quiet time | There is a time with nothing in progress. It needs no protocol, so take it whenever you can | An outage during working hours has to wait |
| Wrap the new part so that it keeps the old promise | The new part has a signal for "all finished" that you can trust | Stopping can take as long as the outside service hangs |
| Change the callers: stop, wait with a limit, hold what is uncertain | You know every caller that stops it | Uncertain work needs the owner's rule, and somebody has to check it |
| Make a repeat harmless | The outside service recognizes a repeated request, or you record each attempt and look before you send | It depends on that service |
| Give the part its own process | A library that hangs has to be contained | One more process to watch. Its exit doesn't tell what was already accepted |

With other methods
- Fits: `cache/dependencies/hexagonal.md`. Its ports are interfaces at the edge of one application, and its adapters are gateways. It shapes one application. This method says how the parts are declared, assembled and replaced.
- Fits: `cache/deployment/modular_monolith.md`. Business modules make good components. This method adds declared needs, an assembly map and contract suites.
- Fits: `cache/domain/domain_driven.md`. A bounded context suggests where a boundary can fall. One context can hold several components.
- Fits: `cache/contracts/contract_first.md` for writing a contract before either side exists, and `cache/contracts/event_driven.md` for the `0..n` requirements. Events also break a start cycle.
- Overlaps: services. A component in its own process is close to a service. A service usually keeps its own copy of what it was given. A component in the same process may borrow it from the caller, so it has to drain before the caller lets go.
- Overlaps: `cache/extension/microkernel.md`. Plug-ins are found and added at run time, as a feature of the product. Here the parts can all be known when you build.
- Clashes: a policy that is woven in from outside (`cache/contracts/aspect_oriented.md`). It hides a need that this method wants declared. A provider that does the logging, with a suite that proves it, keeps it visible.
- Clashes: `cache/data/data_oriented.md`. It may move or reuse memory that accepted work is still allowed to read.
- Clashes: several components that write one table. The contracts no longer cover what really happens.

## Rules
The developer has the same rules under the same numbers.

1. **Declare everything that a component needs.** That includes another component's data, an outside client, a setting and the clock. In the design, every need is a required interface with a name.
2. **Use a component only through its interfaces.** Nobody reaches into its inside, shares changeable state with it or writes its stored data. One direct table read is enough to go around a logging rule.
3. **Write a required interface from the consumer's need, and no wider than that need.** One component can offer several interfaces, one for each kind of consumer.
4. **Put each outside service behind one gateway component.** A library that one component uses inside needs none. The gateway offers the service in your own words, and nobody else knows the service's client.
5. **Keep a rule that needs one transaction inside one component.** A flow across components uses a status and a later step that undoes the earlier one. This limits how small you can cut.
6. **Write down every promise that callers rely on, not only the signature.** That includes refusals, logging, what a repeat does, how long a call takes and what is finished when `stop()` returns. A promise that isn't written down gets changed by somebody who thinks it is internal.
7. **Enforce a protection rule in its provider, on every call.** Don't leave it to the callers, and don't put it in an assertion. Write it as something that the provider promises, not as something that the caller owes.
8. **Judge a replacement by the contract. It may accept more and promise more, never less.** When the contract promises a refusal, accepting more is promising less. Read the contract before you decide which way a change goes.
9. **Run one contract suite against every provider and every stand-in.** A stand-in that fails it is good only for tests that say nothing about the broken promise. A new provider has to pass before it is bound.
10. **Make a requirement optional only when the component still keeps its contract without it.** When you make it optional only to remove an error, somebody silently gets nothing.
11. **Assemble the components in one place for each process, and refuse to start when a mandatory provider is missing or ambiguous.** When two providers fit, the design names the one to use.
12. **Call a component ready only after it has checked what it can check.** Being bound isn't the same as working.
13. **Release an old part's work only after that part has drained.** Say which work, and which running instance.
14. **Treat a timeout as the end of the wait, not the end of the work.** Hold what is uncertain, and let the owner's policy decide.
15. **Give a changed promise a new interface version, even when no signature changed.** Keep it apart from the release number. Many releases can share one interface version.
16. **When a change breaks a consumer, make it in three steps: expand, migrate, contract.** One release is enough only when both sides ship together and no running process or stored data lives through the release. Expand offers the old and the new form. Migrate moves each consumer. Contract, in the sense of "shrink", removes the old form once a search shows that nobody uses it. Turn new behavior on only after the last consumer has moved.

When the config locks this method, all of these hold. These things stay open, and they don't break it: assembling by hand or with a runtime, how components ship, when they are bound, how big they are (as long as they are bigger than a class), how each one works inside, how an interface is written down, and whether reuse is a goal.

## Steps
1. Follow the work. Walk each journey from start to end, and ask who decides each result. Write down the capabilities, and the facts that each one needs.
2. List what will vary: what is likely to change, what is bought and what fails. For each one, name the single place where the change should stay.
3. Propose components. Give each one a responsibility, the change it hides and the data it owns.
4. Compare with a simpler cut. Run both through the list from step 2.
5. Name the interfaces, provided and required, with the number of providers. When a component needs something that nobody owns, go back to step 3.
6. Decide for each component: build it, buy it or reuse something. Qualify what you take.
7. Write the contracts. Ask the owner to confirm each promise that people will notice.
8. Choose how to assemble and ship. Start at the light end of the big choices.
9. Fail each outside service on paper, and follow the chain. Cut the chains that reach too far.
10. Decide how each part that holds work gets replaced, and get the owner's rule for uncertain work.
11. Ask for one thin path through real components as the first piece, with the contract suites running.

How to qualify a bought or reused part
- Hold it against the promises that your component has to keep, not against its list of features.
- Have a developer try it: send a real request, repeat it, and send one that has to fail. For storage, stop the process right after a write and look whether the record is still there.
- Find out what it does in an outage, what it does with a repeated request, how it reports a failure and where it keeps the data.
- Check its license, whether somebody maintains it, and its known vulnerabilities.
- When it fails something you must have, such as durability or privacy, no other feature makes up for that.
- Write down what you took, and why.

## What to write in the design

In the HLD
- The component catalog, one row for each component: responsibility, provides, requires, what it hides, which data only it writes, build or buy.
- The assembly map, one row for each binding: component, required interface, how many, bound to, when, why.
- The rule for version numbers. A workable one: the minor number goes up when no consumer can break. The major number goes up for everything else, a weakened promise included. A consumer states the major version it works with, and the lowest minor.
- The checks that run in every build: assembly, contract suites, interface versions and imports. One check is left for a reader: does the startup code still follow the assembly map?
- The decisions that somebody would otherwise undo, with the reason. For example: "Listeners are optional on purpose. Making them mandatory creates a start cycle."

In the SDD of a part
- Each interface: version, owner, providers, consumers, operations and contract. The one consumer owns an interface that only it uses. The architect owns an interface that several components use, or that every component provides. The provider owns one that only request handlers or startup code use.
- What `start()` and `stop()` establish, how the part gets replaced, and what happens to uncertain work.

In the design entry of a part
- What it provides, what it requires and how many, which data only it writes, and the promises that must stay true. Say where its interfaces are written out, because the developer and the design engineer work from the design entry. No files, no classes. How it works inside isn't part of the design.

A contract has these kinds of clauses. The example is `PaymentTaker.take(order, amount)` in a shop:

| Kind | It says | Example |
| --- | --- | --- |
| Before | What the caller owes | The order is saved, and its number never changes |
| Result | What is true afterward | The card was charged, and the receipt names the charge |
| Refusal | What it refuses, and that nothing changed | A declined card gives "declined". No charge exists |
| Unknown | What it can't know | A lost connection gives "unknown". The charge may still exist |
| Repeat | What the same call does again | It returns the first receipt, and doesn't charge again |
| Same time | What two callers at once get | Two calls for one order make one charge |
| Every call | What happens each time | One line in the payment log, before it returns |
| Never | What it must not do | Return or keep the card number |
| Start and stop | What each one establishes | `start()` returns after the card service accepted our login. `stop()` takes no new charges. `wait_drained()` says yes only when every accepted charge has an outcome |

- Write each clause so that a test can observe it and the owner can check it.
- Put a promise into the interface whose callers rely on it. The last row belongs to the common interface for starting and stopping, not to `PaymentTaker`. When it changes, only the startup and stop code is affected, and the design shows that.

When the design has to change first: ask whether a sentence in the design would become false.
- It would: a new or removed component, any changed promise (also about stopping), a new requirement, another cardinality, another time of binding, another way to ship, another rule for versions. A second provider beside the first is a small change: one more binding, and the suite has to pass.
- It wouldn't: a switch between providers that the design already allows, a new inside behind the same contract, a library upgrade inside a gateway. Designs drift most often at that last one. It becomes a design change as soon as a contract test fails or a promise moves.
- Look at both sides of a change. A new operation is fine for everybody who calls the interface, and it breaks everybody who provides it. A weaker promise is fine for the provider, and it breaks the callers without any sign.

## What to look for in a plan
- An import, a client, a table read, a setting or a clock call that the design entry doesn't name.
- "Same interface" as the whole argument for a replacement. Go through its promises one by one: refusals, logging, repeats, errors, stopping.
- Words such as "faster shutdown", "simpler error handling" or "internal improvement". Each one may be a changed promise.
- A requirement that becomes optional to get rid of a start error. Ask what the component does without it.
- A new provider, and no run of the contract suite.
- An interface change without a list of everybody who uses it and everybody who provides it, stand-ins included.
- A limit on a wait, followed by the same next step as after a real finish.
- New behavior that is turned on in the same release as the expand step.
- A second place that creates components.
- A transaction that is cut in two by a boundary between components.
- A simple stand-in in a test that claims to prove an access rule, or a rule about two callers at the same time.

## Watch for
- Layers instead of components. Every change touches the screen part, the logic part and the database part.
- One component for each class. There are dozens of interfaces with one provider each, and nobody can keep the catalog in view.
- A "common" component that everybody requires. It collects unrelated helpers, and each change means that everything has to be tested again. A shared package that holds only interfaces, their data types and their suites is something else. It has no behavior.
- A requirement that is really the whole provider. A part that sends receipts can suddenly edit customers.
- Look-alikes. A folder named `components` proves nothing. A container that parts call from inside to fetch what they need is the opposite of this method, because it hides every need. Ask: can you tell what a component needs without reading its body?
- Too much trust in a runtime. It gives you order: stop first, then disconnect. It doesn't wait for a part's own work. Taking a part off the list stops new callers, but not the threads that already hold it.
- Variants taken for versions. Variants run side by side, such as a main provider and its backup. Versions follow each other. Both have to pass the same suite.
- A rollback as the safety net. It brings back the code, not the effects. What was sent stays sent.
- Changes that satisfy only the signature. A cached copy or an early return passes every type check. Agents make this mistake easily, because the signature is what they can see. Ask for the suites and the assembly check in every build.

## Example
An online shop takes orders and card payments, and gives loyalty points.

| Component | Provides | Requires | Hides | Owns |
| --- | --- | --- | --- | --- |
| Orders | `OrderCommands`, `OrderQuery` | `StockReservation` 1..1, `PaymentTaker` 0..1, `OrderListener` 0..n | How an order is priced and saved | Orders |
| Stock | `StockReservation` | Nothing | How the warehouse counts | Stock levels |
| Card gateway | `PaymentTaker` | The card service | The card service | Nothing |
| Loyalty | `OrderListener`, `PointsBalance` | `OrderQuery` 1..1 | How points are earned | Points |
| Shop pages | Nothing. It serves screens | `OrderCommands` 1..1, `OrderQuery` 1..1, `PointsBalance` 0..1 | Page layout | Nothing |

- The cut: payment code inside Orders would save one interface. But a new card service would then change Orders, and all its tests would run again. The card service has had outages, so the gateway earns its place.
- The transaction: two buyers want the last item. Stock checks and reserves in one transaction, so both steps stay in Stock. The flow across Stock, the card and Orders gets a status: "held", then "paid" or "released".
- The chain: one morning the card service refuses our login. The gateway can't start. With `PaymentTaker` 1..1, Orders couldn't start either, and nobody could look up an old order. The owner says that looking up must always work. So it is `0..1`, and the contract of Orders says: "Without a payment taker, a new order is refused with 'card payment is down'. Everything else works."
- The cycle: somebody wants `OrderListener` 1..n, so that no order goes without points. But Loyalty needs `OrderQuery` from Orders, so neither could start. It stays `0..n`. When Loyalty starts, it asks `OrderQuery` for the orders that it missed. The reason stands in the HLD.
- The replacement: a new card gateway has the same `take()` and answers faster. It charges again when it is asked again. The contract promises one charge for each order, so it can't replace the old one.
- The trap: Stock promises to refuse more than five of a scarce item. A new provider would grant ten. That looks like accepting more, but it drops a promised refusal.

## Done when
- Each likely change on the list lands in exactly one component.
- Every requirement has a cardinality, and you have followed each outside failure to its end.
- No cycle of mandatory requirements is left.
- Every interface that others rely on has a contract, and a test can observe each clause.
- The owner has confirmed the promises that people notice, and the rule for uncertain work.
- Every binding has a provider, a time and a reason.
- Every decision that looks like a mistake has its reason beside it.

## Then open
- `cache/contracts/which_one_fits_interfaces_across_teams.md`: when you aren't sure that components fit better than contracts or services.
- `subjects/contracts_between_parts.md`: for writing the contracts themselves.
- `cache/contracts/contract_first.md`: when separate teams build the two sides of an interface.
- `cache/contracts/service_oriented.md`: when a capability is offered over a network, across organizations.
- `cache/dependencies/hexagonal.md`: when the design also has to say how one application looks inside.
- `cache/failure/resilience.md`: for what happens when an outside service is slow or down.
- `cache/judging/conformance.md`: for checking that the code still follows the design.
