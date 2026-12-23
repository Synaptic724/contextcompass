# Constraint-based design: coding version

Purpose
- Build the chosen design so that its hard constraints really hold, and show it with a case when one of them can't.

Use it when
- The design entry or the design ticket names constraint-based design, or lists hard constraints that have to hold together.
- Two writers could break a hard constraint of the design at the same moment.
- Your change touches a limit, a key, a way to write, or a fact that the design took as given.
- You found a case that the design allows and a hard constraint forbids.
- The software itself has to make a plan, such as a roster, a timetable or routes.

## Don't use it when
- The rules are few and stable, and one design is credible. One operation that protects what it checks, and a few named tests, are enough. You don't need a list of options.

## What it looks like in code

Most of it is ordinary code. A design that was found this way needs no solver in the product.

| In the design | In the code |
| --- | --- |
| A hard constraint that holds at every moment | A rule in the store, or a check inside the transaction that saves, which no second writer can slip past |
| What has to succeed | A test with an ordinary request on the real store |
| A preference | A sort order or a default that the person can change. Never a filter that hides allowed options |
| A given fact, such as a limit | An input with a name and a unit, kept apart from the rules |
| An assumption, such as "every start is on the quarter hour" | A check at every way in. It refuses what doesn't fit, and it doesn't round |
| A view that helps people choose | A read that may be old. The save never trusts it |
| "Every look at private data is logged" | The log entry is saved before the fields are read. If it can't be saved, the read stops |

**The final check.** In this example, a loading holds a van and a dock, and time is cut into steps of 15 minutes. The table has a unique key on resource and step. A row in it is a claim.

```python
import sqlite3
from typing import Sequence

def claim(store: sqlite3.Connection, loading: str, resources: Sequence[str], steps: Sequence[int]) -> bool:
    """Hold every step of every resource for this loading, or change nothing."""
    wanted = [(resource, step, loading) for resource in resources for step in steps]
    try:
        with store:
            store.execute("DELETE FROM claims WHERE loading = ?", (loading,))
            store.executemany("INSERT INTO claims (resource, step, loading) VALUES (?, ?, ?)", wanted)
    except sqlite3.IntegrityError:
        return False
    return True
```

The store refuses the second writer, even if both saw the dock free. The delete and the inserts are one transaction. So a refused move keeps the old claims, and a loading never collides with its own old time. The same function books and moves.

There are two ways to hold a stretch of time:

| | Claim each step of a shared grid | Store the exact start and end |
| --- | --- | --- |
| The check | A unique key on resource and step | Two stretches overlap if each starts before the other ends |
| What makes it safe | All claims in one transaction | Something that stops two writers from passing the same check. For example, lock the old and the new resources before you check, and hold the locks until the commit |
| It breaks when | A start is off the grid | The check and the save aren't protected together |
| It fits when | Every start is on the grid | Starts can be anywhere |

An end that is off the grid does no harm, if you claim every step that begins before the exact end. A start that is off the grid does. A loading from 9:00 to 9:30 claims 9:00 and 9:15. One from 9:10 to 9:25 claims 9:10. They overlap, and they share no claim.

**The reasoning, kept as a test.** Each rejected design fell for a reason. Keep those reasons as a test that can run again.

```python
from dataclasses import dataclass
from itertools import product
from typing import Callable

@dataclass(frozen=True)
class Loading:
    van: str
    dock: str
    start: int  # minutes after midnight
    end: int

def same_start(a: Loading, b: Loading) -> bool:
    return a.start == b.start

def shared_quarter(a: Loading, b: Loading) -> bool:
    return not set(range(a.start, a.end, 15)).isdisjoint(range(b.start, b.end, 15))

def times_overlap(a: Loading, b: Loading) -> bool:
    return a.start < b.end and b.start < a.end

HELD = Loading("van 1", "dock 1", 540, 570)
CASES = {  # what the planners expect while HELD is already saved
    "same dock, later start": (Loading("van 2", "dock 1", 555, 585), False),
    "same van, other dock": (Loading("van 1", "dock 2", 555, 585), False),
    "back to back": (Loading("van 1", "dock 1", 570, 600), True),
    "nothing shared": (Loading("van 2", "dock 2", 540, 570), True),
}

def qualifies(sees_conflict: Callable[[Loading, Loading], bool], checked_in_save: bool) -> bool:
    for asked, should_pass in CASES.values():
        shares = HELD.van == asked.van or HELD.dock == asked.dock
        accepted = not (checked_in_save and shares and sees_conflict(HELD, asked))
        if accepted != should_pass:
            return False
    return True

def test_which_designs_are_left() -> None:
    left = [c for c in product((same_start, shared_quarter, times_overlap), (False, True)) if qualifies(*c)]
    assert left == [(shared_quarter, True), (times_overlap, True)]
```

