# SOLID: coding version

Purpose
- Build code in which the next change touches one place, and breaks nothing that belongs to someone else.

Use it when
- One request means edits in many places, or it breaks something that belongs to other people.
- The same `if` on a type code is in several functions.
- You add a second implementation of an interface, or a test double.
- Code with business rules imports a provider's library, or reads its status codes.
- A caller gets an object with far more operations or data than it uses.
- The design entry or the design ticket names SOLID.

## Don't use it when

- One group of people asks for every change, and the code is small. It already has one reason to change.
- The code is a script, a prototype or a one-time migration, or nobody touches it.
- The only reason is a possible future. Don't build for a need that nobody has asked for (YAGNI, "You Aren't Gonna Need It").

Simple, direct code is enough there. Use the principles where changes really land, not in every class at once.

Cheap moves cost almost nothing, and make the code easier to change. Do them now, where they fit:
- two groups' rules in two functions
- a table for variants that differ only in data
- a collaborator that gets passed in, not created inside
- a contract test for an interface that already has two implementations
- a provider's words in one adapter

Machinery waits until a real change needs it:
- an interface for a second implementation that nobody asked for
- a plug-in mechanism
- narrow interfaces for callers that don't exist
- a factory for objects that are created once, at start-up
- an abstraction for every class, "just in case"

One of the five principles isn't a matter of choice. Four of them are judgments about structure, and you can decide that one doesn't pay here. Liskov Substitution is about correctness. Wherever a caller can get one implementation in place of another, a broken promise is a bug. Test doubles count as implementations.

## What it looks like in code

- Modules are named for business areas and the people they serve, not `utils`, `helpers` or `manager`.
- The variants stand in one table or registry. No other function tests for them.
- Each kind of caller is written against the few operations that it uses.
- Adapters import the application's interfaces. Modules with rules import no provider, no database library and no adapter.
- One wiring module (the composition root) creates the concrete objects at start-up and passes them in. It holds no rules.
- One contract test runs against every implementation.

None of this asks for classes, or for many files. A module here is any unit that changes as a piece: a function, a class, a file or a package. Three well-named functions in one file are already separate.

**Look-alikes for different people stay apart.**

```python
from datetime import datetime, timedelta

REFUND_AFTER = timedelta(hours=1)

def refund_due(promised: datetime, delivered: datetime) -> bool:
    """Refund policy, decided by the office. It compares exactly."""
    return delivered - promised > REFUND_AFTER

def lateness_label(promised: datetime, now: datetime) -> str:
    """Courier screen, decided by the couriers. Separate from refund_due on purpose."""
    hours = max(now - promised, timedelta()) // timedelta(hours=1)
    return f"{hours} h late"
```

With one shared `hours_late()` helper, the couriers' wish to round down would also change the refunds. A parcel that is 65 minutes late would get none, and no test of the screen would show it.

**A job gets functions for what it needs, and only the data that it uses.**

```python
from dataclasses import dataclass
from datetime import date
from typing import Callable

@dataclass(frozen=True)
class ParcelDue:
    phone: str
    locker: str

def remind(due_on: Callable[[date], list[ParcelDue]], send: Callable[[str, str], bool], day: date) -> int:
    """Text everyone with a parcel due that day. Return how many texts were accepted."""
    return sum(send(parcel.phone, f"Your parcel waits in locker {parcel.locker}.") for parcel in due_on(day))
```

A test passes two small functions. The job can't leak a home address, because it never gets one.

**The interface speaks the language of the rule.**

```python
from typing import Optional, Protocol

class PaymentGateway(Protocol):
    """False inversion: the provider's payload and status words, behind an abstract name."""
    def submit(self, payload: dict[str, str]) -> dict[str, str]: ...

class Deposits(Protocol):
    """Inverted: the rule's own words. The module with the rule owns this interface."""
    def take(self, order: str, cents: int) -> Optional[str]:
        """Return the payment's reference, or None for a refusal. A refusal charges nothing.
        Raise TimeoutError when no answer comes. Then nobody knows whether it was charged."""
    def refund(self, reference: str) -> None:
        """Pay the deposit back, at most once for each reference."""
```

With the first one, the rule still has to know the provider's field names and its status words.

**One contract, a test double and the real adapter.** The adapter turns the database's error into the one that the contract names. The contract test is under "Tests that prove it".

