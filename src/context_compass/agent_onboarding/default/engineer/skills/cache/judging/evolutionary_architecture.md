# Evolutionary architecture: coding version

Purpose
- Build checks that catch a broken promise on the change that broke it, and keep each change small enough to check and to undo.

Use it when
- The design names a promise that has to hold through every change, and you build what keeps it or what checks it.
- A fitness function, which is a repeatable check of a named promise, fails on your change.
- You add, replace or remove a check, a threshold or an exception.
- You are asked to make the pipeline green.
- Your change touches a path with a time limit, data that a running release reads, or the way two parts depend on each other.

## Don't use it when
- The design names no promise. Ask the architect what the check should protect. Without that, nobody can say what a failure means.
- It is a prototype or a one-off tool, or nothing bad happens when a quality slips for a while. Ordinary tests are enough.
- Nobody will act on the result. A check that may always fail isn't one.

## What it looks like in code

A fitness function is ordinary code: a test, a load run, a scan or a monitor. Two things make it one. It names the promise that it protects, and it gives the same verdict for the same evidence. Settle eight things before you write it: the promise and who owns it, the measure, the population, the criterion, the kind, when it runs, what a failure does, and which evidence is kept.

The kind says what a check can see. It judges one promise, or several on the same run (atomic or holistic). It runs on an event, or all the time (triggered or continual). Its criterion is fixed, or depends on context (static or dynamic). A machine runs it, or somebody follows a written criterion (automated or manual).

**Count everything that was due.** Take a shop that sends a message for each order. On the day of an outage, most messages never go out. The median delay of the few that did still looks excellent. So measure the share of everything that was due. An empty population has no verdict. Report it as unknown, never as green.

```python
from dataclasses import dataclass
from typing import Optional, Sequence

@dataclass(frozen=True)
class DueMessage:
    order_id: str
    accepted_after: Optional[float]  # seconds; None: the provider never accepted it

def share_in_time(due: Sequence[DueMessage], window: float) -> Optional[float]:
    """Pass every due message whose window has closed. None means there were none: no verdict."""
    if not due:
        return None
    in_time = [m for m in due if m.accepted_after is not None and m.accepted_after <= window]
    return len(in_time) / len(due)
```

**Judge two promises on the same run when a fix for one can hurt the other.** A lock on a whole product keeps the stock right, and makes every buyer wait in line. A check of the data passes. A timer with one order at a time passes too. Only a burst shows it.

```python
from typing import Sequence

def judge_burst(sold: int, answer_times: Sequence[float], limit: float) -> dict[str, bool]:
    """Judge one burst of orders for the last item. Pass math.inf for an order that got no answer."""
    in_time = sum(1 for seconds in answer_times if seconds <= limit)
    return {
        "exactly one order got the item": sold == 1,
        "95% answered within the limit": in_time >= 0.95 * len(answer_times),
    }
```

**Answer two questions, not one: is it outside the limit, and did it get worse?**

```python
from typing import NamedTuple

class Verdict(NamedTuple):
    breach: bool  # outside the criterion
    regression: bool  # worse than the baseline

def judge(baseline: float, candidate: float, limit: float, tolerance: float) -> Verdict:
    """Compare one candidate with its limit and with the current release, under the same load."""
    return Verdict(breach=candidate > limit, regression=candidate - baseline > tolerance)
```

| Breach | Regression | What it means | What you do |
| --- | --- | --- | --- |
| No | Yes | Within the limit, but your change used up room | Say what the time bought. Expect that question |
| Yes | No | The promise was broken before your change | Don't hold this change for it. Report it to whoever owns the promise |
| Yes | Yes | Your change broke it | The release waits |

**Let an exception end by itself.** Keep it beside the rule, so that the build enforces the date and nobody has to remember it.

```python
from datetime import date

EXCEPTIONS: dict[tuple[str, str], date] = {
    ("supplier_feed", "stock.tables"): date(2027, 4, 30),
}

def exception_allows(importer: str, imported: str, today: date) -> bool:
    """True only for a granted exception that hasn't expired."""
    expiry = EXCEPTIONS.get((importer, imported))
    return expiry is not None and today <= expiry
```

**Build the coupling that the design chose.** Each row can be checked.

| The design says | In code | What checks it |
| --- | --- | --- |
| They succeed or fail together | A call through the public interface, inside one transaction | A burst on the rule that spans both |
| The other part may be late | A record in an outbox table, written in the same transaction as the change. The other part reads it later | A run with the other part switched off. The main work still commits |
| An outside provider may fail | An adapter inside one part, with retries. The main path never waits for it | A rule on imports: nothing on the main path imports that adapter |
| Each part owns its data | No other part writes its tables | A check of who writes which table. An import rule can't see it |

