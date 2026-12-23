# Information hiding: coding version

Purpose
- Write parts that can change inside without breaking the code that uses them.

Use it when
- You are about to return, send or save something that shows how a part works inside.
- The design entry or the design ticket names information hiding.
- You write or change an interface that other code calls.
- The same sum, format or constant shows up in a second place.
- You call a database or an outside provider.
- You want to build an identifier, a link or a file name out of parts that mean something.
- A small change keeps forcing edits in the same other files.

## Don't use it when

- **The code is thrown away soon,** such as a one-time migration or a prototype.
- **The program is small, one person keeps it, and nothing outside is involved.** Data that everybody can see is easier to read. When a decision changes, a search finds every place that knows it.
- **Only one place knows the decision already.** Hiding it saves nothing.
- **The change is a guess.** A plain class with a clear name can be split later.
- **There is one caller and one version, in our own code.** Call the class directly.

## What it looks like in code

- A part's **secret** is a decision that no other code depends on: how a thing is stored, which provider is called, who comes first. It has nothing to do with security.
- A part's **interface** is its promise: everything that other code may rely on.
- The test is a change. When the decision changes and you only edit the part that hides it, it was hidden.

**Private is not hidden.** The field is private here, and every caller still knows how the doors are laid out:

```python
from typing import Optional


class Station:
    def __init__(self) -> None:
        self._doors: list[Optional[str]] = [None] * 40

    def doors(self) -> list[Optional[str]]:
        return self._doors


station = Station()
station.doors()[30] = "parcel-7"  # every caller has to know that the large doors start at 30
```

**Hidden.** The caller talks about parcels, sizes and codes. The doors can get new numbers or be picked in another order, and no caller changes:

```python
import secrets
from dataclasses import dataclass
from typing import Union


@dataclass(frozen=True)
class Reserved:
    code: str


@dataclass(frozen=True)
class NoRoom:
    size: str


class Station:
    """Promise: a code opens only the door with its own parcel, and only once.
    Asking again for the same parcel gives the same code.
    Not promised: which door opens, or what a code looks like."""

    def __init__(self, size_of_door: dict[int, str]) -> None:
        self._size_of_door = dict(size_of_door)
        self._door_for: dict[str, int] = {}
        self._code_for: dict[str, str] = {}

    def reserve(self, parcel: str, size: str) -> Union[Reserved, NoRoom]:
        if parcel in self._code_for:
            return Reserved(self._code_for[parcel])
        taken = set(self._door_for.values())
        free = [door for door, s in self._size_of_door.items() if s == size and door not in taken]
        if not free:
            return NoRoom(size)
        code = secrets.token_urlsafe(16)
        self._code_for[parcel], self._door_for[code] = code, min(free)
        return Reserved(code)

    def open(self, code: str) -> bool:
        """Open the parcel's door. False means that the code is unknown or was used."""
        return self._door_for.pop(code, None) is not None
```

**At the edge,** the database's errors become answers that a caller can act on:

```python
import sqlite3


def save_reservation(db: sqlite3.Connection, station: str, door: int, parcel: str) -> str:
    """Say "saved", "taken" or "try again later". The table's key is (station, door)."""
    try:
        with db:  # saves everything, or nothing
            db.execute("INSERT INTO reserved VALUES (?, ?, ?)", (station, door, parcel))
    except sqlite3.IntegrityError:
        return "taken"
    except sqlite3.OperationalError:  # the database could not do the work, for example it was locked
        return "try again later"
    return "saved"
```

- A closed connection raises another error. That is a bug, so it goes through.
- `OperationalError` also covers some mistakes in the SQL itself. Narrow it in real code, or a typo gets reported as an outage.

**Inheriting gives the parent's secret away.** Every read should be in the log, and one isn't:

```python
class LoggedPhones(dict[str, str]):
    def __init__(self, numbers: dict[str, str]) -> None:
        super().__init__(numbers)
        self.log: list[str] = []

    def __getitem__(self, customer: str) -> str:
        self.log.append(customer)
        return super().__getitem__(customer)


phones = LoggedPhones({"c1": "555-0100"})
assert phones["c1"] == phones.get("c1") == "555-0100"
assert phones.log == ["c1"]  # two reads, one entry
```

