# Functional design: coding version

Purpose
- Write rules that can be tested with plain values, and keep reading, writing and sending in thin code around them.

Use it when
- A whole part is mostly rules, and they have to be tested and replayed without a store. The design entry or the design ticket then names functional design. One pure rule with a shell around it is `cache/storage/functional_core.md`.
- A rule that you have to change can't be tested without a database or a fake clock.
- Several places need the same rule, or somebody has to find out later why it answered as it did.
- You add a state or a result, and have to find every place that handles it.

## Don't use it when

- **The code only stores and shows.** Write one direct handler (a Transaction Script): read, check, and a guarded write that fails when somebody else wrote first. Splitting it up adds a detour and no guarantee.
- **The rule has one caller and rarely changes.** A direct handler with clear inputs and the same guard gives the same answers in fewer lines. A second caller can often call the same handler. Pull the rule out when it would copy the rule instead, or when you want to ask it a question without a store.
- **A large collection changes item by item in a tight loop.** Edit a local list inside one function, and return a finished value at the end.
- **The effect is one write that follows from the decision.** Let the shell do it. Commands and an interpreter only pay when effects are previewed, sent in batches or repeated by a job.

If the design asks for functional design and one of these is true, say so. "When to push back" tells you what to bring.

## What it looks like in code

The samples build on each other. They place parcels on a van run that has a cutoff time and a weight limit.

**Results and states are named cases** (a sum type: a value is exactly one of them, and each has its own fields).

```python
from dataclasses import dataclass, replace
from datetime import datetime
from typing import Union

@dataclass(frozen=True)
class Parcel:
    id: str
    grams: int

@dataclass(frozen=True)
class Run:
    cutoff: datetime
    limit: int
    parcels: tuple[Parcel, ...]

    @property
    def free(self) -> int:
        return self.limit - sum(parcel.grams for parcel in self.parcels)

@dataclass(frozen=True)
class PastCutoff:
    cutoff: datetime

@dataclass(frozen=True)
class TooHeavy:
    free: int

Refusal = Union[PastCutoff, TooHeavy]

@dataclass(frozen=True)
class Refused:
    reason: Refusal

@dataclass(frozen=True)
class Placed:
    run: Run

Placement = Union[Placed, Refused]
```

The free weight is worked out and never stored. So it can't disagree with the parcels.

**A decision is a pure function.** The same facts give the same answer, and nothing else happens.

```python
def decide_placement(parcel: Parcel, run: Run, now: datetime) -> Placement:
    """Decide from the facts given. Read nothing, change nothing."""
    if now > run.cutoff:
        return Refused(PastCutoff(run.cutoff))
    if parcel.grams > run.free:
        return Refused(TooHeavy(run.free))
    return Placed(replace(run, parcels=run.parcels + (parcel,)))
```

The time comes in as a value. A setting or a new id would too. The result holds a new run, and the old one still says what it said.

**Every case is handled by name.** The last branch stops when somebody forgot one. Python 3.10 has no `assert_never` of its own, so write it once.

```python
from typing import NoReturn

def assert_never(value: NoReturn) -> NoReturn:
    raise AssertionError(f"nobody handles {value!r}")

def refusal_text(reason: Refusal) -> str:
    match reason:
        case PastCutoff(cutoff=cutoff):
            return f"This run closed at {cutoff:%H:%M}."
        case TooHeavy(free=free):
            return f"Only {free} g left on this run."
        case _:
            assert_never(reason)
```

**The store has a guarded write** (optimistic locking).

```python
from collections.abc import Callable
from typing import Protocol

class RunKeptChanging(Exception):
    """Somebody else got in first on every try."""

class RunStore(Protocol):
    def read(self, run_id: str) -> tuple[int, Run]:
        """Return the version and the run, from the same read."""

    def write_if_unchanged(self, run_id: str, version: int, run: Run) -> bool:
        """Save it, or return False if the run has changed since `version`."""
```

