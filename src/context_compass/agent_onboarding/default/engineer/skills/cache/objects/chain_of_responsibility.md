# Chain of Responsibility: coding version

Purpose
- Build a chain in which each handler says for itself whether a request is its own, and in which a refusal never slides on to the wrong handler.

Use it when
- The sender can't tell which of several handlers owns a request, and each handler can recognize its own.
- An old and a new system run side by side during a changeover, and each one knows only its own requests.
- Several callers carry a copy of the same ordered "is it yours?" checks.

## Don't use it when
- There is only one handler. Call it directly. The answers stay the same, and there is no order to set up.
- The request already names its owner, for example with a prefix. Use a dictionary from prefix to handler. The search is gone, and two owners for one prefix become a setup error. Keep the same answers for refused, unavailable and unknown.
- Every stage has to run, such as parse, clean up and check. That is a pipeline. A chain stops at the handler that takes the request, even when that handler refuses it.
- A handler can't say "not mine" without a guess. If it has to ask a slow system first, the wait alone can rule a chain out.

## What it looks like in code
- The **client** sends a request into an ordered list of **handlers**. It doesn't know which one will answer.
- Each handler first decides whether the request is its own. Only then does it touch anything that can fail or refuse.
- The order sits in one list, as below, or each handler links to the next one, its **successor**. A list shows the whole order in one place. With links, test that the setup can't build a loop.

A parcel service has taken over another carrier. Each of the two systems knows only its own tracking codes.

```python
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class Answer(Enum):
    PASS = "not mine"
    FOUND = "found"
    REFUSED = "mine, but void"
    UNAVAILABLE = "mine, but I can't look it up now"
    NO_HANDLER = "nobody's"


@dataclass(frozen=True)
class Outcome:
    answer: Answer
    parcel: Optional[str] = None


class CarrierHandler:
    """Answers for the codes that one carrier issued. None marks a void label."""

    def __init__(self, parcels: dict[str, Optional[str]], online: bool = True) -> None:
        self._parcels, self._online = dict(parcels), online

    def handle(self, code: str) -> Outcome:
        if code not in self._parcels:
            return Outcome(Answer.PASS)
        if not self._online:
            return Outcome(Answer.UNAVAILABLE)
        parcel = self._parcels[code]
        return Outcome(Answer.REFUSED if parcel is None else Answer.FOUND, parcel)


def route(code: str, handlers: tuple[CarrierHandler, ...]) -> Outcome:
    for handler in handlers:
        outcome = handler.handle(code)
        if outcome.answer is not Answer.PASS:
            return outcome
    return Outcome(Answer.NO_HANDLER)
```

## Rules
1. **Pass means "not mine", and nothing else.** It is the only answer that lets another handler act. If a handler also passes when it fails, its request goes to one that knows nothing about it, and the caller hears "unknown" during an outage.
2. **A refusal stops the chain.** The owner has answered. A default handler that runs after a refusal applies the action to the wrong thing. Tell the person what would have worked instead.
3. **An owner that can't answer now stops the chain too.** Nobody else can answer for it, and asking further turns an outage into "unknown". Report "unavailable". Keep the request under its original reference, and retry only as far as the agreed policy allows.
4. **A handler that can't tell whether a request is its own stops the chain and reports a routing problem.** Both guesses are dangerous. A wrong pass loses the request, and a wrong match acts on someone else's. This also covers a handler that needs the failed system to recognize its own requests.
5. **Handlers don't share a scope, unless the design gives an order of precedence.** Precedence says who goes first when two handlers can both take a request. Without it, a new order in the setup silently changes the owner.
6. **The end of the chain has its own outcome.** A request can pass every handler. Say that nobody took it, tell the person what to do next, and don't reveal what exists. A silent end looks like success.
7. **The chain finds the owner. The operation behind it decides.** It checks permission, the business rule and the expected revision, which is the version that the request was made for. So a found request has to carry that revision along. Without the check, an old request finds its owner and changes something that has moved on since.
8. **The order sits in one place, and you can see which handlers were asked.** Speed and faults both depend on the order. Keep protected contents out of that trace.

## Steps
1. **Plan:** list the handlers in order. For each one, write how it recognizes its own requests.
2. **Plan:** look at real requests. If one stable part of them names the owner, plan a lookup instead.
3. **Plan:** write what the caller gets for found, refused, unavailable, can't tell and nobody. The design gives the words that a person sees. If it doesn't, ask the architect.
4. **Build:** the outcome type first, with "pass" as its own value. Then the dispatcher, then the handlers, each with the ownership check on top.
5. **Build:** connect a found request to the operation that owns the change.
6. **Hand over:** tell the design engineer the installed order, the scope of each handler, where the order is set, and when an old handler can go.

## Tests that prove it
- A match at the front: no later handler is asked. Then a match further back.
- A refusal, although a later handler would accept the same request.
- An outage at the owner: the answer is "unavailable", and no later handler is asked.
- A request that nobody knows, and an empty chain.
- An old but valid request, through the real operation: refused as stale, and nothing has changed.
- The order from the real setup, through the normal entry point.

```python
def test_a_refusal_never_reaches_the_next_handler() -> None:
    first = CarrierHandler({"A1": None})
    second = CarrierHandler({"A1": "parcel 1", "B2": "parcel 2"})
    assert route("A1", (first, second)) == Outcome(Answer.REFUSED)
    assert route("B2", (first, second)) == Outcome(Answer.FOUND, "parcel 2")
    assert route("C3", (first, second)) == Outcome(Answer.NO_HANDLER)


def test_an_outage_at_the_owner_is_not_an_unknown_code() -> None:
    down = CarrierHandler({"A1": "parcel 1"}, online=False)
    assert route("A1", (down, CarrierHandler({}))) == Outcome(Answer.UNAVAILABLE)
```

## What a break looks like
- `None` or an exception stands for both "not mine" and "failed".
- The last handler does something by default, instead of reporting that nobody took the request.
- A handler changes data before it has decided whose request it is.
- The order exists only in a settings file, and no test loads that file.
- Two callers each build their own list.

## When to push back
- The design asks for a chain, and a stable part of the request names the owner. Proof: a set of real requests, each mapped to one handler by that part. Offer the lookup with the same answers.
- There is one handler, and the second is a guess. Proof: no request today would reach a second one. Offer the direct call behind the same answers.
- Two handlers claim the same request, and the design gives no precedence. Proof: that request. Don't pick an order yourself.
- The design doesn't say what the caller gets when the owner refuses or is down. Ask. A default that you pick becomes a promise that nobody agreed to.

## Watch for
- Middleware with a `next` parameter. It shows how the flow goes on, not what stopping means. Some middleware calls the next one and looks at its result on the way back. Read it before you treat it as a chain.
- Slow handlers at the front. Every handler before the owner adds its own lookup time.
- A chain that outlives the changeover. When nothing needs the old handler anymore, remove it and call the other one directly. Keep the answers for unknown, refused and unavailable.
- Requests that get a new format that names the owner. Move to a lookup while both formats are still recognized.

## Done when
- Every handler can say "not mine" without a guess.
- Each outcome has a test, and one test runs the installed order through the normal entry point.
- No handler changes anything by itself.
- The answers that a caller gets match the design.

## Then open
- `cache/objects/command.md`: the request that was found has to run later.
- `cache/objects/strategy.md`: the receiver is known, and only the way to do the job varies.
- `cache/processing/pipes_and_filters.md`: every stage has to run.
- `cache/failure/routing.md`: the requests are messages between systems.
