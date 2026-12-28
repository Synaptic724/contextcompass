# Component-based design: coding version

Purpose
- Build a component that states what it needs, keeps every promise it makes, and can be swapped without a surprise.

Use it when
- The design entry or the design ticket names `component_based`, or lists what a part provides and requires.
- You replace a provider, or upgrade something behind the same interface.
- You change an error, a refusal, a log line or what `stop()` has finished. Each of them can be a promise.
- You write startup code, stop code or a gateway to an outside service.

## Don't use it when
- You are inside a component. Use direct calls there. The method is about the edges.
- The design names no interface for the part, and nothing about it is expected to change or fail. Modules that import and call each other directly are the plain way.
- You would write an interface for every class. An interface with one provider that never changes is one more hop for every reader.
- You would wrap a library that one component uses inside. It needs no gateway. Record that you use it, and keep it up to date.
- You would give a part its own package and version number, although it always changes together with the rest. That adds a release for each part and protects nothing.

## What it looks like in code
- An interface has its own module. The module also holds the data types that go through it, and its contract suite.
- Every provider comes in through the constructor. The current time comes in as an argument, because the clock is a dependency too.
- A gateway (a small component that wraps one outside service) is the only place that imports the client of that service.
- One startup function for each process creates the components, hands each one its providers and starts them in order.
- A component imports another one only through its `api` module, or from the shared package for interfaces.
- It reads another component's data through that component's interface. A report reads the view that the owner publishes, never the table.
- A component that works in the background takes a receiver with each call, and reports the outcome to it later. The caller writes the outcome into its own data. The worker never does. The receiver is part of the operation, so it isn't a requirement to bind.
- Each component has a declaration beside it: what it provides, what it requires and how many. `1..1` is exactly one, `0..1` is one or none, `0..n` is any number, `1..n` is at least one.

```python
from typing import Optional, Protocol


class PaymentTaker(Protocol):
    """Charges at most once for each order id. A repeat returns the first receipt."""

    def take(self, order_id: str, cents: int) -> str: ...


class Orders:
    """Without a PaymentTaker, a new order is refused with a reason. All else works."""

    def __init__(self, payments: Optional[PaymentTaker]) -> None:
        self._payments = payments
```

The promises stand in the docstrings. `Optional` in the constructor is a `0..1`, and the docstring says what still works without it. For a `1..1`, leave `Optional` out.

Where an interface is defined

| Who uses it | Where it goes | Why |
| --- | --- | --- |
| One component | The `api` module of that consumer | It is written from the consumer's need, not from one implementation |
| Several components, or every component provides it | A shared package that holds only interfaces, their data types and their suites | No single consumer owns it. The package has no behavior |
| No component, only request handlers or startup code | The `api` module of the provider | Nobody else needs it |

When a second component starts to use an interface, move it to the shared package together with its suite. That changes the design, so the architect has to agree.

What the type doesn't tell you
- A `Protocol` describes the shape. A type checker compares it. At run time nothing does, unless the protocol is marked `runtime_checkable`, and then Python checks only that the methods exist.
- An abstract base class makes Python refuse to create an object that leaves out a method.
- Neither one knows whether the provider keeps its promises. Only the contract suite does.

Starting and stopping

```python
from typing import Callable, List, Protocol, Sequence


class StartFailed(Exception):
    """start() found something unusable. The component let go of everything it took."""


class Component(Protocol):
    """Only startup and stop code calls these."""

    def start(self) -> None: ...

    def stop(self) -> None:
        """Take no new work. Return without waiting."""

    def wait_drained(self, seconds: float) -> bool:
        """True: all work that this instance accepted has an outcome. False proves nothing."""


def start_all(in_order: Sequence[Component]) -> None:
    """Start every component. If one fails, stop those that started and pass the error on."""
    started: List[Component] = []
    try:
        for component in in_order:
            component.start()
            started.append(component)
    except StartFailed:
        for component in reversed(started):
            component.stop()
        raise


def retire(old: Component, limit: float, hand_back: Callable[[], None], hold: Callable[[], None]) -> None:
    """Let another component take over the unfinished work only after a real drain."""
    old.stop()
    if old.wait_drained(limit):
        hand_back()
    else:
        hold()
```

- What `stop()` promises belongs to this common interface, not to `PaymentTaker`, because only startup and stop code calls it. Changing it means a new version of this interface, and a look at everybody who calls `stop()`.
- `hold` keeps the claims on everything in flight and marks it uncertain. It hands back only what the old component never got.
- `start_all` stops everything when one start fails, so give it only what the process can't do without. Start an optional provider (`0..1`) by itself. When that fails, its consumer gets `None`, and the rest still starts.
- Register listeners only after every start has succeeded. Unregister them first when you stop.
- `graphlib.TopologicalSorter` gives the start order, and raises `CycleError` for a cycle. Put only the mandatory requirements in it. An optional provider can come later.

