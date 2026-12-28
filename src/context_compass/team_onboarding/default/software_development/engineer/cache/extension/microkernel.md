# Microkernel: coding version

Purpose
- Build a core that runs without its plug-ins, and plug-ins that can't break the core or each other.

Use it when
- The design entry or the design ticket names an extension point (a place where the core accepts plug-ins), a registry or a plug-in.
- You write a plug-in, change what plug-ins have to do, or take one out.
- The code has two or three of these together: a registry, manifests, a plug-in API, hooks such as `activate`.

## Don't use it when

- The design has no extension point here. Don't add one because a task says "make it extensible". Ask which variation is meant.
- Simpler code does the job:

| What varies | Simpler code |
| --- | --- |
| A value | A setting, checked before anything uses it |
| A few known behaviors that ship with the application | A table from a name to a function |
| An outside system that the application needs | An interface that the core owns, and one adapter chosen at startup |
| One implementation that always ships and never gets swapped | Plain code, or an interface with one adapter |

If the design asks for an extension point anyway, see "When to push back".

## What it looks like in code

| Piece | Where it lives | What is in it |
| --- | --- | --- |
| Contract and plug-in API | One module in the core, such as `shop.plugin_api` | Interfaces, value types and outcomes. No entities, repositories or sessions |
| Plug-in | A package of its own, such as `shop_plugins.express` | The translation to one provider. From the core it imports only `shop.plugin_api` |
| Manifest | A file that the core can read without importing the plug-in | Name, own version, extension point, contract versions, what it provides, entry, settings, what it needs outside, what starts it, owner |
| Registry | The core | Admission, agreed versions, refusals with reasons, the state of each plug-in |
| Boundary | One place in the core | Every call to a plug-in, with a time limit |
| Contract tests | One suite | The same tests for every plug-in and every stand-in |

The samples build on each other. They show one small shop, whose plug-ins order pickups from carriers.

**The contract.** Pass values, not the core's objects. Name every outcome that the core has to tell apart.

```python
from dataclasses import dataclass
from enum import Enum

class Pickup(Enum):
    ORDERED = "ordered"          # the carrier accepted it
    REFUSED = "refused"          # the carrier said no: someone has to look at it
    NOT_ORDERED = "not ordered"  # nothing went out: try again later
    UNKNOWN = "unknown"          # it may have gone out: ask status() first

@dataclass(frozen=True)
class Parcel:
    key: str      # the same on every attempt
    address: str  # for this pickup only
    grams: int
```

```python
from typing import Protocol

class CarrierContext(Protocol):
    """The plug-in API: all that the core offers a carrier plug-in."""
    def setting(self, name: str) -> str: ...  # its own settings only
    def report_delivered(self, key: str) -> None: ...  # the plug-in reports, the core acts

class Carrier(Protocol):
    """The extension point "carrier", contract version 1."""
    def activate(self, context: CarrierContext) -> None: ...
    def order_pickup(self, parcel: Parcel) -> Pickup: ...
    def status(self, key: str) -> Pickup: ...
    def deactivate(self) -> None: ...
```

What the core does with each outcome:

- **Ordered:** record it.
- **Refused:** record it, and show it to someone who can fix the cause.
- **Not ordered:** keep the work due. Try again later with the same key.
- **Unknown:** call `status(key)` first. If nothing went out, try again with the same key. If the provider can't tell, do what the design says about the risk of ordering twice.

**Admission.** Find, read the manifests, admit or refuse, record. No plug-in code runs in any of these steps. Check that:

1. the extension point exists;
2. the core and the plug-in share a contract version. The highest one that they share becomes the agreed version;
3. the name is unique;
4. nobody else claims the same thing, unless the configuration chooses one by name;
5. every plug-in that it needs is admitted too;
6. what it needs outside is allowed.

The core starts whatever happens here. A refused plug-in is a missing plug-in. This sample does the first four checks. It leaves out the last two, and plug-ins that are retiring:

```python
from dataclasses import dataclass, field

Claim = tuple[str, str]  # the extension point, and what the plug-in provides there

@dataclass(frozen=True)
class Manifest:
    name: str
    claim: Claim               # such as ("carrier", "express")
    contracts: frozenset[int]  # every contract version that it implements
    entry: str                 # "module:factory", imported only after admission

@dataclass
class Registry:
    supported: dict[str, frozenset[int]]                   # extension point -> versions the core calls
    agreed: dict[str, int] = field(default_factory=dict)   # admitted plug-in -> agreed version
    refused: dict[str, str] = field(default_factory=dict)  # refused plug-in -> reason

    def admit_all(self, found: list[Manifest], chosen: dict[Claim, str]) -> None:
        """Take the whole set at once, so that the order never decides."""
        names = [m.name for m in found]
        fits: list[Manifest] = []
        for m in found:
            versions = self.supported.get(m.claim[0], frozenset())
            if names.count(m.name) > 1:
                self.refused[m.name] = "more than one plug-in has this name"
            elif not m.contracts & versions:
                self.refused[m.name] = f"implements {sorted(m.contracts)}, the core calls {sorted(versions)}"
            else:
                fits.append(m)
        for m in fits:
            rivals = sorted(other.name for other in fits if other.claim == m.claim)
            pick = chosen.get(m.claim, m.name if len(rivals) == 1 else "")
            if pick == m.name:
                self.agreed[m.name] = max(m.contracts & self.supported[m.claim[0]])
            elif pick:
                self.refused[m.name] = f"{m.claim} is configured for {pick}"
            else:
                self.refused[m.name] = f"{m.claim} is claimed by {rivals}: choose one"
```

Whatever people can choose from comes from the admitted plug-ins, never from the list of what was found.

**The boundary.** The core can't know what a plug-in raises. So this is the one place where it takes any error at all. Anywhere else, that hides bugs. `future.exception()` hands back whatever the call raised, so no handler has to catch everything.

```python
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as WaitTimedOut

def order_through_plugin(pool: ThreadPoolExecutor, carrier: Carrier, parcel: Parcel) -> Pickup:
    """The only place where the core calls order_pickup()."""
    future = pool.submit(carrier.order_pickup, parcel)
    try:
        error = future.exception(timeout=5.0)  # the limit comes from the design
    except WaitTimedOut:
        future.cancel()        # a call that hasn't started never will
        return Pickup.UNKNOWN  # one that has started goes on
    if error is not None:
        return Pickup.UNKNOWN  # it may have reached the carrier before it broke
    return future.result()
```

The report is left out here. Count both cases as a fault, and log the error with the plug-in's name. Otherwise a plug-in can fail for weeks in silence.

Give plug-ins a small pool of their own. A call that hangs keeps its thread until it returns. The size of the pool limits how many can hang, and other work keeps its threads.

**Activation.** Record each clean-up in the same step that acquires something. Then a start that fails halfway releases exactly what it had, newest first.

```python
import socket
from contextlib import ExitStack
from tempfile import TemporaryDirectory

class ExpressCarrier:
    def activate(self, context: CarrierContext) -> None:
        with ExitStack() as undo:
            self.labels = undo.enter_context(TemporaryDirectory())
            self.line = undo.enter_context(socket.create_connection((context.setting("host"), 443), timeout=5.0))
            self.sender = context.setting("sender")  # if this raises, the line closes, then the folder goes
            self.undo = undo.pop_all()  # reached only when everything worked

    def deactivate(self) -> None:
        self.undo.close()
```

**States.** Admitted means that it fits. Active means that it started. Neither shows that a call will work.

| State | Takes calls | What people see |
| --- | --- | --- |
| Refused | No. Its code never loads | Nothing. The reason is in the registry's report |
| Admitted | Not yet. If plug-ins start at first use, the first call starts it | It is offered |
| Active | Yes | It is offered |
| Failed: it didn't start, or it broke its contract too often in a row | No, until someone starts it again | "Not available at the moment". Nobody can newly choose it, and a developer gets an alert with the reason |
| Disabled: admitted, then switched off on purpose | No | Not offered |
| Retiring: replaced, but with open work | Only `status` for its own keys, and late replies | Not offered |
| Stopping | No new calls. Running ones finish or time out | Nothing new |