```python
import sqlite3
from typing import Optional, Protocol

class LockerTaken(Exception):
    """The locker already holds a parcel."""

class Lockers(Protocol):
    """reserve() keeps a free locker. For a taken one it raises LockerTaken, and nothing changes."""
    def reserve(self, locker: str, parcel: str) -> None: ...
    def holder(self, locker: str) -> Optional[str]: ...

class FakeLockers:
    """The test double. It keeps the same promises as the real store."""
    def __init__(self) -> None:
        self._held: dict[str, str] = {}

    def reserve(self, locker: str, parcel: str) -> None:
        if locker in self._held:
            raise LockerTaken(locker)
        self._held[locker] = parcel

    def holder(self, locker: str) -> Optional[str]:
        return self._held.get(locker)

class SqlLockers:
    """The adapter. The primary key guards the promise, also when two callers write at once."""
    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db
        self._db.execute("CREATE TABLE IF NOT EXISTS held (locker TEXT PRIMARY KEY, parcel TEXT)")

    def reserve(self, locker: str, parcel: str) -> None:
        try:
            with self._db:
                self._db.execute("INSERT INTO held VALUES (?, ?)", (locker, parcel))
        except sqlite3.IntegrityError as error:
            raise LockerTaken(locker) from error

    def holder(self, locker: str) -> Optional[str]:
        row = self._db.execute("SELECT parcel FROM held WHERE locker = ?", (locker,)).fetchone()
        return row[0] if row else None
```

## Rules

The design entry says what a part promises, not which classes it has. So the last column is yours to decide.

| Principle | What has to hold | What you're free to choose |
| --- | --- | --- |
| Single Responsibility (SRP) | A module changes for one group of people. One group's rule isn't scattered over modules that always change together | A function, a class, a file or a package, and how many of them |
| Open-Closed (OCP) | A new case of the kind that you prepared for means an edit in one deliberate place | A table, functions, an interface or plug-ins. Which kind of change you prepare for |
| Liskov Substitution (LSP) | Every implementation passes the same contract test. No caller checks which one it has | How each one works inside. Optional arguments and stronger promises |
| Interface Segregation (ISP) | Each kind of caller is written against an interface that holds only what it uses | How many classes serve the roles. A protocol or a function |
| Dependency Inversion (DIP) | Modules with rules import no detail that changes for outside reasons. The interface is in the rule's words. Only the wiring code names concrete adapters | Where the files are. Whether you wrap a stable library (usually not) |

**Single Responsibility Principle: one reason to change**

A reason to change is a person or a group that asks for changes for one business reason. It doesn't mean "does one thing". A module can do several related things for one group, and a single method that mixes two groups' rules has two reasons. One person can ask for two groups: when the same owner asks for the refund rules and for the couriers' screen, that's still two reasons. Bug fixes, refactoring and speed work don't count as reasons.

1. **Give each group's rules their own home.** A function is enough at first. Split files when real requests show the lines. Why: a request then touches one place, and only the people behind that rule have to agree. Without it, a change to a screen also changes a policy, and nobody decided that.
2. **Don't share code between two groups because it looks the same.** Share a fact that both rely on, such as the length of a return period. Keep the rounding, the limits and the wording apart. Why: each group will ask for its own change. Without it, one group's change breaks the other's rule. Say in the code that the two are separate on purpose, or the next developer merges them.
3. **Keep one group's rule whole.** A validator, a calculator and a coordinator for one rule always change together. Why: what changes for the same reason belongs together. Without it, one decision means edits in three files, and it's easy to miss one.

**Open-Closed Principle: a new case is new code**

Closed means that working code stays untouched when a new case arrives. No design is closed against every kind of change:

| | A new variant | A new question about every variant |
| --- | --- | --- |
| A table, or one switch in one place | A new row, if it differs only in data. Expensive if it behaves differently | Cheap: one column or one function |
| One object for each variant, behind an interface | Cheap: one class and one entry in the registry | Expensive: every class and every test double has to answer |

4. **Choose the side that really grows.** Look at the design, the planned work and the requests that keep coming back. Why: on the wrong side, every change cuts through the abstraction. You pay once to build it, and again to work around it. Write down the sign that would show a wrong choice, such as "each new variant needs a new method on the interface".
5. **Use the cheapest form that carries the difference:**

| The variants | Form |
| --- | --- |
| There's one, and another "maybe one day" | Nothing yet |
| There are two, and no more are coming | One `if` in one place |
| Callers differ in one setting | An argument with a default |
| They differ only in data | A table |
| They differ in one calculation | A table of functions |
| They differ in several behaviors | An interface with one implementation for each variant |
| People outside the team write them | Plug-ins |

   Three variants show the shape of the thing that you abstract, whatever they differ in. The interface comes with the first variant that behaves differently, once that change is agreed, and not before. Why: until then its shape is a guess. Without it, you carry an interface that the real variant doesn't fit.
