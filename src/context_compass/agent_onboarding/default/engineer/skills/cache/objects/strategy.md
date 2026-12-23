# Strategy: coding version

Purpose
- Swap the algorithm behind a decision, while the decision keeps its meaning for every caller.

Use it when
- Two or more live rules calculate the answer differently, from the same inputs and with the same meaning of the result.
- The same switch on a mode is copied into several callers.
- One of the rules needs tests of its own, or a setup of its own that has to be checked.

## Don't use it when
- Only values differ. Use one calculation and a table of values.
- One rule applies. Use one named function. It can still serve as a strategy later.
- The rules are few, one team changes them together, and one well-named place chooses. A plain conditional there is easy to follow.

## What it looks like in code
- The **context** does the job and calls one algorithm. The **strategies** are the algorithms. The setup chooses one.
- A function that is passed in is a complete strategy. Use an object when a rule has settings or helpers of its own, or has to explain its choice.
- A table that maps a name to a function selects strategies. A table that maps a name to a number is data.

A parcel service ranks the delivery offers that meet the deadline.

```python
from collections.abc import Callable
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Offer:
    carrier: str
    cents: int
    hours: int


Ranking = Callable[[tuple[Offer, ...]], Offer]


def cheapest(in_time: tuple[Offer, ...]) -> Offer:
    return min(in_time, key=lambda offer: (offer.cents, offer.hours, offer.carrier))


def fastest(in_time: tuple[Offer, ...]) -> Offer:
    return min(in_time, key=lambda offer: (offer.hours, offer.cents, offer.carrier))


class Shipping:
    """The context. The deadline holds for every ranking."""

    def __init__(self, rank: Ranking) -> None:
        self._rank = rank

    def choose(self, offers: tuple[Offer, ...], deadline_hours: int) -> Optional[Offer]:
        in_time = tuple(offer for offer in offers if offer.hours <= deadline_hours)
        if not in_time:
            return None
        choice = self._rank(in_time)
        if choice not in in_time:
            raise ValueError("The ranking returned an offer that isn't allowed")
        return choice
```

One place turns the setting into a strategy:

```python
RANKINGS: dict[str, Ranking] = {"cheapest": cheapest, "fastest": fastest}


def shipping_for(setting: str) -> Shipping:
    if setting not in RANKINGS:
        raise ValueError(f"Unknown ranking: {setting}")
    return Shipping(RANKINGS[setting])
```

## Rules
1. **Every strategy keeps the same contract.** The same signature isn't enough. Write down the units, the tie-break, what a missing fact means and what "no result" means. Two functions with the same arguments can still read hours as days, or break ties by the order of the input.
2. **What must hold for every strategy is checked outside of it.** The context picks the allowed candidates, and checks that the result is one of them. Otherwise every new strategy has to remember the rule, and the one that forgets breaks it.
3. **A strategy proposes. It doesn't save, send or reserve.** The facts can change between the choice and the write, and the write checks them again.
4. **A strategy gets only the facts that it needs.** With access to the store or to a provider, it is one more path to review, and plain values can no longer test it.
5. **The strategy is chosen in one place, and an unknown setting is refused.** Choose where the facts that decide it are known, such as the region or the date. A silent default runs a rule that nobody chose.
6. **Switching to another strategy after a failure is a change of policy, and the owner decides it.** Taking the next ranking because the first one has failed changes who gets served.
7. **Keep the rule and its inputs with a decision that someone may question later.** Without them, nobody can explain an old result after the policy has changed.
8. **A shared strategy holds no changing state.** Otherwise one request influences the next.

## Steps
1. **Plan:** show one realistic input on which the rules give different valid answers. If there is none, you don't have two strategies.
2. **Plan:** put the calculations side by side. If the steps are the same and only numbers differ, plan a table.
3. **Plan:** write the contract: inputs, units, ties, missing facts, no result.
4. **Build:** the check in the context first, then the strategies as functions, then the place that chooses.
5. **Hand over:** tell the design engineer which rules are live, who chooses and when, the contract, and where the choice is recorded.

## Tests that prove it
- The input on which the rules differ, through the real setup, once for each setting. An input on which they agree hides a wrong connection.
- The same contract tests for every strategy: a tie in both input orders, one candidate, a missing fact.
- No allowed candidate: no result, under every strategy.
- A strategy that returns a forbidden candidate is refused. So is an unknown setting.
- For a table: every row in use, and a category that isn't in it.

```python
def test_each_setting_runs_its_own_rule() -> None:
    post, courier, ship = Offer("Post", 400, 48), Offer("Courier", 900, 20), Offer("Ship", 100, 200)
    assert shipping_for("cheapest").choose((ship, courier, post), 72) == post
    assert shipping_for("fastest").choose((ship, courier, post), 72) == courier
    assert shipping_for("fastest").choose((ship,), 72) is None


def test_a_tie_does_not_depend_on_the_input_order() -> None:
    first, second = Offer("Alfa", 400, 48), Offer("Beta", 400, 48)
    for offers in ((first, second), (second, first)):
        assert shipping_for("cheapest").choose(offers, 72) == first
```

## What a break looks like
- The same `if mode == ...` in a second file.
- A strategy that filters the candidates by a rule of its own.
- An argument that only one strategy understands, and that callers have to know about.
- An `else` that picks a default rule.
- Tests that pass a strategy in by hand, and none that goes through the setup.

## When to push back
- The design asks for strategy classes, and functions do. Proof: both rules as functions with the same signature. Neither has settings or helpers, or has to explain its choice. Offer the functions.
- The rules differ only in values. Proof: the two formulas side by side. Offer one function and a table.
- Only one rule is live, and no second one is agreed. Proof: the settings in use. Offer one function.
- The rules need different facts, or allow different candidates. Proof: the input that only one of them has. They aren't interchangeable yet. Ask for one contract, or for a result that says "fact missing".

## Watch for
- Look-alikes. Strategy picks how a known job is done. Chain of Responsibility looks for who does it. State changes the answer as the object itself moves on. Template Method keeps the sequence in a base class, and subclasses fill in the steps.
- One rule that is left over. Send the callers to a direct function, and change the setting before you remove the others. Keep what explains the decisions that the old rules made.

## Done when
- The contract is written down, and every strategy passes the same tests.
- A test through the real setup shows that each setting runs its own rule.
- No strategy writes, sends or filters.
- One place chooses, and it refuses what it doesn't know.

## Then open
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: a function or a table might be enough.
- `cache/data/functional.md`: the rule has to give the same answer again from recorded facts.
- `cache/objects/bridge.md`: two things vary, each on its own, and the classes come in pairs.
- `cache/objects/chain_of_responsibility.md`: nobody can tell beforehand which rule a request belongs to.
- `cache/objects/state.md`: the answer depends on what has happened to the object.
- `cache/objects/template_method.md`: a framework expects subclasses.
