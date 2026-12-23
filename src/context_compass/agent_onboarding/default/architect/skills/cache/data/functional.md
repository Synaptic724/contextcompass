# Functional design: design version

Purpose
- Design rules that can be run, tested and replayed on their own, and settle who wins when two changes compete.

Use it when
- A whole part is mostly rules, and they have to be tested and replayed without a store. One pure rule with a shell around it is `cache/storage/functional_core.md`.
- Several rules interact, and a request can end in many different ways.
- The rules change often, and every change has to be checked fast.
- A rule can't be run on its own today, because it fetches its facts as it goes.
- The owner asks for functional design by name, or the config locks it.

## Don't use it when

- **The part mostly stores and shows records.** Changing an address needs one direct handler (a Transaction Script) that reads, checks and writes. Splitting it up adds a detour and no guarantee.
- **The rule is used in one place and rarely changes.** A direct handler with clear inputs and one guarded write (it fails when somebody else wrote first) gives the same answers in fewer lines. A second place can often call the same handler. Pull the rule out when it would copy the rule instead.
- **Large collections change item by item in tight loops.** Copying costs too much there.
- **The main cost sits in the database.** Then the design of the store matters more than the style of the rules.
- **The work is mostly one outside call after another,** with little to decide in between. Write direct code that reads and acts in order, with a small pure function where a rule turns up.
- **Many operations change one long-lived thing.** Objects that keep their own state are more natural for that.
- **Nobody will keep up the discipline.** A language like Python doesn't stop a rule from reading the clock. Without shared reviews and automatic checks, the design only exists on paper.
- **The people who look after the code know objects and not this, and the deadline is close.** Start with a few pure functions inside the structure that they know.

If the config locks it and one of these is true, say so once, with the reason, and let the owner decide.

Don't choose it to make effects safe. Effects are what code does besides giving an answer, such as saving and sending. Functional design can't make a message go out exactly once. The guard in the store and the promises of the outside system do that, and every style needs both.

It doesn't have to cover the whole system. The smallest form is one rule, written as a pure function, inside an application that's built in another style.

## Ask first

Look up three things yourself: the language, whether a type checker runs on every change, and every place that applies the rule today.

Ask the owner the rest, in their own words. They never have to see code. Their part is what the rules are, what each result is called, and which one comes first.

| Ask | What the answer settles |
| --- | --- |
| Where does this rule apply now, and where will it apply later? | One place, and settled: a direct handler. Several places: one decision that all of them call |
| Will anybody ask later why the system said yes or no? | If so, keep the facts of every decision, with the time that it used and the version of the rule. Then it can be replayed: the same facts and the same rule give the same answer again |
| How can this end, and what does the person do next each time? | Every different next step is a result with its own name |
| If a request breaks two rules at once, which reason comes first? | The order of the checks |
| Which moment counts for a deadline: when the request came in, or when it's decided? | The time that goes in. With the first, every new try uses the same moment. With the second, every try reads the clock again |
| Two people take the last place at the same moment. What should the second one see? | The guard. The second request is decided again on fresh facts, and gets an ordinary refusal |
| We can't tell whether a message went out. Is it worse to miss it, or to send it twice? | Missing it is worse: send it again, and accept a few duplicates. Twice is worse: hold it until somebody checks. Both are bad: every message gets a key that stays the same on every try, and the provider has to recognize it |
| Until when is a late message still useful? | When the job stops trying after an outage |
| Something changes after a message went out, such as the delivery time. Should a second one follow? | What goes into the key. With the time in it, a new time makes a new message |
| One line of an incoming file is broken. Do we refuse the file, or skip the line? | What happens to a rejected file, and who hears about it |
| Do the numbers on these records, such as invoice numbers, have to run without gaps? | If so, the counter is read and saved in the same guarded write. If not, a number that's lost in a refused write does no harm |
| Does an amount ever get split, or cut to a percentage? | The rounding rule, and the one point where it's applied |
| What will grow: new uses for the results, or new kinds of results? | New uses are cheap here. A new kind touches every place that handles them |

## What it costs

- **More types.** One for each state and each result, and something that carries the decision to the code that acts on it.
- **A shell for each workflow.** The shell is the thin code around a decision. Where effects are returned as commands, there's an interpreter too.
- **Constant checking.** In a language like Python, nothing enforces the rules below. Plan a type checker on every change, an automatic check for hidden effects, and reviews that look for them. In a language that enforces purity, the compiler does much of this.
- **A slow start.** The first decisions take longer to model. Later changes to the rules are fast to make and to check.
- **Copies.** For a hundred or so records, they cost nothing that matters. For large collections that change one item at a time, they do.

