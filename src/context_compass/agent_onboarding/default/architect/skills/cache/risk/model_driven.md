# Model-driven design: design version

Purpose
- Decide which repeated decisions live in one model, what is derived from it and what stays hand-written, so that a change reaches every place it has to reach.

Use it when
- The same structures or rules have to reach many places, such as a schema, classes, interfaces and documents, and they keep drifting apart.
- Several platforms or languages have to stay consistent for years, and someone can own the generator.
- A privacy or safety rule has to reach every place, and you have to be able to show that it does.
- Someone in the business owns definitions, and has to read and confirm them.
- The code already has generated parts, and you have to work out what they promise.
- The owner names the method, or the config locks it.

## Don't use it when
- All callers can use one shared implementation. Write the rule once, and test it through each caller. This is the plain way.
- The hard part is behavior, such as steps, timing and exceptions. That usually reads better as code.
- Each structure appears once or twice, on one platform.
- Nobody can own the language and the generator after the first release. Then keep the model as a sketch, and write the code by hand. That beats a half-maintained generator.
- The first release has to ship soon, and it isn't clear that the setup pays back.
- Almost every target needs exceptions.
- The owner means the term from domain-driven design. There, "model-driven design" is code that expresses the domain model directly, without a generator.

It isn't all or nothing. In a small system, a targeted version often fits: generate the structure that repeats, keep the definitions that the business owns in a small language, run a small lifecycle straight from its model, and write the behavior by hand.

If the config locks the method, the owner expects the ten rules below to hold. The notation, the tools, the standards, how much is generated, and whether a model is generated from or interpreted may all vary. Diagrams that nothing is derived from or checked against don't count. If that is all the project has, or if the method fits badly, say so once, with the reason, and let the owner decide.

## Ask first

| Ask the owner | What the answer gives you |
| --- | --- |
| What do you mean by "model-driven"? | Which kind. A drawing to talk about isn't this method. A complete design that the code has to follow is, and so is a model that runs. Model Driven Architecture (MDA) also commits the team to a set of standards, such as UML, MOF and QVT, and to their tools. The method works without them |
| When this last changed, where did it have to change, and what was missed? | How much really repeats, and which change has to flow through |
| Which of those places could ask one shared service? | Whether you need a generator at all |
| Which definitions do you want to read and confirm yourself? May a change wait for a release? | What goes into a small language, and whether to interpret it or generate from it |
| When a definition changes, what should happen to the records that are already there? | Whether the value is copied onto each record, or the definition gets a start date |
| Which records does the rule count? Do canceled ones count? If one ends at noon and the next starts at noon, do they collide? | The condition and the bounds. They are part of the rule |
| Who may say what a rule means? | Who has to agree to a change of the model |
| Who keeps the generator working in two years? | If nobody does, generate less, or nothing |
| Do older apps or partners have to keep working after the change? | Whether they need a view that they understand, or the new case has to wait |

## What it costs

Two words first. A **transformation** is the program or the template that turns the model into a target, such as a schema, classes or a document. A **seam** is a named place where hand-written code does what can't be derived.

| | Model-driven design | Hand-written code with tests |
| --- | --- | --- |
| Start | Languages, transformations and their tests come before the first result | Nothing extra |
| A change in structure | Once, in the model | In every place. Reviews have to catch what was missed |
| A change that the language can't express | The most expensive kind. The language, its checker and every transformation that handles it change first | An ordinary change |
| Showing that it's right | The targets agree with each other. One wrong transformation makes all of them wrong, and every test that comes from it still passes. You can't do without independent tests | Nothing agrees by construction. Each place needs its own tests |
| Privacy and security | A rule reaches every place that the transformation covers. So does a flaw | Each place has to apply the rule. One that was missed is a gap |
| Team | Someone owns the languages and the generator for years, and the others learn them. Graphical models are hard to merge | Ordinary skills |
| Speed of the running system | Generated code can be as fast as hand-written code. Interpreting costs a lookup | Every path can be tuned |

Don't count saved typing as the benefit. Agents write code cheaply, and they can write a small generator too. Somebody still has to review it and keep it working. What counts is consistency, one place for each decision, and knowing what a change touches. The share of generated lines measures none of these.

## How it shapes the parts

