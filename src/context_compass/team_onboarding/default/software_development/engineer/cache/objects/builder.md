# Builder: coding version

Purpose
- Turn one construction procedure into several finished forms, and never let an unfinished one out

Use it when
- Several outputs repeat the same collecting, checking and ordering, with real work between the steps
- Input arrives in stages, and it can stop before the end
- Other code can see an object before it is complete

## Don't use it when
- The complete, checked input is there at once, and each output is a short transformation. Write one plain function for each output
- Callers know all the fields together. Use a constructor with named arguments
- You only want chained setters. They make options readable, but they don't say when the object is complete
- The outputs need different procedures. Give each its own

## What it looks like in code

```python
from dataclasses import dataclass
from typing import Protocol, TypeVar

@dataclass(frozen=True)
class Stop:
    number: int
    window: str
    door_code: str
    at_depot: bool = False

Result = TypeVar("Result", covariant=True)

class RouteBuilder(Protocol[Result]):
    def add(self, stop: Stop) -> None: ...
    def finish(self) -> Result: ...

class DriverSheetBuilder:
    def __init__(self) -> None:
        self._lines: list[str] = []

    def add(self, stop: Stop) -> None:
        self._lines.append(f"{stop.number} {stop.window} code {stop.door_code}")

    def finish(self) -> str:
        return "\n".join(self._lines)

class PublicTimesBuilder:
    def __init__(self) -> None:
        self._times: list[tuple[int, str]] = []

    def add(self, stop: Stop) -> None:
        if not stop.at_depot:
            self._times.append((stop.number, stop.window))

    def finish(self) -> tuple[tuple[int, str], ...]:
        return tuple(self._times)
```

The Director runs the shared procedure:

```python
from collections.abc import Callable, Iterable

def assemble(stops: Iterable[Stop], last: int, make_builder: Callable[[], RouteBuilder[Result]]) -> Result:
    builder = make_builder()
    seen = 0
    for stop in stops:
        if stop.number != seen + 1:
            raise ValueError(f"Expected stop {seen + 1}, got {stop.number}")
        builder.add(stop)
        seen = stop.number
    if seen != last:
        raise ValueError(f"The route ended at stop {seen} of {last}")
    return builder.finish()
```

- `RouteBuilder` is the Builder. `DriverSheetBuilder` and `PublicTimesBuilder` are the ConcreteBuilders, and what they return is the Product
- The Director owns the order and the check that everything arrived. A builder only decides what its output keeps
- Each build makes its own builder. Nobody outside can reach the unfinished draft
- The depot stop isn't public, but the Director still counts it. Otherwise a stop that was left out on purpose looks like one that never arrived
- The door code never gets into the public result, so nothing has to be hidden later

The plain way, when the whole route is there at once:

```python
from collections.abc import Iterable

def checked_route(stops: Iterable[Stop], last: int) -> tuple[Stop, ...]:
    route = tuple(sorted(stops, key=lambda stop: stop.number))
    if [stop.number for stop in route] != list(range(1, last + 1)):
        raise ValueError("A stop is missing, repeated or unexpected")
    return route

def public_times(route: tuple[Stop, ...]) -> tuple[tuple[int, str], ...]:
    return tuple((stop.number, stop.window) for stop in route if not stop.at_depot)
```

- This keeps the same promises. For two outputs this small, it is the better choice. The Director earns its place when the steps do real work, such as laying out one page before the next day arrives

Related shapes:
- Staged builder for one result: a private draft, and one finish step that checks it. Its reason is readiness, not several forms, and it needs no Director
- Fluent interface: every call returns the builder, so calls can be chained. It suits optional settings
- Step builder: each stage only offers the next legal calls. Take it when steps keep getting left out. For a few rules, a check while the program runs is enough

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| The Director owns the order and the shared checks. Each builder owns what its output keeps | A shared step is written once, and a new output doesn't touch it | The Director asks which builder it has, and branches |
| Say what makes the product ready, and refuse to finish before that | An unfinished result looks like a small finished one | Half a route goes out as a whole one |
| Check which rows arrived, not only how many, when the result depends on each row | A repeated row can take the place of a missing one, and the count still fits | A customer is missing, and every check passes |
| Count every row, even one that adds nothing to this output | A row that was left out on purpose looks like one that never arrived | A complete input gets refused, or an incomplete one passes |
| Keep the draft private until it is finished | Other code can read it half built | Setters write straight into an object that is already in use |
| The finished product owns its data. The next build can't change it | The builder goes on to the next build, and its buffer changes | Monday's result changes when Tuesday is built |
| Use one draft for each build | A draft changes with every step | Two overlapping builds mix their rows |
| On failure, drop the draft and release only what this attempt opened. Start again from one consistent input, unless the design says how to resume the same one | A half-built draft belongs to an input that failed. Borrowed resources belong to someone else | Temporary files stay, or two inputs mix in one result |
| Build each output with only the fields that its reader may see | A field that is hidden after sending was still sent | Private data reaches a browser |
| Keep "built" apart from "sent" and "printed" | Each has its own result | A finished file gets reported as delivered |