**The shell is the thin code around a decision.** It gathers the facts, calls the decision and acts on the result. No rule lives here.

```python
def place_parcel(store: RunStore, run_id: str, parcel: Parcel, clock: Callable[[], datetime]) -> Placement:
    for _attempt in range(3):
        version, run = store.read(run_id)
        outcome = decide_placement(parcel, run, now=clock())
        match outcome:
            case Refused():
                return outcome
            case Placed(run=new_run):
                if store.write_if_unchanged(run_id, version, new_run):
                    return outcome
            case _:
                assert_never(outcome)
    raise RunKeptChanging(run_id)
```

- The shell may read the clock, so handing it one is fine. The decision only gets the time.
- The design says which moment counts. This loop reads the clock again for every try, because here the moment of the decision counts. When the moment of the request counts, read it once, before the loop, and use it for every try.
- After a refused write, the loop reads again and decides again. It never saves the old result on top of the new state.
- All refusals share one case. So a new reason changes the text, and not the shell.
- The design says how many tries there are, and what the person sees after the last one.
- If a decision needs a fact that only an earlier decision reveals, don't hand it a function that fetches. Take another round: read, decide, read more, decide, write.

**A search asks the same decision.** It works on runs that the shell has already read.

```python
from collections.abc import Iterator

def open_runs(parcel: Parcel, runs: tuple[Run, ...], now: datetime) -> Iterator[Run]:
    """Hand out every run that would take the parcel, as the caller asks for it."""
    for run in runs:
        if isinstance(decide_placement(parcel, run, now), Placed):
            yield run
```

`next(open_runs(parcel, runs, now), None)` stops at the first one.

**A change names the state that it starts from.**

```python
@dataclass(frozen=True)
class Loaded:
    parcel: Parcel
    loaded_at: datetime

@dataclass(frozen=True)
class Delivered:
    parcel: Parcel
    delivered_at: datetime
    signed_by: str

def deliver(loaded: Loaded, at: datetime, signed_by: str) -> Delivered:
    return Delivered(loaded.parcel, at, signed_by)
```

Where any state can come in, such as a scan at the door, write one entry function. It matches every state, calls `deliver` for the right one, and returns a named refusal for the others.

**A stored row becomes one state or a named problem.** Each legal shape is one pattern.

```python
@dataclass(frozen=True)
class BadRow:
    parcel_id: str

def state_from_row(parcel: Parcel, row: tuple[object, ...]) -> Union[Loaded, Delivered, BadRow]:
    """The columns are status, loaded_at, delivered_at and signed_by."""
    match row:
        case ("loaded", datetime() as at, None, None):
            return Loaded(parcel, at)
        case ("delivered", None, datetime() as at, str() as name):
            return Delivered(parcel, at, name)
        case _:
            return BadRow(parcel.id)
```

The last branch isn't a quiet default. It returns the problem by name.

**An effect on an outside system ends in one of three ways.** These cases have no fields, so an enum is enough.

```python
from enum import Enum

class SendResult(Enum):
    SENT = "sent"
    NOT_SENT = "not sent"
    UNKNOWN = "unknown"
```

**A command is a value that describes an effect.** A decision can return it, and nothing has happened yet.

```python
class ProviderRefused(Exception):
    """The provider said no, and promises that nothing went out."""

@dataclass(frozen=True)
class SendText:
    to: str
    body: str
    key: str  # stays the same on every try of the same text
```

**An interpreter runs the commands.** It saves "unknown" first, because that's true from the moment the send starts.

```python
def send_all(commands: tuple[SendText, ...], send: Callable[[SendText], None],
             save: Callable[[str, SendResult], None]) -> None:
    for command in commands:
        save(command.key, SendResult.UNKNOWN)
        try:
            send(command)
        except ProviderRefused:
            save(command.key, SendResult.NOT_SENT)
        except (TimeoutError, ConnectionError):
            continue  # no reply proves nothing, so it stays unknown
        else:
            save(command.key, SendResult.SENT)
```