## Rules
The architect has the same rules under the same numbers.

1. **Declare everything that a component needs.** That includes another component's data, an outside client, a setting and the clock.
   - Reason: whoever assembles the system can then see every need without reading the body, and a test can hand in a stand-in.
   - What breaks: a client at the top of a module can't be swapped for a test. A clock call inside an operation makes a rule about dates impossible to test. The code works today, and fails on the day of a change.
2. **Use a component only through its interfaces.** Nobody reaches into its inside, shares changeable state with it or writes its stored data.
   - Reason: its owner can change the inside only when nobody depends on it. A rule such as "every access is logged" holds only when there is no other way in.
   - What breaks: a query on another component's table skips its log. No test of your own behavior notices.
3. **Write a required interface from the consumer's need, and no wider than that need.**
   - Reason: you depend on every operation in it, a stand-in has to have all of them, and you hold the power to use them.
   - What breaks: a change to refunds reaches a part that only prints receipts.
4. **Put each outside service behind one gateway component.** A library that one component uses inside needs none.
   - Reason: a service has its own outages and changes, and its client brings them along. The gateway keeps them in one place.
   - What breaks: the provider changes its API, and business code has to change with it.
5. **Keep a rule that needs one transaction inside one component.** A flow across components uses a status and a later step that undoes the earlier one.
   - Reason: the check and the write have to happen together, and components can't share a transaction. Each one commits its own step.
   - What breaks: two buyers pass the check, and both get the last item.
6. **Write down every promise that callers rely on, not only the signature.** That includes refusals, logging, what a repeat does, how long a call takes and what is finished when `stop()` returns.
   - Reason: a signature says what can be called. Only the contract says what it means.
   - What breaks: somebody makes `stop()` return early. No type changes, and the next sender repeats work that is still running.
7. **Enforce a protection rule in its provider, on every call.** Don't leave it to the callers, and don't put it in an assertion.
   - Reason: one caller will forget it. And Python removes `assert` when it runs with `-O`. An `if` that raises stays.
   - What breaks: one new caller without the check opens the data to everybody.
8. **Judge a replacement by the contract. It may accept more and promise more, never less.** When the contract promises a refusal, accepting more is promising less.
   - Reason: callers rely on the promises, and they can't see the difference in the signature.
   - What breaks: `None` where an error was promised. A cached copy that skips the log. A provider that grants what it should refuse.
9. **Run one contract suite against every provider and every stand-in.** A stand-in that fails it is good only for tests that say nothing about the broken promise.
   - Reason: a test against a stand-in says something about the real system only as far as the stand-in keeps the contract. Keep the suite with the interface, not with a provider. Then a new provider is held to what its callers need, not to what its builder found enough.
   - What breaks: all tests are green, and nothing checks that the real provider writes its log.
10. **Make a requirement optional only when the component still keeps its contract without it.**
    - Reason: "optional" hides the missing provider from the check at the start.
    - What breaks: the error goes away, and some customers silently get nothing.
11. **Assemble the components in one place for each process, and refuse to start when a mandatory provider is missing or ambiguous.**
    - Reason: a clear error at the start is better than a failure at the first customer who needs the missing part. With two candidates and no recorded choice, the order of a list decides.
    - What breaks: an unrelated edit changes which provider gets used.
12. **Call a component ready only after it has checked what it can check.** Being bound isn't the same as working.
    - Reason: the object exists even when the outside service refuses its password. Let `start()` make one real, authenticated call.
    - What breaks: the start looks fine, and then every call fails.
13. **Release an old part's work only after that part has drained.** Say which work, and which running instance.
    - Reason: "takes no new work" isn't "finished". Work that it accepted may still complete.
    - What breaks: the new part repeats what the old one is still doing, and the customer is charged twice.
14. **Treat a timeout as the end of the wait, not the end of the work.** Hold what is uncertain, and let the owner's policy decide.
    - Reason: after the limit you know nothing about what is still running.
    - What breaks: the same double work as in rule 13, on exactly the day when the service is slow.
15. **Give a changed promise a new interface version, even when no signature changed.**
    - Reason: a version check enforces only what the number says. The interface version names the promises. The release number names the build.
    - What breaks: a changed `stop()` goes out as a minor version. The check lets it through, and the callers break.
16. **When a change breaks a consumer, make it in three steps: expand, migrate, contract.** One release is enough only when both sides ship together and no running process or stored data lives through the release.
    - Reason: an older process, a saved row or a queued message still uses the old form.
    - What breaks: the web process has restarted and the worker hasn't. Now they read each other's rows.

