# Abstract Factory: coding version

Purpose
- Give callers products that really belong together, from one choice that holds for the whole run

Use it when
- Two created objects (products) are each right, give a wrong result together, and are needed at different times
- Families, the sets of products that belong together, come from independent suppliers, and the kinds of products in a set stay the same
- The same conditional picks a writer here and a reader there
- Several files always change together when a provider or a format changes
- You add a family or a product to a factory that exists

## Don't use it when
- The products are always used together, and one place assembles them. A checked pair keeps the same promise with fewer parts
- The products are independent, or one accepts a neutral value. Pass them in separately
- Only one product varies. Pass it in, or use Factory Method when subclasses already pick it
- New required kinds of products keep coming. Each one changes every family

## What it looks like in code

```python
from typing import Protocol

class LabelWriter(Protocol):
    def write(self, parcel: int, depot: int) -> str: ...

class ScanReader(Protocol):
    def depot(self, code: str) -> int: ...

class LabelFactory(Protocol):
    def create_writer(self) -> LabelWriter: ...
    def create_reader(self) -> ScanReader: ...

class DepotFirstWriter:
    def write(self, parcel: int, depot: int) -> str:
        return f"{depot:02d}{parcel:06d}"

class DepotFirstReader:
    def depot(self, code: str) -> int:
        return int(code[:2])

class DepotFirstLabels:
    def create_writer(self) -> LabelWriter:
        return DepotFirstWriter()
    def create_reader(self) -> ScanReader:
        return DepotFirstReader()

class DepotLastWriter:
    def write(self, parcel: int, depot: int) -> str:
        return f"{parcel:06d}{depot:02d}"

class DepotLastReader:
    def depot(self, code: str) -> int:
        return int(code[-2:])

class DepotLastLabels:
    def create_writer(self) -> LabelWriter:
        return DepotLastWriter()
    def create_reader(self) -> ScanReader:
        return DepotLastReader()
```

- A role is one kind of product that callers expect: here a writer and a reader. A family is a set of products that belong together: here one label layout
- `LabelFactory` is the AbstractFactory. `DepotFirstLabels` and `DepotLastLabels` are the ConcreteFactories
- The types fit in every combination. `DepotLastReader().depot(DepotFirstWriter().write(345678, 12))` returns 78, and nothing fails. Only the choice of one family keeps the parcel out of depot 78
- The caller gets one factory and takes both roles from it, even when the label is written today and scanned tomorrow

The plain way is one checked pair, with the names from above:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class LabelPair:
    writer: LabelWriter
    reader: ScanReader

    def __post_init__(self) -> None:
        code = self.writer.write(parcel=345678, depot=12)
        if self.reader.depot(code) != 12:
            raise ValueError("The writer and the reader use different layouts")
```

- A factory needs this check too. Make one such pair from each factory at the start, before any work
- When callers need the roles at different times, a fixed pair of maker functions, both bound to the same version, does the factory's job without a hierarchy
- One operation with a parameter, such as `make(role)`, takes a new role without a new method. The price is a broad return type. The caller has to check what it got, and every family has to register every required role

When the products hold something open:

```python
from contextlib import ExitStack
from pathlib import Path
from typing import TextIO

def open_both(rates: Path, zones: Path) -> tuple[TextIO, TextIO]:
    with ExitStack() as opened:
        rate_file = opened.enter_context(rates.open(encoding="utf-8"))
        zone_file = opened.enter_context(zones.open(encoding="utf-8"))
        opened.pop_all()
        return rate_file, zone_file