- An error that nobody named stops this run. But the results before it are saved, this one stays unknown, and the next run plans the rest. Name an error once you've seen it. Otherwise the same command can stop every run.
- Build the key from what makes it the same message: the parcel and the delivery time. A new time makes a new message. A provider may refuse the same key with different content.
- Plan the commands in a decision, from what's due, what's known to be sent, and the time. Then recovery after an outage is just the next run. Leave out what comes too late to be useful. The design says until when.
- The design says what happens to an unknown one: send it again with the same key, or hold it until somebody checks. To hold it, give the plan its key too. Otherwise the next run sends it again.

## Rules

The first six always hold in a part that uses functional design. The others hold when their condition is met. The architect has all of them in the same words.

1. **A decision gets every fact handed in, and it changes nothing.** The time, the settings, the current state and new ids are inputs. Hand in the value, not something that fetches it.
   - Why: the same facts then always give the same answer. So a decision can be tested with plain values, and replayed after a complaint.
   - What breaks: a clock that's handed in still gets read inside. The same call gives two answers, and nobody can replay it. A setting in a shared variable gives last week's request a different answer today.
   - In code: handing in another pure function, such as a way to sort, is fine.
2. **Values are replaced, never edited.** A change makes a new value, and the old one keeps describing the past. That includes every list inside a value. A function may still edit a list that it made itself and that nobody else sees.
   - Why: nobody can then change a decision's facts while it works, or its result afterward.
   - What breaks: a frozen class with a list inside still changes. Sorting a list that was handed in reorders it for everybody who holds it.
   - In code: inside values, use tuples and `frozenset`. Use `MappingProxyType` over a dictionary that nobody else holds.
3. **Every state and every result has a name, and every case is handled.** Each case has only the fields that belong to it. A case that nobody handles stops with an error.
   - Why: impossible combinations can't be built. And a case that's added later can't get lost in silence.
   - What breaks: a last branch that returns something ordinary swallows the case that somebody adds next month. In Python, a `match` without a fitting case does nothing, and the function returns `None`.
   - In code: if two fields only go together in some combinations and the types can't say so, check the pair when the value is made.
4. **Actions stay outside the decisions.** Only the shell reads the clock, the database or a file, makes ids, writes, sends and logs.
   - Why: every effect then has one place to check. And a decision can run twice, because it does nothing.
   - What breaks: a cache around a function that also logs drops every entry after the first. A generator (a function that hands out items one at a time) that queries as it goes reads whenever its caller asks for more. By then the data may have changed.
   - In code: keep a required log entry right beside the read that it's about.
5. **The store settles competing changes.** A decision is only a proposal, made from what was read. The write goes through only if nothing that the decision read has changed since. If something has, decide again on fresh facts.
   - Why: two decisions made from the same facts can both say yes, and each of them is right on its own.
   - What breaks: reading the newest state and adding the old result to it. That write goes through, and the run is over its limit. A guard on one record also breaks when the rule reads two.
   - In code: deciding again is one more call, and nothing has to be undone. An id that's taken before a refused write is lost. If numbers can't have gaps, read the counter with the version, and save it in the same guarded write.
6. **Outside input becomes a valid value or a named problem before a decision sees it.** Rows from your own database count as outside input.
   - Why: decisions then never have to deal with broken data. And a bad record gets a name, instead of a different guess in every place that reads it.
   - What breaks: one place writes "canceled" and another looks for "canceled", and nothing complains.
   - In code: return a named problem for what people and other systems send, and collect all the problems in a file. Raise an error only for what a mistake in the code causes. The table may keep a status column and blank fields, as long as that shape stops at the parser. A check in the database can refuse impossible rows too. Keep the parser anyway, because other programs may write to the table.