- A **fault** is a broken contract: an exception, or a call past its limit. "Not ordered" while the provider is down is the contract working. Don't count it.
- While a plug-in is failed, its work stays due. Don't send it through another plug-in unless the design says so, because somebody chose this one.
- Number each start of a plug-in: its **generation**. Queued jobs and waiting replies carry the number that they started with. Refuse a call with an old one, because that instance may have closed its connection.

**If the design gives plug-ins a process of their own:** every message carries an identifier, a time limit, a way to cancel, and the contract version. The core starts the process, notices when it dies, and starts it again. Ending a process stops its computing, not the effects that it already caused.

## Rules

The architect has the same rules under the same numbers.

| # | Rule | Why | What breaks without it |
| --- | --- | --- | --- |
| 1 | The core does its main job with no plug-ins. Work that it still owes stays recorded and visible. | This is what "optional" means | One missing package stops everything, or owed work disappears without a trace |
| 2 | The core owns every contract. Plug-ins use only the plug-in API, never anything else in the core. | Whatever a plug-in can reach, the core can't change anymore | A renamed column breaks a plug-in. Protected data gets read past the access log |
| 3 | The core never names a plug-in. It knows plug-ins only through the registry. | A special case moves a piece of the plug-in into the core | The next plug-in needs a core change, and the contract tells half the story |
| 4 | Plug-ins never use each other. If one can't do without another, its manifest says so, and the registry refuses a cycle. | A plug-in that another one needs isn't optional anymore | Removing one breaks the other. In a cycle, no order lets each one start after what it needs |
| 5 | Every plug-in declares itself in a manifest. The registry checks it before any of the plug-in's code runs. | Loading a plug-in can already run its code | A plug-in that should have been refused has already acted |
| 6 | Every contract has a version. The registry refuses a plug-in that shares no version with the core, and says why. | An old plug-in ignores what it doesn't know | A new required field gets dropped, and nobody notices until a result is wrong |
| 7 | The core's rules stay in the core. No plug-in can relax them. | A rule must hold whichever plug-in is loaded | The rule is gone when its plug-in is gone |
| 8 | A plug-in's failure stops at the boundary and gets reported. It never damages the core's data. | The core has to go on, and someone has to know | One plug-in takes the others down with it, or fails for weeks in silence |
| 9 | When two plug-ins claim the same thing, a person chooses by name. The order never decides, and nothing replaces a choice that was refused. | Which one serves is a decision, not an accident | A wrong package in the release sends real work through a provider that nobody picked |
| 10 | When a call may have had an effect outside, a timeout or an exception means "unknown", not "not done". Ask first, then try again with the same key. | A time limit ends the waiting, not the work | The effect happens twice |
| 11 | Every clean-up is recorded at the moment of the acquisition. A plug-in that stops takes no new work, finishes what is running, and then releases. | A start can fail halfway, and a stop can hit running work | Connections and routes leak, or a running call loses its connection |
| 12 | Every plug-in, and every stand-in, passes the contract tests of its extension point. | A manifest only claims | A plug-in says "version 2" and ignores what version 2 added |

Where the rules end:

- **Rule 8** covers errors and slow answers in the core's process. A crash, used-up memory or a thread that never returns gets through. So does code that opens a file or a database on its own.
- **Rule 10** is for calls that can have an effect outside. A call without one, such as `status`, can simply be tried again. Throw away a late answer from the first attempt.
- **Rule 10** also needs a provider that recognizes a repeated key. If it doesn't, a second attempt can do the work twice.

## Steps

**Plan**

1. Read the contract and the failure table of the extension point. The design entry says where they are. Then name the kind of work: the core's side, a new plug-in, a changed contract, or a retirement.
2. Stop and ask for a design decision when the piece changes a contract, adds or removes an extension point, moves a duty between the core and a plug-in, runs plug-ins in another place, gives them more access, or changes the version policy. A plug-in that keeps its contract needs none.
3. List the calls that can have an effect outside. Give each one a key, a time limit and a way to ask for the result.
4. List what activation acquires, and what releases each thing.
5. List the versions that can meet, including the old and the new release side by side during a rollout.
6. Name the test for every rule that the piece touches.

