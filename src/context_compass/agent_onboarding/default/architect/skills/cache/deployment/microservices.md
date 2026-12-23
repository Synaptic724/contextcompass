# Microservices: design version

Purpose
- Decide which parts deserve to ship and run on their own, and settle what each one owns, what it promises and who runs it.

Use it when
- One part has a proven need for its own release, load, runtime or isolation, and a smaller move didn't meet it.
- Several teams each own a business area from building to on-call, and they wait for each other's releases.
- A capability has to move out of an application that is in use.
- Services exist, and they ship together, share tables or fail together.
- The owner names this style, or the config locks it.

## Don't use it when

- **One team can ship everything together.** The best reason for services is that teams stop waiting for each other. One team has nobody to wait for.
- **A smaller move meets the need.** Automate a release that is slow because of manual steps. Give background work a worker process from the same release. Take heavy reads to a read-only copy. Buy a specialist function, such as video, and put it behind an adapter.
- **The boundaries still move.** Moving work between services means moving code, data and contracts.
- **A rule that must hold at once would span two services,** and the owner doesn't accept a pending result.
- **Nobody can run it.** Each service needs releases, alerts, recovery and someone on call.
- **The trouble is an outside provider.** When the text message provider is down, a separate service waits for it just the same. A queue and a worker already keep the rest going.

## Ask first

| Ask | What the answer decides |
| --- | --- |
| "Which part has to ship, grow or fail on its own? When did sharing last hurt, and how much?" | The need. Without a real case, there is no service |
| "What holds that part back today?" | Manual steps or slow checks: fix them first, and measure again. Unrelated changes that still block it: a real need |
| "What has to be true at the same moment?" | These facts stay in one service, for every place and every way in |
| "What may people see while a result is still open, and for how long?" | The pending states. When no answer is acceptable, the parts stay together |
| "Who gets the alert when this part stops, and can that person recover its queue and its data?" | The operator. No name means no service |
| "What must be kept apart, and how will someone check that?" | One isolated service, if narrower access rights aren't enough |
| "Which older versions, links and waiting messages have to keep working, and for how long?" | The versions that the contract supports |
| "If nobody can find out whether a message went out, which is worse: a second one, or none?" | What happens to an unknown effect. The owner decides this, not the code |

## What it costs

- **For each service:** a delivery pipeline, a contract with versions, monitoring and tracing, a store with backups, credentials and an operator. The first service pays for all of this alone.
- **Time:** every remote call adds network time, a time limit and perhaps a repeat. Add up the whole path. An operation of 150 ms with a target of 200 ms has room for one more call of 40 ms, not for two.
- **Availability:** a request that needs two services, each working 99.9% of the time, works about 99.8% of the time. A shared network, login or database can still stop both.
- **Rules:** what one transaction did becomes a pending state, a way to settle failures, and a check that finds stuck cases.
- **Sensitive data:** each copy is one more store to protect, log and keep current.

**Does it pay back?** Take the same set of changes on both sides, and count the hands-on time for each week.
- Suppose that the shared release costs 200 minutes a week for the changes of this part. As a service it costs 50 for the pipeline, 20 for contract checks and 70 for running it. That is 140, and it saves 60.
- With 40 extra hours of work up front, it pays back after 40 weeks.
- Now suppose that each change also needs a matching release of the core, for 100 minutes more. The split costs 240 minutes, and it never pays back.
- Count waiting time separately. It isn't the same as hands-on time.

## How it shapes the parts

**A service is more than a program.** It covers one coherent capability, owns the data for it, answers through a contract, has its own way to production, and has an operator. When one of these is missing, it isn't independent.

**Cut around decisions, not around nouns.** Suppose that a Vans service holds the van and a Drivers service holds the driver. Each can succeed while the other fails, and the parcel gets a van without a driver. One service has to decide both.

**Start from what a caller needs.** "Collect this parcel in this time window" is a good operation. When the cut is too fine, one feature calls several services, writes in several places and ships them together. When it is too coarse, it blocks a release that could have been separate. A part that follows another one closely stays inside it as a module.

**A bounded context is a candidate, not a verdict.** It is the area where one model and its words hold. Several of them can live in one service.

**Choose each connection by what the caller needs.**

| What is needed | What to choose | What it costs |
| --- | --- | --- |
| A decision, now | A request to the service that decides, and its reply | The caller waits, and fails when that service is down |
| Work that can follow | An event from the service where it happened | The other side is behind for a while. Say how long that may be |
| Another service's data, current | Ask at the moment of use | A dependency on that service |
| Another service's data, even while it is down | A read-only copy that shows its age | It lags, and it needs the same protection. Nobody makes a promise from it |

A long chain of calls that wait for each other brings back the shared failure that the split was meant to remove.

**Know what is fixed and what is free.** Fixed for every service are one coherent capability, its own data, a published contract, its own way to production, an operator, and an answer to a lost reply. When the config locks this style, this holds everywhere. When the locked style fits badly, say so once, with the reason, and the owner decides. Each service may choose its language, its database, its number of copies, its inner structure, and whether an interaction waits for a reply. A shared language, platform or database server is fine, as long as ownership and separate releases hold.