7. **When several places need the same answer, they call the same decision.** That includes a search for what's still open.
   - Why: two copies of a rule drift apart. Then the search offers what the booking refuses.
   - What breaks: a query with its own version of the rule. It's right until the rule changes.
   - In code: run the decision on every candidate, and keep what it accepts.
8. **When a request can break two rules at once, the order of the checks is part of the promise.**
   - Why: the order decides which reason the person sees, and each reason leads to a different next step.
   - What breaks: moving the cheapest check to the front changes the answers, although every check is the same.
9. **When the order of changes matters, the order is in the data.** Each change has a number that's exactly one higher than the one before it. The numbers are checked on the way in. If one is missing or comes twice, nothing is applied.
   - Why: correct changes in the wrong order give a wrong result, and no error.
   - What breaks: "add, then remove" leaves nothing, and "remove, then add" leaves the item. Numbers that only have to rise don't show that one is missing.
   - In code: a time only works when no two changes can share one. The order of the lines in a file is a guess.
10. **When an effect goes to an outside system, "we don't know" is a result of its own.** Only a refusal that promises that nothing happened counts as "not done".
    - Why: a lost reply doesn't mean that nothing happened.
    - What breaks: a timeout that's recorded as failed is sent again, and the customer gets it twice. An error in the middle of a batch throws away the results before it, and all of those go out again.
    - In code: save every result as soon as you have it.
11. **When a decision calculates money, it uses exact amounts and rounds once, at a point that the owner has agreed on.**
    - Why: which way half a cent goes is the owner's choice, not a detail of the code.
    - What breaks: a binary floating-point number can land just beside the half cent, and go either way.
    - In code: use whole cents or `Decimal`, never `float`.

These may vary. None of them is a break:

- The shell can be procedural or built from objects.
- Classes are fine, as long as their instances never change and their methods are pure.
- An effect can be carried out by the shell itself, or returned as a command.
- States can have their own cases everywhere, or only where a wrong combination does harm.
- Lazy evaluation, monads and other abstractions are optional.

## Steps

**Plan**

1. Write down each decision: the facts in, the results out, what it promises. Set it beside the design entry.
2. Check whether your change needs the design first. If it does, go to the architect before you build.
3. If you add or change a case, list every place that handles it. Search for its type, and for every field that goes away. Without a type checker, nothing complains before the code runs. Say what happens to rows that are already stored.
4. Say who reads the clock, what the guard compares and which records that covers, what a missing reply becomes, and which test shows each of these.
5. Say which pieces are direct handlers.

**A change needs the design first when it:**

- adds, removes or changes a state or a result that other code handles
- gives a decision a new fact
- changes what a decision promises, such as the order of its checks or how it rounds
- moves an effect into or out of a decision, or changes a guard
- relies on a new outside system, or on a new promise from an old one

**A change is ordinary when every promise stays.** Examples are a faster decision with the same results, a new name for a private helper, more tests, and a repair of code that broke a promise.

**Build**

1. Write the states and the results. Use an enum when the cases have no fields.
2. Write each decision together with its tests.
3. Write the parsers for outside input and for stored rows.
4. Write the shell. If the design asks for replay, let the shell save the facts that it handed in, with the time and the version of the rule.
5. Keep the decisions in modules of their own. Run the type checker and the check for hidden effects on every change.
6. Test the shell with two competing requests against the real store.

**Hand over,** on the design ticket:

- every decision with its facts and results, as the code has them now
- who owns each effect, what the guard compares, and which records that covers
- what each outside system does with a repeated key, and how you found out
- what you couldn't check

## Tests that prove it