```

- When the second file can't be opened, the first one gets closed. After `pop_all`, the caller owns both

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Select the family once for a run, and use that selection for every product | A setting can change between two choices | One run gets products from two families, although each choice was right |
| Check that the products mean the same thing, not only that their types fit | Two texts can have the same type and mean different things | The result looks valid and is wrong |
| Find out which version the input has before you select the family | A matching set says nothing about the input | The right pair reads the wrong file |
| Group only products that have a real compatibility rule | Products that change for their own reasons pull every family along | The factory hands out a clock, a payment client and a repository |
| A new role needs real handling in every family | A placeholder that reports success breaks the promise for that family | Something counts as done that never happened |
| Keep new products private until the set is usable. On failure, release what this attempt opened, and nothing else | Callers must not get half a set. Borrowed resources belong to someone else | The first product stays open, or a connection closes that others still use |
| Say for each product whether it is fresh or shared, and who closes it | Products of one family can have different lifetimes. A formatter that never changes can be shared, and a parser with state is made for each run | State leaks between runs, or nobody closes the connection |
| Refuse an unknown family, and make sure that every family has every role before work starts | A gap in a registry only shows when somebody needs it | A job stops halfway |
| Leave the switch to another family to the workflow | The workflow knows what is allowed for this item | After an unclear failure, a message goes out through a channel that nobody allowed |

## Steps

Plan
1. Trace one call with real configuration. Find every place that picks a product
2. Ask the deciding question: what goes wrong when one product changes and the other stays old? If nothing does, they are independent. Stop here
3. Write a table of the allowed combinations, and one counterexample
4. Put a checked pair beside the factory. Decide by how often callers need the products separately, and how often families change
5. Say for each product: fresh or shared, and who closes it

Build
1. Move the choice to one place. Pass the pair or the factory in from there
2. Move the names of concrete classes into that code
3. Check the combination where the products are assembled
4. Run the real entry point with every configured family

Hand over
1. Write on the design ticket: the compatibility rule, the roles and families, where the choice is made, the lifetimes, and which older versions still work

To change it
1. A new family needs its products, one factory and one registration. Callers stay the same if the existing contracts fit
2. A new role touches every family, and every place that uses it. Say so in the plan
3. When the products come to share one neutral value, the family is gone. Pass in the one product that is left
4. When others use the factory's interface, offer the smaller one beside it, and move them before you remove the old one
5. Work that is already queued keeps the meaning it had when it was prepared. Keep the old family until that work is done

## Tests that prove it
- Every right pair works, through the real entry point
- A pair that is crossed on purpose is refused. Without this test, nobody knows whether the check works
- Family A, then B, then A again. This shows a setting that is left over from the run before
- One run stops after its first product, a run of the other family goes through, and the first one continues. Each keeps its own family
- What each family has to deliver is really in the result. The right type is not enough
- The second creation fails. The first product is released, nothing goes out, and earlier products still work
- An unknown family is refused, and each registered family supplies every role

```python
import pytest

def test_a_crossed_pair_is_refused() -> None:
    with pytest.raises(ValueError):
        LabelPair(DepotFirstWriter(), DepotLastReader())

def test_a_paused_run_keeps_its_family() -> None:
    first, other = DepotFirstLabels(), DepotLastLabels()
    code = first.create_writer().write(parcel=345678, depot=12)
    assert other.create_reader().depot(other.create_writer().write(parcel=1, depot=7)) == 7
    assert first.create_reader().depot(code) == 12
```

## What a break looks like

| What you see | Where to look | Repair |
| --- | --- | --- |
| Two products in one run belong to different families | A "current" setting that can change is read once for each product | Fix one choice for the whole run |
| The signatures fit, but the result is wrong or gets refused | One product expects another format or version | Try the real products together where they are assembled. Add the crossed test |
| The factory has methods that nobody uses together | It became a place to get things from | Keep what has a compatibility rule. Pass in the rest separately |
| A file stays open after a failed start | The first creation worked, and the second failed | Keep both private until the set is usable. Close what this attempt opened |
| After an outage, an item goes out through another family | The worker picked a new family by itself | Put the fallback rule in the workflow. Make a new pair only for a family that is allowed for this item |

## When to push back
- The design asks for a factory, but the products are always needed together in one place. Bring the same tests, right and crossed, passing with a checked pair
- The design adds a role that one family can't really supply. Bring what that family would have to pretend. Offer to supply the capability separately
- The design passes in two products separately. Bring the crossed pair, and its wrong result that looks valid
- The design relies on your factory for products in another system. Bring the missing proof of which version that system used. A local factory only governs its own products

## Watch for
- A registry whose makers each ask for the current setting. It looks like one choice, and it is several
- A generic type that ties one product's output to the other's input. It catches some crossed pairs early, but not two texts with different meanings
- One shared factory for several sites. Each site needs its own factory object with its own fixed settings
- A pairing that was wrong for a while. The corrected pair doesn't repair the results that already went out. Find them and check them again

## Done when
- One place picks the family, and nothing else reads that setting
- A crossed pair is refused, and a test proves it
- A failed creation leaves nothing open
- Every family has every role, and work that is already under way still finds its own family

## Then open
- `cache/objects/factory_method.md`: only one product varies, and a subclass picks it
- `cache/objects/builder.md`: the parts match, and the hard part is to put them together completely
- `cache/objects/prototype.md`: a family creates its products by copying configured examples
- `cache/objects/which_one_fits_creating_objects.md`: it is still open whether you need a pattern
- `subjects/contracts_between_parts.md`: the products live in separate parts or systems