6. **List the variants in one deliberate place:** a table, a registry or the wiring code. Why: some code always has to name a new variant, and then it's one edit. Without it, you search for every function that tests for one, and it's easy to miss one.
7. **Make the expensive side fail loudly.** With a table or a switch, raise an error for an unknown variant. With an interface, declare a new question on the interface, so that the type checker flags each class that can't answer it. Either way, one test asks every registered variant every question. Why: a forgotten case otherwise takes the default branch and looks right.

**Liskov Substitution Principle: keep the promise**

8. **A replacement expects no more, and provides no less.** Its preconditions (what has to be true before the call) are no stronger. Its postconditions (what is true after it) are no weaker. This covers everything that stands in for something else: subclasses, classes that fit a protocol, duck-typed objects and test doubles. Why: callers rely on the promise, not on the class. Without it, the system fails with one implementation only, and callers start to check which one they have.

| The replacement | Is it a substitute? |
| --- | --- |
| Accepts more, promises more, or adds an optional argument | Yes |
| Adds a required argument, or checks the input more strictly | No. It expects more |
| Skips a check that callers rely on, or gives a weaker result | No. It provides less |
| Raises an error that the contract doesn't name | No. Callers can't handle it |
| Adds a method that makes a forbidden history possible | No. See the next rule |

9. **Keep the promises that hold over time.** An invariant is true at every moment: "no locker holds two parcels". A history constraint limits what may happen between two looks: "a reserved locker keeps its parcel until someone releases it". A new `reassign()` can break that while every old test passes. Build the new operation from the ones that the contract knows, such as release and reserve. Or put it into the contract, and tell every caller. Why: callers also rely on what they saw before, not only on the last answer. Without it, a caller finds its locker given away, and no release shows why.
10. **Write down what the caller may do after the call, and test that.** After "reserved", someone tells the customer. Why: a store that forgets the reservation in a restart gives the right answer, and still breaks the promise. A test that writes and reads back at once doesn't notice.
11. **Don't inherit an operation that you'd have to refuse or weaken.** Give the type its own interface. To reuse the code, hold the other object and call it (composition). Ask what callers do with the object, not whether one thing is a kind of the other in real life. Why: a subclass promises that it can stand in for its parent. Without it, a caller meets `NotImplementedError` at run time.

**Interface Segregation Principle: only what the caller uses**

12. **Give each kind of caller only the operations and the data that it uses.** Group by kind of caller, not by single caller and not by method. One class can serve several roles, and two roles can share a method. Keep one interface when callers use most of it, or when a small class has one or two kinds of caller. Split when a third kind arrives. The line between asking and changing is often a good place to cut. Why: test doubles stay small, a change to the other operations is no reason to check this caller again, and code can't leak data that it never gets. Without it, the test of a small job has to imitate the whole object.
13. **Pass a function when the caller needs one operation.** Why: it's the narrowest interface there is, and a test can pass any other function. Without it, you maintain an interface that says no more than a parameter does.
14. **Don't take a narrow interface for a lock.** Why: it says what the job is written to use, not what it can reach. The object behind it still has every method. Where access has to be limited, pass a separate small object that can't do more. Or run the job as its own process, with a database login that reads only what the job needs. Log each access when the rules ask for it. Without it, the design says "this job can't see that", and it can.

**Dependency Inversion Principle: details depend on rules**

15. **Keep details that change for outside reasons out of modules with rules** (the high-level policy). That means a provider, a database product, a vendor's file format, and anything that a test has to replace. The module with the rule defines the interface that it needs, and the adapter imports it. At run time, the rule still calls the adapter. Sometimes the rule can return its decision, and the code around it acts. Then it needs no interface at all. Why: a change of provider stays out of the rules, and you can test the rules alone. Without it, a provider's change edits business rules, and their tests need patching.
    - Depend directly on stable things, such as the standard library or a mature library. A wrapper costs reading and buys little.
    - With one provider, a cheap test environment and no plan to change, one small function around the call is enough.
16. **Write that interface in the words of the rule.** Its methods take and return the rule's own types. An interface that comes out of the provider's own library doesn't count. Why: the rule depends on whatever its interface names. Without it, you have a false inversion: a change of provider still changes the rule.
17. **Don't take injection for inversion.** Dependency injection decides who creates an object. Dependency inversion decides whose definitions the source code names. Why: a provider's client that comes in through the constructor is still the provider's client. Without the inversion, a change of provider still changes the rule.
18. **Create concrete objects in one place, the wiring code.** Only this module names every concrete class. Use a factory when the program has to create such objects again and again while it runs. Why: swapping an implementation is then one edit. Without it, the concrete names spread, and a swap means edits wherever one of them is created.