When you offer it, set it beside the other two ways:

| | Direct handler | Functional design | Objects that keep their state |
| --- | --- | --- | --- |
| Makes easy | Reading one rule from top to bottom | Using one rule in many places, testing it with values, replaying it | Keeping a thing together with everything that changes it. Adding a new kind of thing |
| Makes hard | Asking the rule a question without a store | Adding a state or a result, because every place that handles them changes | Adding an operation for all kinds, because every class changes |
| Main risk | A second place needs the rule and gets a copy, and the copies drift apart | The discipline slips, and nobody notices | Hidden state: an answer that depends on what happened before |

All three need the same guard on writes. Without it, two people can take the same last place in each of them.

## How it shapes the parts

The shape is called functional core, imperative shell. Every piece of code has one job.

| Piece | Its job | What it promises |
| --- | --- | --- |
| **Decision** (a pure function) | Gets every fact and returns a named result | The same facts give the same answer, and nothing else happens |
| **Shell** (thin code around the decisions) | Gathers the facts, calls the decision, acts on the result | It holds no business rules. It reads the clock at most once for each decision |
| **Store** | Holds the one current state | It refuses a write when the facts behind it have changed (optimistic locking) |
| **Parser** | Turns outside input into valid values or named problems | Nothing broken gets past it |
| **Interpreter**, only where it pays | Runs the commands that a decision returned | It reports every effect as done, not done or unknown |

- **Cut by workflow.** A workflow is one thing that a person or a job gets done, from the request to the result. Each workflow has its own shell.
- **Take more rounds when a fact is only known after an earlier decision.** Read, decide, read more, decide, write. Each step either decides or acts, never both.
- **Get what the result needs before you decide.** If an accepted order needs a number or a link from another system, the shell asks for it first and hands it in. Asking afterward leaves accepted orders without one for a while. This only works when an unused one can be thrown away.
- **Return an effect as a command** (a value that describes it) when one of these is true. Otherwise the shell does it directly. One write that follows from the decision needs no command.
  - Somebody wants to see it or approve it first.
  - Effects go out in batches, or a job repeats them.
  - A test should show what would go out, without a stand-in for the provider.
  - There are several ways to run it, such as live and as a dry run that sends nothing.
- **Plan messages from what's due and what's known to be sent.** Then an outage needs no recovery code. The next run plans what's still due, and sends it. When unknown ones are held, the plan gets their keys too. Otherwise the next run sends them again.
- **Give states their own cases where a wrong combination does harm,** or where several parts read them. A display name doesn't need a type of its own.
- **Give something new its own case.** For example, customers can now pick up parcels at a counter. A pretend van for pickups brings a weight limit and a cutoff with it. An optional van allows a delivery without one. "By van, with the run" and "pickup, with the counter" allow neither mistake.
- **Don't expect a type to hold a rule about many records.** "No run is over its limit" is about all the parcels on it. That rule lives in the decision and in the guard.

With the other methods in the config:

| Method | Together with functional design |
| --- | --- |
| Domain-driven design | Fits well. It settles what the words mean and where each model ends. Functional design turns the words into states, results and decisions |
| Behavior-driven design | Do it first. The agreed examples settle the results and their order |
| Test-driven design | Fits well. Decisions are the easiest code to drive with tests |
| Object-oriented design | Choose one of the two for the same rules. A functional core inside an object-oriented application works |
| Hexagonal architecture | Fits well. Ports and adapters are how the shell talks to the outside |
| Event-driven design | Fits well. What an event means is a decision. Delivering it is the shell's job. Events are applied one after the other, so rule 9 applies |
| Formal specification | Fits well. A decision is a precise thing to state properties about |
| Data-oriented design | Pulls the other way. It edits data in place for speed. Where you need both, edit local data inside one function that's pure from outside |
| Aspect-oriented design | Pulls the other way. Logging that's added around every call puts effects into decisions. Keep it to the shell |

## Rules

The first six always hold in a part that uses functional design. They're what an owner gets who asks for it. The others hold when their condition is met. The developer has all of them in the same words.