When an input changes, add its case here first. With a start at 9:10, `shared_quarter` falls, and the test tells you before a customer does. This shows which designs qualify. It doesn't show that your store keeps the rule. For that, you need the tests further down.

**Ranking, when the code chooses.** First drop what isn't allowed, then rank, and keep the ties.

```python
from typing import NamedTuple, Sequence

class Refresh(NamedTuple):
    name: str
    calls_per_hour: int
    oldest_seconds: int

def freshest(designs: Sequence[Refresh], most_calls: int) -> list[Refresh]:
    """The freshest designs that stay under the cap. An empty list means that none does."""
    allowed = [design for design in designs if design.calls_per_hour <= most_calls]
    best = min((design.oldest_seconds for design in allowed), default=None)
    return [design for design in allowed if design.oldest_seconds == best]
```

## Rules

The architect works with the same ten rules, in the same words.

1. **List each choice with the values it may take, before you judge any of them.**
   - Why: you can only rule out, or compare with, what is on the list.
   - What breaks: the first idea wins, and nobody can say what it was better than. If your plan adds a choice that the design doesn't list, say so.
2. **Give each constraint a scope, a meaning and an owner before you calculate with it.**
   - Why: code enforces a guessed number as strictly as an agreed one.
   - What breaks: a limit that nobody asked for becomes a requirement, and your tests defend it.
3. **A hard constraint decides whether a design qualifies. A preference only ranks the designs that qualify.**
   - Why: in one score, a gain somewhere else pays for a broken limit.
   - What breaks: the freshest option wins although it's over the cap. Or a preference turns into a filter, and people never see options that were allowed.
4. **State what has to succeed, as well as what must never happen.**
   - Why: code that refuses everything never breaks a prohibition.
   - What breaks: every conflict test passes, and ordinary orders are refused.
5. **Judge complete combinations of choices, under the same conditions.**
   - Why: a check is only as good as the stored form that it looks at.
   - What breaks: a strict check in the save, on a key that can't see the overlap.
6. **One allowed case that breaks a hard constraint rules a design out. Passing cases only speak for themselves.**
   - Why: "always" needs an argument that covers every case, with its assumptions.
   - What breaks: ten green tests get reported as "a double booking is impossible".
7. **Enforce a hard constraint where the change becomes final, for every writer.**
   - Why: two requests can both act on a view that was true when they read it. A check in one process doesn't bind another one.
   - What breaks: two people get the last place. Or the nightly import overbooks what the screens protect.
   - This is for rules that have to hold at every moment. A view that only helps people choose may lag.
8. **Say what was held fixed, next to every "impossible" and every "best".**
   - Why: the answer is true only for those facts.
   - What breaks: "it can't be done" outlives the day on which a third dock is built.
9. **Only its owner weakens a constraint. A design that needs a weaker constraint is a proposal.**
   - Why: behind a limit is somebody who was promised something.
   - What breaks: you loosen a test to get it green, and a customer's promise goes with it.
10. **When an input changes, redo every elimination that rested on it.**
    - Why: the other designs fell because of that input, and yours stood because of it.
    - What breaks: the key still counts quarter hours, and someone allows a start at 9:10.

## Steps

**Plan**
1. Read the hard constraints, the assumptions, and what was ruled out and why.
2. List every writer: screens, imports, jobs, staff tools and retries. Add whatever changes the facts behind a decision, such as opening times.
3. For each hard constraint, write down where the code enforces it, and the smallest case that would break it.
4. Look up what your store really guarantees: its isolation level, its constraints, who can write to it directly, and what happens on a retry. "It's in a transaction" doesn't yet mean that a second writer can't pass the same check.
5. If you need a value that the design leaves open, ask for it. Don't choose one.

