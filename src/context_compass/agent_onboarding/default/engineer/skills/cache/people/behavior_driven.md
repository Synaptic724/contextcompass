# Behavior-driven development (BDD): coding version

Purpose
- Turn agreed cases into checks that notice a missing or a wrong effect (Automation), and say early which facts the system can't know.

Use it when
- The design ticket brings agreed cases, as Given, When and Then or as a table, or says `behavior_driven`.
- The architect asks which facts the live system can supply for a case.
- A check is green, and people report the very thing that it should have caught.
- A rule changed, and old cases go red.

## Don't use it when

- The rule is settled, and one direct test reads the right effect. Leave out the feature file, the runner and the step code. A plain test with the name of the case does the job.
- The case has no agreed result. A check would turn your guess into the rule. Send the question to the architect, and build the cases that are settled.
- The claim is about every order of events, about load or about delivery to a real person. Named cases can't show that. It needs a mechanism and a test of its own.
- The wording or the flow is still being tried out with people. Check it by hand until its meaning is settled.

## What it looks like in code

- **The case,** in the owner's words. It has one form that is kept up, a table or a feature file. Two forms of one agreement drift apart.
- **The driver** builds the start, calls the entrance and reads the effects. In Cucumber, these are the step definitions.
- **The entrance** is the operation that the real channel calls. Behind it, the decision is a function of facts.

The sample is a shop that takes things back. A thing is refunded if the carrier got it within 30 days after delivery, and day 30 counts.

```python
from datetime import date, timedelta
from typing import NamedTuple, Optional

class Label(NamedTuple):
    order: str
    version: int  # goes up with every swap

class Box(NamedTuple):
    parcel: str
    label: Optional[Label]
    handed_over: date

def decide(box: Box, delivered: dict[Label, date], owed: list[Label]) -> str:
    """The rule as a function of the facts. It changes nothing."""
    if box.label is None or box.label not in delivered:
        return "ask the customer"
    if box.label in owed:
        return "already refunded"
    last_day = delivered[box.label] + timedelta(days=30)
    return "refund" if box.handed_over <= last_day else "ask where to send it"

class Returns:
    """The entrance. It applies the rule and records what is owed."""
    def __init__(self, delivered: dict[Label, date]) -> None:
        self._delivered = delivered
        self._owed: list[Label] = []
        self._first: dict[str, tuple[Box, str]] = {}

    def handle(self, box: Box) -> str:
        if box.parcel in self._first:
            seen, result = self._first[box.parcel]
            return result if seen == box else "ask the customer"
        result = decide(box, self._delivered, self._owed)
        if result == "refund" and box.label is not None:
            self._owed.append(box.label)
        self._first[box.parcel] = (box, result)
        return result

    def refunds_owed(self) -> tuple[Label, ...]:
        return tuple(self._owed)
```

The cases put each of these facts into the code: the day of the handover, the version on the label, and the parcel's own number. This is the table that the owner agreed to. In the code below, `AGREED_CASES` holds its text:

```
case,label,handed over,reply,refunds
day 30,current,2027-03-31,refund,1
day 31,current,2027-04-01,ask where to send it,0
old label,before the swap,2027-03-31,ask the customer,0
no label,none,2027-03-31,ask the customer,0
```

The driver reads the table itself, so there is no second list of expected results:

```python
from csv import DictReader

COAT = Label("order 7", version=2)
LABELS = {"current": COAT, "before the swap": Label("order 7", version=1), "none": None}

def check_agreed_cases(table: str, build: type[Returns] = Returns) -> None:
    """Run every row that the owner agreed to, each with its own start."""
    for case in DictReader(table.splitlines()):
        returns = build({COAT: date(2027, 3, 1)})
        box = Box("parcel 1", LABELS[case["label"]], date.fromisoformat(case["handed over"]))
        assert returns.handle(box) == case["reply"], case["case"]
        assert returns.refunds_owed() == (COAT,) * int(case["refunds"]), case["case"]
```

In a real store:

- Claim the message's own identity with a unique key. If its number is only unique within one account at the provider, the account is part of the key.
- Save the whole content, the result and the effect with that claim, in one transaction. A final refusal is saved as well.
- If two attempts compete, the loser rolls back and reads the winner's record. With the same content, and while the sender is still allowed to see it, it returns the first result. Otherwise it gives the general answer, and nothing changes.
- The facts can change between the decision and the save. Save only if the version, the status and the permission are still the ones that you decided on, or lock them while you decide. Every writer of those facts takes part. If somebody else was faster, start again from the current facts.
- A lookup that is down isn't "no link". Try the lookup again before you save a final result.

