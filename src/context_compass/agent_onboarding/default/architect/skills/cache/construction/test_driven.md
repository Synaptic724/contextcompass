# Test-driven development (TDD): design version

Purpose
- Helps you settle the few decisions that tests can't settle, and give the developer expected results that the tests can trust.

Use it when
- Several concrete rules meet in one part, and somebody can say what the right answer is in each case.
- The config, the design entry or the owner names test-driven development for this part.
- Nobody knows yet what a call should take or give back, and it is still cheap to change.
- The part will live long and change often, so that a set of running examples pays off.
- You check a plan that starts from tests, or a developer shows with a test that the design doesn't fit.

## Don't use it when

The plain way is to design the part, build it, and then check it at the same entry, just as strictly. It can reach the same code with less work. It is enough when:

- **The rules and the call are already clear.** A decision table on paper shows the gaps just as well.
- **The part is plain data entry, or a simple display against a settled contract.** Direct code and a few checks at its normal entry will do.

Do something else first when:

- **The rules are disputed.** Settle them with the people who own them. A test can't say who is right.
- **The main risk is load, speed or several regions.** Reason about the structure, and try it with the real workload. A small example holds no capacity number.
- **Many teams write to one store.** Find every writer, and agree on the contract. Each team's own passing tests say little about who owns what.
- **A useful check takes hours, or needs brittle remote data.** Make the main result observable. One honest broad test beats a thick layer of stand-ins (test doubles, which take the place of real parts in a test).
- **It is a mock-up to throw away, or a migration that runs once.** Take a small worked proof, a reviewed change, and a check with representative data.

One system can mix both ways. Let tests drive the rules that interact, and build the simple displays directly. If the config locks tests first and it fits badly here, say so once, with the reason. The owner decides.

## Ask first

| Question | What the answer points to |
| --- | --- |
| What does the person get back, and what do they do next? | If two refusals lead to two different next steps, the answer has to tell them apart. If they need the result again later, the answer has to name it |
| Who can say what the right result is? | That person or policy stands behind the expected result. If nobody can say it, it is an open question. Only what has an agreed result gets built |
| What happens exactly at the limit? | One example just before it, one on it, and one just after it |
| Which moment counts: when the request came in, or when it was saved? | The two give opposite results for a request that came in just before the limit |
| What if the moment has already passed when something gets confirmed? | It happens at once, or not at all. A job that drops everything in the past decides this without asking anybody |
| What must never happen, even when two people act in the same moment? | This is a rule for every route that writes. Settle its guard before the first test |
| What else can change this data? | Imports, clean-up jobs, admin scripts, older clients. Each has to go through the same guard |
| What does the caller do when no answer comes back? | A timeout can come before the effect or after it. If a second try can do harm or mislead, the call needs a request key. That changes the contract, including how long the first answer is kept, and whether that covers refusals |
| Does anybody outside the team already use this call? | Settle how the old form and the new form live side by side |
| When this rule changes, what happens to everything that already exists? | Old terms or new terms. This includes jobs that are already waiting |
| Does the owner expect a certain style? | Classical TDD checks results, mostly with real parts. Mockist TDD develops each object from what it asks of its neighbors. Outside-in starts at the entry. Where to start and how many real parts run are two separate choices. If nobody asks for a style, leave both to the developer |

## What it costs

Both columns get the same facts, and the same checks before release.

| | Tests first | Design first, then build and check |
| --- | --- | --- |
| Later changes | Tests from the caller's side make tidying safe. Tests of private calls make simple edits expensive | A reviewed design puts jobs in good places early. Too much detail freezes boundaries before a caller has tried them |
| Hidden dependencies | The first test shows what a caller really needs. An interface for every dependency hides the real path | You decide early how the important paths can be observed. A broad check is better evidence when the real part is cheap to run |
| Speed and load | No help. The result may fit only small test data | You can try the tight path early, against the real budget |
| Security | A refusal test can catch an attempt behind the scenes. The real access path still needs its own check | An access design can keep a sensitive field from crossing a boundary at all |
| Work | More examples and stand-ins to write and to keep | Less for a known rule. A late surprise in a public call reaches every caller |
| Time | A small working path early, while you still learn. Slow when the choices are trivial | Fast when the call is settled. A late surprise when the parts come together can eat up the gain |

