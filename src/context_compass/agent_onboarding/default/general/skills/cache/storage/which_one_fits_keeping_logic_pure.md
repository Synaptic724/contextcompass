# Which one fits: When should a rule become a pure function?

Purpose
- Helps you decide where a rule gets its facts, where it decides and where its answer takes effect, and how far all of that stays away from the database, the web framework and outside providers.

Use it when
- A rule has many cases or changes often, and nobody can check it without a database, a stand-in provider or a changed clock.
- Somebody will ask later why a decision came out the way it did.
- Somebody proposes a functional core or ports and adapters, and it isn't clear which problem that solves.
- The same rule is about to be written again, for another way in.

The options
- **Direct procedure** (a Transaction Script), the plain way: one shared procedure reads, decides and saves, with a guarded save and perhaps one small pure helper.
- **Functional core with a plain shell**: the decision is a pure function over values. One shell around it reads the facts, saves the result and carries out the effects, straight through the database and the providers.
- **Ports and adapters with a service that decides as it goes** (hexagonal architecture): every channel calls one service. It reads and writes through interfaces that the application owns, and may decide between those calls.
- **A functional core inside ports and adapters**: that service is the shell. It uses ports for every effect, and hands values to the pure decision.

Keep two things apart when you weigh them:
- **Purity** is about behavior. The same inputs give the same answer, and nothing outside changes. Time, policy and facts come in as values.
- **Dependency direction** is about what the code knows. The application owns its interfaces (ports), and adapters translate between them and one technology.
- A service that asks a clock port in the middle of a rule knows no technology, and its rule still isn't pure. A pure function can sit in a short script that calls the database directly.

None of the four makes a save safe. Each needs the same access checks and logging. Each needs the same **write guard**: a version check or a constraint that refuses the save when the facts have changed since they were read, or a lock that's held from the read to the save. And each needs a way to find out what happened when a reply gets lost.

Ask first
- Look at the project's `dependencies` setting before you offer ports and adapters. It may have settled that part already.

| Ask | When the answer is | It points to |
| --- | --- | --- |
| Which rule is hardest to check today, and which case shows it? | One short, stable check, and the real operation already exercises it | Direct procedure, with a small helper |
| | Several rules that affect each other, with refusals that are hard to reproduce | A pure decision. Start with a result that has a name |
| What do we have to explain later? | Which operation took effect, and who was allowed to do it | The saved record, with its own access control. A pure function adds little |
| | Why an old decision came out that way, after the rule and the date have changed | A pure decision. Pass in the moment and the policy. Keep the few facts and the rule version that it needs, as long as the retention rules allow |
| Which moment counts for a deadline? | When the request came in | Save that moment where the request arrives. Use it again when the same request is tried again |
| | When an attempt starts, or when the change can still take effect | Read the time again for each attempt. When the cutoff must still hold at the save, check it there |
| Who starts the operation, and which outside systems change by themselves? | One way in, or several that can all call one operation. The technology is stable | Direct procedure, or a core with a plain shell |
| | Several channels or providers, each with its own formats and failures | Ports and adapters, only where something really varies. Add a pure core only when the rule earns it |
| Does the next fact depend on an earlier answer? | No, and the facts are cheap to read together | Gather, decide, act, once |
| | Yes. A slow or protected lookup is needed only after an earlier check, or an outside action changes what can happen next | A service that decides as it goes, or two small pure decisions with the effect between them. Don't read every possible fact for every request |
| What else can change the facts before the save? | Other channels, jobs, or a thing that many records share | Any of the four. Try every writer against the real guard. A version on one record misses the fight over the shared thing |
| | Nothing. One writer already checks everything together | Keep that protection, and take the smallest design that does the rest |
| What can have happened when a reply gets lost? | The booking or the payment may have gone through | Any of the four. Find out under the original request's key before anything is sent again |
| | The other system can prove that nothing changed | Decide again, with current facts |

Where each one works best

**Direct procedure**
- Best for one short path, one stable store and a rule that rarely changes, when the real transaction is easy to exercise. A small team with an early deadline is one more reason.
- Several channels are no reason to leave it when they can all call the same procedure.
- It stops fitting when conditions pile up from changing state, clocks and provider replies, and every case needs a real database or a row of stand-ins.

**Functional core with a plain shell**
- Best for one decision with many cases that changes often, or that has to be explained from past facts, while the technology stays the same and every way in can call one operation.
- Keep it to one shell, so that saving and recovering have one home.
- It doesn't fit when the work is mostly ordering reads, or following a provider's answers. Then the shell carries the difficulty, and the core returns a flag.
- Gathering every possible fact gives the facts more time to go stale. It can also read protected facts that nobody needed.