## Steps

**Plan, on the design ticket**
1. Say who asks for this change, and which module belongs to them. If the change touches another group's module, say that too.
2. Look at the history of the files, for example with `git log --name-only`. Which ones changed for whom, and which ones changed together? A count is a hint. Read the commits behind it.
3. Say whether the change adds a variant or a question about every variant. Choose the form.
4. List each interface you touch that has two or more implementations, test doubles included. Write its promises: what has to be true before the call, what's true after it, what a refusal looks like, what stays unchanged, and what holds over time. Take what a promise means from the design. If the design doesn't say, ask the architect.
5. List the callers of what you change, and what each kind of caller uses.
6. List the imports that you add to modules with rules.
7. Write what you leave out on purpose, and the sign that would change that. Then nobody adds it later "for consistency".
8. Tell the design engineer which modules appear, move or go, because the context docs name them.

**Build**
1. Pin what the code does today with tests.
2. Move code, don't rewrite it. Take one step at a time, and run the tests after each: first each group's rules into their own functions, then the repeated conditions into a table, then the interface and its adapter, then the narrow roles.
3. Run the contract test against every implementation, new and old. Run an adapter against the provider's test mode, if there is one.
4. Change behavior in separate steps, with their own tests. Name the request in each commit, and keep one request in each. Then the history can show who asks for what.

**Change an interface that callers already use**

When only a name or a parameter changes, and one commit can hold all the callers, change them together. Otherwise:
1. Expand: add the new operation next to the old one. Define the old one by calling the new one, so that they can't drift apart. Let the contract test cover both.
2. Migrate: move the callers one by one.
3. Contract: delete the old operation when a search finds no caller left. Each phase is its own change.

A search only sees your own code base. If other teams, stored links or people use the interface, follow the rule for published interfaces in `cache/principles/refactoring.md`.

**Hand over**
- Which group each new or changed module serves.
- The variants, and the one place that lists them.
- Each promise that is new or changed, with its contract test.
- The import rule, and the check that runs in the build.
- What you left out on purpose, and what would reopen it.
- The pieces that look alike and have to stay separate.

## Tests that prove it

| You claim | The test |
| --- | --- |
| One group's change can't break another's rule | Test the rule just inside, at and just outside its limit. Then change the rounding on the screen. No test of the rule may fail |
| No variant is forgotten | Ask every registered variant every question. An unknown one raises an error |
| Implementations can replace each other | One contract test for all of them. Include the least that a caller may pass in, a refusal with the right error, and the state after the refusal |
| The promise holds over time | Do something, let other operations run, and look again |
| "Done" means done | Read the result through a fresh connection, after a restart. Only the real store can show this |
| "At most once" holds | Let the first answer get lost, so that the adapter tries again. Only one refund gets paid |
| Two callers can't both win | Two callers want the same thing at the same time, on the real store. Exactly one gets it |
| The caller needs no more than its role | Its test double has only the operations of the role. The record it gets has no field that it may not see |
| The rule doesn't know the detail | The rule's tests run without the provider and without patching. The import check passes |
| The adapter translates | A stand-in for the provider refuses. The adapter returns the refusal that the interface names |

The contract test for the lockers from above:

```python
import sqlite3
from typing import Callable
import pytest

MAKERS: list[Callable[[], Lockers]] = [FakeLockers, lambda: SqlLockers(sqlite3.connect(":memory:"))]

@pytest.mark.parametrize("make", MAKERS)
def test_a_taken_locker_is_refused_and_keeps_its_parcel(make: Callable[[], Lockers]) -> None:
    lockers = make()
    lockers.reserve("A1", "parcel-1")
    with pytest.raises(LockerTaken):
        lockers.reserve("A1", "parcel-2")
    assert lockers.holder("A1") == "parcel-1"
```

An import check for the build. Run it on each module with rules. It doesn't see relative imports, imports by name at run time, or a provider's words inside a dictionary, so somebody still reads the method signatures.

```python
import ast

def forbidden_imports(source: str, forbidden: set[str]) -> list[str]:
    """Return the imports in this source code that reach a forbidden package."""
    found: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.extend(f"{node.module}.{alias.name}" for alias in node.names)
    return [name for name in found if any(f"{name}.".startswith(f"{package}.") for package in forbidden)]
```