**Build**

6. Write down the expected results before you run the code. Take them from the cases in the design.
7. Store a form that can show every conflict. Put the check into the save.
8. Save everything that one rule covers in one transaction: the record and all its claims.
9. Send every writer through it. Check the assumptions at every way in.
10. For a request that can come twice, save its id and its result together with the change. The same caller then gets the same answer again.

**Hand over**

11. Say where each constraint is enforced, and which assumptions the code now relies on.
12. Say what you showed on the real store, and what you only showed on a model of it.
13. If the rule is new for existing data, say how the old records were checked, and that no old worker or replay can still save with the old rule.

## Tests that prove it

| Test | What should happen | What a failure shows |
| --- | --- | --- |
| An ordinary request. The store is up, and nobody else wants the same thing | The record and all its claims are saved. Only then does the caller hear "yes" | A rule that refuses too much, or a "yes" without the claims |
| Two writers at the same moment, by different ways in, for the last free dock. Their times overlap and their starts differ | One is saved. The other is refused, and nothing of it stays | Checks that only the screens make, a key that covers too little, or a way around the check |
| The same van at another dock, and the same dock with another van, at times that overlap | Both are refused | A rule that covers only one of the two |
| Back to back, and nothing shared | Both are accepted | "At or before" in the overlap check |
| A move to a dock that is taken | Refused, and the old claims are all still there | A release and a new claim in two transactions |
| A move that overlaps the loading's own old time | Accepted | A loading that is compared with itself |
| A read in the middle of a move | It shows the old claims or the new ones, never a mix | A move in pieces |
| The same request again, after its reply was lost | The first result comes back, and there is one claim | A retry that counts as a new request |
| An import or a new opening time that would break an accepted claim | It's held back, or the claim is flagged. The design says which | A writer that goes around the check |
| A stop between two writes | Nothing is half saved | More than one transaction |
| A value that breaks an assumption, such as 9:10 on a grid of 15 minutes | Refused at the way in, with a clear reason | Rounding, which claims the wrong time |
| The view stops refreshing, and someone makes an ordinary request | The save decides on current data. The view says that it's out of date | An old view that decides |
| A private field, read by someone who may, by someone who may not, and while the log is down | Only the first gets it. The log has an entry, without the field's value | A way around the log, or a log that leaks |

In every test, look at the reply and at the stored records. One can be right while the other is wrong.

A test on a model of the rule and a test on the real store show two different things. A rule that two writers can break needs the second one.

## What a break looks like
- A check on the screen or in the request, and a plain save after it.
- A unique key on the start, while the rule is about the whole time.
- An import that writes into the table directly.
- A move that releases the old claim in one transaction and takes the new one in the next.
- A penalty, a weight or a sort order where the design says "never".
- A default filter that hides what is allowed.
- A refusal that says who holds the place, when that is private.
- A value that was rounded to fit the grid.
- "No solution" after a search that ran out of time.
- "Dock 1" without its depot, in a system with two depots.
- Times from two clocks, compared without turning them into the same one.

## When to push back

Bring proof, and say what it proves:

| What the developer brings | What it proves | What happens next |
| --- | --- | --- |
| An allowed case that breaks a hard constraint | The design is out | Take the next design that qualified, or compare again |
| A case from outside the supported scope | Nothing about the design yet | The owner decides whether the scope grows |
| An assumption that doesn't hold, such as an import with other values | Every elimination that rested on it is open | Stop the value at the way in, or redo the eliminations |
| Constraints that can't hold together, with a working case for each one that is taken out | The conflict is real, with these fixed facts | Each repair goes to the owner of its constraint |
| A calculated worst case above a limit | It's open | Calculate more tightly, or measure |
| A real run above the limit | The limit is missed | Change the design, or ask the owner about the limit |

For a case, bring the records before, the two requests, and what was saved. Don't loosen the constraint or its test yourself.

Push back too when the method costs more than the decision is worth. Show that one guarded operation keeps every hard constraint, and that no other choice is open.

