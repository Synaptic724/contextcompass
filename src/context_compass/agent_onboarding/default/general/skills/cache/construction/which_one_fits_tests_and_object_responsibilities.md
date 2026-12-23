# Which one fits: Should tests lead the design, or should the team design the objects first?

Purpose
- Choose what to settle first in a piece of work: the call, the owner of a decision, the life of a thing, or nothing at all.

Use it when
- A piece is about to start, and it's open whether a failing test or a sketch comes first.
- The architect and the developer disagree about how much to settle before there is code.
- A caller can't tell two outcomes apart, nobody owns a decision, or an old message arrives after a change.

The options
- **Direct operation with focused checks** (the plain way). Write one operation, a short decision table, and checks of the real outcome.
- **Test-driven development (TDD).** A small failing example from the caller's side shapes the next bit of interface and code. Make it pass. Then refactor: improve the inside while the outcome stays the same.
- **Responsibility-driven design (RDD).** Decide what each object has to know, do and decide, and whom it asks for help. Act the scenarios out with cards before any caller depends on them.
- **Focused object-oriented analysis and design (OOAD).** Start from the goals and the things in the business. Sketch what keeps its identity, which changes are legal, and in which order they can happen. Draw only the views that a decision needs.

These are first moves, not camps. One piece can use two of them after each other. Start with the doubt that costs the most to get wrong and that you can settle now.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Which two outcomes should make the caller do different things? | We can name both, and want to try what the call gives back | TDD. Start with the smallest pair of examples that rules out a wrong interface |
| | We don't agree which outcome is right | The owner, or whoever sets the rule. Work through a scenario together. Don't let a test settle it |
| Who has the facts to decide? Who can explain the result when the first caller is gone? | One operation and one record, and every caller can reach them | The direct operation |
| | Each part knows a piece, and none of them can settle it | RDD |
| What stays the same thing when it moves, is canceled or gets a late reply? | It stays the same, but its details change, and old messages must keep their meaning | OOAD for the identity and the life cycle. Then test both orders of events |
| | One stable record, and nothing refers to an earlier version | The direct operation, or TDD |
| Can two processes claim the same thing at once, even with separate records? | Yes, and granting both does harm | None of them yet. Settle the shared write first, and test it on the real storage |
| | No. It is a calculation on given facts | A local test. A model of objects has little to do here |
| What does the caller need when the result is valid and the reply is lost? | Someone has to find the request again, after a restart or for another caller | Work out the whole inquiry, from end to end. RDD gives it an owner, OOAD keeps the identity, TDD shows whether the call carries enough |
| How fast is a meaningful check, and what does it see? | Fast, under control, and it sees a real or independent result | TDD |
| | A slow remote check, or a mock that repeats the request | Build the smallest route to a real observation first |

Where each one works best

| Option | Works best when | First move | Not when |
| --- | --- | --- | --- |
| Direct operation | There is one entry point and one stable rule, and everybody agrees on the checks that would show a mistake | Write the decision table with the two examples that a test-first developer would pick | It collects several rules, and other routes copy them. Or a new caller can only be tried by building the whole path |
| TDD | The need is agreed, the interface isn't, and another try is cheap. A failing test can tell the rival designs apart | Write one example that tries the interface. Add a near one that a tempting shortcut gets wrong. If it's unclear how the caller gets there, build a thin path from end to end early | The outcome isn't agreed. The interface is already clear. Or the risk sits where a fast test can't see it: storage, a provider, two writers |
| RDD | Several objects could own a decision, and each sees only some of the facts. A timeout, a handoff or a callback could leave work with nobody | Act out a hard case. Each object may use only what is on its card or what another one told it. Every "it would just look that up" is a gap | Everybody has the facts, and the duties are settled. One well-placed function does it |
| Focused OOAD | The hard part is what stays the same thing across changes, and several operations depend on that | Sketch the identity, the legal changes, and the messages that can arrive in another order. The sketch gives you the first test | It is one simple update. Or the views don't decide anything |

Settle something else first in these three situations:
- **A hard requirement spans processes, stores or providers,** and a failure does real harm. Settle what must hold, which boundary enforces it, and what the provider can prove. Try the riskiest point in a small experiment.
- **The code exists, and its tests are slow or unreliable.** Find one observation that you can trust. Write a characterization test, which records what the code does now. Then decide which of that is required.
- **Other teams already call it, and release on their own.** Agree which behavior and which versions they rely on.

