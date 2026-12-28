# Singleton: coding version

Purpose
- Use one globally found instance only where a contract demands it, and share objects in a plainer way everywhere else

Use it when
- An interface that you can't change calls your code without passing anything in, and every call has to see the same object
- You find a global accessor, such as `instance()` or `current`, and have to change it or take it out
- A plan says "only one", and it isn't clear whether that means one object, or one at a time for everybody

## Don't use it when
- Several parts only need to share one object. Create it once in the composition root (the setup code at the entry point), and pass it in
- Something may only happen once at a time across several processes. Put that rule at the shared resource, such as the database
- The object would hold something that changes with the user, the store or the request

## What it looks like in code

```python
from threading import Lock
from types import MappingProxyType
from typing import ClassVar, Optional

class TaxTable:
    """One read-only table for each process. Extensions call TaxTable.instance()."""

    _lock = Lock()
    _instance: ClassVar[Optional["TaxTable"]] = None
    _percent = MappingProxyType({"food": 5, "books": 0, "toys": 20})

    def __init_subclass__(cls, **kwargs: object) -> None:
        raise TypeError("TaxTable cannot be subclassed")

    def __new__(cls) -> "TaxTable":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
            return cls._instance

    @classmethod
    def instance(cls) -> "TaxTable":
        return cls()

    def percent(self, category: str) -> int:
        return self._percent[category]
```

- The promise covers one loaded class in one process. A second worker process has its own table and its own lock
- One lock covers the check, the creation and the storing. Every way to get the object goes through it, also a plain call of the class
- There is no `__init__`. Python runs it on every call of the class, even when `__new__` returns the old object. State that is set there gets reset by the next caller
- The table can't change, so it needs no plan for later edits

The plain way shares one object without a global access:

```python
from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

@dataclass(frozen=True)
class Till:
    number: int
    tax_percent: Mapping[str, int]

def open_shop(till_count: int) -> tuple[Till, ...]:
    tax_percent = MappingProxyType({"food": 5, "books": 0, "toys": 20})
    return tuple(Till(number, tax_percent) for number in range(1, till_count + 1))
```

- Every till shows in its constructor what it needs. A test can build a second shop with other values, in the same process

Ways to create the one instance:
- Lazy: at the first call. The first caller waits for it, and gets its failure
- Eager: at startup. A failure shows before any work starts. You pay for it even when nobody uses it
- A ready object in a module: easy to reach, and it lives as long as the module. Look for other constructors and for reloading before you call it unique
- A container's "singleton" lifetime: one shared object for each container. That is sharing, not this pattern

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Name the scope in which there is exactly one | Another process, or a second loaded copy of the class, has its own instance | Two workers run with two instances, and everybody believes there is one |
| Put a guarantee across processes at the shared resource | A lock inside one process only orders the calls of that process | Two workers sell the last item |
| Keep nothing in the instance that belongs to a narrower scope, such as the current user or store | The lock orders the calls, but the last one still decides what all the others get | One user gets the data of another |
| Check, create and store in one protected step, and store only an object that is ready to use | Two first calls can both find nothing there | Two background workers start |
| Decide what happens after a failed creation: try again, or stay failed. Release what the attempt opened | Retries can hide a creation that never works | Every try leaves something open, and the real failure stays hidden |
| Never call the access point while the object is being created | With a lock that can't be taken twice, the call waits for itself | The program hangs at the first use |
| Call the accessor only where nothing can be passed in. Pass the object on from there | A dependency has to be visible in the constructor or the signature | Methods reach for it in secret, and tests depend on their order |
| Give every other way to get an object an agreed meaning, or refuse it: subclassing, copying, loading from storage | A second way that callers really use changes the promise | Two instances, each called the only one |
| Plan changes to its state separately | The lock for the first creation doesn't cover later edits | Edits from two threads collide |

Why a lock doesn't help against a scope that is too wide. One shared object holds "the current store":

| Step | Should get | Gets |
| --- | --- | --- |
| 1. Till 1 opens store A | Prices of A | The object is set to A. Prices of A |
| 2. Till 2 opens store B | Prices of B | The same object is set to B. Prices of B |
| 3. Till 1 asks again | Prices of A | Prices of B |