## Rules

The developer has the same rules, in the same words.

1. **Each service can be deployed alone, beside the versions that are already running.** One feature may still span several services. Their parts ship on different days, and the feature is switched on at the end. When most ordinary changes need two services at once, the two belong together.
2. **Each service owns its data. No other service reads or writes its tables.** Reports and support tools count. Two services may share a database server, with separate schemas and accounts. They then share its outages too.
3. **No rule that must hold at once spans two services.** Keep the whole decision in one service, for every place and every way in. When facts have to live apart, the owner has to accept a pending state, and the design names the step that settles each failure.
4. **A lost reply means "unknown", not "failed".** Every contract says how a caller finds out what happened, and what people see until then.
5. **One intention keeps one key, through every repeat.** Decide what the key covers: who asks, for which operation, with which inputs. Decide how long a repeat is accepted, counted from the moment when the key was issued.
6. **The change, its receipt and its event commit together.** The receipt is the saved result for a key. None of this protects effects outside the database, such as a payment. They need a key and a recovery of their own.
7. **An event can arrive twice, late or out of order, and the consumer still gets it right.** Decide for each event whether it carries the full state or only the change. With the full state, a consumer may skip an older one. With only the change, every gap matters. A consumer that has to react to every event can't skip any.
8. **An old contract stays until its last caller and its last piece of old work are gone.** Old work means waiting events, unanswered requests, saved links and saved results. Name the oldest version that has to work.
9. **Services decide. Brokers and gateways only carry.** This is also called smart endpoints and dumb pipes. A gateway may check an identity and limit traffic. The business rule stays in the service.
10. **The service that owns the data checks permission for every operation. A valid service identity isn't enough.** Write down for each operation who may do it, and for whom.
11. **One layer retries each dependency, within the caller's deadline.** Give each step of the path its share of the total time, and name the layer that retries.
12. **Every service has a named operator who can recover it.** The operator is a person or an outside team that the owner names. An agent can't be one, because it loses its memory. A name in the repository isn't enough. That person needs the alert, the access and the time.

## Steps

1. Write down the need: what has to ship, grow, fail or be kept apart on its own, and when sharing last hurt.
2. List the decisions and the facts. Mark the rules that must hold at once.
3. Try the smaller moves on the same need. Go on only with what they leave open.
4. Draw the candidate, and walk the same stories through it: an ordinary case, two requests for the same thing, a lost reply, a stopped service, and an old version with waiting work. For each step, write who saves what and what each caller learns.
5. Write the contract for each operation and each event.
6. Settle with the owner what people see while a result is pending, late or unknown.
7. Name the supported versions, the operator, the alert and the way to recover.
8. Count what it costs against what it saves, and write down what would make you go back.

**To move a capability out of a running application**

Prepare
1. List every way to change or send something in this capability: workers, schedules, retries, scripts, callbacks and replies. Note which credentials each one uses.
2. Move one group of records at a time. Choose it by something fixed on the record, such as the depot where a parcel was registered. A percentage of traffic would split one obligation between two programs.
3. Extend the contract first, so that old and new callers both work. Put one interface in front that can reach either side. This is a strangler fig: the new part grows around the old one.
4. Copy the open work with its original keys, attempts and positions in each queue. Let the new service run in shadow: it calculates, but it saves and sends nothing that counts. Compare item by item. Equal counts can hide one missing and one doubled item.
5. Rehearse a lost reply and the way back. Agree on the longest pause.

Switch
1. Pause sending for the group. Go on taking in new work, in one durable place that somebody watches.
2. Fence the old side, which means that a writer whose turn has ended can't act any more. Every write and every send checks the current assignment at that very moment. A changed route doesn't stop an old process, and neither does a check that it made earlier.
3. Account for what has already left. No database lock calls back a request that is on its way. Hold unclear items under their original key, and ask the provider about them.
4. Catch up to the last position, and compare again. Only then give the new service the right to write and to send.
5. Check the first real items and the first late reply. Then take the next group. Remove the old path when no caller, queue or reply needs it.

The way back
- Before the new service has taken on real work, the old side can resume under a new assignment, and work off what was kept.
- After that, don't restore yesterday's data. It loses new work and repeats what was already sent. Repair forward, or make a new fenced move back that takes everything along.
- An older version of the program may return only if it can read the current data.

**To judge services that already exist**
1. Have a developer ship one alone in a test environment, against the current versions of the others, while an old message still waits in the queue.
2. Check which accounts can write which tables. Include jobs and support tools.
3. Have the developer stop it there, and see what the others still do.

Separate images, dashboards and repositories prove packaging, not independence.

## What to write in the design

In the HLD:
- The decision: the need with its measurement, the smaller moves that fell short, the options that lost, the consequences, and what would reopen it. Put "most changes need a matching release" on that last list.
- The service map: for each service, why it is separate, what it alone changes, what others can ask of it, and who runs it.
- What people see when each service is down.
- During a move: which group belongs to which side, and since when. Work that was accepted under old terms keeps them.