1. **A decision gets every fact handed in, and it changes nothing.** The time, the settings, the current state and new ids are inputs. Hand in the value, not something that fetches it.
   - Why: the same facts then always give the same answer. So a decision can be tested with plain values, and replayed after a complaint.
   - In the design: list every fact of every decision. If a rule is about dates and its list has no time on it, the code will read the clock in secret.
2. **Values are replaced, never edited.** A change makes a new value, and the old one keeps describing the past. That includes every list inside a value. A function may still edit a list that it made itself and that nobody else sees.
   - Why: nobody can then change a decision's facts while it works, or its result afterward.
   - In the design: write "returns the new order", never "updates the order".
3. **Every state and every result has a name, and every case is handled.** Each case has only the fields that belong to it. A case that nobody handles stops with an error.
   - Why: impossible combinations can't be built. And a case that's added later can't get lost in silence.
   - In the design: write out the cases with their fields. Don't end a list with "other". If most fields are blank in most states, each state needs its own case.
4. **Actions stay outside the decisions.** Only the shell reads the clock, the database or a file, makes ids, writes, sends and logs.
   - Why: every effect then has one place to check. And a decision can run twice, because it does nothing.
   - In the design: give every effect one owner. A log entry that the law asks for is an effect too. It belongs right beside the read that it's about. Then no decision can get around it.
5. **The store settles competing changes.** A decision is only a proposal, made from what was read. The write goes through only if nothing that the decision read has changed since. If something has, decide again on fresh facts.
   - Why: two decisions made from the same facts can both say yes, and each of them is right on its own.
   - In the design: name the guard, and check that it covers everything that the rule reads. For example, a placement depends on the van's load and on the driver's hours. A version number on the van alone then lets two vans push the same driver over the limit.
6. **Outside input becomes a valid value or a named problem before a decision sees it.** Rows from your own database count as outside input.
   - Why: decisions then never have to deal with broken data. And a bad record gets a name, instead of a different guess in every place that reads it.
   - In the design: say what happens to a rejected file or a bad record, and who decides that.
7. **When several places need the same answer, they call the same decision.** That includes a search for what's still open.
   - Why: two copies of a rule drift apart. Then the search offers what the booking refuses.
   - In the design: promise that the search finds exactly what the decision would accept.
8. **When a request can break two rules at once, the order of the checks is part of the promise.**
   - Why: the order decides which reason the person sees, and each reason leads to a different next step.
   - In the design: ask the owner, and write the order down.
9. **When the order of changes matters, the order is in the data.** Each change has a number that's exactly one higher than the one before it. The numbers are checked on the way in. If one is missing or comes twice, nothing is applied.
   - Why: correct changes in the wrong order give a wrong result, and no error.
   - In the design: say who hands out the numbers. A time only works when no two changes can share one. If they can, the owner has to say which one wins.
10. **When an effect goes to an outside system, "we don't know" is a result of its own.** Only a refusal that promises that nothing happened counts as "not done".
    - Why: a lost reply doesn't mean that nothing happened.
    - In the design: write down what every outside system promises, and what happens to an unknown result.
11. **When a decision calculates money, it uses exact amounts and rounds once, at a point that the owner has agreed on.**
    - Why: which way half a cent goes is the owner's choice, not a detail of the code.
    - In the design: name the rounding rule and its owner. Changing it changes the design.

These may vary. None of them is a break:

- The shell can be procedural or built from objects.
- Classes are fine, as long as their instances never change and their methods are pure.
- An effect can be carried out by the shell itself, or returned as a command.
- States can have their own cases everywhere, or only where a wrong combination does harm.
- Lazy evaluation, monads and other abstractions are optional.

## Steps

1. **List the decisions.** Go through the rules and the workflows with the owner. A decision is a place where a rule picks between results. Mark everything that only stores and shows as a direct handler.
2. **Check the fit.** If most of the list is direct handlers, offer those as the plain way, and this design for the few rules that need it.
3. **List the facts of each decision.** Look for the ones that get forgotten: the time, the settings, new ids, and numbers or links that another system hands out.
4. **List the results of each decision.** Use the owner's words, and add the fact that the person needs for the next step. "Too heavy, 3 kg left" helps. "Refused" doesn't.
5. **List the states of everything that lives for a while,** such as an order: the fields of each state, and the state that each change starts from. Count what a status text with optional fields would allow. Four status words and four optional fields make 4 x 2 x 2 x 2 x 2 = 64 combinations. If only four are legal, all code that reads the status has to guess about the other 60.
6. **Name the guard** for every decision that ends in a write. Take the most care with rules about more than one record. Go through what the decision reads, one fact at a time. The developer can choose how it works: a version that every write compares, or a lock that every writer takes before it reads and holds until the save. A transaction alone isn't a guard.
7. **Give every effect an owner:** the clock, each read, each write, each message, each log entry.
8. **Find out what every outside system promises:** what it does with a repeated key, what its refusal means, and what a missing reply means. What you can't find out becomes an open question, with the name of who answers it.
9. **Agree on examples with the owner:** facts in, result out. Take one for each result, one exactly on each limit, and one with two people at the same moment. "At least 24 hours" and "more than 24 hours" only differ exactly on the limit. Each example becomes a test.
10. **Write it down.** The next section says how.