One shop, four first moves:
- *Change a customer's favorite store.* One record, one rule. Write the operation, read the record back, and check that a refused change changed nothing. That is the direct operation.
- *The checkout only gets "failed".* It can't tell "sold out" from "no answer". Let a failing example from the checkout shape the call, with an answer of its own for "not known yet". That is TDD.
- *The web shop, the tills and a marketplace all sell the last item.* Each one knows a part. Act it out to find who decides. That is RDD. The shared write still has to be settled, because cards can't show that two processes see the same stock.
- *A customer confirms a delivery from an old message, after the date was changed.* The order stays the same order. The date needs a revision, and a confirmation counts for one revision only. That is OOAD. Then test both orders of events.

What each one costs

| | Direct operation | TDD | RDD | Focused OOAD |
| --- | --- | --- | --- | --- |
| To start | Little | Small cycles take time. Good fixtures pay back when the behavior keeps changing | Cards are cheap to change. The people who can settle ownership have to take part | A few views. Modeling every object and message is a burden to everybody |
| To change later | Easy to read. Its rule spreads to new routes if nobody keeps it together | Safe when the tests state what the caller gets. Tests on private calls freeze the inside | One rule, one place. Long chains of delegation hide a short path | Shows what stays the same. Outdated views contradict each other |
| What it can't show | Why a large operation failed | A real effect, when a stand-in gives the answer | Anything that happens at runtime | A writer or a check that is missing from all the views |
| Two writers at once | A short guarded write can be enough | Only a test with real competing writers shows it | Names who has to coordinate. The write still has to be built | Shows where the writers meet. A boundary that is too wide makes everything wait |
| Private data | Few paths to check. Helpers and scripts need the same rules | Can test the refusals. Every entry has to be tried | Shows who doesn't need a detail | Makes the legal changes easy to review |
| To deliver | Fast while the task is really narrow | Early feedback on choices that can be undone. Slow or brittle tests stop it | Finds a missing owner early. Stop when the disputed duty is settled | Avoids an identity or a contract that needs a migration later. Draw only until the decision is clear |

None of them makes the result fast, scalable or secure by itself. That depends on the implementation, so measure it there.

What combines, and what clashes
- **All three together.** OOAD separates the lasting thing from its current details. RDD says who may change it and who reports on it. TDD tries the operation as a caller. Use only what changes a decision.
- **In this team.** Identity, ownership and the shared write belong in the design, so settle them with the architect. Leave the rest of the interface open for the developer's tests.
- **The same answer twice.** A short rehearsal and a test from the caller's side can lead to the same interface. When one of them has shown the missing role, don't repeat it with the other.
- **RDD and OOAD overlap.** Both hand out responsibilities. RDD is strict about what each object can know. OOAD adds the life cycle. Keep one shared record.
- **Clash: a design agreed down to the method calls.** It leaves nothing for the tests to teach. A test that fixes the order of private calls does the same harm from the other side. Fix the outcomes, and leave the inside open.
- **Except when the message is the promise.** The reference and the amount that go to a payment provider have to be checked as a message too.
- **A mock and a read show different things.** A mock shows that the right message went out. Only a read of the real record shows that it took effect. Don't use the answer of the write as its own proof.
- **A test for something that lasts needs known facts:** its identity, its scope and how it's stored. Get them from a sketch, an agreement or an existing contract first.
- **Two categories of the config.** TDD is under `construction`. RDD and OOAD are under `domain`. A lock on one says nothing about the other.

What would change the answer
- **From TDD to a sketch.** To write the expected result, you have to guess which identity or which provider effect counts. Settle that first.
- **From RDD to a direct operation or TDD.** Everybody who has the facts can already answer through one checked operation.
- **From a direct operation to RDD.** A new route brings a duty that nobody can do reliably. Or two parts make the same decision from incomplete facts.
- **From a small sketch to focused OOAD.** Two records that look the same now lead to different actions.
- **From detailed OOAD to a sketch and tests.** The life cycle, the caller and the shared write are agreed. Drop the detail that no open decision needs.
- **From any of them to the mechanism.** The tests pass, and the stored data still conflicts. Then the check or the commit boundary is wrong. Fix that before you add tests or rename classes.

Hold the promise fixed when you weigh them. A cheaper way that loses an outcome or lets two writers collide isn't cheaper.

Then open
- `subjects/testing.md` (architect, developer): the plain way, with checks of the real outcome.
- `cache/construction/test_driven.md`: tests lead.
- `cache/construction/pattern_language.md`: the other method under `construction`. It's for many decisions that hang on each other, where one choice creates the next problem.
- `cache/domain/responsibility_driven.md`: the owner of a decision or a duty is open.
- `cache/domain/object_oriented.md`: the identity, the life cycle or the order of events is open.
- `subjects/rules_that_must_never_break.md` (architect, developer): two writers can claim the same thing.
- `subjects/changing_what_exists.md` (architect, developer): the code is already there.
