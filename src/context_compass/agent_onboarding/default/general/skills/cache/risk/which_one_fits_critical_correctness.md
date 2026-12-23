# Which one fits: How much evidence is enough when correctness is critical?

Purpose
- Choose the evidence that answers the open doubt about a rule that must not break, and stop when more of it can't change the decision.

Use it when
- A rule must never break, and somebody has to say whether the evidence is good enough to build or to release
- Several writers, retries or late replies can touch the same data
- People argue about "more tests" against "a model" or "a proof"
- A new writer, a new outside service or a split write touches a guarantee that was settled before
- A deadline is close, and one question about an important rule is still open

The options
- **One guard and a short argument (the plain way).** One mechanism that every writer uses makes the bad result impossible. A few sentences say why, and a few tests attack the premises at the real boundary.
- **Test-driven and behavior-driven design.** Examples settle with the right people what the correct result is. Failing tests shape the code that produces it, and keep it true through later changes.
- **Formal specification.** A precise model holds the states, the steps and the rule. A checker searches every order in a small finite model, or a proof covers every size under named premises.
- **Risk-driven design.** Rank the concrete ways to fail, and pick what can settle each one. That can be one of the options above, or a question to a provider, a restore exercise or a load test.

Ask first
- How bad a failure would be tells you how strong the evidence has to be. It doesn't tell you which kind fits. The questions in the table do.
- If a contract or a regulator demands a certain kind of evidence, that comes before any preference.
- If the project's settings allow only certain methods, choose among those. When none of them can answer the doubt, say so once, name the promise at risk, and let the owner decide.
- Write the rule so that two different designs could be judged against it. "Two people never have the same seat" works. "A request locks the seat" describes one design.
- Add who has to hold the thing. "At most one holder" stays true when a late message replaces the right holder with the wrong one.

| Question | If the answer is | It points to |
| --- | --- | --- |
| What must be impossible, and what does it cost if it happens once? | "Two people never have the same seat" | A rule of its own. List everything that writes that data, then ask the next questions |
| | "After a change, the message shows the right price" | A question about meaning and output: behavior-driven examples, then tests on the real route |
| Do the right people agree on the result in the edge cases? | No | Behavior-driven examples first. No test and no proof settles an open policy |
| Can two parties decide before they see each other's effect? | No. Every change is decided on current facts, inside one commit | One guard and a short argument. Attack it with competing requests, a failure before the commit and a list of all writers |
| | Yes. The write is split, or an old attempt can still finish | Formal specification of the possible orders. First look for a narrower design that removes the problem |
| When a reply is lost, who can tell whether it really happened? | The receiver keeps a result for exactly that request | Tests at the real receiver, with a repeat and a late reply |
| | Nobody. There is only a local "sent" | Risk-driven design: ask the provider first what it can tell you. A model of a guess about the provider can approve the wrong design |
| Must it happen "eventually", or by a certain time? | Eventually, as long as a named job and a provider keep running | Formal specification of the progress, kept apart from the "never" rule |
| | By a certain time | Agree on the clock, on where you measure and on what a miss means. Then measure the real path. A model without time can't answer it |
| Does the claim have to hold for every size? | Yes | A proof with its premises written down. A finite check only covers the sizes that it searched |
| Does a new partner, service or role get to see data or to make decisions? | Yes | Threat modeling. A model of the orders doesn't show who can see what |
| What would change the decision, who may accept what remains, and which fallback is still possible? | One more check can tell a safe design from an unsafe one while the fallback is still there | Exactly that check, and nothing beside it |
| | A violation has been seen, or nobody can support a premise | A narrower design that is already verified and still keeps the promise. If there is none, hold that part. A deadline is not evidence |

Where each one works best

| Option | Best when | Not when |
| --- | --- | --- |
| One guard and a short argument | The starting data is valid, every writer goes through the guard, and it decides on current facts until the commit | Somebody goes around it: an import, a script, an admin screen, a second process with its own lock. Or it checks one existing row, and the danger is two new rows that overlap |
| Test-driven and behavior-driven design | The right result or the interface is still unclear, or you have to see the real route, the stored state and the outside effect | The danger is an order of events that nobody staged. A retry after the first call has finished can't rule out two accepted writes, and neither can a stand-in that answers at once. More examples of the same happy path leave the gap open |
| Formal specification | Steps that are each allowed can add up to the forbidden result: several writers, partial failure, effects that arrive late | The model leaves out a writer, or treats the disputed read and write as one step. Or one guard already settles the rule, and the model would only repeat its premise |
| Risk-driven design | Several ways to fail compete for little time, or one unknown fact decides whether the design is possible at all | One known rule needs one direct check. And a low estimate never excuses a violation that somebody has seen |