**Run each check in the earliest place where it still means something.**

| Where | What runs there | What a failure stops |
| --- | --- | --- |
| Every commit | Rules on imports and on table ownership, expired exceptions, scans over generated data, unit tests | The merge |
| Every merge | What needs a database or a stand-in provider, such as the burst for the last item | The candidate moves no further |
| Every release candidate | A recorded load, whole user journeys in each kind of browser that customers use, the rollback drill, checks by hand | The release |
| In production, all the time | Probes, scans of live data, the share of messages in time, whether each look at private data has a log entry | Nothing by itself. It alerts, and somebody decides: roll back, fix forward or wait |

- Keep the checks on every commit fast. Once they are too slow to run on every change, they no longer guard every change.
- The same measure can run in two places: as a load run on each candidate, and as a monitor on real orders. The monitor can hold a release too. When the last release used up the room, the next one waits.

## Rules

The architect has these rules in the same words and under the same numbers.

1. **Start from the promises, not from the checks that are easy to write.**
   - Reason: what is easy to check is usually structure and test coverage. A promise that nobody names isn't protected, because nothing fails when it erodes.
   - What breaks: everything is green, and nothing watches the data, the privacy or the running system.
2. **Keep the promise, the measure and the action apart, and write down what the measure leaves out.**
   - Reason: the measure is always narrower than the promise. A timer on the server doesn't see the customer's phone.
   - What breaks: somebody takes a green measure for a kept promise.
3. **Define the population before you measure, and keep every attempt in it: what failed, what timed out, what is still waiting and what was never tried.**
   - Reason: those are its most important members, not noise.
   - What breaks: the measure gets better as the system gets worse.
4. **A binding promise has no threshold to tune. The threshold of a negotiable one changes only through whoever owns the promise.**
   - Reason: a binding promise is kept or broken, with nothing in between. A threshold is part of what was promised, so it isn't yours to move.
   - What breaks: "99.9% of orders are charged once" quietly permits the rest. When the promise is about data, build three things: a guard where the data is written, a test on every change, and a scan of the running system.
5. **Measure at the boundary that the user experiences. Budgets for single components only help to find the cause.**
   - Reason: no component sees the time that passes between components.
   - What breaks: two parts each stay within one second. A new call between them takes two. Every component check passes, and the customer waits.
6. **Give each promise its own verdict, binding ones first. Never blend them into one score.**
   - Reason: no gain in speed may pay for a broken binding promise.
   - What breaks: a fast release that charges twice scores as well as a slower one that doesn't.
7. **Fix the criterion before you see the result. When it depends on context, such as opening hours, fix that rule in advance too.**
   - Reason: a criterion that is chosen afterward is a relaxed threshold. Record which branch of the rule applied, so that a reader can see why an outage didn't count.
   - What breaks: "it was busy, so slower is fine" passes every time.
8. **Give every check a known-bad case that it must reject and a known-good case that it must accept. Run both whenever the check changes.**
   - Reason: a check that can't fail protects nothing.
   - What breaks: somebody makes the scan faster, and it skips half of the cases. It stays green for months.
9. **Report a breach and a regression separately. A breach is outside the criterion. A regression is worse than the baseline.**
   - Reason: they need different answers.
   - What breaks: with only pass or fail, a change that ate up nearly all the room gets no question. A change that altered nothing gets the blame for an old breach.
10. **Grant an exception, don't loosen the rule. Give it a scope, a reason, a check that covers the gap, and an expiry date that the build enforces.**
    - Reason: sometimes a rule can't be met for a while, for a good reason. An exception is visible, narrow and temporary. Whoever owns the promise grants it, not you.
    - What breaks: a loosened rule stays loose for everybody, and nobody remembers why.
11. **Keep every change small, and possible to undo.**
    - Reason: a check that fails on a small change points at the change. The same failure after a month of changes starts a search.
    - What breaks: nobody knows what broke it, and rolling back takes everything else along.
12. **Tie together what must change and succeed together. Keep apart what changes for different reasons or fails separately.**
    - Reason: coupling decides how big the next change has to be. Splitting parts that have to change together only moves the coupling to where it is harder to see.
    - What breaks: too loose, and a rule that spans two parts can't be kept. Too tight, and the outage of a message provider stops the orders.
13. **Somebody else reviews a change to a check, apart from the change that it would let through.** The owner looks at it when something passes afterward that fails today. Whoever owns the promise looks at the rest.
    - Reason: whoever needs the green result shouldn't decide what green means. You may draft the change. You don't accept it.
    - What breaks: a skipped check, a narrower population or a higher limit passes for a fix.