Don't promise the owner fewer defects or an earlier delivery. Promise early feedback on the call and on who does what, while both are cheap to change.

## How it shapes the parts

- **The first test is the first caller.** It shows what a caller has to know, and what the answer lets it do. When every caller would have to look up the same fact before it can ask, move that job behind the call.
- **Two situations that look the same to the call but need different answers show that the call has lost a fact.** No change on the inside can repair that. Add the fact to the call, or move the decision to the part that has it.
- **Two refusals that a caller would treat differently show that the answer has lost a fact.** Name the reasons. A test can only show that something is missing. What people have to tell apart is for the owner to say.
- **A decision from a snapshot is a proposal.** Only the write makes it true. Keep the two apart: a decision that is quick to test, and one writer that checks and saves together.
- **A rule has one home.** Callers rely on the result, and not on how it was found. Then the search, the storage and the order of the steps can change behind the call.
- **A small change to the business rule can make a guard much simpler.** If every courier has lockers of their own, two couriers never compete for one. That is a different rule. Offer it to the owner, and don't assume it.
- **The first path is thin and goes all the way through.** When the wiring is the uncertain part, ask for the thinnest path that works, from the real entry to a separate reader. This is a walking skeleton. It comes before more rules go in, while the wiring is cheap to change.

## Rules

The developer has the same rules in the same words. After each one comes what it asks of you.

1. **Settle before the first test only what is costly to undo. The tests shape the rest.** An easy choice is cheaper to try than to discuss. When you fix every class and method first, the tests can only repeat your sketch. The setting `required_before_code` says which parts get designed before there is code. This rule says how deep: the promises and the costly choices, not the inside.
2. **An expected result comes from outside the code: a policy, a person's written choice, or a value worked out by hand.** You give it, and you say who decided it. If nobody has decided it, you give the question instead.
3. **Nobody changes an expected result to make a test pass. Either the code is wrong, or the promise changes, and that is decided before the test is edited.** You decide it with the owner. When the history is unclear, the behavior stays as it is until then.
4. **Work on one behavior at a time: its test fails for the right reason, it passes, and then the code is tidied.** This is red, green, refactor. So give results that can be built one by one. Your list may change, because the first test may change the call.
5. **A test checks a promise to a caller, not a private choice.** So say what is promised. When two answers are both right, write that either will do. Otherwise the one that the code happens to give turns into a promise.
6. **Tidying keeps every result that a caller can see. A different result is a new behavior, with its own agreed example and its own failing test.** So you don't have to approve tidying. You do have to know about a different result. When clients outside the team use the call, its shape counts as a result too.
7. **A rule that must always hold is guarded at the write. One guard covers the read and the change together, and every route that can write goes through it.** This applies as soon as two requests can meet. You name the part that guards the rule (the invariant), and the routes. The developer picks the mechanism, as long as it covers everything that the rule needs. Splitting the part into more services doesn't make the guard safer.
8. **A passing test speaks only for the route, the data and the real parts that it ran.** So say for each promise where it has to be shown: in a quick test, on the real database, or with the real provider.
9. **A part, an interface or a layer that exists only for a test has to show what a real caller would lose without it.** If the answer is "nothing", it stays out of the design.

**What may vary:** the test framework, the names of the tests, how many assertions a test has, where the first test starts, and classical or mockist style. A sketch or a hard decision may come before the first test. When an owner expects the method to be done properly, hold the team to the rules, and not to one of these.

## Steps

1. **Write one outcome for a real case.** Give the starting situation, the action, and what each person sees afterward. Add the first refusal as a second case.
2. **Sort the decisions.** Settle the costly ones now, each with the cheapest proof that will do:

| Costly to undo | What settles it |
| --- | --- |
| Which part can refuse the second of two requests, and whether everything that the rule needs stays in one store | Write down the order of events in which both requests would get a yes. Then a small trial on the real database |
| A call that clients outside the team use | An agreement on how the old and the new form live side by side |
| An effect at an outside provider, such as a payment or a text message | The provider's contract. What does its acknowledgment mean? Does it recognize a repeated request, and for how long? Then give "started", "not known" and "confirmed" an expected result each |
| A rule that must hold in every possible case | A written argument: which changes are allowed, what enforces the rule, which routes can write. When the order of events is hard to think through, check a model of it |
| Who may see sensitive data | The access rules, before the data crosses a boundary |
| A tight limit on speed or load | A trial with a representative load |
| A policy that nobody has decided | The person who decides it |

3. **Leave the rest to the tests, and say so.** That is how something is searched, which data structure, the names, the split into functions and classes, and which stand-ins are used.
4. **Write the expected results.** Take one row for each rule and for each side of each limit: the starting situation, the action, the expected result, and who decided it.
5. **Put each open question on the design ticket, with the person who can answer it.** Work that doesn't hang on the answer can start.
6. **Check the developer's plan** against the table further down.
7. **When a test breaks or a change comes in, decide first what kind it is:**

| What changes | What it is | What you do |
| --- | --- | --- |
| The inside. The same callers get the same results | Tidying | Nothing. The design stands |
| The code no longer does what the design promises | A repair | Nothing in the design. The developer restores the promise, with a test that fails on the old code |
| A result that somebody was promised | A new promise | Change the design first, together with the owner. Write down the old and the new result, the reason, the options, the other parts and the existing data that it touches, and what will show the new result |
| Where a rule is guarded, or how its data is split | A new structure | Reopen the decision. Show how the rule is still kept. Tests that run each store alone would miss the difference |

8. **When a developer pushes back with a test, read what it proves.** The same call with two right answers: the call has lost a fact. Two requests that both got a yes: a guard is missing, or a route goes around it. A pile of stand-ins to learn one fact: a job sits in the wrong part.
9. **When the code exists and has no design, ask for tests that record what it does now** (characterization tests). They show what is, and not what is right. Take each surprising result to the owner before it becomes a promise. Somebody may already rely on it.

## What to write in the design

Write this in the design entry of the part, except for the expected results. Name no file, class or helper.

| What goes in | Example: parcel lockers at a pickup station |
| --- | --- |
| The outcome | A courier drops off a parcel and gets a locker. The station's list then shows that parcel in that locker |
| The rule, its guard and the routes | A locker holds one parcel at a time. One part assigns lockers. The scanner, the website and the nightly clean-up go through it |
| What happens on failure | The same request, sent again with the same key, gets the first answer. The same key with other contents is refused |
| The policy, with its limit and its clock | A parcel is kept for 72 hours after the drop-off. A pickup at exactly 72 hours is allowed. The time of the scan counts |
| The expected results | The rows from step 4. They stand in `tests_components_design.md`, and the entry's line "How we'll know" points there |
| What will show each promise | Two scans in the same moment, on the real database. Then a read of the station's list |
| What is left to the tests | How a free locker is found. Any locker that fits will do |
| Why, and when to look again | One database, because one small team runs all of it. Look again when couriers measurably wait for each other, or when a second station shares the data |

Keep the promise apart from what a run showed. The design says what must be true. The context docs say which test showed it, and on which route.

## What to look for in a plan

| In the plan | Why it matters | What to ask for |
| --- | --- | --- |
| Expected values with nobody behind them, or taken from a run of the code | The test will confirm whatever the code does | Who decided it. If nobody has, it is your question for the owner |
| All tests first, then all the code | The first test often changes the call. Then the others are wrong | One behavior at a time, and a list that may change |
| Tests that only look at the reply | The write may never have happened | A known starting state, and a read through a separate reader |
| Every case with one kind of item and an empty start | Code that checks only one of two rules passes | One case for each rule, with everything else free |
| A race between two threads as the only proof of the guard | It can pass by luck | A check at a fixed point that the writer holds the guard before it reads. A list of every route that writes |
| A stand-in for every neighbor | Wrong wiring stays hidden | Which real parts run together, and in which test |
| A new interface that only a test will use | It adds a part and no promise | What a real caller would lose without it |
| A timeout played by a stand-in that says "failed" | A timeout can also come after the effect | One case before the effect, one after it, and how the caller finds out which it was |
| A changed expected result in an old test | It is a new promise, or a way around a defect | The decision behind it. Without one, the test stays as it is |
| Nothing about what stays open | A pass will be read as "it works" | What the tests don't show, such as the real provider or the load |