- `get` doesn't call your `__getitem__`. How `dict` works inside is its secret, and this class bet on it.
- Every read returns the right number, so every test that checks numbers passes.

Hold the dictionary instead. Then there is one way to read, and it logs:

```python
from typing import Optional


class Phones:
    """Promise: every read is logged with its reader. Secret: where the numbers are kept."""

    def __init__(self, numbers: dict[str, str]) -> None:
        self._numbers = dict(numbers)
        self._log: list[tuple[str, str]] = []

    def number_for(self, customer: str, reader: str) -> Optional[str]:
        self._log.append((reader, customer))
        return self._numbers.get(customer)
```

**Three ways to write an interface down**
- A docstring and tests. That is enough for one class.
- A `Protocol`. A version only needs the right methods. It doesn't inherit anything, and only the type checker looks at it.
- An abstract base class. It refuses to create an object that misses a method.

## Rules

The architect's version has the same rules in the same words. Use the numbers when you argue.

1. **One part knows each decision.** A decision that is likely to change is known by one part. When two parts have to agree on it, it isn't hidden yet. Merge the parts, or move the decision into one of them.
   - Why: the price of a change depends on how many places know the decision, not on how hard the new code is.
   - What breaks: two places read the same number in two ways. Nothing crashes.
2. **Callers use only what is promised** (program to an interface, not an implementation). A caller never reads a private name, never takes a returned value or an identifier apart, never works out the part's rule a second time, and never checks which version it got. It never relies on an order, a timing or a format that nobody promised.
   - Why: what callers rely on can't change anymore, whether anybody promised it or not.
   - What breaks: a change inside one part breaks code that never touched it.
3. **Interfaces use the caller's words.** What goes in and what comes out is in the words that the caller thinks in. It never has the shape of the storage, and it never uses an outside provider's words. The one exception is a layout that several parts need for speed. It becomes part of the interface on purpose, written down as a promise.
   - Why: a value with the shape of the storage carries the decision to everyone who reads it. An interface with a provider's keys and codes carries the provider's decisions.
   - What breaks: there is an interface, and a new provider still changes every caller.
4. **Never hand out what you protect.** A part returns a copy or a value that can't be changed, never its own data that a caller could change.
   - Why: a caller that holds the real list can change it, and then the part can't keep its own rules. The caller also learns that "first in the list" means "next".
   - What breaks: an entry is gone, and the part never knew. Later the order changes, and every caller that took the first entry is wrong.
5. **Translate at the edge.** Errors, codes and identifiers from an outside system become the part's own outcomes before they leave it. A bug in our own code is not an outcome. It stays an error.
   - Why: a caller that catches the database's errors depends on the database. And a bug that is reported as "try again later" is hidden from the people who have to fix it.
   - What breaks: you replace the database, and the screens have to change.
6. **Hide how, never what the caller needs to act.** Every case that needs a different next step has its own outcome. A failure never comes back as a "no".
   - Why: "taken" means offer something else. "Try again later" means wait a moment. A caller that can't tell them apart does the wrong one.
   - What breaks: during a short outage, people are sent away from free doors.
7. **Write the promise down.** It says what each value means, which outcomes there are, in what order results come, how long a value stays good, what a failure means, and whether a call is safe to repeat. What isn't written isn't promised. Where callers would guess, write "not promised".
   - Why: callers fill every gap by looking at what the part does today. Then they rely on it, and it isn't yours to change anymore.
   - What breaks: you speed up a list, its order changes, and a report is wrong. Nobody had written the order down.
8. **What has left the code is a promise.** A decision inside a link, a file, an export or a letter is out of reach. Old values keep their old meaning, and are never read with the new one. An old form goes when that is agreed and nothing uses it anymore. Only the owner makes an exception.
   - Why: nobody can edit a message on somebody's phone.
   - What breaks: an old value, read with the new meaning, points to another real thing. Every check that asks "does this exist?" passes.
