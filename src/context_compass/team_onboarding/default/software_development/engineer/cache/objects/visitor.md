# Visitor: coding version

Purpose
- Add operations over a stable set of types without editing the types, and without leaving one of them out.

Use it when
- New reports, exports or checks keep coming, and each one has to cover the same few types.
- Every new operation means an edit in each of those classes.
- An operation once ignored a new type, and nobody noticed.

## Don't use it when
- New types come more often than new operations. Every new type needs an answer from every visitor. Put the behavior on the types.
- The set of types is small and closed, and there are one or two operations. Write one function for each operation, with a case for every type.

## What it looks like in code
- Each **element** has `accept`, and picks the visitor's method for its own type. The **visitor** holds one operation, with a method for every type. So the result depends on both. That is called double dispatch.
- In Python these are two ordinary method calls. One `visit` name with different type hints doesn't choose by type when the program runs.
- A visitor without data of its own can be used again. One that adds something up belongs to a single run.

| Change | With a visitor | With a method on each type |
| --- | --- | --- |
| A new operation | One new visitor. The types stay as they are | An edit in every type |
| A new type | An answer in every visitor | One new class |

A shop's order has product lines and gift cards. Fill in the grid first:

| Type | Receipt text | Revenue |
| --- | --- | --- |
| Product | Its name and price | Adds the price |
| Gift card | "Gift card" and its value | Adds nothing until the card is spent |

```python
from dataclasses import dataclass
from typing import Protocol, TypeVar

Result = TypeVar("Result", covariant=True)


class LineVisitor(Protocol[Result]):
    def visit_product(self, line: "Product") -> Result: ...

    def visit_gift_card(self, line: "GiftCard") -> Result: ...


@dataclass(frozen=True)
class Product:
    name: str
    cents: int

    def accept(self, visitor: LineVisitor[Result]) -> Result:
        return visitor.visit_product(self)


@dataclass(frozen=True)
class GiftCard:
    cents: int

    def accept(self, visitor: LineVisitor[Result]) -> Result:
        return visitor.visit_gift_card(self)


class Revenue:
    """Adds up, so every run needs a new one."""

    def __init__(self) -> None:
        self.cents = 0

    def visit_product(self, line: Product) -> None:
        self.cents += line.cents

    def visit_gift_card(self, line: GiftCard) -> None:
        """Adds nothing, on purpose: the card isn't spent yet."""
```

The plain way for the other column, which is enough while there are only two:

```python
from typing import Union


def receipt_text(line: Union[Product, GiftCard]) -> str:
    match line:
        case Product():
            return f"{line.name}: {line.cents} cents"
        case GiftCard():
            return f"Gift card: {line.cents} cents"
        case _:
            raise TypeError(f"No receipt text for {type(line).__name__}")
```

## Rules
1. **Every pair of type and operation has an explicit answer.** "Adds nothing" is an answer, if someone has decided it. A default that treats an unknown type like a known one gives a wrong total and no error.
2. **The walk has one owner.** One loop, or one visitor for a whole subtree, decides what is visited and in which order. If both the caller and the visitor go through the elements, everything counts twice.
3. **A visitor that adds things up is new for each run.** A used one adds the second run to the first.
4. **Nobody changes the elements during a walk, unless the promise of the iterator covers it.** Otherwise the walk may miss one or see it twice. Write who may edit the records underneath.
5. **A visitor gets only the elements and fields that its reader may see.** Each new report is another way out for data.

## Steps
1. **Plan:** fill in the grid, with the types as rows and the operations as columns. Every cell gets an answer.
2. **Plan:** look at the last changes. Did they add operations or types? Visitor pays off for operations.
3. **Build:** `accept` on each type first, then the visitors, then one loop.
4. **Hand over:** tell the design engineer the grid, who owns the walk, and what a new type has to bring along.
5. **Later, for a new type:** give it `accept`, add its method to the visitor interface, and fill in the answer of every visitor. A delivery fee, for example, gets a line on the receipt, a total of its own in the revenue, and a clear zero in a count of products.

## Tests that prove it
- Every cell of the grid, through one real walk.
- A second run with a new visitor gives the same totals.
- An empty collection, and the order of the output.
- A type without an answer fails loudly.

```python
ORDER = (Product("mug", 900), GiftCard(2000), Product("cup", 500))


def test_every_run_starts_from_zero() -> None:
    for _ in range(2):
        revenue = Revenue()
        for line in ORDER:
            line.accept(revenue)
        assert revenue.cents == 1400


def test_every_kind_of_line_has_a_text() -> None:
    assert [receipt_text(line) for line in ORDER[:2]] == ["mug: 900 cents", "Gift card: 2000 cents"]
```

## What a break looks like
- A base visitor whose methods do nothing by default. A new type slips through.
- An `else` or a `case _` that returns a normal value.
- Totals that double, because the caller and the visitor both have a loop.
- A visitor that is kept in a field and used again.

## When to push back
- Types grow faster than operations. Proof: the last changes, sorted into new types and new operations. Offer methods on the types, or one function for each operation with a case for every type.
- The set of types is small and closed, and there are only one or two operations. Proof: the filled grid. Offer the functions.
- The design adds a type and doesn't say what the existing reports do with it. Proof: the empty cells. Ask. Don't let a default answer for the owner.

## Watch for
- Types and operations that both come from independent suppliers. A table with a key for both kinds can fit better. Check at registration that no pair is missing, or return a clear "not supported".
- Removing it. Move each operation into a function with a case for every type. Check both versions against the same grid and in the same order. Move the visitors that others wrote before you remove `accept`.

## Done when
- The grid has no empty cell, and each cell has a test.
- One place owns the walk.
- A new type can't pass through an existing operation unnoticed.

## Then open
- `cache/objects/iterator.md`: the data can change during the walk.
- `cache/objects/composite.md`: the elements form a tree.
- `cache/objects/interpreter.md`: the elements are the nodes of a small language.