In an SDD, or in the HLD when there is none, the promise of each operation:

| Part | What to write |
| --- | --- |
| Who may ask | The caller, and the check that the service itself makes |
| Accepted | What is saved when the caller sees this. "Queued" isn't "done" |
| Refused | Each reason, and that nothing happened |
| Repeated | What the key covers, and how long a repeat is accepted |
| Unknown | How to ask what happened, and what people see until then |
| Time | How long a caller waits, and what the whole path may take |

And for each event: which service sends it, what has happened when it is sent, its ID, the record with its revision, the version of its form, and whether it carries the full state or only the change. Leave personal details out. The consumer asks for them when it needs them.

In a design entry, only what must stay true:
- "Pickups alone decides whether a van and a driver are free. Both are held together, or neither is."
- "Booking a pickup never waits for Notices."
- "A repeated request gets the first result. It never books a second pickup."
- "A compatible change to Notices ships while the core stays on its version."

Its line "Details" says where the operations and the events are written out, because the developer builds from them.

## What to look for in a plan

- **One service ships.** When the plan says "deploy both", ask which promise is missing.
- **The pairs.** It covers the old caller with the new service, and the new caller with the old service.
- **Old work.** It covers waiting events, unanswered requests and saved links from before.
- **Readers.** New fields are optional. It says what an old reader does with a state that it doesn't know.
- **Meaning.** An event keeps its meaning under its name. A pickup that is only held isn't "booked". It gets an event of its own.
- **Remote calls.** Each one has a time limit, a result for "unknown", the same key for repeats, and one layer that retries.
- **Receipts.** They live in the service's own database. A cache may answer faster, but an empty cache proves nothing.
- **Tables.** No account, report or migration touches the tables of two services.
- **The way back.** The old version can read what the new one writes, or the plan says how to repair forward.
- **The result.** Something watches what people care about, such as messages that are due and not sent. A healthy process proves only that it answers.

## Watch for

- **A distributed monolith.** Services ship together, share a database or fail together. Merge them, or fix the boundary.
- **A service for each noun, each table, each layer or each developer.** None of these is a capability.
- **"The broker has it" taken for "it is done".** The broker confirms that it keeps the message. Only the consumer knows whether the work happened. A dead-letter queue, the place for events that couldn't be processed, is a waiting room and not an end.
- **A check just before a send.** A key prevents a second message. It doesn't stop a message that became wrong a moment ago. Either the owner accepts this gap, or the design needs a stronger order.
- **Undoing by the clock.** A deadline has passed without a reply, so someone refunds. The other side may have accepted in time. Ask both services first.
- **Rules in the middle.** A central bus that holds the business rules takes the decision away from the service that owns the data.
- **A second place taken for a reason to split.** When two depots share the vans, one service still decides about them.

## Example

A parcel company. The core is one application, with Pickups, Fleet and Customers as modules. Notices became a service. Its own team changes templates and providers several times a week, and the shared release still blocked them after it was automated.

| Program | Why it is separate | It alone changes | Others can ask it to | Who runs it |
| --- | --- | --- | --- | --- |
| Core | - | Pickups, vans, drivers, customers | Book, move or cancel a pickup. Give an address for a stated purpose | The core team |
| Notices | Its own release rhythm, after two measured months of blocked changes | Due messages, attempts, provider answers | Say what happened to a message | The notices team, on call |

"Book a pickup", as the contract says it:

| Result | What it means |
| --- | --- |
| Accepted | A van and a driver are held for the whole time window, and the pickup is saved |
| Refused: no capacity | No pickup exists |
| Same key, same request | The first result again, even if another van would be chosen today |
| Same key, other request | A conflict. The first result stands |
| No reply | Unknown. The page says "We're checking your pickup", and asks again with the same key |

- **What stayed together:** vans and drivers, because one decision holds both.
- **What may lag:** messages. When Notices stops, pickups go on, and the events wait in the core's outbox.
- **What the owner accepted:** a customer who cancels a second before a message goes out still gets it. The link in it shows the current state.
- **What would reopen it:** most changes to Notices need a matching release of the core.

## Done when

- Each service has a need that was measured or is required, and the smaller moves that fell short are named, or the config locked the choice.
- Each service has its data, its promises and its operator on the map.
- No rule that must hold at once spans two services.
- Each contract says what a refusal, a repeat and a lost reply mean.
- The supported versions are named, and so is what ends the support.
- The owner has agreed to what people see while a result is pending, late or unknown.
- One ordinary change to each service can ship while the others stay as they are.
- The decision says what would reopen it.

## Then open

- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when the choice is still open.
- `cache/deployment/modular_monolith.md` for the core, and for the modules inside a service.
- `cache/contracts/api_design.md` for the contract of an operation.
- `cache/failure/integration.md` for events, messages and work that spans services.
- `cache/failure/resilience.md` for time limits, retries and limits on damage.
- `cache/data/schema_evolution.md` when stored data changes while versions overlap.
- `cache/domain/domain_driven.md` to find boundaries through the words that people use.
- `cache/describing/decision_records.md` to write the decision down.
