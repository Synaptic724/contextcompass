# Factory Method: coding version

Purpose
- Let a subclass choose one product, while one shared workflow keeps every check and every refusal

Use it when
- A framework or a published base class already runs subclasses, and a new variant needs another object at one step
- Others write or maintain the subclasses, and their variants have to pass the same checks as yours
- You add, change or remove a creation method that subclasses override

## Don't use it when
- One application owns all the variants and picks between them. Pass in the finished object, or a function that makes it. It is the same choice, with fewer places to look
- There are two fixed variants, and one team maintains both. One conditional can be enough
- The variants only differ in values, such as an encoding. Pass the value in
- A second object depends on the same choice. Choose both together
- The variant needs other steps, not another object. Give it its own workflow

## What it looks like in code

```python
import csv
import io
from abc import ABC, abstractmethod
from typing import Protocol

Row = tuple[str, int]

class PriceReader(Protocol):
    def read(self, raw: str) -> list[Row]:
        """Return (sku, cents) rows. Raise ValueError when the format is wrong."""

class CsvPriceReader:
    def read(self, raw: str) -> list[Row]:
        try:
            rows = list(csv.reader(io.StringIO(raw), strict=True))
        except csv.Error as error:
            raise ValueError("Malformed CSV price list") from error
        if not rows or rows[0] != ["sku", "cents"]:
            raise ValueError("Not a CSV price list")
        return [(sku, int(cents)) for sku, cents in rows[1:]]

class PriceImport(ABC):
    @abstractmethod
    def make_reader(self) -> PriceReader:
        """Return a fresh reader for this supplier's format."""

    def prepare(self, raw: str) -> dict[str, int]:
        prices: dict[str, int] = {}
        for sku, cents in self.make_reader().read(raw):
            if not sku or cents <= 0 or sku in prices:
                raise ValueError(f"Bad price row for {sku!r}")
            prices[sku] = cents
        return prices

class CsvPriceImport(PriceImport):
    def make_reader(self) -> PriceReader:
        return CsvPriceReader()
```

- `PriceReader` is the Product, the object that gets created. `CsvPriceReader` is a ConcreteProduct. `PriceImport` is the Creator, and `CsvPriceImport` is a ConcreteCreator
- `prepare` is the shared workflow. `make_reader` is the factory method, and the only thing that a subclass replaces
- A JSON variant adds one reader and one Creator. Nothing above changes
- The entry point still has to pick the Creator, from the configured format
- A header with no rows is a valid empty list. A file without this header is refused. Without the header check, a CSV reader takes a one-line JSON file for a header and returns no rows

The plain way, with the readers from above. The loop of `prepare` becomes a function that gets the reader, and the choice becomes a lookup:

```python
from collections.abc import Callable, Mapping

READERS: Mapping[str, Callable[[], PriceReader]] = {"csv": CsvPriceReader}

def reader_for(kind: str) -> PriceReader:
    if kind not in READERS:
        raise ValueError(f"Unknown price list format: {kind!r}")
    return READERS[kind]()
```

- Pass in the reader itself when one object can serve every run. Pass in the function when each run needs a fresh one

Three kinds of creation methods:
- Abstract: every Creator has to supply it. Take this one when a wrong default would fail in a misleading way
- With a default: the base makes the usual product, such as the one that existing users have. A special subclass overrides it
- With a parameter: the caller asks for a kind of product. Write down which kinds each Creator supports. When one function owns the whole switch, a plain function is simpler

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Override only the creation step. The shared workflow keeps the checks and the failure handling | One place decides what gets refused | A subclass replaces the whole operation, and lets in what the others refuse |
| Every product keeps the same contract: the same shape, the same failures, and the same meaning of an empty result | The workflow can use any product without asking which one it has | The workflow gets a branch for each class, or a failure passes as "nothing to do" |
| Check the expected format inside the product, before the first row | The product is the first place that knows the format | A file goes to the wrong product, and looks like a day without data |
| Call the creation method from the public operation, never from the base constructor | The subclass hasn't set its own configuration yet. Languages differ too. In Java the override can run before the subclass's fields are set. In C++ the version of the class under construction runs | It works in a direct test and fails at startup, or it makes the wrong product |
| Say in the contract whether the product is fresh or shared, and who closes it | The return type says neither, and an override can change it | Files stay open, one run leaks into the next, or an expensive setup repeats on every call |
| Choose the Creator in one place, where the kind of input is known | The pattern doesn't make this choice. It only moves what gets chosen | The wrong Creator runs, and no test of a product sees it |
| Treat a default creation method as a promise | Subclasses that don't override it rely on it | A new default changes extensions that nobody looked at |