| What has to be true | What shows it |
| --- | --- |
| The rule is right | The agreed examples: one for each result, and one exactly on each limit |
| The rule never breaks | All inputs, when there are few enough to try them all |
| The right reason comes first | A request that breaks two rules |
| States survive storage | Save and read back every state. Rows with impossible shapes come back as named problems |
| Two at once are safe | Two decisions from the same read, against the real store |
| The search and the rule agree | Everything that it offers is accepted, and everything that it leaves out is refused |
| An outage heals | Provider down: nothing counts as sent. Provider back: the next run sends what's still due |
| A lost reply isn't a failure | The provider delivers and the reply gets lost: the result is unknown |
| An unexpected error loses nothing | The second send fails with an error that nobody named: the first one still counts as sent |
| Decisions are clean | The check for hidden effects, on every module that holds decisions |

All inputs of a small world:

```python
CUTOFF = datetime(2027, 1, 11, 17, 0)

def test_a_run_never_goes_over_its_limit() -> None:
    for loaded in range(0, 101, 10):
        for extra in range(0, 101, 10):
            run = Run(CUTOFF, 100, (Parcel("a", loaded),))
            outcome = decide_placement(Parcel("b", extra), run, now=CUTOFF)
            if isinstance(outcome, Placed):
                assert loaded + extra <= 100
            else:
                assert outcome == Refused(TooHeavy(100 - loaded)) and loaded + extra > 100
```

Two clerks, and one last space. The store starts with an empty run for 100 g:

```python
def test_two_clerks_cannot_both_take_the_last_space(store: RunStore) -> None:
    version, run = store.read("north")  # both clerks read at the same moment
    first = decide_placement(Parcel("a", 60), run, now=CUTOFF)
    second = decide_placement(Parcel("b", 60), run, now=CUTOFF)
    assert isinstance(first, Placed) and isinstance(second, Placed)  # each is fine on its own
    assert store.write_if_unchanged("north", version, first.run)
    assert not store.write_if_unchanged("north", version, second.run)
    again = place_parcel(store, "north", Parcel("b", 60), clock=lambda: CUTOFF)
    assert again == Refused(TooHeavy(40))
```

The check for hidden effects. Add the calls that your project uses:

```python
import ast

FORBIDDEN = frozenset({"now", "today", "random", "uuid4", "open", "execute"})

def hidden_effects(code: str) -> list[str]:
    """Name every forbidden call in the text of a module that holds decisions."""
    found: list[str] = []
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Call):
            name = ast.unparse(node.func).split(".")[-1]
            if name in FORBIDDEN:
                found.append(f"line {node.lineno}: {name}()")
    return found
```

It goes by names. So it misses an effect behind another name, and flags a harmless function that shares one. It still catches the most common slip. Check the imports the same way: no database, network, random or file module. `datetime` has to stay, because the decisions need the type. That's why the calls are checked too.

What these tests don't show:

- Trying all inputs proves the rule for those inputs only.
- Tests of a decision never show that the shell guards its writes.
- A stand-in for the store never shows what the real database does.

## What a break looks like

| In the code | Rule | Put it right |
| --- | --- | --- |
| `now()`, `today()`, `random`, `uuid4`, an environment variable or a module variable inside a decision | 1 | Let the shell read it, and hand in the value |
| A clock, a repository or a client in the signature of a decision | 1 | Hand in what it would return |
| `.append`, `.sort()`, `.update` or an assignment on an argument, or a function that changes something and returns nothing | 2 | Return the new value |
| `list`, `dict` or `set` as a field of a frozen class | 2 | A tuple, a `frozenset` or a read-only mapping |
| `status: str` beside optional fields, and checks against status texts | 3 | One case for each state |
| `case _:` or `else:` that returns something ordinary | 3 | Name every case, and stop in the last branch |
| A result type everywhere, and callers that ignore the refusals | 3 | Handle every result, or pass it on |
| A log, a counter, or a cache around a read, inside a decision | 4 | Move it to the shell |
| A frozen class with a method that reads the clock, or a "core" package that imports the database client | 4 | It only looks functional. Move the effect out |
| A generator that queries while it yields | 4 | Read first, then generate from values |
| A decision, and then a plain save | 5 | Compare the version on every write |
| A failed save, then a reload and a save of the same result | 5 | Read and decide again |
| A second copy of the rule, in a query or on a screen | 7 | Call the decision |
| Checks in another order than the design says | 8 | Put them back, or change the design first |
| Changes applied in the order of the file, with no number checked | 9 | Check the numbers first |
| A timeout in the same branch as a refusal | 10 | Give it a result of its own |
| `float` in an amount, or rounding in more than one place | 11 | Exact amounts, rounded once |

