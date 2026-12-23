# Structural patterns: design version

Purpose
- Decide when an arrangement of objects belongs in the design, which promise it changes, and what to ask of a plan that uses one.

Use it when
- A plan puts something between a caller and the part that does the work: a translator, a wrapper, a stand-in, a front door or a shared pool.
- A cache, a journal, a permission check or a delayed load is about to be added to an operation that others rely on.
- The same translation, assembly or check sits in several places, and the copies have started to differ.
- A developer shows that a supplier, a device or a group of items can't keep what the design promises.

## Don't use it when
- One function keeps the same contract. With one caller, one stable supplier and no optional steps, direct code costs less to explain and to maintain.
- The need is a guess. Separate two concerns in today's code if that helps. Don't build an extension point for a device or a supplier that nobody has asked for.
- The copies only look alike. Three suppliers with similar replies and different meanings are three things to keep.
- The team can't test it responsibly. A direct request is safer than a cache that nobody can check.

None of this puts off what is required now. A permission check belongs in the first route that reads protected data. A supplier whose words conflict with yours needs its translation with the first caller.

## Ask first

| Ask the owner | What the answer settles |
| --- | --- |
| What will people do first when this answer comes back positive? | What the answer has to prove. Judge everything else against it |
| May people act on an older answer, if its age is shown? | No: every route gives the current answer or "unavailable". Yes: a separate operation for recent answers, with an age limit |
| Who may see this, and can that change while an answer is on its way? | Whether permission is checked again when the answer is released, and which routes need the check |
| What should a count or a record prove: one request, or every attempt? | Where the record is made, and so the order of the wrappers |
| If that record can't be made, should the work stop? | Required or best effort. "Stop" adds a refusal to the contract |
| Is the rest still useful when one input is missing? | What a Facade may call "ready", and whether a partial result is allowed |
| If one thing appears in two places, does it count once or twice? | What the total of a Composite means |
| Does every view have to work on every output? | The supported pairings of a Bridge |
| Which other suppliers, devices or views are agreed, and which are only an idea? | An agreed one can justify a boundary now. An idea can't |

## What it costs
Every one of these adds a place to look, a setup that can be wrong, and a path that has to be tested as a whole.

| Pattern | The plain way | It pays when | What it costs |
| --- | --- | --- | --- |
| Adapter | A function and a small table beside the call | Several callers need the same translation, it takes several calls, or suppliers change on their own | Test cases for every code and failure, and for replies from the wrong site. A change in the contract reaches every adapter |
| Bridge | One function selects, another formats | Both kinds of change really happen, each without the other | A shared set of operations. A change in it reaches every output |
| Composite | A list with grouping, or one recursive function | Callers do the same meaningful thing at any level | Rules for combining and for editing that hold at every level |
| Decorator | The step inside the operation | Optional additions differ per object, across several implementations | The setup decides part of the contract, so its order has to be tested |
| Facade | Direct calls, or one shared function | Several callers repeat the same assembly and mean the same by "ready" | It depends on every part it uses, and it attracts unrelated methods |
| Flyweight | One shared constant, or plain copies | A measurement shows many copies of a few heavy values | A pool with a key, a scope and a release rule, and time for the lookups |
| Proxy | One operation that checks and then reads | Several callers need the same access, loading or remote rule | Someone owns permission and freshness. Every way around it has to be closed |

## How it shapes the parts
Most of these live inside a part, and its callers never notice. A pattern becomes a matter for the design when it changes what a caller can rely on.

- **Adapter** gives an existing component the contract that a caller expects.
  - The promise stays the same as long as the supplier sends every fact that the contract needs. A missing fact makes the promise weaker, or needs another supplier.
  - The contract sits with the caller. The supplier's words and errors stop at the adapter. Permission is decided somewhere else.
- **Bridge** gives two kinds of change their own code, such as what a document shows and how it's written out.
  - It adds a promise: which pairings are supported, and that every output keeps the meaning of the shared operations.
  - When a device can't show a field that a view promises, refuse the pairing or design a narrower view.
  - It doesn't mean fewer classes or fewer combinations. It decides where an edit lands.
- **Composite** gives one operation to a single item and to a group.
  - It adds a promise: what a group answers when it's empty, when a child is missing, and when an item appears twice.
  - The group owns how results combine. Someone also has to own changes to the groups.
- **Decorator** adds an optional responsibility around the same operation.
  - The promise stays the same only if the addition can't stop the call or change the result. A required addition brings a new refusal.
  - The order decides what a record or a count means. So the setup is part of the design.