## Watch for

- **Two sensible rules that make a bad pair.** The reminder goes out 24 hours before a parcel is sent back. The time to ask for a longer stay ends 24 hours before, too. Whoever reads the message five minutes later is too late. Lay each new limit beside the limits of its neighbors.
- **A wrong word that the tests harden.** "Free" may mean "empty" to one caller and "not reserved" to another. A passing suite then protects the wrong one. Settle the word first.
- **Examples used as proof of "never".** Examples find single flaws. "Never" needs the guard, and an argument about which routes can write.
- **A regulated rule with only local tests.** People can reach the data on a path that the test never runs. Check the whole control against the evidence that the rule asks for.
- **A folder full of tests read as proof of the method.** Tests that were added later look the same. The order of the changes, or a recorded failing run, shows which came first.

## Example

A parcel service puts lockers at a pickup station. Couriers drop parcels off with a hand scanner.

**The outcome.** You ask what a courier does after a "no". The owner says: "If the parcel is too large for all our lockers, it goes to the counter. If they are all taken, the courier comes back tomorrow." So the answer needs two different refusals.

**What is costly to undo.** You ask what else writes. The website reserves lockers, and a nightly job frees them. So you settle that one part assigns lockers for all three. The scanners can't all be updated on one day, so you also settle what they send and get back.

**The expected results.**

| Start | Action | Expected | Who decided |
| --- | --- | --- | --- |
| One large locker is free | A courier scans a large parcel | That locker. The station's list shows the parcel in it | The owner |
| The large lockers are taken, one small one is free | The same | "All taken". The list is unchanged | The owner |
| The station has small lockers only | The same | "Too large for this station" | The owner |
| One large locker is free | Two couriers scan large parcels in the same moment | One gets it, the other hears "all taken". The list shows the winner's parcel | The rule "one parcel in a locker" |
| A parcel was dropped off on Monday at 10:00 | A pickup scan on Thursday at 9:59, 10:00 or 10:01 | Yes, yes, no | The owner: 72 hours |

**What is left to the tests.** How a free locker is found, and in which order.

**The pushback.** Your entry said that the station reports how many lockers are free. The developer shows two cases: one free small locker, and one free large one. The call is the same in both, and the right answers differ. You change the entry: the call takes the size of the parcel.

## Done when

- Every decision that is costly to undo is settled, or is an open question with a name beside it.
- Every expected result says who decided it, and it wasn't the code.
- Every limit has an example on it and on both sides of it.
- Every rule that must always hold has one guard, and a list of the routes that write.
- The entry says what is left to the tests, and names no file, class or helper.

## Then open

- `cache/construction/which_one_fits_tests_and_object_responsibilities.md`: while you still choose whether tests or object roles should lead.
- `cache/people/behavior_driven.md`: when the examples have to be found together with the people who use the system.
- `cache/domain/domain_driven.md`: when one word means two things.
- `cache/domain/responsibility_driven.md`: to sketch who does what before the first test. Keep the sketch open.
- `cache/contracts/contract_first.md`: when several clients build against the call at the same time.
- `cache/dependencies/hexagonal.md`: when the part needs a port to an outside service. A port that only mirrors every query for the tests adds nothing.
- `cache/risk/formal_specification.md`: when a rule has to hold in every order of events.
- `subjects/rules_that_must_never_break.md`: when you settle a guard.
- `subjects/what_happens_when_it_fails.md`: when an answer can get lost, or a provider sits outside the transaction.
- `cache/describing/design_models_and_patches.md`: when a promise changes.
