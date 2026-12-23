# Testing: design version

Purpose
- Say for every promise how someone will see that it holds, and which wrong version the test would catch

Use it when
- You write a promise in the design and have to say how it will be proven
- You check the tests in a developer's plan
- Two people who know the work give different answers to the same case, and both sound right
- A developer says that a promise can't be tested, or that the design can't tell two cases apart

Don't use it when
- The rule is simple and settled. One reviewed sentence and one focused test are enough.
- Nobody who can decide the result is available. A test can't decide it either. Write the question down, and go on with the settled cases.
- The question is speed, load or what people understand. Measure under a realistic load, or watch someone use it.

Ask first
- Which two results would make someone act differently? When both can be named, write the pair. When people disagree on which one is right, the rule is still open.
- Who sees what really happens, day by day? They often know the case that breaks the rule.
- What is the person told when the answer is no, and what can they do next?
- Can two requests claim the same thing at the same moment, even by making two separate records? If yes, settle what guards it before any code. If it's only a calculation on given facts, a quick local test is enough.
- Where can someone see that it really happened, apart from the reply? If nowhere, design that place first.
- What can the person do when the reply never arrives? Finding out later takes a reference to the request that still works then.

What it costs
- It takes time from the people who know the rule. That pays off when a wrong reading would mean a second design.
- Every setup has to be kept up to date. So does every stand-in (test double), an object that takes the place of a real part in a test.
- Tests tied to the insides can cost more to change than the program.

How it shapes the parts
- Every promise needs a place where it shows: a reply, a stored result that someone else can read, or a message that leaves the part.
- When two cases need different results but look the same to the part, a fact is missing. Add it to the request or to the reply.
- Keep the check of a shared limit and the change it allows in one part, under one guard. Apart, each passes its own tests, and the limit still breaks.
- Put an outside service behind an interface in this system's own terms. Don't add an interface only to make a test easier.
- Settle early what is expensive to change: who may write what, what a provider's answer means, what keeps its identity through a change, and calls that others already use. Leave the shape of a call inside one part to the developer's first test.

Rules
- **The expected result comes from the design, never from the code.** A result that the code worked out repeats the code's mistake, and the test passes. One exception: a test that records what inherited code does now. That stays an observation until the owner says that it was meant.
- **Show each rule with a pair of examples that differ in one fact.** The ordinary example also passes with a wrong rule. The second one has to catch a wrong version that someone could really build. One example is enough when the rule is simple and settled.
- **Test at the edge of a part, not on its insides.** The edge is where a caller asks for something or sees the result. Check the reply and what changed. Check a message only when sending it, its content, its order or its count is the promise. A test on the insides breaks when nothing is wrong. One exception: a calculation on given facts can have tests of its own.
- **A stand-in refuses what the real one refuses.** Otherwise your tests pass on behavior that the real one doesn't have. Run the same tests against both. A stand-in with one prepared answer is different. It only shows what the caller does with that answer.
- **What only the real thing can show is tried with the real thing.** That is two requests at once, limits that the storage keeps, a provider's real answers, the wiring from the real entry, and load. A stand-in only gives back what its builder believed. Keep these tests few.
- **A pass proves only what was run.** Write down what stays open. Examples can disprove an "always" or a "never", but they can't establish it. That also takes a guard that every writer goes through.
- **Say what is still true, and not only what didn't happen.** "The seat is still Sam's" also catches a change that went around the records. "No cancellation was recorded" doesn't.
- **Don't turn a free choice into a promise.** When the owner is fine with either result, write that. Otherwise a test freezes a choice that belongs to the developer.

Steps
1. Take one promise. Name who relies on it, and the edge where they see it.
2. Write the ordinary example: the starting facts, one event, the result (Given, When, Then). What happened earlier belongs in the start.
3. Change one fact at a time: it moved in between, a fact is missing, the request comes twice, someone else was first, this person isn't allowed. Keep the example when a believable wrong version gets it wrong.
4. Take each open result to the owner, with both answers and what each one leads to. Write down the answer, who gave it, and why the other one lost.
5. Take each starting fact out in turn. When the result doesn't change, leave the fact out.
6. Sort the examples: a quick test, or the real thing. Write down what stays unproven when all of them pass.