## Steps

Plan
1. Trace one real call, from the entry point to the first use of the product. Write down the shared steps, with their inputs and failures
2. Find out who relies on the extension point: the framework, the registrations, the subclasses of others. If nobody does, plan the plain way
3. Write the product's contract: the shape, the failures, what empty means, fresh or shared, and who closes it
4. Say in the plan which step varies, and which checks stay in the base

Build
1. Move the creation expression to one place first. Sometimes that is all it needed
2. Declare the creation method on the base, as narrow as possible. Move each concrete creation into its subclass
3. Register each Creator at the boundary, by the configured kind. Refuse an unknown kind
4. Run good and bad input through the shared operation, with every Creator

Hand over
1. Write on the design ticket: the extension point, the product's contract, where the Creator gets picked, and how to add a variant

To take it out
1. Keep the shared operation as the one that callers use. Move the choice to the entry point, and pass in a product or a function that makes it
2. Move the registrations and the independent extensions before you delete a class name
3. Keep the same checks, the same meaning of each error, and the same lifetimes
4. When the classes are private and nobody can notice a difference, it is a refactoring. When others build on the subclasses, ending that is a change to the design. Take it to the architect, with a plan for the move

## Tests that prove it
- Every Creator gives the same result for the same facts
- Every Creator refuses the same bad input, through the shared operation. A test of the product alone never sees a skipped check
- A file in the wrong format is refused, and a valid empty file is not
- One test starts at the real entry point with the real configuration. Only this one sees a wrong registration. It also shows a creation method that runs too early
- When the product holds something open, it is closed after a success and after a failure

```python
import pytest

@pytest.mark.parametrize("raw", ["", "name,cents\n", '[{"sku": "A1", "cents": 250}]'])
def test_a_wrong_file_is_not_an_empty_list(raw: str) -> None:
    with pytest.raises(ValueError):
        CsvPriceImport().prepare(raw)

def test_a_valid_empty_list_stays_valid() -> None:
    assert CsvPriceImport().prepare("sku,cents\n") == {}
```

## What a break looks like

| What you see | Where to look | Repair |
| --- | --- | --- |
| One variant accepts input that the others refuse | It overrides the whole operation, and skips the shared check | Narrow it to the creation method. Run the bad input through every Creator |
| A product passes its own test and fails at startup | The base constructor calls the creation method too early | Call it from the public operation, or pass a finished product into the constructor |
| A good file gives an empty result, and nothing fails | The wrong Creator was picked, or the product doesn't check its format | Pick the Creator from explicit configuration. Check the format first. Test the real entry point |
| The new variant's codes are looked up in the old table | The product varies, but an object that depends on it is fixed | Choose the two together |
| There are as many subclasses as constants | Each one makes the same product with another value | Pass the value in, and keep one path |

## When to push back
- The design asks for subclasses, but one application owns every variant. Bring the one place that picks, and the same tests passing with a function passed in
- The design says that only the product varies, but the new variant needs other steps. Bring the two sequences side by side
- The design varies one product, and a second one depends on it. Bring one crossed case whose result looks right and is wrong
- The design says to pass in a function, but a framework finds its extensions through subclasses, and their owners can't all change at once. Bring the registrations, and who owns each
- "Too many classes" is no proof when others already build on the extension point

## Watch for
- Names prove little. A `ReaderFactory` can be anything, and `Order.from_row()` is only another way to initialize an object. Look for a base operation that calls a creation step which subclasses override
- Template Method is a fixed workflow with steps for subclasses. Factory Method is the one step that creates. Each can exist without the other
- A variant with other steps gets squeezed into the creation method. Then a change of the rules hides behind a creation name
- An extension that you don't control replaces the whole workflow. Check what goes in and what comes out
- A valid empty result. Whether it may clear what is there now is a question for the design, and the product can't know

## Done when
- No subclass overrides the shared workflow
- Good, bad, empty and wrong-format input went through every Creator
- A test runs through the real entry point
- The contract says whether the product is fresh or shared, and who closes it
- The design ticket says how to add a variant

## Then open
- `cache/objects/abstract_factory.md`: a second product has to match the first
- `cache/objects/template_method.md`: subclasses vary other steps than the creation
- `cache/objects/which_one_fits_creating_objects.md`: it is still open whether you need a pattern
- `cache/extension/microkernel.md`: others add whole extensions, not only one product
- `cache/principles/refactoring.md`: you take the hierarchy out
