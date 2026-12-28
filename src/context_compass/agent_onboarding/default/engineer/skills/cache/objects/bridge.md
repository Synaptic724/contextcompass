# Bridge: coding version

Purpose
- Give two kinds of change their own code when both keep happening, so that one change doesn't edit a class for every pair.

Use it when
- Two choices meet in the same classes, such as what a document shows and how it's written out, and real changes have hit each of them on its own.
- Class names are pairs, such as `ReceiptScreen`, `ReceiptLabel` and `PickingListScreen`.
- Branches on the kind of view sit inside branches on the device.
- A change in one output package edits every view.

## Don't use it when
- There's one view or one output. One function can select and format in a clear order.
- The difference is only a title or the order of the columns. Pass an argument.
- There are two outputs, but the rules of the views don't change. Try one function that is passed in, before any class hierarchy.
- Each pair has its own layout and its own information. Separate classes are right then. Three versions with different needs are a reason to keep them apart.
- A new device serves one much narrower view. Write one function for it, and don't promise pairings that nobody needs.
- The second output is only a guess. Separate the two concerns in today's code, and stop there.

## What it looks like in code
The **Abstraction** is the operation that the application calls. Its variants decide what to show. The **Implementor** is a small set of output operations. Its variants decide how that looks. Each view holds one output.

```python
import json
from dataclasses import dataclass
from typing import NamedTuple, Protocol

class Line(NamedTuple):
    name: str
    shelf: str
    price: str

class Output(Protocol):  # the Implementor
    def heading(self, title: str) -> str: ...
    def row(self, cells: tuple[str, ...]) -> str: ...

class PlainText:
    def heading(self, title: str) -> str:
        return title.upper()

    def row(self, cells: tuple[str, ...]) -> str:
        return " | ".join(cells)

class JsonLines:
    def heading(self, title: str) -> str:
        return json.dumps({"title": title})

    def row(self, cells: tuple[str, ...]) -> str:
        return json.dumps(cells)

@dataclass(frozen=True)
class PickingList:  # one Abstraction: shelves, never prices
    output: Output

    def render(self, lines: tuple[Line, ...]) -> list[str]:
        return [self.output.heading("Picking list"), *(self.output.row((x.shelf, x.name)) for x in lines)]

@dataclass(frozen=True)
class Receipt:  # another Abstraction: prices, never shelves
    output: Output

    def render(self, lines: tuple[Line, ...]) -> list[str]:
        return [self.output.heading("Receipt"), *(self.output.row((x.name, x.price)) for x in lines)]
```

Two functions that are passed in, one to select the cells and one to format a row, make the same split with less code. Start there when the output needs only one or two operations.

The supported pairings live in one place. This continues the sample above:

```python
from typing import Union

SUPPORTED = {(PickingList, PlainText), (PickingList, JsonLines), (Receipt, PlainText)}

class UnsupportedPairing(Exception):
    """This document can't be promised on this output."""

def build(document: type[Union[PickingList, Receipt]], output: Output) -> Union[PickingList, Receipt]:
    if (document, type(output)) not in SUPPORTED:
        raise UnsupportedPairing(f"{document.__name__} on {type(output).__name__}")
    return document(output)
```

## Rules
1. **Put each decision on one side.** The view decides what to show. The output decides how it looks. Why: a decision in the wrong place changes for both reasons. What breaks: an output hides a row for some readers, and the next output forgets to.
2. **Keep the meaning of every shared operation in every output.** Why: the view relies on it, and the types can't check it. What breaks: an output quietly cuts a cell that doesn't fit. The code runs, and the picker doesn't see the shelf.
3. **List the supported pairings, and refuse the others when the objects are put together.** Why: the two sides are only as independent as the devices allow. What breaks: a narrow label printer looks like any other output, so someone prints a receipt without prices.
4. **Keep the shared operations few and stable.** Why: a new or changed operation reaches every output. When every output really needs something new, add it to the shared set and plan the edit for each of them.
5. **Keep device details out of the shared operations.** No pixel positions, and no error types of one device. Why: otherwise the views depend on the device again, only through another file.
6. **Settle the output before rendering starts.** Fix it for the life of the view, or for one render. Both work as long as the input and the abilities of the output stay the same until the render ends. Why: the pairing was checked for one output, and a switch halfway skips that check.
7. **Don't take the chosen class as proof of access.** Why: `Receipt` says which view was meant. It doesn't show that this reader may see it, or that nothing else reached the screen. Check access in the application.

## Steps
**Plan**
1. Look at recent changes, and at changes that are agreed. For each one, note which files it touches, and whether it's about what to show or how it looks. When only one kind shows up, stop. You don't need a Bridge.
2. List the pairings that people really use. Mark the ones that a device can't keep.
3. Take the shared operations from combinations that already work.

**Build**
1. Move the decisions of one view onto the shared operations.
2. Move one output at a time. Rerun the original cases from the entry point after each.
3. Add the check that refuses an unsupported pairing.

**Hand over**
1. Give the list of supported pairings.
2. Say what a new view costs now, and what a new output costs.

## Tests that prove it
- Keep the view and change the output: the same facts in another format.
- Keep the output and change the view: other rows and fields, without an edit in the output.
- One test for each supported pairing, when a wrong one could hide a state, misuse a device or show data to the wrong people.
- An unsupported pairing is refused before anything is rendered.
- A view without rows still gives its heading.

## What a break looks like
- A view asks which output it has, or an output asks which view it serves.
- An output cuts, reorders or skips what it was given.
- The shared operations take coordinates, or raise one device's errors.
- A class named for a pair appears again.
- Every small change adds an operation, and each time all outputs have to be edited.

## When to push back
- The design asks for a Bridge, but only one side has ever changed, and no change to the other is agreed. Bring the recent changes, and one function that passes the same cases.
- The design promises every view on every output, and a device can't show a required field. Bring the rendered result. The ways out are a refused pairing or a narrower view.
- Every pair has its own rules. Bring two pairs that differ, and propose separate classes.

## Watch for
- **It isn't about fewer classes.** Two views and two outputs are four classes either way. The gain is where an edit lands. A new output is one new class, as long as the shared operations are enough for it.
- **Pairings still add up.** Every one that you support still needs its check.
- **A Strategy isn't a Bridge.** It swaps one way of doing one job, such as sorting the lines. Look for a second role that changes by itself before you use the name.
- **An old output package.** Put an Adapter behind the output role. The Adapter translates, and the Bridge separates.
- **Removing it.** When one view and one output are left, send callers to one named render function. Keep the same fields and the same refused pairings. Drop the extension points only when no remaining caller relies on them.

## Done when
- A change in what is shown edits one view, and a change in how it looks edits one output.
- The supported pairings are listed and tested, and the others are refused.
- No view uses the code of a specific output.
- The original cases still give the same results from the entry point.

## Then open
- `cache/objects/adapter.md` when an existing output has the wrong interface.
- `cache/objects/strategy.md` when only one job varies.
- `cache/objects/composite.md` when a view is made of nested parts.
- `cache/principles/refactoring.md` when you split classes that exist for every pair.