What to write in the design
- The rule, in one sentence with its condition. Code can fit a few examples and still break the rule.
- The pair: the starting facts, the one that differs, the event and both results
- Who agreed to the results, and what is still a question
- Where the result is seen, apart from the reply
- What stays unproven
- No test files, tools or classes. Those are the developer's.
- What the real thing has to show:

| The promise | What to try with the real thing |
| --- | --- |
| Only one of two can have it | Both ask at the same moment, on the real storage. Compare both replies with what was stored. |
| It survives a restart | Read it after a restart, through a fresh connection. |
| A provider does something for us | What its "yes" means, and what it does with a repeat after a lost reply. |
| Only some people may see it | Every route that reaches the data, not only the main one. |
| People can use it | One path from the real entry to the place where the result is read. |

What to look for in a plan
- Think of a believable wrong version of each promise, and find the test that would catch it. When there is none, the plan has a hole.
- The expected results are written out, and they match the design.
- One test fails today, and the plan says what its failure will show.
- The tests enter where people and other parts enter. When they start below that, nobody has shown that the feature can be reached.
- Each stand-in that keeps state runs through the same tests as the real one.
- Two requests at once are tried on the real storage. Tests that make one call at a time never show a race.
- No test fixes the order of calls inside, or a choice that the design leaves open.
- When a developer proves that two cases can't be told apart, or that a promise shows nowhere, change the design and not the test.

Watch for
- "Covered by tests". It names no result, no place and no wrong version.
- "Invalid requests are rejected". It hides who is told what, and whose data shows in the answer.
- An event that already holds the result. "When the customer cancels" assumes that it works. Write what the customer does.
- One promise that is really three: the message arrived, the request was accepted, the change took place. Each one is seen in a different place.
- A starting fact that the provider may never send. The test passes with a made-up value, and the question stays open.
- A lost reply written as a "no". The change may have been made, and a second try can make it twice.
- Button names, field names or addresses in an example about a rule. They belong there only when that interaction is the promise.

Example

A shop says: "Orders from 50.00 ship free."

| Starting facts | Event | Result |
| --- | --- | --- |
| Goods for 55.00, no coupon | The customer checks out | Shipping is free |
| Goods for 55.00, a coupon for 10.00 | The customer checks out | Shipping costs 4.90 |

- The rule: orders from 50.00 ship free, counted after the coupon.
- Agreed by the owner. Before that, both results of the second case sounded right.
- It catches code that looks at the price before the coupon. The limit needs its own example: exactly 50.00 ships free.
- Seen on the bill, and in the stored order that the warehouse reads.
- With the real thing: one order, from the checkout page to the warehouse.
- Not proven: whether customers understand why they pay.
- It changed the design: the part that works out shipping has to be told about the coupon.

Done when
- Every promise has its pair, or a reason why one example is enough.
- You can name a wrong version that each pair catches.
- Every result has someone who agreed to it, and the open ones are on the list of questions.
- What the real thing has to show is written down, and so is what stays unproven.

Then open
- `subjects/rules_that_must_never_break.md` when a promise says "always" or "never", or two can act at once
- `subjects/what_happens_when_it_fails.md` when a reply can get lost or a provider can be down
- `subjects/contracts_between_parts.md` when another part relies on the promise
- `cache/people/behavior_driven.md` when several people each hold a piece of the rule, or the owner names this method
- `cache/construction/which_one_fits_tests_and_object_responsibilities.md` when it isn't clear what to start with: a test, the objects or plain code
- `cache/risk/formal_specification.md` when an "always" needs more than examples
- `cache/language_models/test_a_models_answers.md` when a language model writes the answer, and there is no single right one