**Where a decision lives.** Ask: would it change if the platform changed?

| The decision | Where it lives |
| --- | --- |
| It changes only when the business changes | The model. It names no product, and none of a product's data types |
| It changes when the platform changes | The platform choices of a transformation |
| It's about one supplier's interface | A platform-specific model, or a hand-written adapter |
| It's a definition that the business owns | A small language of its own (a domain-specific language, DSL). Plan for the owner to read it, and for a developer to write it. If the owner writes it too, its error messages have to be good enough for them |
| It's a sequence of steps, or a choice made over time | Hand-written code |

The standard names: a model of the business without any computing is the computation-independent model (CIM). The platform-independent model (PIM) adds the system's decisions. A platform-specific model (PSM) adds the technology. A PIM is only independent of the platforms that you name. Write down what it still takes for granted, such as "times are exact moments" or "the rule holds at the moment of saving, for every writer". When a target can't honor one of these, that takes a decision.

**Which rules go into the language.** A model can only pass on what its language can say.

| Put a kind of rule into the language when it | Leave it as a seam when it |
| --- | --- |
| comes back, for several things or in several models | appears once |
| has to reach several targets | lives in one place in the code |
| says what must hold | is behavior: steps, or a choice over time |
| can be carried by the targets, or the seams it leaves are acceptable | works out values, such as totals or an end time |
| changes no faster than the language can | changes more often than the language could |

A seam costs nothing to set up, but the model doesn't show the rule. When the same kind of hand-written rule turns up at a third seam, ask whether the language should learn it.

**Generate, or interpret at run time.**

| | Interpret | Generate |
| --- | --- | --- |
| A changed definition | Works as soon as the program reads it again | Works after a rebuild, a review and a release |
| Who can catch a mistake | The program, while it runs | Also the compiler, the database and the reviewer, before the release |
| Records that exist | Get the new value too, whenever code computes from it again | Keep what was computed at the time |
| Fits | Definitions that the business changes often. A small lifecycle | Rules that have to be in place before a record is written |

An interpreted definition also applies to old records. If a price, a rate or a length of time has to stay as it was, copy it onto the record when it's written, or give each definition a start date.

**A lifecycle.** Model which event leads from which state to which. If a step depends on a condition, such as "canceled in time", that condition is a guard. Put it into the model, or name it as a seam. Otherwise the lifecycle looks complete, and the real rule hides in the code that picks the event.

**Where generated and hand-written code meet.** Keep them in separate files where the language allows it, usually a generated base class with a hand-written subclass (Generation Gap).

## Rules

The developer works with the same ten rules, in the same words.

1. **The model is the source of what is derived from it. Change a derived part through its model, its language, its transformation or a declared input, and then regenerate.** A declared input is anything else that the build needs, kept by name under version control.
2. **Write every model in a defined language, and have a tool check it against that language on every change.** The tool finds a model that breaks the language. It can't find a model that says the wrong thing. For that, the owner reads it in a form that they understand.
3. **Keep every transformation explicit, versioned and repeatable. The same inputs give the same output.** If the output changes by itself, nobody sees a real change in it.
4. **When a target can't carry a rule, record a seam with an owner and a test. Never drop the rule silently.** Don't weaken the rule to fit the target either.
5. **A rule keeps its condition and its bounds in every target, or in the seam that replaces it.** Without its condition, a rule refuses what is allowed. If you leave the rule out because the condition doesn't fit, conflicts get through.
6. **Hand-written code lives only at declared seams.** Marked regions inside a generated file (protected regions) are for additions without business meaning, such as an index for speed. A business rule in one is hidden, unless it's recorded as a seam.
7. **A clean rebuild from the declared inputs reproduces every target.** This is the test for hidden inputs. A rebuild over the old files doesn't show them.
8. **Test the running target against expected results that didn't come from the same model.** Take them from the owner's examples, before anyone looks at generated output.
9. **Compare a live target with the model as often as you like. Change it only after an agent that didn't make the change has read the difference. When it deletes or rewrites data, the owner reads it too.** A tool that forces a target to match also deletes what the model doesn't know, and the data with it. Let it do that on a copy, never on production.
10. **Only the owner settles what a rule means. The person who edits the model doesn't.** If the model can't say what a late reply does to a canceled order, that's a question, not a default.

