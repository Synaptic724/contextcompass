# Which one fits: When should a team generate code from models?

Purpose
- Decide whether a shared rule or structure is written by hand in each place, partly generated, or derived from a model that the team maintains.

Use it when
- One change has to reach several places, and they keep drifting apart.
- Someone proposes a generator, a schema-first tool or a small language of your own.
- A generator already exists, and nobody is sure that it still pays.
- You're deciding for one repeated part of a design. The answer doesn't have to cover the whole system.

The options
- **Hand-written code with tests**, the plain way: one written agreement, one home for each rule, the simplest code that does it, and a test of every reader and writer with cases from the agreement.
- **Selective generation**: a small model owns the regular part that repeats, such as table definitions and interface types. Unusual behavior, connections to other systems and data migrations stay hand-written.
- **Model-driven design**: a model in a precise language is the main place to change the shared rules. Maintained transformations (programs or templates) derive the targets from it, such as schemas, classes and clients.

A sketch of the model can explain things in all three. A sketch that nothing is derived from doesn't keep any code in step.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Where did the last change have to land, and which of those places can use one implementation? | All of them can call one service or share one package | Hand-written code. Write the rule once, and test it through each caller |
| | Several places have to apply the same rule in different runtimes | Weigh deriving the rule against writing each copy by hand |
| Which parts change together every time? | Names and formats differ, and the meaning is the same | Generation. Keep the meaning in a small model, and the differences in the mappings |
| | Each place has its own rules, or changes at its own pace | Hand-written code. Generate only the stable part that they share, if it earns its upkeep |
| What does each place have to tell apart? | Two cases that look alike, such as a parcel that needs no shelf and a parcel whose shelf was forgotten | Any option, as long as the difference and its check reach every place that needs them. Test the real reader |
| | Only a time and a status | A smaller view for that place. Generating the whole model for it adds little |
| Who decides what the rule means, and can you see what each installed place does with it? | The owner can agree on cases, and the team can run them everywhere | All options are open. Compare them with the same cases |
| | Nobody can observe one of the places | Solve that first, and keep generation narrow. An output that you can reproduce isn't proof that it behaves correctly |
| What falls outside the repeated shape? | Timeouts, access checks and migrations, each with a policy of its own | Selective generation, with those parts in maintained code and a test where the two meet |
| | Little. The rule is stable, and it can be checked in each place | Consider generating the check too, and not only the types |
| Do you have to show where a rule ended up? | Yes, in several outputs | Generation helps to trace it. If one service owns the rule, tracing alone doesn't justify a generator |
| Who can rebuild and repair everything? | The team can build from declared inputs into an empty folder | Generation is a credible option |
| | The only good output sits in an old folder, or on one machine | Recover the missing inputs first, or maintain the targets by hand |
| What would pay the effort back? | The same coordinated edits keep losing rules, or take a lot of time | Try generation on one bounded part. Compare the effort and the results before and after |
| | Changes are rare, or almost every one needs an exception | Hand-written code, or a smaller generated part |
| Which records and old versions are still there after the release? | Some stay in use | Plan the upgrade, and test each pair of versions. No option does that for you. Until it's safe, hold the new case back or give old readers a view that they understand |
| | Everything moves together, and you can rehearse it with real data | A direct migration can be enough. A generated schema for a new, empty system is a separate check |

Where each one works best

**Hand-written code with tests**
- Best when one implementation can serve the callers, and the rules change mostly in irregular ways.
- Also when the deadline is close, the needs are still moving, or nobody can maintain a generator after the first release. A second toolchain becomes a bottleneck as soon as people patch generated files to ship.
- Not when many runtimes that can't share code need the same rule. Everyone who changes it has to find every place. A test catches a missed place only if somebody thought of that place and that case.

**Selective generation**
- Best when several places repeat names, types and limits, while the behavior differs from case to case.
- Not when most places need exceptions. Then you pay almost the whole price of a generator, and you maintain the hand-written versions as well.

**Model-driven design**
- Best when many places need the same structural rule each time it changes, some of them can't share code, and the rule is stable enough to state precisely.
- Not when the difficulty is behavior, or when nobody can own the language and the generator for years.

