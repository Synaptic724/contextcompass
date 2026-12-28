# Testing: coding version

Purpose
- Prove each promise with a test that would fail if the code were wrong

**Your role's own testing rules come from your role,** such as the kinds of tests, their folders, the coverage and what gets a stand-in. Go by them. This page helps with what they leave open.

Use it when
- You plan or build a piece, before you write any of its code
- You fix a bug, or change code that has no tests
- You're about to put a stand-in where storage or an outside service goes
- A test passes the first time, needs many stand-ins, or breaks on a harmless change

Don't use it when
- The result isn't decided. A test would turn your guess into a rule. Ask the architect, and go on with the settled cases.
- A model answers: `cache/language_models/test_a_models_answers.md`.
- The rule and the call are already clear. Then skip the small steps, but not the tests. Write the whole rule after the first failure, and keep the examples that could disprove it.

What it looks like in code

The design says: orders from 50.00 ship free, and the coupon comes off first.

```python
from decimal import Decimal


def shipping(goods: Decimal, coupon: Decimal) -> Decimal:
    return Decimal("0.00") if goods - coupon >= Decimal("50.00") else Decimal("4.90")


def test_an_order_from_50_ships_free() -> None:
    assert shipping(Decimal("55.00"), Decimal("0.00")) == Decimal("0.00")


def test_the_coupon_comes_off_first() -> None:
    assert shipping(Decimal("55.00"), Decimal("10.00")) == Decimal("4.90")
```

- The two examples differ in one fact. Their results are typed in from the design.
- Code that forgets the coupon passes the first test and fails the second.
- Both pass with `>` in place of `>=`. Only an example at exactly 50.00 catches that, or a search (`cache/construction/tests_that_make_up_cases.md`).

A stand-in (test double) takes the place of a real part in a test. This one keeps state, which makes it a fake. It refuses what the real stock refuses.

```python
class OutOfStock(Exception):
    pass


class FakeStock:
    def __init__(self, units: int) -> None:
        self._units = units

    def take(self, count: int) -> None:
        if count > self._units:
            raise OutOfStock()
        self._units -= count
```

A contract test is one set of tests for every version of a part, the fake and the real one. Put the refusals in it, with the same exception.

```python
from typing import Callable, Protocol
import pytest


class Stock(Protocol):
    def take(self, count: int) -> None: ...


@pytest.mark.parametrize("make_stock", [FakeStock])  # add the real one, on a test database
def test_refuses_more_than_it_has(make_stock: Callable[[int], Stock]) -> None:
    stock = make_stock(1)
    with pytest.raises(OutOfStock):
        stock.take(2)
    stock.take(1)  # the refusal changed nothing, so the last one can still be sold
```

Rules
- **Write one test first, and see it fail for the right reason.** A test that never failed may not be able to. The right reason: it reached the code, and its assertion shows the wrong result. A missing function is a fine first failure. A setup that can't start shows nothing. When a test passes the first time, make sure that it reaches the code and that a wrong version would fail it.
- **The expected result comes from the design, never from the code.** A result that the code worked out repeats the code's mistake, and the test passes. One exception: a test that records what inherited code does now. That stays an observation until the owner says that it was meant.
- **Only a change in the design changes an expected result.** When an old test fails, first find out which it is: the code broke the promise, the promise changed, or the setup is wrong. Fitting the test to the code hides the break.
- **Show each rule with a pair of examples that differ in one fact.** The ordinary example also passes with a wrong rule. The second one has to catch a wrong version that someone could really build. One example is enough when the rule is simple and settled.
- **Test at the edge of a part, not on its insides.** The edge is where a caller asks for something or sees the result. Check the reply and what changed. Check a message only when sending it, its content, its order or its count is the promise. A test on the insides breaks when nothing is wrong. One exception: a calculation on given facts can have tests of its own.
- **Read the stored result through a fresh connection.** Start from a known state. Code that answers "done" without saving passes a test of the reply alone.
- **A stand-in refuses what the real one refuses.** Otherwise your tests pass on behavior that the real one doesn't have. Run the same tests against both. A stand-in with one prepared answer is different. It only shows what the caller does with that answer.
- **Stand in only for what this system owns.** Put a provider behind an interface in your own terms, and stand in for that. A stand-in for the provider's own client only shows that you call it the way you believe it works.
- **What only the real thing can show is tried with the real thing.** That is two requests at once, limits that the storage keeps, a provider's real answers, the wiring from the real entry, and load. A stand-in only gives back what its builder believed. Keep these tests few.
- **Run the tests on the commit, not on the shared folder.** The folder can hold changes that your commit doesn't, so a pass there can belong to other code. When another change landed first, run them on both together. Two changes can clash without touching the same file.
- **A pass proves only what was run.** Write down what stays open. Examples can disprove an "always" or a "never", but they can't establish it. That also takes a guard that every writer goes through.

