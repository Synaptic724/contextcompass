# Test-driven development (TDD): coding version

Purpose
- Helps you build one behavior at a time, with tests that would really fail if the code were wrong.

Use it when
- You plan or build a piece whose design ticket names test-driven development.
- Several rules meet in one operation, and the expected results are agreed.
- You don't know yet what a call should take or give back.
- You change code that has no tests, or you fix a defect that must not come back.
- All tests pass, and the defect is still there.

## Don't use it when

- **The rule and the call are settled, and the code is short.** Write it in one go after one failing test, and check it just as strictly at its normal entry. The result can be the same.
- **Nobody has agreed on the expected result.** Ask first. A failing test can't decide a policy.
- **The open question is speed or load.** Measure it with a representative load.
- **The only useful check takes hours, or needs brittle remote data.** Make the main result observable first, and write one honest broad test.
- **It is a throwaway, or it runs once.** A small worked proof and a check with representative data are enough.

## What it looks like in code

The samples build one module named `station`: lockers at a parcel pickup station.

**Red: a test that fails for the right reason.** The empty function is only there so that the test gets as far as its assertion.

```python
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Locker:
    name: str
    height_cm: int

def choose(free: list[Locker], parcel_cm: int) -> Optional[Locker]:
    return None

def test_a_parcel_gets_a_locker_that_is_high_enough() -> None:
    assert choose([Locker("A1", 40)], 30) == Locker("A1", 40)
```

It fails with `None` where locker A1 was expected. That is useful: it reached the right call, and it shows the wrong result.

**Green: one case after the other.** The test list holds the agreed cases and the open questions. For each case, name a mistake that somebody could really make.

| On the test list | Expected | The wrong code that it catches |
| --- | --- | --- |
| 60 cm parcel, free lockers of 40 and 80 cm | The 80 cm locker | A fixed answer, or "any free locker" |
| 40 cm parcel, free locker of 40 cm | That locker | `<` where `<=` belongs |
| 41 cm parcel, free locker of 40 cm | A refusal | "One is free, so it fits" |
| 30 cm parcel, two that fit, listed in both orders | The same one both times | "The first in the list" |
| The scanner sends the same drop-off twice | Open: ask the architect | |

**The test changes the call.** `has_space(free_count, parcel_cm)` looks simple. With one free locker the call is `has_space(1, 60)`, no matter if that locker is 40 or 80 cm high. The right answers differ, so no code behind this call can be right. The answer can lose a fact too. A parcel that is too large goes to the counter. When all lockers are taken, the courier comes back tomorrow. One `None` for both helps nobody.

```python
from enum import Enum
from typing import Union

class Refusal(Enum):
    TOO_LARGE = "no locker at this station is high enough"
    ALL_TAKEN = "every locker that is high enough is taken"

def plan_drop_off(lockers: list[Locker], taken: set[str], parcel_cm: int) -> Union[Locker, Refusal]:
    fitting = [locker for locker in lockers if parcel_cm <= locker.height_cm]
    if not fitting:
        return Refusal.TOO_LARGE
    free = [locker for locker in fitting if locker.name not in taken]
    return min(free, key=lambda locker: (locker.height_cm, locker.name)) if free else Refusal.ALL_TAKEN
```

**The plan and the write are two things.** `plan_drop_off` is a pure function: the same input gives the same answer, and nothing changes. It proposes something from a snapshot, and stays quick to test. The write makes it true. The table `drop_offs` has one row for each parcel that is in a locker.

```python
import sqlite3
from contextlib import closing

def taken_lockers(db: sqlite3.Connection) -> set[str]:
    return {name for (name,) in db.execute("SELECT locker FROM drop_offs")}

def drop_off(path: str, lockers: list[Locker], parcel: str, parcel_cm: int) -> Union[Locker, Refusal]:
    with closing(sqlite3.connect(path, timeout=5)) as db, db:
        db.execute("BEGIN IMMEDIATE")  # take the guard, and only then read
        planned = plan_drop_off(lockers, taken_lockers(db), parcel_cm)
        if isinstance(planned, Locker):
            db.execute("INSERT INTO drop_offs VALUES (?, ?)", (parcel, planned.name))
        return planned
```

**Real parts or stand-ins on the way in.** Two styles reach the same code with the same outward examples:

- **Classical TDD** runs the decision and the database together, and checks the saved drop-off. It shows what really got saved. It can fail for several reasons, so add quick tests of the decision.
- **Mockist TDD** starts at the entry, and asks what the entry needs from its neighbor: "take this parcel". A mock plays that role until the real part exists. It shows early which service the entry needs. Then run the same outward examples through the real part. Until you do, nobody has shown that anything gets saved.

Which one to take is in your role's testing rules (`testing_discipline.md`): mock at the true boundaries, and use the real parts for what a mock can't show, such as what gets saved.