Between components, rely on the contract and its suite. Don't check every argument again in every component, because then one rule lives in several places and drifts apart. Check input where it enters the system: a form, a message, a file. A protection rule is the exception. Its provider checks it every time (rule 7).

Who breaks when an interface changes

| Change | Those who call it | Those who provide it |
| --- | --- | --- |
| Add an operation | Fine | Break, stand-ins included |
| Add an optional parameter that keeps the old behavior | Fine | Break until they accept it |
| Accept more | Fine, unless a refusal was promised | Break if they can't handle it |
| Promise more | Fine | Break until they can keep it |
| Remove or rename an operation, or require a new parameter | Break | Fine |
| Accept less | Break | Fine |
| Drop or weaken a promise | Break, and nothing shows it | Fine |
| Give a provider a new requirement | Fine | The startup code has to supply it |

A type checker finds the missing operation. Only the contract suite finds the weakened promise.

## Steps

Plan
1. Read the design entry, and the interfaces that it points to: what the component provides and requires, how many, its promises, and what starting and stopping establish.
2. List every interface that the piece touches. For each one, write down whether you provide or use it, and which promises you rely on.
3. For each change, ask whether a sentence in the design becomes false. If so, it is a design change. Take it to the architect before you build.
4. When an interface changes, list everybody who uses it and everybody who provides it. Stand-ins, saved rows and queued messages count too.
5. When you replace something, say what happens to its unfinished work.

Build
1. Write the interface, its data types and its contract suite first.
2. Build the provider until the suite passes. Run the suite on the stand-in too.
3. Build the consumer. Take every provider through the constructor. Its first test shows you what it really needs.
4. Add the declaration and the startup code, and run the assembly check.
5. Run one path through the real components, from end to end.

When you change an interface in a way that breaks a consumer
1. Expand. Add the new form, and keep the old one filled as before. The minor number goes up.
2. Migrate. Move one consumer after the other. Each one declares the new minor number that it needs.
3. Turn the new behavior on after the last consumer has moved.
4. Contract, in the sense of "shrink". Search the code and the declarations for the old form, and look for saved rows and queued messages that still have it. Then remove it. The major number goes up.

When you replace a part that holds work
1. Look for a quiet time first. With nothing in flight, you need no protocol.
2. Stop handing work to the old instance before you hand any to the new one. Never hand one item to both.
3. Call `stop()`, and wait for the drain with a limit.
4. Drained: hand back what is left, and start the new one.
5. Not drained, or an error: keep the claims on what is in flight, and mark it uncertain. Hand back only what the old one never got. Then start the new one.
6. Record each attempt with the instance that made it. A late report from the old one is news about the old attempt only.

| Stage | What is certain | What can still happen |
| --- | --- | --- |
| Stop asked | Somebody asked | It may still take new work |
| Closed | It takes no new work | Work that it accepted is still running |
| Drained | Everything it accepted has an outcome, and each one is recorded | Effects outside: the service may still deliver |
| Unbound | Nobody passes calls to it | Its own threads may still run |
| Released | Its claims and connections are gone | Nothing from this instance |

Hand over
- The interfaces that changed, with the old and the new version.
- Which providers and stand-ins passed the suite.
- New or changed bindings, with the number of providers.
- Promises that no test covers.

## Tests that prove it
The contract suite is one function that takes any provider. It returns the promises that this provider breaks. This one goes on from the first sample:

```python
from typing import Callable, List

Charges = List[str]


def broken_promises(make: Callable[[Charges], PaymentTaker]) -> List[str]:
    """Run this on every provider and stand-in. `make` connects it to a list of charges."""
    charges: Charges = []
    payments = make(charges)
    receipts = {payments.take("order-1", 500) for _ in range(2)}
    broken = [] if len(receipts) == 1 else ["a repeat returns the first receipt"]
    if charges != ["order-1"]:
        broken.append("charges at most once for each order id")
    return broken
```

A provider that charges on every call has the same signature, and it returns a good receipt each time. A test that looks only at the returned value approves it. This suite reports both broken promises.