## When to push back

Bring proof to the architect. Never bend a rule quietly, because the next reader counts on it.

| You find | Bring |
| --- | --- |
| A decision needs a fact that the design doesn't list | Two situations with the same listed facts that need different results |
| The rule reads more than the guard covers | A test in which two writes both go through, and together break the rule |
| The guard refuses too many writes | The number of refused writes under real load, and a split that no rule crosses |
| The provider doesn't recognize a repeated key, or its refusal doesn't promise that nothing went out | Its documentation, and a test against it |
| A requirement puts an effect into a decision, such as a log entry for every evaluation | The requirement, and what a cache or a replay would do to the log |
| A state or a result is missing, or can never happen | The facts that lead to it, or the check that rules it out |
| The split adds nothing here | The same rule as a direct handler, with the same guard and the same results |
| Copying costs too much | A measurement with the real sizes |

## Watch for

- **A bare name in a `case` matches everything.** `case SMALL:` catches every value and calls it `SMALL`. Write `case Size.SMALL:`.
- **Type hints aren't checked when the code runs.** `deliver` takes a parcel that's already delivered, and doesn't complain. Run a type checker on every change. First see it report two mistakes: a `match` with one case taken out, and a wrong state handed to a change. Until then, don't count on it.
- **Anybody can build a state directly.** Python has no private constructors. Build states only in the module that owns them, and look for others in review.
- **Equal isn't the same.** Two versions of one order share an id, and they aren't equal. To find out whether it's the same order, compare the ids.
- **Functions made in a loop all see its last value.** Bind it when you make them: `lambda hour=hour: hour`.
- **A list as a default argument is shared between calls.** Use `None` or a tuple.
- **Recursion stops at about 1,000 calls,** even when the call is the last thing in the function. Use a loop for anything long.
- **Too much machinery.** Early returns are the plain way to chain checks that can fail. Don't build a toolkit for results or monads. Use `sum`, `min`, `any` or a comprehension. Keep `reduce` for a step that deserves its own name, and remember that it works from the left.
- **Fear of copying.** A new tuple with 120 records takes less than a microsecond. One read from a database takes far longer. Measure before you give up on replacing values.

## Done when

- Every rule can be tested with plain values, without a stand-in for anything.
- The decisions, states and results have the same names and cases as the design entry.
- A check on every change shows that no module with decisions calls or imports an effect.
- Every `match` on a state or a result names all the cases, and stops in the last branch.
- A test with two competing requests passes against the real store.
- Every send to an outside system can end as sent, not sent or unknown. A repeat uses the same key.
- The handover says what each outside system does with a repeat, and what you couldn't check.

## Then open

- `cache/construction/test_driven.md`: you want to drive the decisions with tests
- `cache/storage/functional_core.md`: only the split between decisions and shell is asked for, inside another style
- `cache/storage/transaction_script.md`: a direct handler is enough
- `cache/describing/state_machines.md`: many states, and many changes between them
- `cache/failure/idempotency_keys.md`: a repeat mustn't do the work twice
- `cache/failure/retries.md` and `cache/failure/timeouts.md`: the shell calls an outside system
- `cache/dependencies/hexagonal.md`: the shell talks to several outside systems
- `cache/data/data_oriented.md`: a measurement shows that copying costs too much
- `cache/judging/conformance.md`: the checks have to run on every change
- `subjects/rules_that_must_never_break.md`: a rule has to hold when changes compete
