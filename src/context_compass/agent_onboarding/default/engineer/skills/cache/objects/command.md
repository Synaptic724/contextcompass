# Command: coding version

Purpose
- Turn a request into something that can wait, be repeated or be undone, without acting on the wrong facts when it finally runs.

Use it when
- A request gets a life of its own: someone confirms it now, and it runs later, in a batch or from a queue.
- A delayed callback reads form values that may have changed in the meantime.
- Several independent callers carry copies of the code that carries out the same action.
- A local edit needs undo, or a history has to keep the original request.

## Don't use it when
- The call runs at once and nothing outlives it. Use one function for the button, the shortcut and the menu. It can take an expected revision and a request key too, and be just as safe to retry.
- You only expect to need a queue, an undo stack or a registry of commands. Build them when a real request needs them. The pattern itself needs none of them.

## What it looks like in code
- The **client** forms the request and binds it to the **receiver**, the part that owns the rule and the effect.
- The **invoker** runs commands through one common call. It doesn't know what they do.
- The receiver checks the request against the current facts. Then it applies or refuses it.

| Form | Fits | Take care |
| --- | --- | --- |
| A call with bound values | One action inside one process | Bind the values, not the form that shows them |
| An object with `execute()` | Several kinds of action behind one invoker | The object carries values. The rules stay with the receiver |
| A data command, a record that a handler reads | A request that outlives the process | Give it an action name, required fields and a format version. Check it like a new request when it is read |
| A macro command, a group behind the same call | A batch | Say whether part of it may succeed |

A shop confirms price changes now and applies them later. This is the receiver:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class PriceChange:
    product: str
    expected_revision: int
    cents: int
    key: str


class PriceList:
    """The receiver. It owns the rules, the effect and the recorded results."""

    def __init__(self, prices: dict[str, tuple[int, int]]) -> None:
        self.current = dict(prices)  # product: (revision, cents)
        self._results: dict[str, tuple[PriceChange, str]] = {}

    def apply(self, request: PriceChange) -> str:
        if request.key in self._results:
            bound_request, result = self._results[request.key]
            return result if bound_request == request else "conflicting key"
        result = self._change(request)
        self._results[request.key] = (request, result)
        return result

    def _change(self, request: PriceChange) -> str:
        if request.product not in self.current:
            return "missing"
        revision, _ = self.current[request.product]
        if revision != request.expected_revision:
            return "stale"
        self.current[request.product] = (revision + 1, request.cents)
        return "changed"
```

This runs in memory and for one user. A real store saves the change and the result in one transaction, and checks who is asking.

In Python, a call with frozen values is already a command:

```python
from collections.abc import Callable
from functools import partial

Command = Callable[[], str]


def run_batch(commands: tuple[Command, ...]) -> list[str]:
    """The invoker. It knows neither prices nor rules."""
    return [command() for command in commands]


def confirm(prices: PriceList, request: PriceChange) -> Command:
    return partial(prices.apply, request)
```

## Rules
1. **Capture the values when the intention is formed. Check them against the current facts when the command runs.** The target can change in between. Without the capture, the command acts on whatever the screen shows by then. Without the check, it overwrites a newer change.
2. **The receiver owns the rules and the effect. The invoker knows neither.** The rules have to hold for every way in. A check that sits in the command or the invoker is missing from the next caller.
3. **A request that can be retried has a stable key, and the key is bound to the exact target and inputs.** The same key with the same inputs returns the recorded result. The same key with other inputs is a conflict. A new intention gets a new key. Look keys up for one user and one kind of request, never across all of them. Without the key, a retry acts twice. Without the binding, a reused key reports someone else's success.
4. **The effect, the key, the binding and the result are saved together, if a crash or a lost reply can come between them.** Otherwise the effect is there, nobody can find it, and the next attempt repeats it.
5. **Decide which results use up a key.** If refusals are recorded too, a repeat reports the same refusal, even when the facts have changed since. The person then needs a new request, not another try.
6. **Check permission before you read or return a recorded result.** The result already says something about the target.
7. **An acknowledgment from a queue isn't a result.** It says that processing can begin. Only the receiver knows what happened.
8. **Undo is for local changes. An effect that others have seen needs a new operation that compensates for it.** The seat that you gave back may belong to someone else by now. The new operation passes today's checks, and the old one stays in the history.
9. **A group says whether part of it may succeed.** It also says whether the next item runs after a refusal. "All or nothing" needs one transaction around every change. Work that crosses that boundary needs a way to recover, and people may already have seen the half that is done.

## Steps
1. **Plan:** name every place that forms the request, the values that it captures, and the receiver with its checks.
2. **Plan:** write what a late, a repeated and a refused request returns. Write how long requests are kept, and which protected data they hold.
3. **Build:** the frozen request first, then the receiver with its checks, then the command and the invoker.
4. **Build:** send every invoker through the same request, and remove the copies.
5. **Hand over:** tell the design engineer who invokes it, where waiting requests are stored, their format version, and how long they live.

## Tests that prove it
- The target changes between capture and run: the command is refused as stale, and the newer state is untouched.
- The same command twice: one effect, and the same result both times.
- The same key with other inputs: a conflict, and nothing changes.
- One item in the middle of a batch is missing: the later ones still run, if the design allows part of a batch.
- The form is edited after the confirmation: the command keeps the old values.
- The reply is lost after the commit: the same request again returns the recorded result. Run this through the real store.
- Two requests compete for the same target, through the real store.

```python
def test_a_late_command_never_overwrites_a_newer_change() -> None:
    prices = PriceList({"mug": (1, 900), "cup": (1, 500)})
    mug = confirm(prices, PriceChange("mug", 1, 800, "key-1"))
    cup = confirm(prices, PriceChange("cup", 1, 450, "key-2"))
    prices.current["mug"] = (2, 950)  # someone else was faster

    assert run_batch((mug, cup, cup)) == ["stale", "changed", "changed"]
    assert prices.current == {"mug": (2, 950), "cup": (2, 450)}
    assert prices.apply(PriceChange("mug", 2, 700, "key-2")) == "conflicting key"
```

## What a break looks like
- A lambda that reads `form.price` when it runs.
- A retry that makes a new key each time.
- A worker that trusts a stored request because it was valid when it was queued.
- "Undo" that sets a status field back on something that others have already acted on.
- A screen that says "done" when the request was only accepted.

## When to push back
- The design asks for a command, and every call runs at once. Proof: the list of callers, none with a queue, a batch or undo. Offer one function with the same revision, key and results.
- The design promises undo for something that leaves the system. Proof: who has seen or used the effect by then. Offer a compensating operation.
- The design calls a batch "all or nothing", and the work crosses two stores. Proof: the moment when one store has committed and the other hasn't. Ask what should happen to half a batch.
- The design doesn't say what a late request does. Ask. Don't let it act on whatever is there by then.

## Watch for
- A record with named fields is only a request. Something still has to check it and run it.
- A history with undo for several values that depend on each other. Let the command hold a memento, a captured earlier state.
- Removing a command layer. Send its live callers through one receiver call with the same checks. If stored requests can still arrive, keep the old reader until every one of them is settled.

## Done when
- No command reads anything changeable that it didn't capture.
- The late, the repeated and the conflicting request each have a test through the real store.
- Every caller uses the same receiver, and the invoker holds no rule.
- The caller can tell "accepted" from "done".

## Then open
- `cache/objects/memento.md`: undo has to bring back several values at once.
- `cache/failure/idempotency_keys.md`: requests are retried between systems.
- `cache/failure/transactional_outbox.md`: the request is saved with a change and sent later.
- `subjects/work_in_the_background.md`: a worker runs the commands.