## Rules

The architect has the first nine in the same words.

1. **Settle before the first test only what is costly to undo. The tests shape the rest.**
   - Why: an easy choice is cheaper to try than to discuss. A costly one isn't.
   - What breaks: with too little settled, a rule needs data from two stores that nothing guards together. With too much settled, the tests only repeat the sketch. The guard, the contract and the provider come from the design. Names, helpers, data structures and the split into functions are yours.
2. **An expected result comes from outside the code: a policy, a person's written choice, or a value worked out by hand.**
   - Why: you write the test and the code, so one mistake can sit in both. Work the value out before you write the code.
   - What breaks: a test that asks the code for the expected value passes with any code.
3. **Nobody changes an expected result to make a test pass. Either the code is wrong, or the promise changes, and that is decided before the test is edited.**
   - Why: the expected result is the promise. The architect and the owner decide about it. You bring the failing test.
   - What breaks: everything is green, somebody gets something else than they were promised, and nobody decided that.
4. **Work on one behavior at a time: its test fails for the right reason, it passes, and then the code is tidied.**
   - Why: the first test often changes the call. If you wrote them all up front, they are all wrong now. And a test that you never saw fail may check nothing.
   - What breaks: a failure from broken test data or a wrong name says nothing about the behavior. A missing function is fine as the first failure of a new call. After that, the test has to reach its assertion and show the wrong result.
5. **A test checks a promise to a caller, not a private choice.**
   - Why: the inside has to stay free to change.
   - What breaks: a harmless rearrangement turns tests red, and people start to edit expected results. A private function may have a test for its own choice, such as "the lowest locker that fits". At the entry, accept every locker that fits, and check that the reply and the saved row name the same one.
6. **Tidying keeps every result that a caller can see. A different result is a new behavior, with its own agreed example and its own failing test.**
   - Why: the same tests before and after are your proof that nothing changed. A different result in the same step takes that proof away.
   - What breaks: "prefer the locker that was used last" slips in as a cleanup. When clients outside the team use the call, its shape counts as a result too, and both forms may have to work for a while.
7. **A rule that must always hold is guarded at the write. One guard covers the read and the change together, and every route that can write goes through it.**
   - Why: two requests can each make a correct plan from the same snapshot. This applies as soon as two requests can meet.
   - What breaks: both hear yes, and one locker holds two parcels. A constraint in the database or a version check can do the same job as a lock. After a failed version check, the loser has to read again and decide again. Before you make a guard finer, measure how many requests really wait.
8. **A passing test speaks only for the route, the data and the real parts that it ran.**
   - Why: two parts can each be right and still be wired up wrong.
   - What breaks: the quick tests pass, and the real entry uses another database, another unit, or no guard.
9. **A part, an interface or a layer that exists only for a test has to show what a real caller would lose without it.**
   - Why: it is one more place to look, and it hides the real path.
   - What breaks: you need six nested stand-ins to learn one fact. Then a job sits in the wrong part. A real adapter to something outside is a good reason. A plain function can play a role without a class.

**What may vary:** the test framework, the names of the tests, how many assertions a test has, and where the first test starts. A sketch or a hard decision may come before the first test.

**When a reply can get lost,** these come on top. The caller sees the same timeout whether the request never arrived, is still running, or was saved.

- **Give each intended operation a key, tied to one caller and to the exact request.** Without it, a second try looks like a new request. It gets refused, because the first try holds the locker.
- **Look for the key under the guard, before you decide anything.** Otherwise two copies of one request can both find nothing. The same key with the same request gets the saved answer. The same key with other contents is refused, because an old answer to a new question misleads.
- **Save the change and the answer in one transaction.** Otherwise one can exist without the other.
- **Save a refusal too, if a repeat is promised the first answer.** The repeat then gets the same refusal, even if a locker is free by now. A new attempt takes a new key.
- **"Nothing found" means "not known"** as long as the first request can still finish, or you read a copy that lags behind.
- **A saved answer says what happened then.** A fresh read says what is true now. How long the answer is kept is part of the contract.
- **A provider outside your transaction needs its own way.** A repeat is safe only if it recognizes the key for long enough, or lets you look up what happened first.

## Steps

**Plan, on the design ticket**

1. Copy the expected results from `tests_components_design.md`. The design entry's line "How we'll know" points there. If one is missing, ask the architect. Never read it off the code.
2. Write the test list: the agreed cases, the wrong code that each one catches, and the open questions. The list may change as you learn.
3. Choose what to run by what could be wrong. Don't argue whether a test is a unit, integration or acceptance test. Say which route it runs, and what comes out:

| What could be wrong | What to run | What a pass leaves open |
| --- | --- | --- |
| The rule itself | A quick test of the decision, with plain data | Whether the real entry uses it |
| The wiring between a writer and a reader | The real entry and the real database, read back over a new connection | Whether the deployed program uses this database |
| What the person gets | The entry that people really use | Other versions and settings, many people at once |
| Two in the same moment | The real writer with its guard | Routes that go around it, waiting under load |
| An outside provider | The provider's own record after a lost reply | Everything that its contract doesn't promise |

4. Start where you are least sure. If that is the wiring, build the thinnest path all the way through first (a walking skeleton). Its outer test may stay red while quick tests drive the rules inside. If it is the rule, start with the decision and connect it afterward.

**Build**

1. Write one test that calls the code the way a real caller will.
2. Run it, and read the failure. Is it the right reason?
3. Make it pass. With one case, a fixed value will do (Fake It). The next case that differs has to break it (triangulation). When the rule is plain to you, write it directly (obvious implementation), and keep the cases that could prove it wrong.
4. Run the earlier tests too.
5. Tidy while everything passes. Then run the same tests again.
6. If a new test passes at once, check that it reached the code, and that wrong code would fail it. Then note that the behavior was already there.
7. Go back to the list. Cross out, add, reorder. Take the next one.

**Change code that has no tests**

1. Find the entry that is really used. Call it with known data, and write a test for what it does now. This is a characterization test. It records, and it doesn't approve.
2. Take surprising results to the architect. Somebody may rely on them.
3. Keep the test of the ordinary case. For the agreed fix, write a regression test: it expects the right result, and it fails on the old code.
4. If the test needs to put something else in, open the code in one place (a seam) where a value or a neighbor really varies, and pass it in. If the caller already knows the fact, a plain value is enough.
5. Check that the real caller passes in the real thing.
6. When a change of structure fails, take back only that change, and try a smaller one.

**Hand over, on the design ticket**

- The behavior, and who decided its expected result.
- How it failed before: the case and the output.
- The smallest change that fixed it, and why.
- What you ran: the command, the data and the result. "All tests pass" is a claim that nobody can check.
- What is still open, such as the real provider, another route or the load.
- What kind of change it was: a new behavior, a repair, tidying, or a record of what was already there.

## Tests that prove it

- **Break the code on purpose.** Swap `<=` and `<`, or put the old fixed value back. If no test fails, the tests are blind there.
- **Take a limit from both sides, and in both orders.** Two reservations may touch: one ends as the next begins. Test a new one right after an old one, and a new one right before an old one. One order alone misses half of the mistakes.
- **Build cases that sit on the limit.** A property test (one general rule, many generated cases) can miss it, unless you generate cases right at the limit (`cache/construction/tests_that_make_up_cases.md`). A covered line doesn't show it either.
- **Start from a known state, and read back over a new connection.** If the data was already there, code that writes nothing can pass.
- **Check a refusal twice:** the reply, and that the earlier data is unchanged. Close every other way out in the test data, or the code will rightly say yes.
- **Break one rule at a time.** Two independent rules need two cases, each with everything else free.
- **Compare identity, not looks.** A waiting reminder can show the right date by accident, after a parcel's stay was changed and changed back. Compare the parcel's number and the revision of its record.
- **Test the late case.** When a job is created, its due time may already have passed. A worker that drops everything in the past does nothing, and nobody notices.
- **Check the result by default** (state verification). Check a message (interaction verification) only when the attempt, its contents, its order or its number matters to somebody. Two text messages to a customer look like one in your reply.

**The guard needs four checks.**

1. Stage the bad order. Take two plans from the same snapshot, and save both without the guard. Both succeed. This shows that the guard is needed.
2. Check that the lock of the database that you really use refuses a second writer. Then check at a fixed point that the real writer holds it (below).
3. Release two requests together. Expect one yes, one no with the right reason, and one saved row that belongs to the yes. The last row alone can hide a second yes.
4. List every route that writes. Each one goes through the guard.

A race that went well proves little. The first request may have been done before the second one started. The next test doesn't depend on timing. It lives in a file of its own. `station_db` is the path of a new database with an empty `drop_offs` table.

```python
import sqlite3
from contextlib import closing
from unittest.mock import patch

import station

def another_writer_is_refused(path: str) -> bool:
    with closing(sqlite3.connect(path, timeout=0)) as other:
        try:
            other.execute("BEGIN IMMEDIATE")
        except sqlite3.OperationalError as error:
            return "locked" in str(error)
        return False

def test_the_writer_holds_the_guard_around_its_read(station_db: str) -> None:
    real_read = station.taken_lockers
    refused: list[bool] = []

    def probed_read(db: sqlite3.Connection) -> set[str]:
        refused.append(another_writer_is_refused(station_db))
        taken = real_read(db)
        refused.append(another_writer_is_refused(station_db))
        return taken

    with patch.object(station, "taken_lockers", probed_read):
        station.drop_off(station_db, [station.Locker("A1", 40)], "parcel 1", 30)
    assert refused == [True, True]
```