- **Facade** gives one entry point for a common use of several parts.
  - It adds a promise: what "ready" means, what happens when an input is missing, and which of several writes took place.
  - One consistent view of parts that change separately needs a version or a snapshot that they share. Calling them one after the other doesn't give that.
  - It knows its parts, and they don't know it. Say whether other callers may still go to the parts directly.
- **Flyweight** shares heavy data that never changes between many things.
  - No promise changes, if each thing keeps its own identity, position and selection. Leave this one to the developer, with a measurement.
- **Proxy** stands in for something, and controls when, how or whether it's reached.
  - It often changes a promise. A cache changes what "current" means. A delayed load moves the failure to the first use. A remote call adds "unknown" as an outcome.
  - It carries an access rule only when nothing can go around it.

They stack when each one answers its own question. An Adapter settles what a reply means, a Proxy who may have it, and a Decorator what gets recorded. A Facade can combine the results. A port, which is a contract that the application owns for one conversation with the outside, is often filled by an Adapter.

## Rules
The developer's skills have the same rules in the same words.

| Pattern | Rule | Why it matters to the design |
| --- | --- | --- |
| Adapter | **The target contract belongs to the caller.** | A contract in the supplier's words changes whenever the supplier does |
| Adapter | **Never invent a fact that the supplier didn't send.** | The caller can't tell a guess from a fact |
| Bridge | **List the supported pairings, and refuse the others when the objects are put together.** | The types fit even when a device drops a field that the view promises |
| Composite | **Write down how results combine: the order, an empty group, a missing child, and a thing that is reached twice.** | Two screens can give two totals for the same group, and both look right |
| Composite | **Check the whole shape when a change is published, against the version that is still current.** | As soon as groups can be edited, two moves can each be valid and make a loop together |
| Decorator | **The order of the wrappers is part of the contract.** | Outside a cache, a record means a request. Inside, it means a read |
| Decorator | **Say whether each addition is required or best effort.** | The caller has to know which failures it can get |
| Decorator | **Never make an access rule depend on someone attaching a wrapper.** | The next setup can leave the wrapper out |
| Facade | **Say what "ready" means, and answer "ready" only when every required input was checked.** | Callers act on a positive result without looking behind it |
| Facade | **Several writes behind one call don't take effect as one unit.** | The promise needs one transaction, or steps that can each be recovered |
| Flyweight | **Measure before you share.** | The memory may sit somewhere else |
| Flyweight | **Share only what means the same everywhere and never changes.** | Otherwise a change to one thing shows on all of them |
| Proxy | **A proxy protects only what can't be reached around it.** | The rule is about the data, not about the class |
| Proxy | **Check permission before the read and again before the answer is released, on stored answers too.** | Permission can be withdrawn while the answer is on its way |
| Proxy | **A stored answer is never evidence of what is current.** | The same stored answer fits a source that has changed and one that hasn't |

## Steps
1. Start at a real entry point. Write what its caller does first after a positive answer.
2. Write what the answer promises: about which thing, which version, for whom, how complete, and how it fails.
3. Pick one change that is already happening or required. Follow the edits that it causes today.
4. Describe the smallest design that keeps those promises. Then describe the one with the pattern.
5. Give both the same job: the same outage, refused caller, stored answer and repeated request. A small design that skips the refusals or the log isn't a fair rival.
6. Compare where edits land, what the setup decides, and what has to be tested.
7. Write which change would pay for the pattern, and what would reverse the choice.
8. Put the promises into the design entry. Leave the classes to the developer.

## What to write in the design
Write the promise in the caller's terms. "Uses a Proxy" tells nobody who may read what. Sentences like these do:

- **Freshness:** "Gives the parcel's place now and the time it was seen, or says that it's unavailable." Or: "Gives the last known place, at most two hours old, with its age."
- **Access:** "Only the sender and the receiver may see the photo. This is checked again right before the photo is handed over. There is no other way to the photos."
- **Records:** "Every admitted request is recorded once, also when a stored answer serves it. Without the record, the request is refused."
- **Groups:** "The weight of a crate counts each parcel once. If a parcel has no weight yet, or turns up twice, the crate has none."
- **Pairings:** "Receipts work on the screen and in mail. They aren't offered on the label printer."
- **Ready:** "The order, the shelf map that it names, and a shelf for every item."
- **Several writes:** "When the order is saved and the message isn't, the caller hears that the message is pending."