14. **Never retire a check because it fails often.**
    - Reason: it is either right, and the system needs fixing, or wrong, and it needs revising.
    - What breaks: the promise goes unwatched exactly while it is in trouble. For a good reason to retire one, show that its promise is gone, or that another check catches the same failures. Whoever owns the promise decides.

## Steps

**Plan**
1. Read the promise in the design entry: who owns it, binding or negotiable, the criterion, what a failure does.
2. List the existing checks that your change touches. Ask of each one: after this change, does its scope still match its promise?
3. Settle the eight things for each new check. Write down what its measure leaves out.
4. Cut the change into steps that can each be released, watched and undone alone. A change that takes weeks to merge isn't small, however well it was planned. Three ways help. A feature toggle keeps released code off until a setting turns it on. A parallel change adds the new structure beside the old one, moves over, and then removes the old one. A new path takes a small share of the work while the old one keeps running.
5. Put the checks, the steps and the way back into the plan on the design ticket. If a threshold or an exception has to change, ask for that separately.

**Build**
1. Write the known-bad case first, and watch the check reject it. Then add the known-good case.
2. Set the tolerance from the baseline's own spread. Run the current release several times under the same load. Choose a tolerance above the largest difference between those runs. A load that varies a lot needs more runs and a wider tolerance. Record the tolerance with the runs that it came from.
3. Change shared data in three steps: expand, migrate, contract. The old release has to work after each of the first two. The last step can't simply be undone, so release it alone and at a quiet time.
4. When a promise is about the way you release, do the thing itself in a test environment. The rollback drill below is one.
5. When an incident slips past every check, undo the release first. Then add the check that was missing. Bring it up to the same standard: a promise, an owner, a criterion, an action, a known-bad case.

**When a check fails on your change**
1. Run the current release again under the same conditions. Now you know whether it is a breach, a regression or both.
2. Find where it went. This is what the budgets of single components are good for.
3. Fix the code, or choose another way. Then run the same check again.
4. Look at what the fix opens. A cached answer makes the path quick, and it can be out of date. Take such a question to whoever owns the promise.
5. Record it on the design ticket: the check and the version of its criterion, the result and the baseline, the cause, the decision, the second result, and any open question with a name.

**Replace a measure that has gone stale**
1. Leave the promise as it is.
2. Run the old and the new measure on the same events for a while, and compare them.
3. Show the new one its known-bad and its known-good case.
4. Give the criterion a new version. Keep the old results readable, so that they still mean what they meant.
5. If the promise itself should change, that is a question for whoever owns it.

**Hand over**
1. Name each promise that you touched, and each check that you added or whose scope you changed.
2. Say what each check doesn't see.
3. Give the run in which the known-bad case failed, the version of each criterion, and each exception with its expiry date. The design engineer needs them for the context docs.

## Tests that prove it

Keep the known cases beside the check. This shop has two warehouses, and its two scans have different scopes on purpose:

```python
from collections import Counter
from typing import Iterable, NamedTuple

class Shelf(NamedTuple):
    item: str
    warehouse: str
    on_hand: int
    reserved: int

class Charge(NamedTuple):
    order_id: str
    warehouse: str
    cents: int

def short_shelves(shelves: Iterable[Shelf]) -> list[tuple[str, str]]:
    """Return (item, warehouse) where more is reserved than is there. Never add warehouses up."""
    return [(s.item, s.warehouse) for s in shelves if s.reserved > s.on_hand]

def charged_twice(charges: Iterable[Charge]) -> list[str]:
    """Return each order with more than one charge, across all warehouses."""
    counts = Counter(charge.order_id for charge in charges)
    return sorted(order_id for order_id, count in counts.items() if count > 1)

def test_rejects_a_shortage_that_another_warehouse_could_cover() -> None:
    bad = [Shelf("jacket", "north", on_hand=1, reserved=2), Shelf("jacket", "south", on_hand=9, reserved=0)]
    assert short_shelves(bad) == [("jacket", "north")]

def test_rejects_one_charge_in_each_warehouse() -> None:
    bad = [Charge("o1", "north", 500), Charge("o1", "south", 500)]
    assert charged_twice(bad) == ["o1"]

def test_accepts_a_fully_reserved_shelf_and_one_charge_for_each_order() -> None:
    assert short_shelves([Shelf("jacket", "north", on_hand=2, reserved=2)]) == []
    assert charged_twice([Charge("o1", "north", 500), Charge("o2", "north", 500)]) == []
```

If somebody later groups the charges by warehouse, the second test fails. The gap shows up in the build, not on a customer's bill.