## What a break looks like

| Sign | What's wrong | Repair |
| --- | --- | --- |
| One file changes for the requests of two groups, in the same lines or through a shared helper | Two reasons to change in one module | Separate it along the groups |
| Several small classes always change together for the same group | One rule in pieces | Merge them |
| Three or more functions compare the same type code | A new variant will be forgotten somewhere. It's fine while the variants are fixed | One table, or one object for each variant |
| Every new variant needs a new method on the interface | Closed against the wrong change | Go back to a table, or to one switch in one place |
| `isinstance` or `type(x) is` in a caller that should only know the interface | A replacement breaks the promise, and the caller works around it | Repair the implementation, or stop treating the two as substitutes |
| An override raises `NotImplementedError`, does nothing, or checks more than its base class. (In the abstract base class itself, raising it is fine) | It isn't a subtype | Its own interface, and composition |
| A bug appears with one implementation only | The same names, but another promise | Run the contract test against both |
| A test double accepts what the real one refuses | The tests pass against a promise that production doesn't keep | Run the contract test against the double too |
| A rule reads `answer["status"] == "queued"` | The provider's words are in the rule | Translate them in the adapter |
| Tests of a rule need patching or a live provider | The rule depends on a detail | An interface in the words of the rule, or a function |
| A small job imports a large package, or gets personal data that it never uses | Its role is too wide | A narrow role with its own record |
| An interface changes every time its only class changes, and no test double uses it | It mirrors the class | Delete it, and use the class |
| A registry or a plug-in point with one entry, long after it was built | The forecast didn't come true | Call the one entry directly |

## When to push back

Bring the change that hurts, not a letter of SOLID. A missing interface isn't a fault by itself.

| The design | Your proof |
| --- | --- |
| Gives one shared piece to two groups | A request from each that pulls it in another direction |
| Splits one rule over several parts | The commits in which all of them changed together |
| Is closed against the wrong change | The last requests, each of which needed a new method on the interface |
| Expects two things to replace each other, and one can't keep the promise | The contract test that fails |
| Has an interface with a provider's words in it | What a change of provider would change in the rule |
| Asks for an interface, a registry or a layer that no agreed change needs | The later change that would add it, and how small that is |

The project's own history counts for more than any rule here. When it shows who asks for what and what changes together, use it.

## Watch for

- **Shapes prove nothing.** A Python protocol describes the shape of a class, and it only helps when a type checker runs. An abstract base class refuses to create an object when its class misses a method. Neither knows what a method does. `isinstance` against a runtime-checkable protocol even accepts a method that takes the wrong arguments.
- **The pull to merge.** Two similar functions look like an easy cleanup. Ask who decides about each one first.
- **The pull to add.** Before you add an interface, a factory or a registry, look on the ticket and in the design for "left out on purpose".
- **A retry inside an adapter.** A refund that's repeated after a timeout can pay twice. "At most once" belongs in the contract and in its test.
- **Services as a cure.** Cutting a system into services doesn't separate the reasons to change.
- **What Python changes.** There's no compile step between modules, so narrow interfaces save no rebuilds. They still pay in small test doubles, easier reading, lighter imports, and less data within reach. And the type checker doesn't complain at callers that never used the changed method.
- **Structure that has lost its reason.** Merge roles that every caller uses in full. Delete a module that only forwards. Take things out in small steps, with the same tests before and after, and say so when you hand over.

## Done when

- You can say which group each changed module serves.
- A new variant means one new entry, plus its own code if it behaves differently.
- Every implementation passes the same contract test, test doubles included.
- No caller checks which implementation it has.
- No module with rules imports a provider, a database library or an adapter, and the build checks that.
- Every new interface or layer answers a change that somebody asked for.
- The ticket says what you left out, and what would bring it back.

## Then open

- `cache/principles/refactoring.md`: to move existing code there in small, safe steps
- `cache/principles/which_one_fits_duplication_and_coupling.md`: similar code tempts you to share it
- `cache/principles/grasp.md`: you don't know which object should own a job
- `cache/principles/information_hiding.md`: callers know too much about storage, formats or timing
- `cache/dependencies/hexagonal.md`: the whole application needs its own interfaces to the outside
- `cache/storage/functional_core.md`: a rule can return its decision, and the code around it acts
- `cache/objects/strategy.md`: several behaviors vary together
- `cache/objects/adapter.md`: you translate a provider's calls and answers
- `subjects/contracts_between_parts.md`: other parts rely on the interface that you change