**Build the core's side**

1. Write the contract module and the start of its contract suite.
2. Make the core run with an empty plug-in list.
3. Build the registry, then the boundary, then the states.
4. Turn on the import check for every change.

**Build a plug-in**

1. Write the manifest.
2. Translate both ways: the contract's request into the provider's, and every answer or error of the provider into one of the contract's outcomes.
3. If the provider sends notices, let the core store each one and answer at once. Hand it to the plug-in later, where plug-ins run. Then a broken plug-in can't break the page that receives them. The plug-in finds the key that a notice belongs to and reports it. The core acts on it, under its own rules.
4. Run the contract suite against a stand-in for the provider that records what it was given.
5. Add the plug-in to the configuration. If another one claims the same thing, the owner's choice goes in there too.

**Change a contract**

| Change | Same version? | Why |
| --- | --- | --- |
| A new field that plug-ins may ignore | Yes | Old plug-ins still keep every promise |
| A new outcome that the core accepts | Yes | Old plug-ins never return it. The core still handles the old ones |
| A plug-in returns an outcome that the core doesn't know | No | The core can't act on it |
| A new operation that every plug-in must have | No | Old plug-ins don't have it |
| A field that plug-ins must use, or a new duty | No | Old plug-ins ignore it and break the promise |
| The same field with a new meaning, such as local time that becomes UTC | No | Everything fits together and does the wrong thing. No check of names and types sees it |

1. If the plug-ins ship with the core, change the contract, the core, every plug-in and the suite in one release.
2. If they ship on their own, take three releases. The core supports both versions. Every plug-in moves. The core drops the old version.
3. Keep a feature that needs the new version off until every active plug-in has agreed to it. Read the agreed versions, not the manifests.
4. Code in the core can turn the new call into the old one, to keep an old plug-in running. Do that only if the old plug-in then keeps every new promise. Otherwise refuse it.
5. Never delete a stored setting because the running plug-in doesn't know it. After a rollback, the newer plug-in will need it again.

**Retire a plug-in**

1. Change the choice in the configuration, and mark the old plug-in as retiring. Don't just drop it. A refused plug-in takes no calls, so nobody could ask it about its open work.
2. Let running calls finish or time out.
3. Settle every "unknown" through its `status`. Keep it until no late reply can arrive.
4. Remove the package and its stored settings. Its account at the provider goes too, if nothing else needs it.

**Hand over**

- The registry's report from a real start: what was admitted, with which version, and what was refused and why.
- Each extension point and contract version that changed.
- The pairs of versions that you tested.
- What no test covers, such as what the plug-in can open on its own.

## Tests that prove it

| Test | Rule |
| --- | --- |
| Start the core with an empty plug-in list and run its main job from start to end | 1 |
| Import check on every change: no core file imports a plug-in, no plug-in imports anything from the core but the plug-in API, and no plug-in imports another | 2, 3, 4 |
| Search the core's files for the names of plug-ins and of what they provide, such as "express" | 3 |
| Give the registry an unknown extension point, no shared version, a double name and a double claim. Each one is refused with a reason, before its code loads, and the core starts | 5, 6, 9 |
| Give it the same manifests in reverse order. The result is the same | 9 |
| Let the configuration choose a plug-in that gets refused. Nobody takes its place | 9 |
| Make a plug-in raise, run past its limit, fail to start and crash its process, and take its provider down. The main job goes on, and each outcome is right | 8, 10 |
| Let activation fail at each step, and count what is still open. Use an old generation, and see it refused | 11 |
| Run the contract suite on every plug-in and every stand-in | 10, 12 |
| Test every pair of versions that can meet. Switch the new feature on while an active plug-in still has the old version, and see it refused | 6 |

No test proves rule 7. In review, check that no rule from the core's promise gets decided in a plug-in.

The contract suite can start like this:

```python
def check_carrier(carrier: Carrier, parcel: Parcel) -> None:
    """The start of the shared suite. Run it on every plug-in and every stand-in."""
    first = carrier.order_pickup(parcel)  # an exception here fails the suite
    assert isinstance(first, Pickup)
    assert carrier.order_pickup(parcel) is first  # the same key gets the first result
    if first is not Pickup.UNKNOWN:
        assert carrier.status(parcel.key) is first
```