## Steps
1. **Look at what exists.** Strong signs of this method: model files that a build step reads, a generator in the build, "generated, do not edit" at the top of files, pairs such as `ParcelBase` and `Parcel`, or one schema from which several languages get their code. Signs that it was given up: a generated folder that no build step writes, models that no longer parse, generated files with months of hand edits. If it was given up, recover the current rules from the running targets before you decide to revive it or to stop.
2. **Fix the scope.** Name the decisions that come back in several places, the targets, and one change that has to flow through. Write down what you leave out, and where it lives instead.
3. **Choose a language for each kind of decision.** Take the smallest one that can say it. Decide which kinds of rule it carries.
4. **Settle the smallest model that covers the scope,** and nothing else. It comes from the people who know the work. If you read it out of the database, the database has become the design. Show it to the owner as a table, a drawing or a few plain lines. They confirm each rule, with its condition and its bounds.
5. **Settle each target.** Write down the platform choices, and what the target can't carry (the loss record). Each loss gets a seam.
6. **Decide for each model** whether it's generated from or interpreted, and where hand-written code attaches.
7. **Collect the expected results** from the owner, for the tests of rule 8. Take cases on both sides of each rule.
8. **Name who answers** for the meaning, the model, the transformations, the platform, and the independent test. One agent can hold several of these. The independent test goes to someone who didn't write the transformation.
9. **Write it into the design,** and agree on it with the owner.

**When it changes later,** first find out what kind of change it is:

| What changes | Who agrees | What it reaches |
| --- | --- | --- |
| The model | The owner, for the meaning | Every target that is derived from the changed part |
| The language | Whoever owns the transformations, with you | Every model written in it, and every transformation that reads it |
| A transformation or a template | Whoever owns it | Everything that it produces, for all models |
| The platform choices | Whoever owns the platform | That platform's targets. It can create new seams |
| Hand-written code at a seam | Whoever owns the seam | Only that code |

- Have a developer regenerate from the model before and after, and read the difference. That is the whole effect on the derived parts.
- Work out the rest yourself: hand-written code, existing records, and older versions that stay in use.
- The generator makes the end state. The way from the old state is written by hand and reviewed.
- Weigh the options with "do nothing" among them. Don't add a pretend record to fill a required field. The rules then apply to it too. With one pretend shelf for all parcels that need none, the second such parcel is refused.

## What to write in the design

In the HLD, or in the SDD if it's about one part:

| Part | What to write |
| --- | --- |
| Scope | What is modeled, which targets come from it, which change has to flow through, and what is left out, with where it lives instead |
| Languages | One for each kind of decision, its version, and what it can't say |
| Taken for granted | What the model still assumes about any platform |
| Targets | Which transformation makes which target, with which platform choices, and what is interpreted at run time |
| Losses and seams | What each target can't carry, what replaces it, who owns that, and which test shows it |
| Hand-written parts | Where they attach, and which texts are declared inputs |
| Who answers | For the meaning, the model, the transformations, the platform, and the independent test |
| Checks | On every change: does each model obey its language, and does a rebuild still give what is committed (the drift check)? Regularly: a clean rebuild, and a read-only look at the live targets |
| Reopen when | The language can't say a rule that a target needs. The same kind of rule shows up at a third seam. Seams outnumber derived rules. A step in the lifecycle starts to depend on a condition. A platform change takes a guarantee away. Another target repeats the same structure. Nobody keeps the generator and its checks working any more |

In the design entry, only what must stay true:
- each rule, with which records it counts and where its ranges end
- that this part is derived from the model, and never edited by hand, except at a declared seam
- what this part has to do by hand, because its target can't carry it
- where the targets, the seams and the rest are, in the line "Details", because the developer builds from them
- the name of the method. The project manager copies it to the design ticket, and that opens the versions of the other roles

Give the model to whoever writes the code at a seam. A few dozen lines that state the rules are the most precise brief that they can get.