9. **A secret changes freely, a promise changes by agreement.** A part's secret can change without asking anyone. A promise needs everyone who relies on it, and the owner when it reaches the people who use the system. When they can't all move at once, add the new way beside the old one, move the users, then remove the old one (parallel change).
   - Why: the users of a promise can't all be changed in the same edit, and some of them aren't code.
   - What breaks: a change that looked private breaks links, exports or another team's code.
10. **Hold a part, don't inherit from it** (composition over inheritance). Reuse a part by holding it and calling what it promises. Inherit only from something that was made for it: a small interface, a documented hook of a framework, a family of errors, or a true subtype that can replace its parent everywhere.
    - Why: a subclass depends on when its parent calls the method that it overrides. That is the parent's secret. And every other method comes along too, with its own way around your rule.
    - What breaks: the parent changes inside, and a subclass stops working. Its tests never touched the method that changed.
11. **Don't reach through one part to get to another** (Law of Demeter). Ask the part that you have, or take the value that you need as input. This is about structure that can change. It doesn't apply to published values such as dates, to calls that return the same object, or to plain records whose fields are the promise.
    - Why: which part holds which is a decision too, and each step of the chain teaches it to the caller.
    - What breaks: contact details move to another part, and code that only wanted a phone number has to change.
12. **A separate interface earns its place.** It needs a second version, an outside system behind it, a test that needs a stand-in, or another team on the other side. Without one of these, callers use the part directly. With several versions, one place chooses which one runs.
    - Why: people open two files to see what one call does. And adding the interface later is a small edit.
    - What breaks: nothing. It is only more to read.
13. **Hide what is known to change, not what might.** A planned change, an outside system, an expected failure and a rule that people argue about are evidence. Without evidence, write plain code that is easy to change, and hide the decision when the second reason to change it arrives.
    - Why: a hidden decision costs reading and upkeep, whether the change comes or not.
    - What breaks: the change that does come cuts across the parts that were built for another one.
14. **Hidden is not protected.** Who may see or do something is a promise, and it is checked on every request. A private name or a token without meaning is not an access check.
    - Why: hiding asks who has to know a decision. Access asks who may see or do something.
    - What breaks: nobody can read the pickup code, and whoever holds it can still open the door.

## Steps

**Plan**
1. For each edit, ask two questions. Whose secret does it touch? Does it change a promise?
2. When it touches only the secret of the part that you work in, go ahead. When it changes a promise, or another part's secret, the design has to allow it first. Ask the architect.
3. Search for every place that knows the decision: constants, sums, formats, sort orders. Include what is outside the code: links, exports, scripts, instructions for staff.
4. Write the interface before the code behind it. Its docstring answers the questions in rule 7, and says what isn't promised.

**Build something new**
- Return the answer that the caller needs, not the data to work it out from.
- Give code only the values that it needs. A reminder needs a phone number and a time, not the whole parcel.
- When a caller only has to keep a value and hand it back, make it a value without meaning (an opaque token).
- For a list in pages, let the token stand for the last entry that was shown, not for a page number. When someone adds an entry in between, nothing is repeated or skipped.
- When a call can be repeated after a lost answer, let the caller send an identifier, and return the first outcome.
- Choose between versions in one place, near the start of the program, and pass the chosen one in (dependency injection). A few lines of setup are enough.

**Build, when many places know the decision already**
1. Find every place.
2. Write the interface that the callers need, in their words. Leave the old decision behind it.
3. Move the callers one at a time. Run the tests after each one.
4. When no caller uses the old form anymore, make it private, and add a check to the build.
5. For what has left the code, read old values with their old meaning, and move their users. The old way ends when that is agreed and nothing uses it anymore. Only the owner makes an exception. It can still be running at step 7.
6. Make sure that the design names the secret and the promise.
7. Now change the decision, not earlier.

Step 5 in code. The old codes contained a door number, and the doors got new numbers:

```python
from typing import Optional

PARCEL_BEHIND_OLD_CODE = {"S7-14": "p1", "S7-15": "p2"}  # written down before the numbers changed


def parcel_for(code: str, parcel_behind: dict[str, str]) -> Optional[str]:
    """None means that the code has expired. An old code is never read with the new numbers."""
    if code in parcel_behind:
        return parcel_behind[code]
    return PARCEL_BEHIND_OLD_CODE.get(code)
```

