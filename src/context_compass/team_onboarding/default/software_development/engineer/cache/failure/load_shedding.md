# Load shedding: coding version

Purpose
- Keep the important work finishing when there is more work than the system can do

Use it when
- Under load, everything gets slower for everybody
- The design entry or the design ticket says what may be left out or refused under pressure
- Requests wait in a line that has no limit
- A slow dependency fills the service, although no more requests come in than usual

## Don't use it when
- The accepted work is similar in cost and importance. A fixed cap on the work in progress is enough. It has no modes that can go wrong.
- The optional part can leave the busy path altogether. Compute it at another time, and put a cap on the rest.
- The shortage is known and cheap to fix, and the wait stays bounded in the failure that you agreed on. Add capacity.

Even then, keep a hard limit if more work can be let in than the system can finish.

## What it looks like in code
A gate decides before the work takes anything. It counts and decides in one step.

```python
from enum import Enum
from threading import Lock


class Work(Enum):
    ORDER = "place an order"
    PRODUCT_PAGE = "product page"
    SALES_REPORT = "sales report"


class Answer(Enum):
    FULL = "full"
    WITHOUT_REVIEWS = "without reviews"  # and the page says that they are missing
    REFUSED = "refused"  # nothing was started


class Gate:
    """Ask before the work takes a connection. Call `done` when admitted work ends, also after an error."""

    def __init__(self) -> None:
        self._lock, self._running, self._busy = Lock(), 0, False

    def ask(self, work: Work, oldest_wait: float) -> Answer:
        with self._lock:
            if self._running >= 30 or oldest_wait >= 0.4:
                self._busy = True
            elif self._running < 15 and oldest_wait < 0.2:
                self._busy = False  # lower values to leave than to enter
            places = 40 if work is Work.ORDER else 35  # the last five are kept for orders
            if self._running >= places or (self._busy and work is Work.SALES_REPORT):
                return Answer.REFUSED
            self._running += 1
            cheaper = self._busy and work is Work.PRODUCT_PAGE
            return Answer.WITHOUT_REVIEWS if cheaper else Answer.FULL

    def done(self) -> None:
        with self._lock:
            self._running -= 1
```

The numbers are only examples. Take yours from a load test of the resource that you protect.

| Work | Under pressure | What people see |
| --- | --- | --- |
| Optional and expensive, such as a report | Refuse it before the query | "Not started. Try again later" |
| Useful without its extras, such as a product page | Serve the core from the current record | The core, and a note about what is missing |
| Important, such as an order | Keep the last places for it, and let it in until the hard limit | A clear "not accepted" at the limit, and never a guess |
| Already accepted, such as a refund that is due | Leave it pending, and drain it later at a limited pace | It is still pending, and how old it is |

## Rules
- **Refuse work before it takes the resource that needs protection.** A refusal after the query, or after the wait for a connection, has already cost what you wanted to save.
- **Leave out only what people can safely do without, and show that it was left out.** A page without reviews still helps. A stock level that is guessed to save a query leads to an order that can't be filled.
- **Never shed what was already promised. Committed work and unknown results stay, with their identity.** Refuse new work instead. Accepted work may wait. Retire it only when the design says that it has gone stale, with a reason and a count. Money that is still owed goes to a person instead.
- **Measure what you protect.** The work in progress and the age of the oldest waiting request show a slow dependency. The number of requests per second doesn't, because it stays normal.
- **Leave the busy mode at lower values than you enter it.** With one value for both, the mode flips with every small change. You can also ask that the pressure stays low for some time.
- **Keep a hard limit above the modes.** Past it, refuse all new work, the important work too. Otherwise the service accepts what it can't finish.
- **Put a limit on every line of waiting work.** A line without a limit refuses people too. It does it slowly, and no number shows it.
- **Say which kind of "no" it is.** "Refused, nothing was started" can be sent again. "Let in, but the reply got lost" is an unknown result, and a repeat could do the work twice. HTTP 503 says that the service can't take the request for now, and it can carry `Retry-After`. HTTP 429 is about a rate. Neither one tells what happened to a write. Keep the reason in your own records.
- **Leave room for the refusals.** Quick refusals bring callers back quickly, and often together. That is load as well.