**Ports and adapters with a service that decides as it goes**
- Best when channels or outside systems really change, and the work is mostly lookups and actions with simple decisions between them. The service can put off a slow or sensitive lookup until it needs it.
- It doesn't fit one way in and one stable store. A port that only renames a table, or a service that only passes calls on, hides the flow and protects nothing.
- A clock that's easy to fake makes a rule testable. The rule still isn't pure, because it looks at the time and the state while it decides.

**A functional core inside ports and adapters**
- Best when the rules and the technology change separately, and both for real. A new refund rule then changes the core, and a provider's new format changes one adapter.
- It doesn't fit when every feature needs a new port, a new mapping and a new decision type that always change together. A helper or a more direct service reads better.

What each one costs

| | Direct procedure | Core, plain shell | Ports, decides as it goes | Core inside ports |
| --- | --- | --- | --- | --- |
| Upkeep | One flow to trace. Rule changes and storage changes meet in the same code | The rule has its own home. The shell still changes with the tools | Technology is kept apart. A rule that's spread between calls is still hard to find | Rules, order of work and technology change separately. A change in what a fact means can touch all three |
| Testing | The real, guarded operation. Many rule variants repeat the setup | The rule with values, the shell against the real store | Stand-ins for failures. Real adapters for contracts, wiring and competing saves | All of these. Tests of the rule prove nothing about storage races or delivery |
| Speed | Reads late, and lets the store filter. Can hold a transaction open over a slow call | Cheap on a few facts. Big snapshots and repeated decisions cost | Watch for a port that hides many or repeated calls | Small reads keep it quick. Several mappings and repeated reads add up |
| Load | Shared data sets the limit | The same. Decisions run side by side, but saves still compete | The same. An adapter is a place to add batching | The same. One version over too much makes unrelated saves collide |
| Privacy | Checks sit in the operation. A shortcut to the store goes around them | The rule gets only what it needs. Facts kept for later need access and retention rules | Narrow contracts leave sensitive fields where they are. Access checks still have to run | Both protections, and more copies to protect |
| Team | Fewest types and layers | A value model and a shell | Ports, adapters, wiring and contract tests | Both. It pays only when rules and technology really change apart |
| First delivery | Fastest for a short operation | Some work up front, paid back as cases pile up | More up front. A second real channel then comes cheaply | The most, when it's built everywhere. Much less when you lift one rule out of a service that exists |

What combines, and what clashes
- **The clock can be both.** The service reads the time once through a port, and passes the moment into the pure rule. The port serves the service's tests. The value keeps the rule pure.
- **A hidden read makes the rule impure.** A clock callback does it. So does an object that queries the database when you read one of its fields. Pass in plain values that the application owns.
- **Deciding, saving and sending are three things.** The rule proposes. The guarded save settles it. A message that's owed is saved with the change, in an outbox, and sent afterward. Running the rule again proves neither the save nor the delivery.
- **Facts that come in stages stay visible.** Make the narrow check first, then the sensitive lookup, then the next decision. A provider call that changes something outside is an effect, even when it's named like a read.
- **No open transaction around a provider call.** It blocks other saves, and it can't make the provider part of the transaction.
- **You can start in place.** Lift one calculation out of the existing procedure, and check old against new answers on the same facts. Leave the guarded save and the messages where they are.
- **Stop when the machinery outgrows the rule.** When the result types and the code that runs the effects change more often than the rule, go back to a named helper.

What would change the answer
- **Toward a pure decision:** somebody has to recompute an old decision, and running the old code would set off real effects. Or the cases that matter take costly setup. Lift out the smallest piece that takes values and returns a named result. To find out what was saved, the saved record is enough.
- **Toward ports:** one channel's formats, or a provider that changes by itself, start to reach into the application. A second channel alone can call the operation that exists.
- **Toward a service that decides as it goes:** the rule has shrunk to a few checks between real lookups. Or gathering everything reads protected facts for nothing, or causes many retries. Keep the pure parts that still mean something. When the order of the reads changes, check again what the guard has to cover.
- **Toward a direct procedure:** the rule has moved into something stable, such as a database constraint, nobody replays it, and the shell has only one useful form. Keep a pure helper that's still worth having. Before you call the smaller shape equal, try the real entry point, a competing save and an interrupted effect.

Then open
- Direct procedure: `cache/storage/transaction_script.md` (developer), `cache/storage/enterprise.md` (architect)
- Functional core, with either kind of shell: `cache/storage/functional_core.md`
- Ports and adapters: `cache/dependencies/hexagonal.md`. To weigh it against its neighbors: `cache/dependencies/which_one_fits_dependencies_inside_an_application.md`
- Pure functions and immutable values for a whole part: `cache/data/functional.md`
- Where the business rules of a part live: `cache/domain/which_one_fits_structuring_business_logic.md`
- Messages that follow a save, and safe retries: `cache/failure/transactional_outbox.md` and `cache/failure/idempotency_keys.md` (developer), `cache/failure/resilience.md` (architect)