- Demand the first result for a repeated key only where the provider can recognize one.
- Test what the provider's stand-in received: required parts arrive unchanged, and nothing protected gets stored or logged.
- Test meanings too, such as the time zone of a field.

The import check has its own traps:

- Compare whole parts of a name. `shop` must not match `shop_plugins`.
- Cover every spelling: `import shop.orders`, `from shop import orders`, and relative imports.
- It sees imports only. It misses code that is loaded by name, a database connection and a call over the network. So review the registry's configuration as well.

## What a break looks like

| In the code | Rule | Do this |
| --- | --- | --- |
| `if carrier.name == "express":` in the core | 3 | Move it into the plug-in. If the contract has no room for it, ask for a contract change |
| A plug-in imports `shop.orders` "for one quick lookup" | 2 | Ask for a field in the contract |
| The trial plug-in imports the parser of the main one | 4 | Ask for the shared part in the plug-in API |
| An entity, a repository or a session in a contract's signature | 2 | Pass the few values that the job needs |
| A plug-in returns `bool` | 10 | Return an outcome. `False` can't say whether it was "not done" or "unknown" |
| `except WaitTimedOut: return Pickup.NOT_ORDERED` | 10 | Return `UNKNOWN`, and ask `status` |
| The clean-up is recorded on the last line of `activate` | 11 | Record it with each acquisition |
| The first plug-in found wins, or a refused choice falls back to another | 9 | Refuse, and say which choice is missing |
| A screen lists what was found or configured, and not what was admitted | 3 | Build the list from the registry |
| A field means something new, and the version is the same | 6 | Raise the version |
| Work from the core's promise sits in a plug-in, "because only this one needs it" | 1, 7 | Move it back |

## When to push back

| What you found | The proof to bring |
| --- | --- |
| The system can't do its main job without the plug-in | The run with no plug-ins, and what failed |
| The plug-in only works if a rule of the core bends | The rule, and the case that breaks it |
| The provider does something that the contract has no outcome for | The recorded answer, and the outcome that you would have to fake |
| The provider can't recognize a repeated key, or can't say what happened to an earlier one | Its answer. "Unknown" can't be settled then, and the owner has to accept the risk of twice or not at all |
| The design counts on the contract for protection | The files, networks and database rights that the process has |
| Every new plug-in needs a change in the core | The last changes. The contract came too early, or the boundary is in the wrong place |
| One plug-in, always shipped, never swapped | The list of plug-ins, and no plan for another. An interface with one adapter does the same with less |

## Watch for

- **A manifest that says more than the code does.** Admission checks the claim only. Run the contract suite on every plug-in in every build.
- **"Failed" with no way out.** Someone has to start the plug-in again, or the next release does. Trying again on its own doesn't cure a wrong setting or a bug.
- **A restart with calls in flight.** Stop taking work, wait a short time, and record the rest as "unknown". The next process asks before it tries again.
- **A stop hook as the only clean-up plan.** It may never run.
- **A late start.** An activation that finishes after its plug-in was replaced must not take work. Check the generation where the call goes out.
- **A new provider asked about the old one's work.** Only the one that got the request can answer for it.

## Done when

- The core runs its main job with an empty plug-in list, in a test.
- The import check and the search for names find nothing.
- Every plug-in and every stand-in passes the same contract suite.
- Every refusal in the registry's report has a reason that someone can act on.
- No path leads from a timeout or an exception to "not done", where the call may have had an effect outside.
- A start that fails at any step leaves nothing open.

## Then open

- `cache/dependencies/hexagonal.md`: the core needs the outside system, so an adapter is enough.
- `cache/objects/adapter.md`: translate a provider's calls and errors into the contract.
- `cache/failure/timeouts.md`: set the time limits on calls to plug-ins.
- `cache/failure/idempotency_keys.md`: make a second attempt safe.
- `cache/failure/bulkheads.md`: keep a plug-in that hangs away from other work.
- `cache/judging/conformance.md`: run the import check on every change.