| Test | What it proves | What it leaves open |
| --- | --- | --- |
| The contract suite, on each provider and stand-in | Each promise, on a few examples | Load, and two callers at once |
| Two real connections that want the same last item, on the real database | The promise about two callers at once. A stand-in that takes one call after the other can never fail this test | |
| The assembly check on the declarations | No provider is missing or ambiguous, and there is no cycle | Whether a provider works |
| Constructors and startup code against the declarations. `inspect.signature` reads the constructor | The declarations describe the real code | |
| A start in which a mandatory component fails | Those that started are stopped in reverse order, no listener is registered, and nothing reports ready | |
| A stop with work in flight | `stop()` means what the contract says | A service that hangs longer than your limit |
| An import check with `ast` | Nobody imports another component's inside, or an outside client outside its gateway | Queries on somebody else's table, raw web calls, a promise that is broken behind a valid import |
| The version check on each binding | The declared versions fit: the same major number, and a minor number that is high enough | Whether the number is honest |

Run all of them in every build. Some things still need a reader: queries on somebody else's table, raw web calls, and the startup code against the assembly map.

## What a break looks like

| In the code | What it means |
| --- | --- |
| A client or an `os.environ[...]` at the top of a module or deep in an operation | A need that nobody declared |
| An outside client imported in business code | The next change of that service will spread |
| One table written from two components | The interfaces are bypassed, and the contracts cover nothing |
| A component that creates its own providers | No single place shows the assembly |
| A provider picked by list index, import order or the order of a registry | Two providers fit, and nobody chose |
| An optional requirement that is called without a check | It was made optional to silence an error |
| An `assert` in front of protected data | A protection that can be switched off |
| A new `stop()`, error type or log call, and the same interface version | A promise changed quietly |
| Empty methods in a stand-in or a backup provider | Somebody added an operation, and forgot the providers |
| A readiness check that looks only at the bindings | Bound was taken for working |
| An interface with type hints and not one stated promise | There is no contract |

## When to push back
Bring the proof, not the opinion.
- The design asks for an interface where one provider will never change. Show the list of likely changes and the extra hop. Propose a direct call.
- A mandatory requirement creates a cycle, or stops something that has to stay up. Show the output of the assembly check, or a start with the failing part.
- A bought part can't keep a promise. Show the line of the suite that fails against the real service.
- A boundary cuts through a rule that needs one transaction. Show the run with two connections that breaks the rule.
- The contract says nothing about something that a caller relies on. Show the caller, and propose the clause.
- The design wants you to wait until work is finished, and the service's client gives no signal for that. Show it. No wrapper can know it either.
- The design wants a swap in the middle of work, although there is a quiet time. Show the quiet time, and what the drain costs.

Don't solve any of these by making a requirement optional, by adding an empty method or by calling the change internal.

## Watch for
- The same signature with a weaker promise. A cached copy, an early return and `None` in place of an error all pass the type check. "Make it faster" and "fix the failing call" are the tasks that lead there. Read the contract before you start.
- A wait from inside a callback. The drain waits for the callback to return, and the callback waits for the drain. The program hangs, and no lock is involved. In a callback, record the outcome and return. Let the stop routine or another task decide about the switch.
- A receiver that is gone too early. The last outcomes arrive while the old part drains. Keep the receiver until the drain is over.
- A connection that drops in the middle of a call. You can't tell whether the other side accepted it. Report what the contract has for this case, such as "unknown". It may still have happened. A new provider knows nothing about it.
- `ThreadPoolExecutor.shutdown(wait=True)` returns when the pending work is finished. With `wait=False` it returns at once, and running work goes on. One word changes the promise.
- An old part that you only dropped. Taking it out of the assembly, or dropping the last reference to it, doesn't stop its threads.
- A rollback. It brings back the code, not the effects. First account for everything that the new release accepted: done, failed or uncertain. Check that the old release can read what the new one wrote. If you can't account for it, hold the uncertain work and fix forward.
- Saved data. Rows, queued messages and files are an interface between the release that writes them and the one that reads them.
- New behavior that is turned on too early. Wait until every consumer reads the new form.

## Done when
- Every need of the component is in its constructor and in its declaration.
- The suite passes on every provider. You know which stand-ins fail it, and what they may be used for.
- The assembly, import and version checks run in the build.
- A start that fails partway leaves nothing running.
- No sentence in the design entry has become false.
- The handover names each promise that no test covers.

## Then open
- `subjects/contracts_between_parts.md`: for writing a contract clause by clause.
- `cache/objects/adapter.md`: when a provider has the wrong shape for the interface.
- `cache/construction/test_driven.md`: for finding the interface from its first caller.
- `cache/dependencies/hexagonal.md`: when the design uses ports and adapters.
- `cache/concurrency/cancellation_and_timeouts.md`: for waiting with a limit.
- `cache/failure/idempotency_keys.md`: for making a repeat harmless.
- `cache/failure/orchestrated_sagas.md`: for a flow across components with steps that undo.
- `cache/data/schema_evolution.md`: when saved rows live through the release.
- `cache/judging/conformance.md`: for import checks and other checks in the build.
