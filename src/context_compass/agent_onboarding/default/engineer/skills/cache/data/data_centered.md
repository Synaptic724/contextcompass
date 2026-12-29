# Data-centered design: coding version

Purpose
- Write stream code whose loops have the shape of the data, so that empty groups, last groups and odd records come out right without special cases. The detailed method is Jackson Structured Programming (JSP).

Use it when
- Your piece reads or writes a stream (records or events, one after another) that has groups in it, or the ticket names data-centered design or JSP.
- You are about to write `previous_key`, `first_time`, or the same closing code a second time after a loop.
- The output is grouped or ordered differently from the input.
- One stream mixes the events of many orders, parcels or customers.
- Something at the end of a group decides about all of it.

## Don't use it when

Simpler code will do, or another kind of code is right:

- **One level, nothing optional, and the output follows the input.** Write the loop. Say in the plan that this is the whole structure.
- **One query returns the data in the needed shape.** Write the query.
- **The shape comes from a calculation or a search.** Write functions by what they compute. They can sit inside a loop of this method.
- **Someone asks and the system answers, or two requests can collide.** There is no stream to follow. Collisions take transactions and locking.
- **The code runs once** and is thrown away. Write it the short way.
- **One run sees everything, it fits in memory, and you only regroup it.** Read it into a dictionary and write it out. Name the clash (two streams that can't be worked through together) in the plan, with the size that you counted on. Mind the empty groups: a dictionary built from the items has no entry for a group without items.

## What it looks like in code

**Write the structure first, in the docstring.** `A = B, C` is a sequence. `A = B | C` is a selection, exactly one of them. `A = B*` is an iteration, zero or more. Then write one loop for each iteration, and one branch for each alternative.

A depot gets a manifest each night. It lists routes, and the parcels of each route.

```python
from collections.abc import Iterator
from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    kind: str         # HEADER, ROUTE, PARCEL or TRAILER
    text: str = ""    # the day, the route's name or the parcel's id
    number: int = 0   # a parcel's grams, or the trailer's count of parcels


class WrongTotal(ValueError):
    """The trailer's count differs from the parcels in the manifest."""


def loading_list(records: Iterator[Record]) -> list[str]:
    """MANIFEST = HEADER, ROUTE-GROUP*, TRAILER. ROUTE-GROUP = ROUTE, PARCEL*."""
    lines: list[str] = []
    total = 0
    record = next(records)                   # read once after opening
    day = record.text                        # HEADER
    record = next(records)
    while record.kind == "ROUTE":            # ROUTE-GROUP *
        route, parcels, grams = record.text, 0, 0
        record = next(records)
        while record.kind == "PARCEL":       # PARCEL *
            parcels += 1
            grams += record.number
            record = next(records)           # read again once this one is used
        lines.append(f"{route}: {parcels} parcels, {grams} g")
        total += parcels
    if record.number != total:               # TRAILER
        raise WrongTotal(f"the trailer says {record.number}, the manifest has {total}")
    lines.append(f"{day}: {total} parcels")
    return lines
```

What the structure gives you, without a special case:

- A route without parcels gets its line. The inner loop runs zero times.
- The last route gets its line. The line belongs to the end of the route's loop.
- Every condition looks at a record that has been read and not yet used. That record waits for the component that owns it.
- Nothing reads past the trailer. It is the last component, and it has no read.

**Check the shape before, and the values inside.** This program trusts the shape. With an odd record it stops with an error that helps nobody, or returns a short list as if nothing were wrong. So a shape check runs first and refuses the whole file. The total is checked inside the program, because a legal shape can carry a wrong count.

```python
import re
from collections.abc import Iterable

LETTERS = {"HEADER": "H", "ROUTE": "R", "PARCEL": "P", "TRAILER": "T"}
MANIFEST = re.compile(r"H(RP*)*T")

def has_legal_shape(kinds: Iterable[str]) -> bool:
    """MANIFEST = HEADER, ROUTE-GROUP*, TRAILER. ROUTE-GROUP = ROUTE, PARCEL*."""
    shape = "".join(LETTERS.get(kind, "?") for kind in kinds)
    return MANIFEST.fullmatch(shape) is not None
```

**A group that is decided at its end.** Now each route ends with a RELEASE record that says yes or no. Nothing tells the two kinds of route apart before that. Go on as if the answer were yes (a posit), and hold everything back. When the last record says no, drop it all and take the other branch (backtracking).

```python
def read_route(records: Iterator[Record]) -> tuple[list[Record], bool]:
    """ROUTE-GROUP is RELEASED-ROUTE or HELD-ROUTE. Both are ROUTE, PARCEL*, RELEASE.
    Call it once ROUTE has been used, and read the next record after it."""
    pending: list[Record] = []
    record = next(records)
    while record.kind == "PARCEL":      # posit: the route is released
        pending.append(record)          # forgetting the list undoes this
        record = next(records)
    if record.text == "yes":
        return pending, True            # RELEASED-ROUTE: the parcels may leave now
    return [], False                    # HELD-ROUTE: nothing has left
```

| Side effect before the deciding record | Example | What to do |
| --- | --- | --- |
| Harmless. Forgetting local data undoes it | A list of parcels in memory | Nothing |
| Recoverable. It can be undone, at a cost | Rows in a staging table that nobody reads yet | Delete them when the branch was wrong |
| Unacceptable. It can't be undone | A row that a customer sees, a message that is sent | Never before the deciding record |

Use the staging table when a group can get too large for memory. When the deciding record is always the next one or two, read those records together and branch on them. You need no posit then.

**Two groupings that cross.** Routes end where they end, and a cage is full at 40 parcels. That is a boundary clash. Write two programs, joined by a stream of what both share.

```python
from collections.abc import Iterable, Iterator
from itertools import islice

def parcels_of(routes: Iterable[tuple[str, list[str]]]) -> Iterator[str]:
    """Program 1. ROUTES = (ROUTE, PARCEL*)*. It writes the stream of parcels."""
    for _route, parcels in routes:
        yield from parcels

def cages_of(parcels: Iterator[str], size: int) -> Iterator[list[str]]:
    """Program 2. PARCELS = CAGE*. A cage holds 1 to size parcels. It knows no routes."""
    while cage := list(islice(parcels, size)):
        yield cage
```

When the order differs too, that is an ordering clash. Put a sort between the two programs.

**One program inside the other (program inversion).** `yield` in place of a write gives one record each time someone asks. `record = yield` in place of a read takes one record with each `send`. Call `next` once before the first `send`, so that the program runs to its first read. Send `None` to mark the end, and catch the `StopIteration` that this last `send` raises. Only the reads or the writes change. The loops stay. A paused generator can't be saved, and `pickle` raises `TypeError`. So this fits a single run.

**Many sequences in one stream (an interleaving clash), or work that outlives a run.** Take what the process remembers out of the code, and pass it in as data. This is its state vector.

```python
from dataclasses import dataclass

@dataclass
class ParcelState:
    """Everything that the process of one parcel has to remember."""
    at: str = "START"   # the place where it waits: START, SCANS or END
    scans: int = 0
    stray: int = 0      # events that didn't fit where they came
```

```python
def parcel_process(state: ParcelState, event: str) -> None:
    """PARCEL-EVENTS = COLLECTED, SCAN*, then DELIVERED or RETURNED. STRAY at every place."""
    if state.at == "START" and event == "COLLECTED":
        state.at = "SCANS"
    elif state.at == "SCANS" and event == "SCAN":
        state.scans += 1
    elif state.at == "SCANS" and event in ("DELIVERED", "RETURNED"):
        state.at = "END"
    else:
        state.stray += 1   # counted, and nothing else changes
```

| Waits at | Allowed next | Then waits at |
| --- | --- | --- |
| START | COLLECTED | SCANS |
| SCANS | SCAN | SCANS |
| SCANS | DELIVERED or RETURNED | END |
| END | nothing | |

Every row of the table has a branch, and every other combination reaches the last one. The main program finds the state by the parcel's id, calls the process and stores the state again. In a database, the state is a few columns on the parcel's row.

A process with a single place to wait doesn't need `at`. It keeps its key and its totals. The group's loop then turns into "has the month changed?". That is fine here, as long as the docs keep the structure that this code carries out.

## Rules

The architect has the same rules in the same words. Argue with the reason, not with the rule.

1. **Describe every stream that the program reads or writes, as its owner understands it. Use only sequence, selection and iteration.**
   - Why: the empty group, the optional part and the last group become visible before there is code.
   - What breaks: every boundary is found by hand, and each fix adds a condition.
2. **Derive the program's structure from all of its streams, not from one. Keep only the parts that handle one stream, and that stream's structure must come back.**
   - Why: the output has groups of its own, and they need a place in the program.
   - What breaks: output is written from inside the input's loops, with an extra test here and there.
3. **Never bend a structure to make parsing easier. Read further ahead, or backtrack.**
   - Why: each alternative has work of its own. When two are merged, that work has no place.
   - What breaks: the code finds out the difference later, with a flag.
4. **Give every operation one place, chosen by how often it happens. Close a group at the end of its own component, never from inside the next group.** Two tests on a key are fine: as the condition of the group's own loop, on the record read ahead, and as "has the key changed?" in a process with saved state, when the design keeps the structure that it carries out.
   - Why: work that happens once for each group has no home in a flat loop over records.
   - What breaks: the closing code is there twice, inside the loop and after it. Forget the second one, and the last group is gone.
5. **Read once after opening, and once after each record is used. Every condition tests the record that was read ahead.** When the next record isn't enough to decide, rule 3 applies.
   - Why: only the next record tells whether a group goes on. It has to be in hand, and not yet used.
   - What breaks: records are used twice or skipped, and flags such as `first_time` appear.
6. **Name every structure clash, and write down how it is resolved: programs joined by a stream, a sort or saved state, or everything held in memory when it fits.**
   - Why: a clash comes from the data. Rewriting the loop doesn't remove it.
   - What breaks: one loop tracks two kinds of group, and the next developer adds one more flag.
7. **Do nothing that can't be undone in a posited branch, which the program only assumes to be right. Hold the group's output until the deciding record has been read.**
   - Why: people and other systems act on what they see.
   - What breaks: a held group goes out, or a run that stops halfway leaves half a group behind.
8. **Decide for each stream what happens to a record that fits nowhere. Refuse the whole stream when it can go back to its owner. Give the record its own branch when the stream can't be refused.**
   - Why: code that is written from a structure assumes that the structure holds.
   - What breaks: the first odd record makes it do something that nobody chose.
9. **Check counts, totals and identities as operations of their own. A legal shape can carry wrong values.**
   - Why: a structure describes order and grouping, and nothing else.
   - What breaks: a file with a wrong total is accepted, because every record is in its place.

Free to choose: the notation, the language, how the programs run, where saved state lives, and how a structure gets checked.

## Steps

**Plan**

1. Take the structure of each stream from the design, and hold it against real records when there are any. When a structure is missing, ask the architect. One sample file doesn't show everything that the stream may contain.
2. Project the program structure onto each stream (rule 2). When the design has no program structure, make one. Pair the components from the top down, two streams at a time. Two components correspond when they occur equally often, in the same order, and the output can be produced from what has been read so far. The components above them have to correspond too, and be the same kind.
3. Name every clash, and every group that is decided late. Sort the side effects with the table above. When a clash splits the program, take the next steps for each part.
4. List the operations in any order: reads, writes, calculations, checks.
5. Give each one its place. Ask how often it happens. "Once for each route, after its parcels" is the end of the route's loop. When an operation has no obvious place, stop. The program structure is most likely wrong.
6. Write the condition of each loop and each branch, in terms of the record that was read ahead.
7. List the tests.

**Build**

1. Write the shape check, or the branch for odd records.
2. Write the loops and the branches. Name each one after its component.
3. Put the operations in their places.
4. Keep each program free of the other one's groups.

**Hand over**

1. Read your code back. Every loop is an iteration. Every `if` on the kind of record is a selection. Everything else is a sequence. Draw what comes out, and put it beside the stream's structure. The two have to match.
2. Tell the design engineer where the code is flatter than the structure, and which structure it carries out.
3. Say what a rerun does with earlier output, and what the first run does with state that was saved before your change.

## Tests that prove it

| Test | What it proves |
| --- | --- |
| Each iteration with zero, one and many. Put an empty group last | Empty groups and last groups |
| A stream with nothing between its first and last record | The empty case at the top |
| Each branch of each selection | Every alternative has its own work |
| An unknown record, one in the wrong place, and a stream that is cut short | Odd records are refused or counted, as decided |
| A legal shape with a wrong total | The value checks |
| A group that is refused at its end | Nothing of it has left |
| A group that crosses the other boundary | Both totals are right |
| Every event at every place where the process can wait | Allowed ones move it on. All others are counted and change nothing else |
| The input in several runs, with the state stored and loaded in between | The same result as one run over everything |
| The same run twice | The output is replaced, not doubled |

Projection is a check on paper. It proves the structure, not the operations. That is what the tests are for.

```python
def test_empty_last_route_gets_its_line() -> None:
    manifest = [
        Record("HEADER", "2027-03-01"),
        Record("ROUTE", "North"), Record("PARCEL", "P1", 700), Record("PARCEL", "P2", 200),
        Record("ROUTE", "South"),
        Record("TRAILER", number=2),
    ]
    assert loading_list(iter(manifest)) == [
        "North: 2 parcels, 900 g",
        "South: 0 parcels, 0 g",
        "2027-03-01: 2 parcels",
    ]
```

## What a break looks like

The most common one is the control break. **This code is wrong:**

```python
from typing import Optional

def lines_by_key_change(records: list[Record]) -> list[str]:
    lines: list[str] = []
    current: Optional[str] = None
    parcels = 0
    for record in records:
        if record.kind == "ROUTE":
            if current is not None:                  # already inside the next route
                lines.append(f"{current}: {parcels}")
            current, parcels = record.text, 0
        elif record.kind == "PARCEL":
            parcels += 1
    return lines                                     # the last route has no line
```

| In the code | What it hides | What to do |
| --- | --- | --- |
| `previous_key`, `current`, closing code repeated after the loop | A control break | One loop inside the other |
| `first_time`, `in_group`, a `try` that finds the end of a group | Reads in the wrong place | Read ahead |
| Two "has it changed?" tests in one loop, such as week and month | A boundary clash | Two programs and a stream |
| Look-ups in other collections to get the order right | An ordering clash | A sort with a name |
| A dictionary that rebuilds groups which an earlier step flattened | A split by step instead of by group | Keep the group whole, and close it where it ends |
| A write to live data before the group's last record | A side effect inside a posit | Hold it back |
| An `else` that nobody decided on | Odd records that vanish | Refuse them, or count them |

Not a break:

- A key as the condition of the group's own loop, such as "while the day read ahead is in this month".
- "Has the month changed?" in a function that gets its saved state passed in, when the docs show the structure.
- Output at the end of a group that is decided late.
- Everything in memory, when it fits and the clash is named.

## When to push back

| You find | Bring this as proof | Ask for |
| --- | --- | --- |
| Real records that break the agreed structure | The records, and the place where the shape check stops | A new answer from the stream's owner |
| An operation without an obvious place | The operation, how often it happens, and the components that it falls between | Another look at the program structure |
| A group in the output that the input doesn't mark | An input in which that group is empty, and so missing | A record for it, from the input's owner |
| One program for groups that cross, or for another order | The items of both streams, side by side | A split, or a written decision to hold the data in memory |
| Two programs where one run holds everything | The largest real size | One program, with the clash still named |
| Output before the deciding record | What is left behind when the run stops between the two | Output that waits |
| No groups, or no stream that decides the shape | The structure on one line | The plain loop, or functions by what they compute |

## Watch for

- **Your own first draft.** A loop over records easily turns into a control break, because so much existing code looks like that. Check for it before you hand over.
- **A computed group can be empty too.** An order line with the quantity zero gives no labels. Test it.
- **A sort key that is too short.** The next program expects each group in one piece, and a fixed order inside it. Sort by both.
- **A rerun that adds.** Replace the output of the same day, also in files that a later program reads.
- **Old saved state.** After a change, it may lack a field or stand at a place that no longer exists.
- **A guess about a misfit.** An event that arrives at the wrong place gets counted and shown to someone. It never gets applied to whatever seems closest.

## Done when

- Every loop and every branch has a name from a structure, and the docstring shows that structure.
- Your code, read back, gives the structure of every stream.
- No operation is written twice, except the read.
- The tests in the table that apply are there, and they pass.
- Nothing leaves a group before the record that decides about it.
- The same run twice gives the same output.
- The design engineer knows which structure stands behind code with saved state.

## Then open

- `agent_onboarding/default/engineer/skills/testing_discipline.md` to turn the table of tests into a suite.
- `cache/construction/test_driven.md` when tests come first. The structures give you the list.
- `cache/processing/pipes_and_filters.md` when you join several programs by streams.
- `cache/describing/state_machines.md` when a process has many places to wait.
- `subjects/what_happens_when_it_fails.md` for runs that stop halfway or run twice.