Steps
1. Plan: list the examples from the design. Next to each one, write the edge, the stand-ins, and what has to run on the real thing. Send every open result to the architect.
2. Build: when the pieces were never connected, start with one thin path (a walking skeleton): in through the real entry, into the storage, and out where the result is read. Its test may stay red while you build the inside.
3. Build: write the next test, and watch its assertion fail.
4. Build: write the least code that passes. Then add the example that a shortcut gets wrong.
5. Build: clean up, with the same tests passing before and after.
6. Hand over: commit, then test a clean copy (`working/work_in_the_shared_folder.md`).
7. Hand over: write down the commit, what ran, what failed, what was skipped, and what stays open.

Start differently for a bug or inherited code:
- Record what it does now, through the entry that is really used (a characterization test). Ask which of it was meant.
- Write the test with the right result, and see the old code fail it. The ordinary case keeps passing.

Tests that prove it

| What runs | What a pass shows | What stays open |
| --- | --- | --- |
| One rule, called directly | The logic of that rule | Who calls it |
| A part through its edge, with stand-ins | It applies its rules and gives the right replies | Whether the real storage acts like the stand-in |
| A contract test on the fake and the real one | Both keep the listed behavior, refusals included | What isn't listed, and two calls at once |
| The real storage or provider | Its limits, its errors, two requests at once | The wiring, and other writers of the same data |
| The outer layer, with a stub inside | The exact message that clients send becomes the right call, and each result the right reply | Everything inside |
| The whole system from its real entry | The main paths are connected | Most branches, and a provider's real answers |

What a break looks like
- A test breaks, and nothing changed for the caller. It checks the insides.
- All tests pass, and the real storage refuses. The fake is too kind.
- Two customers both get a "yes" for the last item. The check and the change aren't under one guard.
- The run is green, but the test that matters was skipped. Or it stopped before its assertion. Neither is an answer.
- A test passes and fails on the same commit. Find out why. Running it until it passes hides the problem.
- A caller asks which version it got. The two don't keep the same promise.

When to push back
- Two cases need different results, and the call in the design can't tell them apart. Show both.
- The promise shows nowhere from outside. Show the wrong version that passes every test.
- The real storage or provider doesn't do what the design counts on. Show the test that ran on it.
- The design fixes an inside that no caller relies on. Show the harmless change that it forbids.

Watch for
- Two requests at once, tested by luck. One often finishes before the other looks. Stop the code between its check and its write, and let a second writer try. Only one of them may get through. Compare both replies with what was stored, because one stored row can hide two "yes" replies.
- A lost reply read as a "no". Test a stop before the change and a stop after it. "No result yet" stays open while the first request can still act.
- A fake that hands back the object it keeps. A test can change it without saving, and still pass. Store and return copies.
- A number without its unit. A weight of 500 passes as grams and as pounds. Check it where it's shown.
- A free choice turned into a promise. The test at the edge demands one result where the design accepts two.
- Many stand-ins for one test. Look at how the parts are cut before you add another one.
- A suite so slow that nobody runs it. Measure the wait for a machine apart from the tests. Move what tests a rule below the web and the database. Keep the slow ones for what only the real thing can show. They run later, on the same commit, and still have to pass.

Done when
- You saw each new test fail, or you know the wrong version that it catches.
- Each fake passes the same tests as the real one.
- The tests ran on the commit, and the hand-over says what stays open.

Then open
- `subjects/rules_that_must_never_break.md` when two can act at once
- `subjects/what_happens_when_it_fails.md` when a reply can get lost
- `subjects/contracts_between_parts.md` when other parts rely on what you change
- `subjects/changing_what_exists.md` when the code has no tests or no design
- `cache/construction/test_driven.md` when tests should also shape the design
- `cache/practices/ci_cd.md` when a pass on your commit breaks after it joins the others
- `cache/screens/usable_by_everybody.md` when the piece has a screen
