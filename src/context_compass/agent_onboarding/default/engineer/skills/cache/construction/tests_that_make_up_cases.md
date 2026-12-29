# Tests that make up their own cases: coding version

Purpose
- Write down a rule that holds for every input, and let a program look for the input that breaks it (property-based testing).

Use it when
- "It worked with all our examples", and a customer's order broke it
- You replace a calculation with a faster one, and both have to give the same answer
- Something gets written out and read back, such as an export, a file or a message
- You're about to type the twentieth example for one rule
- An interface has a description, and nobody knows whether it keeps to it

## Don't use it when
- You can't say the rule without writing the calculation a second time. Type in a few results from the design (`agent_onboarding/default/engineer/skills/testing_discipline.md`).
- Three examples settle it, such as a table of fees.
- The question is two requests at the same moment (`subjects/rules_that_must_never_break.md`), how a page looks, or speed.
- A case needs a real supplier, or takes seconds. A hundred of them are too many for every change.

## What it looks like in code
Delivery windows that overlap or touch get joined. This runs without a library:

```python
import os
import random
from typing import List, Set, Tuple

Window = Tuple[int, int]  # from and until, in minutes. "Until" isn't part of it
SEED = int(os.environ.get("CASES_SEED", "1"))  # the run at night sets a new one
KEPT: List[List[Window]] = [[(0, 6), (1, 2)]]  # found once: a window inside another one


def join(windows: List[Window]) -> List[Window]:
    """The code under test."""
    joined: List[Window] = []
    for start, end in sorted(windows):
        if joined and start <= joined[-1][1]:
            joined[-1] = (joined[-1][0], max(joined[-1][1], end))
        else:
            joined.append((start, end))
    return joined


def minutes(windows: List[Window]) -> Set[int]:
    """The slow way that is plainly right: list every minute."""
    return {minute for start, end in windows for minute in range(start, end)}


def made_up(rng: random.Random) -> List[Window]:
    """Half of the cases sit close together, so that windows meet. The others use the whole day."""
    latest = rng.choice([12, 1433])
    starts = [rng.randint(0, latest) for _ in range(rng.randint(0, 5))]
    return [(start, start + rng.randint(1, 6)) for start in starts]


def test_joining_keeps_every_minute() -> None:
    rng = random.Random(SEED)
    cases = KEPT + [made_up(rng) for _ in range(300)]
    for case in cases:
        joined = join(case)
        assert minutes(joined) == minutes(case), f"seed {SEED}: {case}"
        assert all(a[1] < b[0] for a, b in zip(joined, joined[1:])), f"seed {SEED}: {case}"
    assert sum(len(join(case)) < len(case) for case in cases) > 30, "the windows hardly ever meet"
```

With Hypothesis (Python 3.11 or newer), the tool makes up the cases, and cuts a failing one down to the smallest that still fails. fast-check does the same for JavaScript:

```python
from hypothesis import example, given, strategies as st

pairs = st.tuples(st.integers(0, 1433), st.integers(1, 6))


@given(st.lists(pairs.map(lambda pair: (pair[0], pair[0] + pair[1])), max_size=5))
@example([(0, 6), (1, 2)])  # found once, and kept
def test_joining_keeps_every_minute(case: list[tuple[int, int]]) -> None:
    joined = join(case)
    assert minutes(joined) == minutes(case)
    assert all(a[1] < b[0] for a, b in zip(joined, joined[1:]))
```

**Which rule to look for.** When you have a second way to the answer, take the first one. In one comparison with planted faults, it needed 6 cases on average, and the third one 56:

| Rule | Example | What it misses |
| --- | --- | --- |
| **The new way against the old one,** or against a slow one that is plainly right (a model) | `join` against the list of minutes. The answer with the cache against the one without it | What both get wrong |
| **There and back again** | Write an order to a file, and read it. It's the same order | A fault that both halves share. Code that does nothing passes too, so look at what was written as well |
| **What a change of the input does** (metamorphic) | The order of the lines doesn't change the total. One more item never makes the parcel lighter | A lot, when it's alone. Take several |
| **What never changes** (an invariant) | No stock below zero. The parts add up to the bill | The most. An empty answer often passes. Put a stronger rule beside it |
| **It gives an answer or a refusal, and never crashes** | Any text in the search field | Whether the answer is right. Good for anything that comes from outside |

**When only an order of steps breaks it,** the program makes up the steps too: add, cancel, pay, in any order. It does each step on the real thing and on a simple model, such as a dictionary, and compares the two after every step. A step that isn't allowed right now is left out, or has to be refused by both. Hypothesis has this as `RuleBasedStateMachine`, with up to 50 steps in each case. So keep the store small and quick.