## Steps

Plan
1. Write down each finished output: its fields, its order, who may read it, and what happens when the input is incomplete
2. Find out how the input proves where it ends. Without that proof, no builder can check completeness. Make sure that all rows come from the same version of the facts
3. Put two plain functions beside the builder. Go on with the builder only if the shared steps do real work, or if holding the whole input costs too much
4. Say who owns the input stream, the draft and the finished product. Say which parts are borrowed, and for how long

Build
1. Pull out the shared procedure, and write it once
2. Write one builder for each output against it
3. Let the finish step hand out an independent value, or something open whose new owner is named. Hand over a file in one step, so that nobody opens half of it
4. Stop a build in the middle. The last good result has to stay usable, and the next build has to start clean

Hand over
1. Write on the design ticket: what makes the result complete, the fields of each output, what happens on failure, and who owns the result

To take it out
1. Keep the operation that callers use, and let it accept the complete input as one value
2. First move the callers that feed the steps themselves. Then replace the Director and the builders with plain functions

## Tests that prove it
- The same input gives every output, in the right order
- Each output has exactly its permitted fields. Compare the whole result, and don't only look for one field
- A missing, a repeated and an extra row are each refused, and nothing comes back
- A valid empty input gives a valid empty product
- An old result stays the same after the next build
- A build stops in the middle. Nothing stays open, the last good result is still there, and the next build starts clean
- Two overlapping builds don't mix

```python
import pytest

ROUTE = [Stop(1, "09:00", "1234"), Stop(2, "09:30", "", at_depot=True)]

def test_the_depot_counts_but_is_not_shown() -> None:
    assert assemble(ROUTE, 2, PublicTimesBuilder) == ((1, "09:00"),)

@pytest.mark.parametrize("stops", [[], ROUTE[:1], [ROUTE[0], ROUTE[0]]])
def test_an_incomplete_route_gives_nothing(stops: list[Stop]) -> None:
    with pytest.raises(ValueError):
        assemble(stops, 2, PublicTimesBuilder)
```

- In the last case the number of stops is right. Only the check of each stop finds the mistake

## What a break looks like

| What you see | Where to look | Repair |
| --- | --- | --- |
| An earlier result changes when the next one is built | The finish step returned the builder's own buffer | Copy it into an independent value |
| A short result goes out as complete | The finish step checks nothing, or it only counts | Check the rows that you expect by their identity |
| The Director branches on the class of the builder | A choice about one output got into the shared steps | Send neutral input to every builder. If the procedures really differ, write two Directors |
| Other code reads an object with missing fields | Setters write into the public object | Use a private draft and one finish step, or create the object from a complete input |
| Temporary files pile up after failed runs | Nobody owns the draft | The attempt releases what it opened |
| Private fields show up in the browser | The full result was built, and then columns were hidden | Build a separate result on the server, with only the permitted fields |

## When to push back
- The design names Builder, but the input is complete and each output is a short transformation. Bring the plain functions, passing the same tests
- The design wants one shared procedure, but the outputs need different steps. Bring the branch that the Director would need
- The design says that only a complete result goes out, but the input can't prove where it ends. Bring a cut-off input that passes every check
- The design asks for plain functions, but holding the whole input is too expensive, or the shared steps are already copied. Bring the measurement, or the copies

## Watch for
- A repeated check of dates, order or completeness in every builder. It belongs to the Director
- A correction that edits a finished product. Build a new one from the corrected input. The old one stays a true picture of the old input
- A fact in a finished view that is no longer true. When somebody acts on it, the operation that makes the change checks it again

## Done when
- The rule for completeness is written down, and a cut-off, a repeated and an extra row are refused
- Every output has only its permitted fields
- An earlier result survives the next build and a failed build
- The Director doesn't know which builder it has

## Then open
- `cache/objects/abstract_factory.md`: the parts that go in have to match
- `cache/objects/prototype.md`: the build starts from a copy of a configured example
- `cache/objects/which_one_fits_creating_objects.md`: it is still open whether you need a pattern
- `subjects/security.md`: the outputs differ in who may read them
- `subjects/what_happens_when_it_fails.md`: the finished result goes to another system, such as a printer or a mail service, and that can fail