Name a pattern in the design entry only when the design depends on its structure. Then write which behavior and which structure have to stay, and leave the rest open. The project manager copies the name to the design ticket, and that opens the developer's skill. In the HLD or the SDD, write the smaller design that you turned down and what would bring it back.

## What to look for in a plan
In every plan that uses one:
- It says which job each wrapper has, and which outcome would change without it. If none would, take it out.
- It names the smallest rival, with the same refusals, failures and records.
- It says where the objects are put together, in which order, who shares them, and how long they live.
- It traces one real call from end to end. A picture of the classes doesn't show which object answered, or whether the answer was a stored one.
- It tests the assembled path from a real entry point. Tests of each wrapper alone miss a wrong order and a way around. Tests with stand-ins alone miss what the real supplier does.
- It says how the piece gets removed when its reason is gone.

| The plan uses | Ask it to show | Send it back when |
| --- | --- | --- |
| Adapter | Which field of a real reply supplies each promised fact. The outcome for every code and failure. How a session is bound to one site or account | A missing fact is filled in, or the adapter decides about permission |
| Bridge | Recent changes that hit each side on its own. The supported pairings, and where the others are refused | One side has a single variant, and nobody has asked for a second |
| Composite | The answer for an empty group, a missing child and a repeated item. What happens with two edits at once | Callers still ask whether they have an item or a group |
| Decorator | The order, and what each record means at its place. What the caller sees when the addition fails | An access rule sits in a wrapper that can be left out, or every path always needs the wrapper |
| Facade | The inputs behind "ready", and the version that ties them together. The outcome after the second write fails | A missing input comes out as an empty one |
| Flyweight | The measurement, the key, what stays with each thing, and when a value is released | Nothing was measured, or a position or a selection sits in the shared value |
| Proxy | Every route to the real thing. The check at release, also on stored answers. What the caller gets when the source is down | Something else can reach the real thing, or an older answer passes as current |

## Watch for
- **A record behind a cache.** It misses every request that the cache answers.
- **A Facade that promises "current", over a Proxy that may give an older answer.** The promise breaks, and nobody has edited the Facade.
- **A shared value that remembers.** A position or a selection in a Flyweight ties separate things together.
- **Output operations for every case.** Then both sides of a Bridge have to know the devices.
- **Counting copies.** A third copy is a reason to look, and no proof. Ask whether the copies mean the same and change for the same reason. A rule that does harm when copies differ needs one home from the start.
- **More than the caller needs.** A broad interface, a copied payload or a cache can show private data to someone who only asked for a status.
- **The same interface, near and far.** A remote object brings delay, lost replies and unknown outcomes, even behind the interface of a local one. Put them into the contract.
- **A pattern as the reason.** The reason is a change, a promise or a measurement. The benefit in this project is a judgment until something measures it.

## Example
A parcel service shows its support desk where a parcel is. The carrier answers in letter codes. Only staff of the right depot may ask, and every look is logged. For a trial, the owner wants to know how often people ask.

- **One operation** checks the depot, records the request, asks the carrier and logs that look, translates the code, checks the depot again and answers. With one caller and one carrier, this is the easiest to read and to test.
- **Three pieces** do the same: an Adapter for the carrier, a Decorator for the trial record, and a Proxy for the depot rule. They pay when a second carrier arrives with its own series of calls, and when a customer app needs the same answer without the trial.
- The three pieces bring two new risks. A setup can put the record in the wrong place, and a new route can go around the Proxy.
- The design entry says: the current place or "unavailable", the depot checked again at release, every look logged, and one trial record for each admitted request. It doesn't say which of the two was built.

## Done when
- Every promise that a pattern changes is in the design entry, in the caller's terms.
- The owner has settled how old an answer may be, who may see it, and what a record proves.
- The smallest design with the same promises is written beside the choice, with what would reverse it.
- The plan tests the assembled path, with a refusal, an outage, a stored answer and a repeat where those can happen.

## Then open
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md` to choose between direct code, a Decorator, a Proxy, an Adapter and a subclass.
- `subjects/contracts_between_parts.md` to write down what a caller can rely on.
- `subjects/security.md` when an access rule is involved.
- `cache/dependencies/hexagonal.md` when every outside system has to sit behind a contract of your own.
- `cache/domain/domain_driven.md` when another system's words and model would leak into yours.
- `cache/objects/creational.md` when the question is who creates an object and chooses its variant.
- `cache/objects/behavioral.md` when the question is how objects share a decision or tell each other about a change.
- `subjects/record_a_decision.md` when the choice is worth writing down with its reasons.