- From here on the code works with the parcel, never with the door number.
- The old meaning is a promise now. One part keeps it for as long as old codes can arrive.

**Build, when you take inheritance out**
1. Give the class a field that holds an instance of the old parent.
2. Let each method that callers use forward to that field.
3. Drop the inheritance.
4. Delete the forwarding methods that no caller uses.

**Hand over**
- Say which secret changed. The design entry stays true, and the context docs change.
- Or say which promise changed, and who agreed to it.
- Say where an old way still works, and what ends it.
- Say which leaks you found and left alone.

## Tests that prove it

| What has to hold | The test |
| --- | --- |
| The decision is hidden | Run the same checks on two versions of the part, or on the old one and the new one while you switch. All of them pass on both. |
| Callers don't know it | Change the decision. Only its part and that part's tests need an edit. |
| Outcomes can be told apart | Write one test for each outcome. Cause an outage, and show that it doesn't look like a "no". |
| A bug stays an error | Close the connection first. The error comes through. |
| A refusal leaves nothing behind | Cause a refusal, then count what is stored. |
| A call is safe to repeat | Send it twice. Same answer, one change. |
| The order holds | Add an entry while someone pages through a list. Nothing is repeated or skipped. |
| Nobody can change the inside | Change what you got back, then ask again. The part didn't change. |
| Old values keep their meaning | Use a value from before the change. It reaches the same thing. An unknown one gets "expired". |
| A rule has no way around it | Try every way to read. Each one is in the log. |

The same checks for every version, with the hidden `Station` from "What it looks like in code":

```python
def check_station(station: Station) -> None:
    first = station.reserve("p1", "small")
    assert isinstance(first, Reserved)
    assert station.reserve("p1", "small") == first  # asking again is safe
    assert station.reserve("p2", "small") == NoRoom("small")
    assert station.open(first.code)
    assert not station.open(first.code)


check_station(Station({1: "small", 2: "large"}))
check_station(Station({71: "small", 70: "large"}))  # new numbers, same checks
```

A check for the build. It finds private names that are read from outside:

```python
import ast


def private_reads(code: str) -> list[int]:
    """Line numbers where the code reads a private name of something other than self."""
    lines: set[int] = set()
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Attribute) and node.attr.startswith("_") and not node.attr.startswith("__"):
            if not (isinstance(node.value, ast.Name) and node.value.id == "self"):
                lines.add(node.lineno)
        elif isinstance(node, ast.ImportFrom) and any(a.name.startswith("_") for a in node.names):
            lines.add(node.lineno)
    return sorted(lines)
```

- A finding is a place to look at, not a proof.
- It can't see code that relies on an order, on timing, or on what a value means. For those, read the caller with the interface beside it.

## What a break looks like

| In the code | How the decision gets out | Repair |
| --- | --- | --- |
| A method returns `self._items` | Callers can change it, and they learn its order | Return a tuple or a copy. Better, answer the question that the caller has. |
| Callers do sums with what they get back | The value has the shape of the storage | Return the result of the sum. |
| A caller catches `sqlite3.IntegrityError`, or checks a provider's code | Outside errors come through | Translate them at the edge. |
| A provider's client or the database driver is imported in many files | Everyone knows the outside system | One part in front of it, and only that part imports it. |
| `code.split("-")`, or a check on the first letter of an identifier | The identifier means something | A value without meaning, and an operation that answers the question. |
| The same choice is made in two places | A caller repeats the rule | Ask the part that owns the rule. |
| `station._doors` outside the class, `from x import _y`, or a test that sets private fields | A caller reads the inside | Add the operation that it needs. |
| Code takes `[0]`, or expects the order in which things were added | A caller relies on what it saw | Promise the order, or add an operation that returns the one that is meant. |
| `parcel.customer.contact.phone` (Message Chains) | The caller knows who holds what | Take the phone number as input, or ask the parcel for it. |
| A subclass of `dict`, `list` or a provider's client overrides one or two methods | It bets on how the parent works | Hold it. |
| A subclass overrides a method only to raise an error (Refused Bequest) | It doesn't want what it inherits | Hold the parent, and offer only what you promise. |
| `isinstance` on a version | The caller knows which version it has | Put the case into the operation or its outcomes. |
| Half of a class only calls one other class (Middle Man) | It hides nothing that will change | Take it out, and call the part that knows. |
| An old link, export or script contains a position or a number | The decision has left the code | Keep its old meaning, and move its users. |