## What to look for in a plan
- Does it change a model, a language, a transformation or a declared input? If it changes only generated files, why?
- Does it regenerate everything that depends on the changed source?
- If the language changes, does every existing model still pass its check?
- Does every new loss have a seam, an owner and a test?
- Do the expected results come from the owner's examples, and not from the generator?
- Does the meaning change? Then the owner agrees first.
- How do existing records get to the new version, and which older versions have to keep working?
- Does a rule end up in a template, in a protected region, or in the code that picks an event?
- Does anything force a live target to match?

When a developer says that the design doesn't fit, look at what they bring:

| What the developer brings | What it proves | What happens next |
| --- | --- | --- |
| A rule that the language can't say | No target can get it from the model | Change the language, or record a seam |
| A real target that refuses an allowed record, or accepts a forbidden one | The rule, its condition or its bounds got lost on the way | Repair the transformation, or record a seam. The rule stays as it is |
| The same kind of hand-written rule at a third seam | The rule comes back | Weigh adding it to the language |
| More seams than derived rules, or an exception in almost every change | The generator no longer pays | Generate less, or write it by hand |
| A rebuild in an empty folder that gives something else | An input isn't declared | Find it and declare it, before anyone relies on the generator |
| One implementation that can serve every caller | The repetition is gone | Write the rule once, and stop generating it |

## Watch for
- A model that is silent about something. Readers take silence for a decision, so list what it leaves out.
- A model that doesn't say whether it shows the system as it is, or as it should become.
- A mark, such as "sensitive", that no target and no seam uses. It protects nothing. Someone still has to limit and log each read.
- A product's data types or table names in the model that should be independent.
- A language with loops, expressions and places for any code. It has become a worse programming language.
- A model that nobody regenerates from. It turns into an old drawing.
- Reading a database back into a model. You only get what the database kept. A rule that it couldn't carry is gone, and nothing shows that it ever existed.
- Tests that were generated from the same model as the code. They confirm its mistakes.

## Example

A parcel service describes a parcel in four places: the depot's database, the driver app, a feed for partners and the tracking page. New kinds of parcel keep getting lost on the way.

The scope: model the parcel, its kinds and its lifecycle. Derive the tables, the app's types, the feed's format and the page's fields. Route planning, payments and messages stay hand-written. The change that has to flow through is a new kind of parcel.

| Decision | Where it lives | Why |
| --- | --- | --- |
| A shelf place holds one parcel. Only parcels that are still in the depot count | The model, with its condition | It's the depot's rule on any platform. Without the condition, a place could never be used again |
| The database refuses a second parcel with a conditional unique index | A platform choice | Another database might need a check by hand |
| The driver app works offline, and can't check the places | A seam. The app suggests a place, and the depot decides. It has an owner, and a test with two drivers and one place | The target can't carry the rule |
| A phone number is sensitive | The model marks it. A hand-written access layer limits and logs each read | The mark alone does nothing |
| A chilled parcel stays three days at most | A small language that the depot manager reads, interpreted at run time | It changes without a release. The last day is stored on each parcel, so parcels that are already there keep theirs |
| The order in which vans are filled | Hand-written code | It's behavior, it appears once, and it changes often |

One of the depot manager's cases: "Collect a parcel, then store another one in the same place. That has to work." No generated test would find it if the condition got lost.

Then lockers arrive, and a parcel in a locker has no shelf place. The place becomes optional in the model, and every target gets that. Three things don't come from the model: moving the records that exist, telling an older driver app what an empty place means, and opening a locker.

## Done when
- The scope names the targets, the change that has to flow through, and what is left out.
- The owner has read the model in a form that they understand, and has confirmed it.
- Every rule says which records count and where its ranges end.
- Every loss has a seam, an owner and a test.
- The design holds expected results from the owner. None of them came from the generator.
- Someone is named who keeps the languages and the generator working.
- The record says what would reopen the choice.

## Then open
- `cache/risk/which_one_fits_models_or_handwritten_code.md` when it isn't settled that a generator pays.
- `cache/domain/domain_driven.md` when the words and the rules for the model still have to be worked out with the owner.
- `cache/data/data_modeling.md` when the model is mostly about data.
- `cache/contracts/contract_first.md` when only an interface is generated.
- `cache/describing/state_machines.md` when you model a lifecycle.
- `cache/data/schema_evolution.md` when existing records or older versions have to come along.
- `cache/risk/formal_specification.md` when a rule in the model is worth proving before there is code.