**A lost reply needs these:**

- Lose the request before the write, and lose the reply after it. Both look the same to the caller. The lookup has to tell them apart.
- Send the same key with other contents. It has to be refused.
- Let the saving of the answer fail. The change has to be gone too.
- Let two callers use the same key. Each one gets an answer of its own.

**Stand-ins (test doubles).** A real part that is cheap to run and easy to control is better evidence. Where stand-ins go is in `testing_discipline.md`: at the true boundaries, such as files, the network, a database or a clock. The link to somebody else's package also needs a test against the real one. The job in the test decides what it is: an object of the type `Mock` that only returns a value is a stub.

| Stand-in | Use it to | What it can't show |
| --- | --- | --- |
| Dummy | Fill an argument that the test never uses | Anything about that part. If many tests need it, the call asks for too much |
| Stub | Put the caller into a situation with a prepared answer | That the real part ever gives this answer |
| Spy | Record calls, and look at them afterward | Calls that take another way |
| Mock | Expect one exact call | That a real part does the job |
| Fake | Run a simple version that works | Locking, lasting storage, and whatever else only the real one does |

## What a break looks like

| What you see | Why it passes all the same | What would show it |
| --- | --- | --- |
| The code under test computes the expected value | The same mistake is on both sides | The value worked out by hand |
| Every test uses one locker and one size | Code that ignores the size passes | The only free locker is too low |
| A stand-in returns a locker, and the test reads the reply | Perhaps nobody saved it | The real entry, an empty database, a separate read |
| The acceptance test calls an internal object | The real entry may be missing or wired up wrong | Enter where the person enters |
| Every private call is checked | The test copies the order of the code | Keep the real decision, and check the effect that the caller relies on |
| A timeout is a stand-in that says "failed" | It assumes the very thing that the caller has to find out | One case lost before the effect, one after it |
| An expected result and the code changed together | It may hide a new promise | The decision behind it |

When a rule gets broken in real use and you find several of these, reproduce it at the real entry, and put the real writer behind its guard first. Then keep one outward example with a separate reader. Then add the quick cases for each rule and limit. Clean out the tests of private calls last. A large new layer of stand-ins at the start makes the defect harder to find.

## When to push back

| What you found | What to show the architect |
| --- | --- |
| The call can't tell two situations apart | Both situations, the identical call, and the two right answers |
| The caller can't act on the answer | The two refusals, and the different next steps |
| An expected result has nobody behind it, or two contradict each other | The rows, and the question that is open |
| A route goes around the guard, or the rule's data sits in two stores | The order of events in which both requests get a yes, played through with real writes |
| The design fixes helpers or layers that get in the way | The stand-ins that one fact takes, and what a real caller would lose without the layer |
| The design assumes how a provider behaves | What its contract says, or what its record shows after a lost reply |
| Tests first doesn't fit this piece | How long the check takes, or that the open question is the load |

## Watch for

- **Units.** 540 is 9:00 in minutes after midnight, and 0:09 in seconds. A stand-in that expects 540 passes with both. Check the value once at the far end, the way a person sees it.
- **Two ways to the same value.** A due date counted from the drop-off can equal one counted from when the job was queued. Choose test data in which they differ.
- **A policy that the decision looks up by itself.** The same call can then give two answers. When the policy can change, pass it in.
- **A caller that reads another part's tables and decides for itself.** It has taken over that part's job, and no guard covers it. Tell the part what you need: "take this parcel". Asking it for a fact that it owns, such as the station's list, is fine.
- **A guard that isn't free in time.** The write then fails with a storage error. What the caller sees is part of the design. Ask, if it isn't there.
- **Tests of a private design that is gone.** Remove them. Keep every test that still protects a promise.

## Done when

- The tests and `tests_components_design.md` have the same expected results, and somebody stands behind each one.
- You saw each new test fail for the right reason, or you noted that the behavior was already there.
- Breaking the code on purpose makes a test fail, for each rule and at each limit.
- Each promise was shown on the route and with the real parts that the design asks for.
- The same tests passed before and after the last tidying.
- What is still open is on the ticket.

## Then open

- `agent_onboarding/default/engineer/skills/testing_discipline.md`: when you plan the tests of a whole part.
- `cache/people/behavior_driven.md`: when the examples still have to be found with the people who use the system.
- `cache/storage/functional_core.md`: to keep a decision apart from its write.
- `subjects/rules_that_must_never_break.md`: when you choose a guard.
- `cache/failure/idempotency_keys.md`: when a request can be sent twice.
- `cache/risk/formal_specification.md`: when a rule has to hold in every order of events.
- `subjects/changing_what_exists.md`: when you start from code without tests.
- `cache/principles/refactoring.md`: when the tidying gets bigger than a few small steps.