**In the history**
- `git log --name-only` lists the files of each commit. Count the pairs that keep changing together.
- A strong pair is a question, not a verdict. Open those commits and ask which decision they changed. When it is the same one each time, the two files share a secret. When it isn't, there is nothing to fix.
- One part that changes for many different reasons holds several secrets (Divergent Change).
- One change that needs small edits in many parts is one secret that has spread (Shotgun Surgery).

## When to push back

| What you find | The proof to bring |
| --- | --- |
| The interface lacks an outcome | The case, and what a caller does wrong without it |
| The interface has the shape of the storage or of one provider | A second version that would have to fake something to fit |
| A "secret" has already left the code | The links, files, exports or instructions that contain it |
| A change that should stay in one part spreads | The files that one change had to edit, and the decision that they share |
| Two parts share one secret | The commits in which both changed for the same reason |
| Callers rely on more than the design promises | The callers, and the order, timing or format that they use |
| The design hides something that nobody plans to change | One caller, one version, and no change to it so far |
| A boundary costs too much time | A measurement, and the layout that would become a written promise |

- **Not a reason: you would build the inside in another way.** The inside is yours. Change it without asking, as long as every promise holds.
- **When the code has made a secret public, the code gets fixed.** Don't ask for a design that excuses it.

## Watch for

- **You see more than what is promised.** Reading a part's code shows what is there today. Before you use something, find it in the interface. If it isn't there, ask for it.
- **A wrapper that passes the storage's values on.** It is a new layer, and it hides nothing.
- **A token that can be read.** Base64 is an encoding. When people can take a value apart, they will.
- **A token that is a key.** Whoever holds it can use it. Write down what it allows, when it ends, and how its use is logged.
- **A shared helper for two parts.** When they compute something alike for different reasons, let each part keep its own copy. One helper turns two secrets into one shared decision.
- **A record that travels between parts.** Removing a field, renaming it, or changing what it means changes a promise.
- **Counting dots.** `parcel.sent_at.date().isoformat()` is fine, because a date is a published value. One call on `parcel.customer` can already be one too many.
- **Underscores in Python.** One underscore says "not public". Two protect against a clash with a subclass. Neither one stops a caller, so a review and a check in the build have to.
- **No answer over a network.** The call may or may not have worked. Ask again with the same identifier, if the other side recognizes it, and never report it as a "no".

## Done when

- You can say the part's secret in one sentence and its promise in one sentence. The docstring says the promise, and what isn't promised.
- A change to the secret edits one part and its own tests.
- No caller reads a private name, does sums with internal values, or catches an outside system's errors.
- Every outcome that needs a different next step has a name and a test.
- Nothing that leaves the system contains a decision that may change.
- Old values that are still out there have a test that keeps their meaning.
- The check for private reads runs in the build.
- Every separate interface has a second version, an outside system, a stand-in or another team to show for it.

## Then open

- `cache/principles/refactoring.md`: when you move a decision that many places know behind one part.
- `cache/principles/grasp.md`: when the question is which part gets which job.
- `cache/principles/solid.md`: when a review argues about how narrow an interface should be.
- `cache/principles/which_one_fits_duplication_and_coupling.md`: when two parts have code that looks alike.
- `cache/objects/adapter.md`: when you fit an outside provider to an interface in the caller's words.
- `cache/objects/facade.md`: when many parts use a tangled subsystem.
- `cache/failure/idempotency_keys.md`: when a call has to be safe to repeat.
- `cache/data/schema_evolution.md`: when stored data or messages change while old readers still exist.
- `subjects/contracts_between_parts.md`: when you agree on an interface with the other side.
- `subjects/security.md`: when the question is who may see or do something.
- `cache/judging/conformance.md`: when the build should check that the boundaries hold.