**An interface against its description** (OpenAPI, GraphQL): a tool reads the description, makes up requests, allowed and forbidden ones, and compares every answer with it. Schemathesis does that. RESTler and EvoMaster do similar work.
- **Only in a place that you can throw away** (`cache/practices/a_place_to_try_it.md`). It creates, changes and deletes. As of December 2026, Schemathesis also sends DELETE to paths that are described only for reading, and switching off that check only hides the result. Look up how to stop the requests themselves.
- **Look how many requests got through.** A run in which nearly every answer is "not signed in" or "not found" can still end green.
- A description that was made from the code shows only that the two agree. It can't show that either is what was agreed on.

## Rules
1. **The rule comes from the design, and you write it down before you open the code.**
   - Why: a rule that was read off the code repeats its fault. On 25 programs that agents had built, rules from the description and rules from the code each found many faults that the others missed. The first kind found mostly wrong states and sums, and the second mostly bad input that nobody had caught. So start with the design, and add the second kind afterward.
   - What breaks: two parts disagree, and the repair changes the right one.
2. **A broken rule is a question, and not yet a fault.**
   - Why: the rule or the made-up input can be wrong too. When an agent searched 100 well-known packages this way, people checked 50 of its better reports. A bit more than half were real faults.
   - Do: compare it with the design. When the design doesn't say, ask the architect. Don't narrow the input until the test passes.
3. **Allow every input for which the rule holds, and let values meet.**
   - Why: each limit can shut out the case that matters. But two random values from a wide range hardly ever meet. With all windows spread over the day, about six of ten runs with 100 cases missed a `<` in place of `<=`. With half of the cases close together, none did. Hypothesis lets values meet by itself. A plain random generator doesn't.
4. **Count the cases that reached the point.**
   - Why: a test that returns early for a case that doesn't suit counts it as passed.
   - Do: build suitable cases, or throw the others away so that they don't count (`assume` in Hypothesis). Demand a least number at the end, as the sample does.
5. **Every case starts clean.** Make its state inside the test.
   - Why: a pytest fixture runs once for the whole test, and not for each case. So the second case finds the rows of the first.
6. **A case that was found stays in the test.** Write it in as an example, with a word on what it was.
   - Why: the tool's own memory is only a cache. It can be gone after an update, and on a server for checks there is none.
7. **The checks for a change try the same cases every time. A run at night looks for new ones.**
   - Why: a new find that is older than the change stops somebody who didn't cause it. Hypothesis fixes its cases on a server by itself. So without a second run, nobody looks for new ones.
   - Do: at night take a new seed and many more cases, set a limit on the time, and print the seed. In Hypothesis, turn `derandomize` off for that run. On a server it's on, and then a seed from the command line changes nothing. A find becomes a ticket.

**How many?** 100 cases are the usual default, and mostly enough for the checks. In 40 projects, three of four planted faults that such tests found showed within the first 20 cases. Thousands belong in the night.

## Steps
1. **Plan.** Copy the rule from the design onto the ticket, word for word, with the inputs for which it holds. When there is none, ask the architect.
2. **Build.** Write the test. Plant two faults that somebody could really make, and see it find both.
3. When it finds a case of its own, keep the case, and take the rule back to the design (rule 2). Then repair the code.
4. **Hand over.** Name the rule, the number of cases, the inputs that you left out, and the run at night.

## Tests that prove it
- Break the code on purpose: `<` for `<=`, or leave out the `max`. The test finds it with its usual number of cases.
- Let it show you twenty of its cases. Could they come from a real day?

## What a break looks like
- The test works out the expected value with the same formula as the code.
- The `try` in the test also swallows the failure.
- The warnings of the tool are switched off, such as "too many cases thrown away".
- After a find, the input got narrower, and the code stayed as it was.

## When to push back
- **The rule in the design isn't true.** Show the smallest case that breaks it, and both answers.
- **The design has examples and no rule.** Show two inputs that the examples don't decide.

## Watch for
- The smallest case can look harmless, because the tool goes to the edge of the rule. An error of 0.51 where 0.5 is allowed can be the small end of an error without a limit. Try a big input by hand.
- One fault can hide another. Run it again after the repair.
- Special values such as "not a number", or an empty text. Say in the rule whether they may come.

## Done when
- The rule stands in the design's words, and each wrong version that you planted was found.
- Enough cases reached the point, and the test says so itself.
- Every case that was found is in the test, and a run at night looks for more.

## Then open
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: for the examples that stay beside the rule.
- `cache/risk/formal_specification.md`: when every order of steps has to be searched, and not only some.
- `cache/concurrency/test_threaded_code.md`: when threads are part of the question.
- `cache/contracts/api_design.md`: when the description of the interface is wrong.