**A generator that is already there**
- Compare the cost from now on. What it took to build a reliable generator is already paid.
- Replacing it isn't free. First you have to recover what it promises, and every place where people extend it.

What each one costs

Judge all three with the same rules, the same tests, and the same old records to move. Then count three things: what you pay once, what comes back with every change, and how many exceptions are still edited by hand.

| | Hand-written code with tests | Selective generation | Model-driven design |
| --- | --- | --- | --- |
| Making a change | An ordinary review. A shared change has to reach every place that can't reuse the code | The shared structure moves together. Behavior changes on its own. Someone has to own the border between the files | Once, in the model, if the language can say it. If it can't, the language and the generator change before the feature |
| Showing that it's right | Agreed cases at each reader and writer. One shared implementation needs fewer copies of them | The generated and the hand-written part tested together. An extension that compiles can still override a valid rule | Checks of the model, the mapping and the rebuild, and then independent cases on the targets. One wrong mapping spoils every generated example |
| Speed of the running system | Tune any path in its own language or store | Keep the generated path where it's good enough. Tune a slow path that you measured | Generated code can be as fast as hand-written code. Interpreting a model at run time costs extra |
| Growth | One shared service can carry growing use. More runtimes mean more coordination | Good while the variants are regular. Watch the extensions and version pairs | One mapping makes many copies. Releasing them together gets harder |
| Security | Reuse one guard. Check each installed reader for a path that skips it | Generate only the allowed fields. Keep live access behind a border that can be audited | A privacy rule reaches every covered place. A flawed template exposes a field everywhere. A mark in a schema neither blocks nor logs a read |
| Team | Ordinary skills. Many mappings by hand get expensive | A small generator, and steady work where the parts meet | A language, transformations, tools and versions to maintain. Finding a fault takes skills on both sides of the mapping |
| Time | Quick for one target and a change that is well understood | A small part can pay early. Stop widening it when each new case needs its own code | Setup comes first. Later changes are fast, if the rebuild and the checks cover the whole set |

The share of generated lines tells you how much was generated. It doesn't tell you what was saved.

What combines, and what clashes
- **Independent tests go with all three.** Their expected results can't come from the generator.
- **Test-driven work fits** the hand-written parts, and the generator itself.
- **Hand-written adapters can use generated types.** They keep the connection, the permissions and the outcome to themselves.
- **A generated schema needs a hand-written migration.** The schema is the end state. The migration deals with the records and the readers that are already there.
- **A check in a client helps, and it doesn't decide.** The client only knows what it has seen. The place that saves still applies the rule. If the clients can leave the check to that place, you may have nothing to generate.
- **One interpreter can replace several generated versions,** if every target can run it. Check each installed interpreter and its configuration.
- **A hand edit clashes with the next rebuild,** which removes it. Put hand-written code in its own file, or declare its text as an input of the build. Then test a rebuild over the old files, and a rebuild from nothing.
- **A hand-written extension can quietly take over a decision that the model owns.** Say who owns each decision at the border.

What would change the answer
- **Generate more** when several places that are released separately keep losing the same distinction, even after a review, and the team can say exactly what the shared part is.
- **Generate less** when a shared runtime or service removes the repetition, when most changes to the generator are special cases and overrides, or when the team can't reproduce the build. Before you replace the generator, recover the current agreement and check the running targets.
- **Stop at the generated shapes** when those are right and the expensive mistakes are elsewhere: two people acting at once, unsafe retries, moving live records, or who may read what. Put the effort there.
- **Look at the choice again** when two supported readers use one field for different cases, or when a target can't represent an approved rule. Passing shape checks don't settle either of them.

Then open
- `cache/construction/test_driven.md` for hand-written code with tests.
- `cache/risk/model_driven.md` for model-driven design. For selective generation too: keep its scope small, and use the parts about seams, rebuilds and independent tests.
- `cache/contracts/contract_first.md` when the repeated part is an interface between parts or teams.
- `cache/data/schema_evolution.md` when old records or old versions stay in use.