- Each change held the lock, and each first call passes its own test. Only the third step shows the mistake
- Give each run its own object for the store, or pass the store in with each call. Values that never change can stay shared

## Steps

Plan
1. Ask two separate questions. Must it be the same object? Must code find it without being handed it? If only the first is true, share it the plain way
2. Write down the contract that demands global access, such as the signature of the callback
3. Write down the scope, what the object holds, what starts it, what happens when that fails, and who closes it
4. Look up how many processes run. If the need is "one at a time for everybody", design the rule at the shared resource

Build
1. Finish the object before you store it
2. Protect the first creation, or create it at startup
3. Keep the accessor at the edge. Everything behind it gets the object through its constructor

Hand over
1. Write on the design ticket: the scope, who calls the accessor, what a failure does, and who closes the object

To take it out
1. Find every way in: class attributes that hold an instance, accessors such as `instance` or `current`, modules that create a client when they are imported, and constructors that return a stored object
2. Pass the instance in at a place that the composition root controls
3. Give the code that has moved the very same instance, until the old access is gone
4. Leave the old accessor as a thin entry while others need time to move
5. Then let the composition root create and close the object
6. When independent code was promised the global access, ending it changes the design. Take it to the architect

To replace the instance while the program runs
1. Code that holds the old one keeps using it. Decide whether two versions may work side by side until the old work is done
2. When only one may be open, take no new work, wait until the old one is confirmed closed, and then open the next. Coordinate that at the outside system

## Tests that prove it
- The first calls overlap, and all of them get the same object
- Every supported way to get the object returns the same one, also a plain call of the class
- Context A, then B, then A again in one process. The third result still belongs to A
- The first creation fails. No half-made object can be reached, what it opened is released, and the next call does what you decided
- A rule about "one at a time" is tested at the shared resource, with competing calls from two processes
- The tests pass in any order

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

def test_overlapping_first_calls_get_one_object() -> None:
    together = Barrier(4)

    def first_call() -> TaxTable:
        together.wait(timeout=10)
        return TaxTable.instance()

    with ThreadPoolExecutor(max_workers=4) as pool:
        calls = [pool.submit(first_call) for _ in range(4)]
        tables = [call.result(timeout=12) for call in calls]
    assert all(table is tables[0] for table in tables)
```

- This test tries one order of threads. That the lock covers the whole step is the reason it holds in the others

## What a break looks like

| What you see | Where to look | Repair |
| --- | --- | --- |
| Two background workers start | The check for "nothing there yet" is apart from the creation | Protect both in one step, or create the object at startup under a named owner |
| A test fails only after another test | The first test changed an object that lives as long as the process | Give each test its own object. Keep values that change in their own scope |
| Methods deep inside call the accessor | The constructor hides what the class needs | Pass the object in, and delete the lookups inside |
| Closing one import changes another store's data | One object holds settings that belong to separate runs | Share what never changes. Bind each store's settings to its own run |
| Shared state is empty again after a second call | `__init__` ran again on the same object | Set the state once, before the object is stored |

## When to push back
- The design asks for a Singleton, but every user of the object can get it passed in. Bring the entry point where it is created once, and the constructors that take it
- The design counts on one instance, but several processes run. Bring two workers with two instances
- The design keeps a current user, store or request in it. Bring the three steps above, with the wrong third result
- The design says to pass it in, but an outside interface calls back with nothing. Bring the signature, and offer an accessor for that edge only

## Watch for
- An accessor that makes a new object on each call. That is a lookup, and nothing is unique
- One object by convention, created at startup and passed around. That is plain sharing, and it needs no pattern
- A lock on every access. Get the object once for each part, and pass it on. Measure before you replace a clear design for speed

## Done when
- The scope is written down, and nobody relies on more than that
- The contract that demands global access is named, and only that edge uses the accessor
- The instance holds nothing with a narrower scope
- Overlapping first calls, a failed creation and A, B, A are tested

## Then open
- `subjects/rules_that_must_never_break.md`: only one at a time, across processes
- `cache/dependencies/hexagonal.md`: one place at the edge that creates everything and passes it in
- `cache/principles/refactoring.md`: you take a global access out step by step
- `cache/objects/which_one_fits_creating_objects.md`: the choice is about creating objects, and not about sharing one