## Watch for
- **The end of a stretch of time.** Count the start, and leave the end out (a half-open interval). If you count both, you refuse two loadings in a row.
- **Gaps.** A rule such as "at least 15 minutes between two depots" needs a look at the loading before and at the loading after. They may have been booked in any order. A gap of exactly 15 minutes passes.
- **Moves.** Leave out only the loading that is being moved when you look for conflicts.
- **Groups.** Every pair can fit while the whole group doesn't. Three loadings at nine and two docks show it.
- **Numbers near a limit.** Count in whole units. Check the answer against the original constraint again, because rounding can turn a miss into a pass. A value right on the limit passes, and one retry can break it.
- **The age of a view.** It counts from the moment when the data was captured to the last moment when someone can still use it. Suppose a view reads every 30 seconds, and takes up to 5 seconds to show the result. It can be 35 seconds old. If it reads from a cache that is already 10 seconds old, it can be 45. A failed refresh makes it older still, so mark the view as unavailable once it's past its limit.
- **Time for one, and results per second.** Two steps of 10 and 40 milliseconds take 50 for each request. A pipeline can finish one every 40, and each still takes 50. A quick refusal, a timeout or an empty reply isn't a success. Count those apart.
- **Ties.** If the design wants every equal option, or a second measure decides between them, don't throw a tie away.
- **A tool with several goals.** Some tools let a lower goal take a little from a higher one. Read the tolerance before you promise a strict order.
- **A loosened model.** If you allow fractions to search faster, an empty result still rules the strict model out. An answer with fractions isn't a plan yet.
- **Swaps.** Two docks are the same only if swapping them changes nothing: not what is free, what fits, where it is, or any score.

If you run a solver or a search, pass on how it ended:

| How the search ended | What you know | What to do |
| --- | --- | --- |
| Proven best | Nothing that the model allows ranks higher | Check the tolerance and the rounding, then the assumptions |
| A design that works, not proven best | It works. A better one may exist | Say how much better one could still be |
| Proven impossible | Nothing works with these fixed facts | Explain the conflict. More searching won't help |
| Stopped with nothing found | Nothing | Say that it's open. That isn't "impossible" |
| The model was rejected | The question was never asked | Correct the model |

## When the software itself makes the plan

This is for a roster, a timetable, routes, or who gets which room. A must is a hard constraint, and a wish is a preference. The architect has these rules in the same words:

- **Drop every plan that breaks a must, and rank only the rest by the wishes.** In one score, enough wishes would buy off a must.
- **Say how the search ended.** The best plan after ten seconds isn't the best there is, and "nothing found" isn't "impossible".
- **When nothing fits, name the musts that can't hold together.** "No solution" tells nobody what to change.
- **Check every must again when the plan is saved.** The facts may have changed while it was being made.

For the code:

- Return the plan together with how the search ended, as one of the five lines in the table above. Whoever gets only a plan takes it for the best one.
- To find the musts that can't hold together, take out one at a time and search again. If the rest still has no plan, leave that one out for good. What remains is the clash. When a search runs out of time, keep that one in, and say that the list may be too long.
- After a repair, search with all the musts again. There can be a second clash.
- Save the plan in the transaction that checks the musts, like every other writer. If one no longer holds, save nothing, and make a new plan from the new facts.
- Keep the inputs, the rules, the time limit and the ending with each plan. Somebody will ask why they got the night shift.

| Test | What should happen |
| --- | --- |
| A small case that people have solved by hand | Every must holds, checked by code that the search doesn't use |
| A case in which three musts can't hold together | The answer names those three, and no fourth |
| A search that is stopped early | It says "works" or "open", never "best" or "impossible" |
| A fact that changes between the search and the save | Nothing is saved, and the reply names the must that no longer holds |

## Done when
- You can name the place in the save that enforces each hard constraint.
- Every writer goes through it, imports and jobs included.
- On the real store, an ordinary request succeeds, and of two writers at once only one does.
- A refused move and an interrupted save leave nothing half done.
- Every way in checks the assumptions.
- The hand-over says what was shown, what wasn't, and which assumptions the code relies on.

## Then open
- `cache/storage/transaction_script.md` for the plain way: one operation, one transaction.
- `cache/failure/idempotency_keys.md` when the same request can come twice.
- `subjects/rules_that_must_never_break.md` when writers compete for the same record.
- `cache/risk/formal_specification.md` when too many orders of events could break the rule for tests to cover them.
- `cache/construction/test_driven.md` when you build the guarded operation test by test.