| Check | It must reject | It must accept |
| --- | --- | --- |
| Share in time | A day when one channel delivers nothing, and the other is fast | A day when everything arrives in the window |
| Time for the whole path | A slow call between two parts that are each within budget | The current release |
| Burst | A second sale of the last item. Also a lock that keeps the data right and makes everybody wait | One sale, with quick answers for all |
| Charged once | The provider's confirmation arrives three times and leaves three charges | It arrives three times and leaves one |
| Rule on imports | An import of another part's private code | An import of its public interface |
| Expiring exception | The day after the date | The date itself |
| Log completeness | One look at private data without an entry | A look with its entry |
| Rollback drill | A candidate that drops a column which the current release still reads | A candidate that only adds a column |

**The rollback drill.** Put the candidate over the current release, roll it back, and roll it forward again. After each step run the main user journeys. Every step has to finish without a helping hand. Going back has to stay within its time limit. A step that never finishes counts as failed. The drill mostly fails for a reason that no code test sees: the candidate changed the data in a way that the earlier release can't read.

## What a break looks like

| What you see | What it usually means |
| --- | --- |
| The measure gets better during an outage | Failures fell out of the population |
| Every component is within its budget, and customers complain | Time is lost between components, and nothing measures the whole path |
| A threshold, a filter or an exception changes in the same commit as the code that failed | The check was bent to fit the code |
| A check was never red, and has no known-bad case | Nobody knows whether it can fail |
| A check is skipped, or marked as allowed to fail | The promise is unwatched |
| The import rules are green, and one part writes another part's table | The rule lives where this check can't look |
| After a growth step, a scan reports odd new failures or none at all | Its scope no longer matches the promise |
| The check is green, and the outcome gets worse | The measure has lost the promise |

## When to push back

Bring a measurement, not an opinion.

- **The promise can't be checked as written.** Two readers of the same evidence could disagree. Ask for what is missing: the scope, the population, the criterion or the context.
- **This design can't meet the criterion.** Bring the baseline, the candidate, and where the time went. Ask for a change to the design or to the criterion. Both belong to somebody else.
- **Two promises pull against each other.** Bring one run that keeps the first and breaks the second.
- **The breach is older than your change.** Bring the baseline run that fails already. Holding your change would punish the wrong one, and whoever owns the promise needs to know.
- **The measure has lost its promise.** Bring a case where the check is green and the outcome is bad. Propose a new measure.
- **The coupling is wrong for the promise.** Bring a run with the other part or the provider switched off, and show what stops.
- **The design wants flexibility that nobody named a need for.** Ask which expected change needs the queue, the plug-in system or the separate service. Each costs more to run and to recover.

## Watch for
- **"Make the pipeline green."** There are two honest ways: fix the code, or ask whoever owns the promise to change the criterion. Skipping the check, filtering its population or raising the limit are easy and wrong.
- **A check that fits today's code.** It passes, and it couldn't fail. Such checks are quick to write and look finished. The known-bad case is the guard against them.
- **A scan taken for a guard.** A scan finds a broken rule after it broke. Prevention is the constraint or the lock at the write. You need both.
- **Little traffic.** With 200 orders a day, the slowest 5% are ten orders. A small share of real traffic shows a broken page, not a small slowdown. Lean on checks before release, and send test transactions through production. Keep those out of real lists, reports and stock.
- **The end of an exception.** The date ends the permission, not the consequences. What was written under it is still in the database, and other checks still have to cover it.
- **"Holistic" for a timer that crosses several components.** Holistic means several promises judged on the same run. A timer judges one, however far it reaches.
- **Two meanings of static and dynamic.** Static analysis reads code without running it. A static criterion is a fixed limit. A timer with a fixed limit measures a running system against a static criterion.

## Done when
- Each new or changed check names its promise, and its eight things are settled.
- Its known-bad case was rejected and its known-good case was accepted, in the version that you hand over.
- You looked at each existing check that your change touches, and said whether its scope still fits.
- No threshold, population or exception changed without whoever owns the promise.
- The change can be undone. Where the pipeline has a rollback drill, this candidate passed it.
- The hand-over says what the checks don't see.

## Then open
- `cache/judging/conformance.md`: for rules on imports and table ownership, and for judging a finding.
- `cache/data/schema_evolution.md`: before you change data that a running release reads.
- `cache/failure/transactional_outbox.md`: when the design says that another part may be late.
- `cache/practices/ci_cd.md`: when the pipeline itself has to be built or repaired.
- `subjects/rules_that_must_never_break.md`: for the guard behind a binding promise.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: for the ordinary tests beside these checks.