## Steps
Plan
1. Take from the design which work matters most, what may be left out, and what a refusal looks like. If the design doesn't say, ask. The owner decides who gets less.
2. Find the resource that runs out. Choose a measurement that follows it.
3. Find the earliest point where you know what kind of work it is, before a large body is read, a connection is taken or a write begins.
4. Put in the plan: the values to enter and to leave, the hard limit, and the answer for each kind of work.

Build
5. Decide and count in one step. Give the place back on every way out.
6. Mark what was left out in the answer itself, so that a screen can't show it as empty or zero.
7. Count apart: finished, finished with less, refused, and failed.

Hand over
8. Tell the design engineer the order of importance, the values, and what callers get in each case.

## On the evening itself
It's slow right now, and somebody asks for a bigger server. When people can't do what they were promised, open `team_onboarding/default/software_development/general/team/incident_loop.md` first. Then find out whether it's a shortage or a jam. Count how many come in a minute and how many get finished, and look at how old the oldest waiting one is.

| What you see | What it is | What helps |
| --- | --- | --- |
| More come in than usual, and as many get finished as always | **A shortage.** There is more work than the system can do | Refuse or pause what is optional. More capacity helps too, once it really serves |
| As many come in as usual, and fewer get finished | **A jam.** Something behind is slow or full, such as the database or a provider | Look there first. More workers would only wait in front of it, and make it worse |
| The line is empty, and results still don't arrive | The work is stuck further on | Look at the provider before you pay for another worker |

- **Work out when the line is gone.** 50 orders a minute come in, and 40 get finished: after 20 minutes, 200 are waiting. When only 30 come in again, that takes another 20 minutes. Give the owner this time, next to the time until a bigger server really serves.
- **Count repeated tries apart.** They keep the workers busy, and finish nothing new.
- **Look at who gets the work next.** More workers can move the jam to the people who check orders by hand.

Pausing something or adding a server changes the live system. It takes the owner's yes, or a line in `special_instructions/live_system.md`.

## Tests that prove it
- Push the load over the limit. The important work still finishes inside its target. A test that only shows a refusal proves little.
- Look at a refused request: no connection, no query, no write.
- Keep the request rate normal and slow a dependency down: the gate still reacts.
- Let all refused callers come back at the same moment: the important work still finishes.
- Shed new work while accepted work is pending: the accepted work is still there with the same identity, and it drains afterward.
- Run the cheaper path in the normal test suite. In real life it runs rarely, so nobody notices when it breaks.

```python
def test_the_mode_does_not_flip_between_the_two_values() -> None:
    gate = Gate()
    assert gate.ask(Work.PRODUCT_PAGE, oldest_wait=0.1) is Answer.FULL
    assert gate.ask(Work.PRODUCT_PAGE, oldest_wait=0.4) is Answer.WITHOUT_REVIEWS
    assert gate.ask(Work.PRODUCT_PAGE, oldest_wait=0.3) is Answer.WITHOUT_REVIEWS
    assert gate.ask(Work.PRODUCT_PAGE, oldest_wait=0.1) is Answer.FULL
```

## What a break looks like
- The refusal happens deep in the code, after the connection was taken.
- Pending refunds or messages disappear when the service is busy.
- The busy mode goes on and off every few seconds.
- Response times look better during an overload. Fast refusals are counted together with real answers.
- A list comes back empty, and nobody can tell "nothing there" from "left out".

## When to push back
- The design doesn't say which work matters most. A developer shouldn't decide who gets less.
- The work is all alike. Show that a fixed cap meets the same target under the same burst.
- The design lets something go that was already confirmed to a person. Name the promise that it breaks.
- The service is short of capacity on normal days too. Show the numbers. Shedding would only hide it.

## Watch for
- A rule that always refuses the same small group. Look at refusals by kind of work and by kind of caller.
- Other instances and other paths that use the same resource without asking the gate.
- Selective rules that have outlived their reason. When a fixed cap holds under the same burst and the same slow dependency, take the rules out.

## Done when
- Under overload, the important work meets its target in a test
- A refused request costs none of the protected resource
- Every answer shows what was left out, and every refusal says that nothing was started
- Nothing that was accepted got lost

## Then open
- `cache/failure/bulkheads.md` to keep a share for the important work
- `cache/failure/rate_limiting.md` for the limits of single callers, and for the drain afterward
- `cache/failure/circuit_breakers.md` when a failing dependency is the cause
- `cache/failure/watching_and_changing.md` for seeing it in a running system