## What to write in the design

**In the SDD of the part,** or in the HLD when the system is small. Use lists and tables. A developer who starts with an empty memory can work from them.

1. The words: every state and every result, with its cases and the fields of each case.
2. The decisions: the facts in, the results out, what each one promises, the order of its checks, which moment counts for a deadline, and who owns the rule.
3. The effects: who owns each one, and why it's there. Keeping the facts for a replay is one of them.
4. The guards: which records each one covers, how often a refused write is tried again, and what the person sees after the last try.
5. The outside systems: what each one promises about repeats, refusals and missing replies.
6. The choices: each with its date, what was rejected and why, and what would reopen it. Reopen the choice of functional design itself when the rules turn out to be one simple check, or when copying shows up in a measurement.
7. The open questions: who answers each one, and by when.

**In the design entry of the part:**

- That it uses functional design. This opens the developer's version of this skill.
- What must stay true, in sentences that a test could prove wrong. "No run goes over its limit, even when two clerks place at once" can fail. "Weight is handled correctly" can't.
- Each decision with its facts and its results, and the names of the states. The code uses the same names, so that the two lists can be compared line by line. Leave out files and classes.
- In its line "Details", where the rest is, because the developer builds from it.

**A change needs the design first when it:**

- adds, removes or changes a state or a result that other code handles
- gives a decision a new fact
- changes what a decision promises, such as the order of its checks or how it rounds
- moves an effect into or out of a decision, or changes a guard
- relies on a new outside system, or on a new promise from an old one

**A change is ordinary when every promise stays.** Examples are a faster decision with the same results, a new name for a private helper, more tests, and a repair of code that broke a promise.

**For a change that needs the design first, write down:**

- the promise that changes, and why
- the new and changed cases
- the options, with the reason for each no
- the decisions and screens that it touches, and every new effect
- what the existing records become
- who decides, and the examples that will show that it works

When the owner changes a policy, change the promise in the design before anybody edits the code.

## What to look for in a plan

| In the plan | What it means | Ask for |
| --- | --- | --- |
| A rule about dates, and no time in its inputs | The decision will read the clock | The time as an input |
| A clock, a repository or a client as an input of a decision | It still fetches. The same call can give two answers | The value that it would fetch |
| A result that the design doesn't have | The decision promises something new | The change in the design first |
| A result called "error" or "other" | Several next steps are hidden in one | A name for each |
| "Save the result", with no word on what's compared | The last writer wins | The guard, and which records it covers |
| "If the save fails, reload and add it" | An old decision lands on a new state | A second decision on fresh facts |
| "Retry on timeout" | Unknown is treated as failed | What the provider promises about a repeated key |
| Tests for the decisions only | Nothing shows that the writes are guarded | A test with two competing requests against the real store |
| A new case, and no list of the places that handle it | Some of them will be missed | The list, and what the existing records become |
| A decision and a shell around a simple form | A detour with no guarantee | A direct handler |
| A type for every field, or a home-made toolkit for chaining steps | More abstraction than the problem needs | Types where a mix-up does harm, and plain early returns |

Look longest at the shell and at the outside systems. Decisions are easy to check, because anybody can call them. A correct decision inside a shell that treats a timeout as a failure is still wrong.

When the developer says that the design doesn't fit:

- **A fact is missing.** They're right if two situations with the same listed facts need different results. Add the fact. Then settle who reads it, and whether the guard covers it.
- **The guard doesn't cover the rule.** Go through what the decision reads. If something isn't covered, they're right.
- **The guard refuses too many writes.** It covers too much. Split it, but only along a line that no rule crosses.
- **A requirement needs an effect inside a decision.** For example, an auditor wants a log entry each time the rule is evaluated, not each time an order is placed. A cache or a replay would then change the log. Either log every request in the shell and keep the decision pure, or make the evaluation an effect on purpose. Both are fair. The owner chooses, and the design says which.
- **The provider doesn't recognize a repeated key.** Then the owner has to choose: accept a few duplicates, or hold unknown messages until somebody checks.
- **Copying costs too much.** Ask for a measurement with the real sizes. Then allow local edits inside one function that's pure from outside.
- **The split adds nothing here.** If the rule has one caller and rarely changes, agree to a direct handler with the same guard.

## Watch for

- **"Pure" taken for "right".** A decision can hold the wrong rule. It can also work on old facts.
- **A yes taken for a reservation.** Nothing is taken until the store has accepted the write.
- **An owner's question answered in the code.** Which refusal comes first, what "in time" means, what happens to a broken file: somebody decided each of these. Make sure that it was the owner.
- **Names that the owner doesn't recognize.** Then only developers can check the rules.
- **A promise of exactly one message.** The design can't give it. Check what the provider does with a repeated key, and test it.

## Example

A parcel service puts parcels on van runs. Each run has a cutoff time and a weight limit. Clerks at several counters and a website place parcels at the same time.

| Decision | Facts in | Results | What it promises |
| --- | --- | --- | --- |
| Place a parcel | The parcel, the run with its parcels, the time | Placed, with the new run. Past cutoff, with the cutoff. Too heavy, with the weight that's left | A run never goes over its limit. The cutoff is checked before the weight |
| Find open runs | The parcel, the day's runs, the time | The runs that are open for it | Exactly the runs that "place a parcel" would accept |
| Plan the texts | The deliveries, the keys known to be sent, the time | One command for each text | Only texts that are due, not known to be sent, and still useful |

- **Order.** The owner wants the cutoff first. After the cutoff, the next step is tomorrow. With too much weight, it's another run today.
- **Guard.** Each run has a version that every write compares. That covers the rule, because the free weight depends on that run alone. *Rejected:* adding the parcel to whatever is there now, because two clerks can both fill the last 5 kg. *Reopen it when* a rule looks at two runs, such as a limit on a driver's day.
- **Effects.** The moment of the decision counts for the cutoff, so each shell reads the clock once for each decision. Only the placing shell writes runs. Texts are commands, because a job repeats them. Their key is the parcel and the delivery time.
- **Open question.** Does the text provider recognize a repeated key? The developer finds out before the release.
- **Plain way.** Changing a customer's address is a direct handler.

The design entry says:

- Placing parcels uses functional design.
- "Place a parcel" gets the parcel, the run with its parcels, and the time. It ends as placed, past cutoff or too heavy. The other two decisions are listed the same way.
- No run goes over its weight limit, even when two clerks place at the same moment.
- The counters, the website and the search get their answer from the same decision.
- The cutoff is checked before the weight.
- A text without a reply counts as unknown, never as failed.

## Done when

- Every decision has a full list of facts, with the time, the settings and the ids, and a full list of named results.
- The owner has settled the order of the refusals and agreed on the examples.
- Every decision that ends in a write has a guard that covers everything it reads. The design says what happens after a refused write.
- Every effect has one owner, and none of them sits inside a decision.
- Every outside system has a line on repeats, refusals and missing replies, or an open question that somebody answers.
- Everything that only stores and shows is marked as a direct handler.
- The design entry says that the part uses functional design.

## Then open

- `cache/domain/which_one_fits_structuring_business_logic.md`: the owner wavers between this, objects and a direct handler
- `cache/storage/which_one_fits_keeping_logic_pure.md`: it isn't clear how far the split should go
- `cache/storage/functional_core.md`: only the split between decisions and shell is wanted, inside another style
- `cache/data/which_one_fits_designing_around_data.md`: the data is the hard part, more than the rules
- `cache/domain/domain_driven.md`: people don't agree yet on what the words mean
- `cache/people/behavior_driven.md`: the results and their order still have to be agreed on
- `cache/dependencies/hexagonal.md`: the shell talks to several outside systems
- `cache/data/data_oriented.md`: speed over a lot of data decides
- `cache/risk/formal_specification.md`: a rule has to be proven, not only tested
- `subjects/rules_that_must_never_break.md`: a rule has to hold when changes compete
- `subjects/what_happens_when_it_fails.md`: an outside system can fail or stay silent
- `subjects/record_a_decision.md`: the choice has to be written down with its reasons