If the project uses Gherkin:

- The runner matches the text of a step, and ignores Given, When and Then. "Given the coat is refunded" and "Then the coat is refunded" are the same step. Word the setup as an act, such as "the shop refunded the coat". Word the check as something seen, such as "the books show the refund".
- Each row of a Scenario Outline is a scenario of its own. The runner doesn't empty your database in between. Your setup does.
- A case about several records at once needs a data table inside one step, such as two orders under one phone number. As rows of an outline, each run sees only one of them, and the difficulty is gone.
- A Background runs before every scenario. Keep it short, and never undo it halfway through one.
- Each step has one definition, kept where the action belongs. With two that match, the runner can't choose.
- `Rule` needs Gherkin 6 or later. Check the project's runner first.

## Rules

The architect has rules 1 to 10 with the same numbers and the same words. Rules 11 to 14 are about the checks.

1. **A case counts once the owner has agreed to its result. Until then it is a question.**
   - Why: a check turns whatever it expects into the rule.
   - What breaks: your guess becomes policy, and the green suite protects it.
2. **Only the owner changes a case. A red check never does.**
   - Why: the case is the record of what was meant. If it follows the code, nothing is left to hold the code against. The setup and the driver are yours to repair. The facts and the result aren't.
   - What breaks: the expected text changes in the same commit as the code, and nobody decided it.
3. **The two cases of a pair differ in exactly one fact.**
   - Why: with two differences, nobody can say which one did it.
   - What breaks: the code looks at the wrong one, and both cases are green.
4. **Given is what was already true, When is one event, and Then is what somebody can observe.**
   - Why: an event that already contains the result tests nothing.
   - What breaks: the setup does the work, and the check passes without the code.
5. **Then names the effect, where the person who depends on it would look. A reply alone is not the effect.**
   - Why: people rely on the money or the free place, and not on the message.
   - What breaks: the handler answers "refund", and no refund exists.
6. **A refusal is a result. It says what stayed the same and what the person can do next.**
   - Why: somebody who hears nothing believes that it worked.
   - What breaks: a silent refusal. Or a check that reads only "no cancellation was recorded", while something changed the order another way. Read that the order is still open.
7. **What a request is about and whether the sender may ask for it are two checks.**
   - Why: a matching label shows which order it is. It doesn't show who sent it.
   - What breaks: one of the two is missing. You don't notice it as long as both always agree in your tests.
8. **The same message again gets the first result and adds no effect. A new message about something that is already done is a case of its own.**
   - Why: senders repeat when an acknowledgment gets lost.
   - What breaks: two refunds. Or somebody hears "refund" again, for something that was settled long ago.
9. **A fact that decides a case has to reach the decision. What the outside didn't say stays unknown.**
   - Why: a guess in an adapter looks like a fact to everybody behind it.
   - What breaks: the adapter fills in the customer's latest order, and the wrong thing gets refunded.
10. **The general rule stays next to its cases. The cases explain it and don't replace it.**
    - Why: code can pass five cases and break the rule on the sixth.
    - What breaks: a branch for the date in the example, or a rule that holds for one customer only.
11. **The expected result never comes from the code that it checks.**
    - Why: a mistake in the rule would set both sides.
    - What breaks: `assert handle(box) == decide(box, ...)` is green for every mistake in `decide`.
12. **Every case builds its own start.**
    - Why: otherwise the case before it decides the result.
    - What breaks: green in the full run and red alone, or the other way round.
13. **A check counts once it has failed on a believable wrong version.**
    - Why: only then do you know what it notices. A missing step or a service that is down isn't that failure.
    - What breaks: a false green. It passes, and the defect that everybody thinks it catches gets through.
14. **Wait for the effect of this request, and not for any effect.**
    - Why: something else can record an effect while you wait.
    - What breaks: the test finds the refund of another parcel.

## Steps

Before the cases are agreed

