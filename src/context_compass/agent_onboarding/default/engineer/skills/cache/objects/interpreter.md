# Interpreter: coding version

Purpose
- Build a small language for searches or rules in which every valid sentence has one meaning, and everything else is refused.

Use it when
- People combine named conditions with and, or, not and parentheses, and they want to save and reuse them.
- The fixed controls can't express the combinations that people already need.
- Several callers carry copies of the code that handles the same operators.

## Don't use it when
- A fixed set of filters with one way to combine them covers the need. Use structured inputs and a predicate, a function that answers yes or no for one record. You save the parser, its error messages and the versions of a language.
- The callers share operators, but nobody types text. Share one evaluator. The text language can wait.
- An operator is only imagined. Leave it out until someone needs it.

## What it looks like in code
1. The **parser** checks the words, called tokens, against the **grammar** and builds a tree.
2. Each node of the tree is an expression. A **terminal expression** looks up one fact. A **nonterminal expression** combines the results of its children.
3. Each evaluation gets the facts of one record. They are the **context**.

A shop saves searches such as `(boots OR sandals) AND waterproof`. Older products don't say whether they are waterproof.

```text
search = either, end
either = both, { "or", both }
both   = single, { "and", single }
single = "not", single | term | "(", either, ")"
term   = "boots" | "sandals" | "waterproof"
```

Braces mean "any number of times". `not` binds tightest, then `and`, then `or`. Don't drop `end`. It says that the parser has to use up the whole input.

The tree evaluates itself. `None` means that the record doesn't say:

```python
from dataclasses import dataclass
from typing import Optional, Protocol

Facts = dict[str, Optional[bool]]


class Expression(Protocol):
    def evaluate(self, facts: Facts) -> Optional[bool]: ...


@dataclass(frozen=True)
class Term:
    name: str

    def evaluate(self, facts: Facts) -> Optional[bool]:
        return facts[self.name]


@dataclass(frozen=True)
class Not:
    child: Expression

    def evaluate(self, facts: Facts) -> Optional[bool]:
        value = self.child.evaluate(facts)
        return None if value is None else not value


@dataclass(frozen=True)
class Combined:
    """AND is settled by one False, OR by one True. Else unknown stays unknown."""

    settled_by: bool
    left: Expression
    right: Expression

    def evaluate(self, facts: Facts) -> Optional[bool]:
        values = (self.left.evaluate(facts), self.right.evaluate(facts))
        if self.settled_by in values:
            return self.settled_by
        return None if None in values else not self.settled_by
```

## Rules
1. **The parser reads the whole input or refuses it.** It says where it went wrong. Without this, `boots sandals` quietly searches for boots only.
2. **Write the grammar and the precedence down before the parser.** Precedence is how tightly an operator binds. A reviewer can't tell from code whether `a OR b AND c` was meant that way.
3. **Every operator says what it does when a fact is missing.** If missing counts as false, `NOT waterproof` is true for a product that nobody has checked. That is another promise.
4. **A search selects only what is true, and keeps unknown apart from false.** A product with a missing fact hasn't failed the test.
5. **Facts stay out of the expression. They come in with each evaluation.** Then one tree serves every record, and it can be saved.
6. **The language filters what the reader may already see. It grants nothing.** Load the records through the normal access check, and keep the parser away from the store. Otherwise a search becomes a way around the access rules.
7. **Input is never run as code.** Read it with your own grammar, not with the evaluator of the programming language. Whoever types a search could otherwise run anything.
8. **Limit the length and the nesting.** Choose the limits from the searches that you expect. A parser that calls itself fails on input that is nested too deeply.
9. **A new version of the grammar is checked against the saved sentences first.** Nobody is watching when the meaning of a saved search changes.

## Steps
1. **Plan:** collect the searches that people need, a few invalid ones, and the expected answer when a fact is missing. Show that fixed filters can't do it.
2. **Plan:** write the grammar, the precedence and the limits. Ask whether an unknown result has to say which facts are missing, because the evaluation then has to collect them.
3. **Build:** the nodes and their evaluation first, then the parser, then the messages for bad input.
4. **Build:** connect it to the records that the reader may see.
5. **Hand over:** tell the design engineer the grammar and its version, what a missing fact does, the limits, and where saved searches are kept.

## Tests that prove it
- Change only the parentheses, and check that the result changes.
- One record with a missing fact, through AND, OR and NOT.
- Refuse `boots AND )`, `(sandals`, `boots sandals` and `boots $`.
- The same tree on two records.
- Input just over each limit.
- Every saved search, before and after a change of the grammar.

```python
boots, sandals, waterproof = Term("boots"), Term("sandals"), Term("waterproof")
plain = Combined(True, boots, Combined(False, sandals, waterproof))
grouped = Combined(False, Combined(True, boots, sandals), waterproof)
old_boots: Facts = {"boots": True, "sandals": False, "waterproof": None}


def test_only_the_parentheses_change_the_result() -> None:
    assert plain.evaluate(old_boots) is True  # boots OR sandals AND waterproof
    assert grouped.evaluate(old_boots) is None  # (boots OR sandals) AND waterproof


def test_not_keeps_a_missing_fact_unknown() -> None:
    assert Not(waterproof).evaluate(old_boots) is None
```

In your own tests, let the parser build both trees.

## What a break looks like
- `if fact:` in a node. It turns "unknown" into "no".
- A parser that returns as soon as it has a valid tree.
- A node that loads something from the store.
- `eval` on the input.
- A new operator or a new precedence, and nobody has run the saved searches.

## When to push back
- Fixed filters would do. Proof: the list of searches that people really run, each one made with the fixed controls. Offer structured filters and a predicate.
- The design doesn't say what a missing fact means. Proof: one record, one search with NOT, and the two answers that are possible. Ask which one is meant.
- The language keeps growing. Proof: the operators that were added, and what each one brought with it: limits, messages, combinations to test, saved searches to move. For the syntax, a parser generator can take over. It builds the parser from a written grammar.

## Watch for
- Several operations on one tree, such as evaluate, display and check. If the kinds of node are stable and the operations change on their own, a Visitor keeps each operation in one place. If the grammar and its evaluation change together, leave the evaluation on the nodes.
- Removing the language. Translate the saved searches that have a proven equivalent in fixed filters. Keep the old evaluator for the rest, or ask the owner how to replace them. Run both on the same records before the parser goes.

## Done when
- The grammar, the precedence and the meaning of a missing fact are written down, and the tests follow them.
- Bad input is refused with the place where it went wrong.
- The search runs only on records that the reader may see.
- The saved searches still mean what they meant.

## Then open
- `cache/objects/visitor.md`: several operations share one stable set of nodes.
- `cache/objects/composite.md`: the tree itself is the hard part.
- `cache/data/schema_evolution.md`: saved searches have to survive a new version.