What each one costs

| | One guard and a short argument | Test-driven and behavior-driven design | Formal specification | Risk-driven design |
| --- | --- | --- | --- | --- |
| **To start** | Least: one rule and a few checks | Little: familiar tools. Examples need the people who know the work | Time and skill. A narrow model keeps it small. A deep proof is a much larger commitment | Some investigation up front |
| **To keep** | Cheap, because one rule is easy to see. A new writer can break it without anybody noticing | Stable test data takes work. Tests that assert internals make refactoring costly | It has to change with the design. A stale model approves a design that the code has left | A list of risks that leads to no decision is only work |
| **Speed and load** | Can make unrelated work wait. Measure it on the real path | Realistic, measured tests show waiting. Fast unit tests don't | Says nothing about measured speed or capacity | Can pick a load test or a recovery test |
| **Growth** | The argument stays short while the guard gets slow, or stops covering everything | Many examples can still miss a rare order | States multiply with each independent party. Smaller models or a proof help | Open it again when growth adds writers or ways to fail |
| **Security and privacy** | One boundary is easy to check. A new consumer or an admin tool can go around it | Examples can check refused actions and the real response | Checks the access rules that are in the model. An overlooked data flow stays outside | Picks threat modeling when a trust boundary changes |
| **What stays open** | Everything that goes around the guard | Every input and order that nobody ran | Whether the code follows the model, larger sizes, and whatever was left out | The risks that nobody saw |
| **Time to deliver** | Fast if the guard can be built in. A missed writer turns it into rework | Fast for small changes. An open business question or an uncontrolled environment slows it down | Can reject a design before code depends on it. A model that is too large eats that time | Can lead to an earlier, smaller and safe release |

What combines, and what clashes
- **Examples, then a model.** The examples settle what the words mean. The model then looks at every order around them.
- **A model, then tests.** The bad order that a checker returns becomes a failing test. Keep that test. A clean model doesn't replace it, because the model says nothing about the code.
- **Risk-driven design with any of them.** It decides whether the extra work can still change a decision.
- **One guard against a small model check.** These two compete. If the argument shows why every write keeps the rule, and tests attack its premises, a search adds little. Before you compare them, give both the same writers, the same data and the same rule.
- **No swapping.** One kind of evidence can't supply the missing premise of another. A proof that rests on "the provider recognizes a repeat" needs the provider's word, not a longer proof.
- **A clash over time.** A failing unit test asks for attention just when the one chance comes up to find out whether the provider makes the design possible. Take the chance first, and go back to the test later.
- **A clash over effort.** A full model of a plain update that can only run in one order takes time and makes nothing safer.

What would change the answer
- **From the guard to a model:** new writers, split commits, retries or late effects make "one decision at a time" false, or expensive to show.
- **From a model to the guard:** a simpler design sends every writer through one mechanism. Check that the bad order really can't happen there, and drop the model.
- **From a finite check to a proof:** the claim has to cover more than the sizes that were checked.
- **From examples to a model:** the tests pass, but other orders would still fit both a right and a wrong result.
- **From a model to tests and measurements:** the model is clean, but the installed route, the configuration or the provider can break a premise. Or the promise is about time.
- **From any of them back to examples:** the result depends on a policy that nobody has settled.
- **Stop** when another check can't separate the designs that are left, or when the evidence supports the design and the right person accepts what remains. Write down which premise, new writer or new exposure would open the question again.

Then open
- `subjects/rules_that_must_never_break.md`: for the plain way, one guard and its argument
- `cache/risk/formal_specification.md`: when the order of events is the danger, or the claim has to cover every size
- `cache/construction/test_driven.md`: when the result is agreed, and the interface or the mechanism is open
- `cache/people/behavior_driven.md`: when people don't agree yet on the right result
- `cache/risk/risk_driven.md`: when several risks compete, or one outside fact decides
- `cache/risk/threat_modelling.md`: when the doubt is who can see, change or trigger something