1. For each Given, write down how the live system will know it: from which message, field or record. Mark what it can't know.
2. Try it in a controlled exchange with the real provider. A made-up fixture answers nothing here.
3. Look for facts that get lost on the way: a version that nobody stores, or a link that the adapter drops.
4. Tell the architect before the owner agrees to a result. Say what can be known, and what it would take to know more.

Plan

5. Choose the entrance: the operation that the real channel calls.
6. For each Then, name the place where you read the effect.
7. For each case, name a believable wrong version that it has to catch. Mark every fact that your setup makes up.
8. For each claim, choose the smallest check that would notice the mistake. The first table under "Tests that prove it" helps.

Build

9. Write the outer check first. See it fail because the effect is missing.
10. Build the decision as a function of the facts, test first. Name each test as a sentence about what the caller can rely on. If the sentence needs many verbs, the part has several jobs. Look for the guess that hides between them, such as "the newest order".
11. Go back outside. The decision can be right while one effect is still missing.
12. Clean up while everything is green. The expected results stay as they were agreed.

Hand over

13. For each case, say: passed, checked by hand, or not run. Name the build, the entrance and the storage.
14. List the facts that your setup made up. Say what is still open: what the provider really does, delivery, competing writers, whether people understand the answer.

## Tests that prove it

| The claim | The smallest check that would notice the mistake | What it still misses |
| --- | --- | --- |
| The decision is right | The function, with every pair and with the states that nobody mentioned | A wrong fact that comes in from outside |
| The operation applies it | The real entrance. Read the record, what is free now, and the work that waits | A wrong translation in the adapter |
| The adapter keeps the facts | A controlled exchange: with a link, without one, and with a link from somebody who isn't allowed | What the live provider does in another setup |
| The rule survives competition | The real store with two sessions. One reads, the other commits, then the first tries to save. Then the other order | The writers that you didn't think of |
| An outside effect happens once | The part that sends, with the same message twice. Count the effects on the other side | The delivery to the person |
| People understand it | Somebody uses it, and tells you what happened and what they would do next | How many people do |

Check every row of a policy where the decision is. A few checks through the whole route show that the route gets there. Clicking all rows through the same screen adds no evidence.

**Break it once on purpose.** This version says the right words and does nothing. The check has to fail on it, for the reason that you expect:

```python
import pytest

class SaysRefundOnly(Returns):
    """A believable wrong version: the right words, and no refund."""
    def handle(self, box: Box) -> str:
        return "refund"

def test_the_check_notices_a_missing_refund() -> None:
    with pytest.raises(AssertionError, match="day 30"):
        check_agreed_cases(AGREED_CASES, build=SaysRefundOnly)
```

**A limit needs three tests:** one step before it, exactly on it, and one step past it. Only that tells "before" from "up to".

**Repeats need four tests:**

1. The same message again: the first result, and one effect.
2. A new message after it is done: "already done", and no new effect.
3. The same message after the permission ended: the general answer, and the first effect stays.
4. The same identity with other content that would be valid as a new message: the general answer, and nothing changes. Then send that content under a new identity. It has to work. Only that shows that the identity was the reason.

```python
def test_a_repeat_adds_no_refund() -> None:
    returns = Returns({COAT: date(2027, 3, 1)})
    box = Box("parcel 1", COAT, date(2027, 3, 10))
    assert returns.handle(box) == "refund"
    assert returns.handle(box) == "refund"  # the same parcel gets its first result
    assert returns.handle(box._replace(parcel="parcel 2")) == "already refunded"
    assert returns.refunds_owed() == (COAT,)
```

**A general rule over many made-up inputs** finds what the cases leave out, such as "every refund has a current label and a day within the limit". A version that always refuses passes it as well. So keep a case in which the refund is owed.

**Time.** Move a clock that you control, or let the worker take one step. Don't sleep. Check "still waiting" and "done" as two states. If the wait ends without the effect, the check has seen nothing. The worker may still do it. A longer wait makes the check calmer, and a missed deadline stays missed.

**Outside effects.** Know what your stand-in can show:

| Stand-in | What a green check shows | What it can't show |
| --- | --- | --- |
| Always answers "accepted" | Your code goes on after an acceptance | That the right message went to the right person |
| Records every call | Who, what and how often | That anything arrived |
| A receiver that you control, or the provider's test inbox | It arrived there | What the live provider does in another setup |

**A lost answer about money or another outside effect** needs one case for each thing that the provider can say afterward. What is owed stays open until it is settled:

| What the provider says about the first attempt | The next step |
| --- | --- |
| Done, and the reference, the amount and the currency match | Mark it settled. Send nothing |
| It ended for good without an effect, and can't take effect later | It is still owed. Send again as the contract says, for the same debt |
| "No record yet", still running, or no answer | Keep it open and ask again. The first attempt may still be on its way |
| No answer, but the provider promises that the same key and content never act twice within a time window | You may repeat exactly the same request inside that window. After it, only ask |

## What a break looks like

| What you find | Why the check is green anyway | What to do |
| --- | --- | --- |
| The setup starts with the coat already refunded, and the check reads a success flag | The code under test does nothing | Start before the event, and read the recorded refund |
| Then compares only the words of the reply | The words are right, and the effect is missing | Read the effect where the person would look |
| The setup makes two unrelated orders, and not one that was swapped | The hard part of the case is gone | Make one order, and swap it |
| The expected value comes from the same function | Both sides share the mistake | Take it from the agreed table |
| The adapter takes the customer's latest order | The test has only one order | Have two at once |
| The version is checked, and the save uses only the order number | Nothing happens in between in any test | Let a swap commit between the check and the save |
| The due time is right, and the queue drops a job whose time has already passed | The test stops at the calculation | Start late, and read the queue |
| A step has no code, or was skipped | The report counts it as fine | Report it as not run |
| The expected text changed with the code | The case follows the code | Look for the owner's decision. Without one, put the case back |

When a check goes red, find out what failed before you touch the case:

| What you see | What it is | What to do |
| --- | --- | --- |
| A step has no code, or the service can't be reached | Nothing was observed yet | Repair the connection, and run it again |
| It fails only after another case ran | It has no start of its own | Give it its own data |
| The reply is right, and the effect is there twice | The effect isn't protected | Repair the effect. The case stays |
| The facts are right, and the result is wrong | The code breaks the rule | Repair the code. The case stays |
| The case describes last month's rule | A decision may have changed it | Find that decision. Change the case only with it, and keep the old case with its version |
| A button moved, and a rule check broke | The check hangs on the screen | Repair the driver. Keep a screen check only if the button's place is a promise |

## When to push back

- **The system can't know a deciding fact.** Show the recorded exchange with the provider, and the field that isn't there. Say what can be known. The owner then chooses another rule, another provider or a check by hand.
- **A pair is missing.** You can write two versions that people would tell apart, and both pass every agreed case. Show the case that separates them, with both results.
- **Two agreed cases can't both be true.** Show the facts under which they collide.
- **The case fixes a screen, a field or a provider,** and the promise is about something else. Propose the same case in the owner's words.
- **The cases are asked to prove what they can't,** such as every order of two writers. Name the mechanism and the test that would.
- **The piece needs less.** The rule is settled, and a direct test reads the effect. A feature file and its step code would be one more thing to keep in step.

Don't push back with a changed case. Even a better result is the owner's to decide.

## Watch for

- Counting calls to a helper. Do it only when the call itself is the promise, such as one refund request to the payment provider. Otherwise the test ties itself to the inside of the code.
- "Accepted" by a provider, read as "arrived".
- A green check with a made-up link or permission, read as proof that the live route supplies it.
- Data of real people in cases and logs.
- The notation as the goal. A table with a plain driver serves an agreement as well as a feature file.
- A general answer that says too much. Somebody who isn't allowed must not learn that the order exists.

## Done when

- Every agreed case has a check that goes in at the real entrance and reads the effect.
- Each check has failed once on a believable wrong version, for the reason that you expected.
- Every case also passes alone and in another order.
- Every made-up fact that the live system hasn't shown yet is on the list.
- No expected result changed without the owner.

## Then open

- `cache/construction/test_driven.md`: for the decision behind the entrance
- `cache/people/use_case_driven.md`: when the ticket names a case with moves, contests or lost replies
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: to decide what gets tested where
- `subjects/rules_that_must_never_break.md`: when another writer can change a deciding fact before the save
- `cache/failure/idempotency_keys.md`: for repeated messages
- `cache/failure/transactional_outbox.md`: when an effect is sent on after the save
- `cache/objects/adapter.md`: for the part that translates what comes from outside
- `cache/contracts/contract_first.md`: when the exact fields of an interface are the promise
