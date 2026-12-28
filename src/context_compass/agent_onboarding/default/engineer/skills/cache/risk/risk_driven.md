# Risk-driven design: coding version

Purpose
- Run the check that settles a risk, report what it really showed, and build so that the failure can't slip back in.

Use it when
- The design ticket names a risk and asks you for a check, such as a prototype, two saves at the same time, or a list of everything that writes.
- You are about to write "the tests cover it" about a rule that has to hold in every case.
- Two callers can look at the same thing and then change it.
- Your change adds a writer, a reader of protected data, a copy or a second database to a part that has a "holds while" in its design. That is what a judgment about a risk depends on.
- A risk on the ticket rests on an outside system that nobody here has called yet. To get to know one, open `cache/contracts/connect_to_another_system.md` first.
- You want to add a retry, a backup or a fallback to make a risk go away.

## Don't use it when

- **No risk on the list touches the part.** The architect keeps the risk list in the HLD. When one touches your part, its design entry and the ticket say so. Otherwise, build it with ordinary tests. It needs no model, no race and no prototype. When you see a failure that nobody has named, write it on the design ticket as a failure scenario. The architect ranks it with the owner.
- **One test answers the question.** "Can the name field hold 100 characters?" needs one test and nothing more.
- **An earlier check answered it, and its "holds while" is still true.** Point to that result.
- **The owner accepted the risk because somebody catches the failure in time.** Then plain code will do, for as long as that safeguard stays.

## What it looks like in code

Sort the question first, because that decides which check can answer it.

| | To find | To prove |
| --- | --- | --- |
| The question | Is there a way that works? | Does it hold in every case? |
| What settles it | One working example: a test, a prototype or a calculation | A model that goes through every case, or a structure that can't break the rule |
| Examples | Does the payment service answer in time? Can this setup carry the load? | Is no seat ever sold twice? Does every read leave a log entry? |

Then pick something that can show the answer.

- When the doubt is about understanding, a picture that the owner can correct will do (an analogic model). When it is about order, timing or load, use a model that computes the answer, such as states or a calculation (an analytic model).
- Source code shows you the modules. It doesn't show you order, so write the steps or the states down over time. A single point of failure shows best when you write down where things run.

Where a big risk was settled, the code has these shapes.

**One part writes.** Every change to the guarded rows goes through it, and the database itself refuses a break. The refusal becomes an answer that the caller can pass on, such as "that seat has just been taken".

```python
import sqlite3

SCHEMA = "CREATE TABLE tickets (seat TEXT PRIMARY KEY, buyer TEXT NOT NULL)"

def sell(database: sqlite3.Connection, seat: str, buyer: str) -> bool:
    """Sell the seat, or return False when somebody already has it."""
    try:
        with database:
            database.execute("INSERT INTO tickets (seat, buyer) VALUES (?, ?)", (seat, buyer))
    except sqlite3.IntegrityError:
        return False
    return True
```

The key does the refusing. There is no moment between looking and selling in which another buyer can get in. With these arguments, only the key can refuse. When a table has more rules, find out which one refused before you answer "taken".

**The guard covers the whole rule.** A key on the seat stops two sales of one seat. A rehearsal room that is rented by the hour needs more: a key on the start time lets a booking at 9:30 in while the room is taken from 9 to 10. There, the database has to refuse every overlap (an exclusion rule). When a booking takes a room and a trainer, a clash of either one has to be refused.

**One part reads protected data.** It checks who is asking, and it writes the log entry in the same transaction as the read.

**A job that fails tells somebody.** It keeps the last good data or takes another way, and a person hears about it while there is still time to act.

**Tests carry the name of the failure:** "two buyers want the last seat, and one gets it". One more test fails when another module writes the guarded rows or reads the protected ones.

## Rules

The rules in bold are the architect's rules too, in the same words. The four marked "coding only" are yours.

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Write every risk as a failure scenario: the condition, the failure that somebody could see, and the check that would show it.** | A word such as "concurrency" suggests no check | The work is done, and nobody can say whether the risk went down |
| **Every check names the risk it is for and the result that would change the design.** | A check that can't change anything doesn't reduce a risk | A day goes into something useful that settles nothing |
| **Tests can't prove that a problem never happens. When a rule has to hold in every case, settle the rule with a model or with a structure that can't break it. Then let tests show that the code keeps that structure.** | The failure sits in the order of the steps, not in the input. A test that runs one caller after the other never gets there | "We ran it a thousand times", and the seat is sold twice anyway |
| Look and write in one step that nobody can split (coding only) | Between looking and writing, another caller can look too. Both see "free" | Four of the six possible orders sell the seat twice |
| **A model proves something only about the design as modeled. Connect it to the real system with a separate check.** | It takes for granted that the database does it in one step, and that everybody uses that step | The design is right, and a script writes around it |
| **Whatever decides a rule has to see everything the rule covers.** | Two databases that each guard their own rows know nothing about each other | Each one is right, and together they break the rule |
| Build the list of writers by searching the code, never from memory (coding only) | Memory doesn't make a list complete. It misses the nightly job, the script or the admin screen | One forgotten writer goes around the guard |
| Keep that list complete with an automated check (coding only) | A search gives you today's list | The next bulk tool writes directly, and two people with the same seat are the first to notice |
| Give every prototype a time limit and a fallback before it starts (coding only) | It may not give a clear answer. The limit says when to stop asking, and the fallback says what to build then | You find out at the end that the direct way fails, and then you build the safe way as well |
| **A known break of a required rule outweighs any estimate of how rare it is. Change the design, or promise less.** | "Once in a thousand" isn't "never". How often it happens only says how fast to repair it | A rule that must always hold becomes a rule that mostly holds |
| **Treat every fix as a change with failures of its own.** | A retry can send a ticket twice | The risk is marked as reduced, and the fix brings the next failure |
| **"Reduced" is a claim until somebody else can rerun the check. Point to the command and its result.** | The architect and the owner decide on what it showed | They decide on how sure you sounded |
| **A judgment holds only while its assumptions hold. Write "holds while" and "reopen when" next to it.** | You know what the check took for granted: this database, these settings, these writers | The next change breaks an assumption that nobody wrote down |
| **The person who bears the damage accepts what is left, by name.** | You found the risk, but you don't pay for it | "Accepted" only means that somebody stopped looking |
| **Stop when the risk is low enough, not when a template is full or a budget is used up.** | Once the question is answered, another check buys little, and being late is a risk too | Days go into certainty that nobody needs, or code starts on top of an open risk |
| **No saving in time justifies a check that puts protected data outside its controls.** | Saved days and permission to take a risk are two separate decisions | Private data has been seen, and nothing takes that back |

## Steps

**Plan**

1. Copy the failure scenario to the design ticket. When the ticket has only a word, such as "performance", write the scenario yourself and ask the architect to confirm it.
2. Say whether the question is to find or to prove.
3. Name the check, the result that would change the design, the time limit, and the fallback. Start with the cheapest check that could settle the question.
4. Read every "holds while" of the part against your change. Say what you add: a writer, a reader, a copy or a database. When your change makes a "holds while" untrue, stop and tell the architect. That risk is open again, and it gets settled before you build on it.

**Build: two saves at the same time.** For a rule that has to hold in every order.

1. Write the design as steps, and run two callers through it in every order.
2. When an order breaks the rule, close the gap. If the steps are your own, change them. If the design asks for them, take that order to the architect, together with steps that hold.
3. Race two real connections on the same kind of database as the real one, with the same settings. Run many rounds.
4. Make the list of everything that writes.
5. Check that the guard covers the whole rule: every overlap and every scarce thing, not only the same key.

**Build: a list of everything that writes.** For a rule that holds only if everybody keeps it.

1. Search the code for every statement that inserts, updates or deletes the guarded rows. Include scheduled jobs, scripts and admin screens.
2. Note for each one whether it goes through the guard.
3. List what writes the data that the rule depends on, such as the seating plan or the opening hours. Ask of each one: can this change leave something that is already sold breaking the rule, or pointing at something that is gone?
4. Turn the list into a test, so that the next writer shows up by itself.

**Build: a prototype.** For an outside system that nobody has tried.

1. Ask one question: does it answer in the form and in the time that we need?
2. Check that it is worth its days. `direct` is the quick way that may fail, and `safe` is the way that is known to work. The prototype pays when it costs less than both of these: `chance * (safe - direct)`, the days you save when the direct way works, and `(1 - chance) * direct`, the days you lose when you build the direct way for nothing.
3. Use the provider's test environment. When you have no access, tell the project manager. Code against a guessed interface reduces nothing.
4. Stop at the time limit. When the answer is still unclear, say so, and bring the fallback.
5. Write down the call, the answer, the time it took, and that it came from the test environment.

**Build: a calculation.** For a doubt about load.

1. Multiply the things per day by the requests for each one, and by the share of the busiest hour. Divide by 3,600. That gives the requests a second. Guess high.
2. Multiply by ten, as a margin.
3. Compare that with what the planned setup can carry within the target time. Take the number from an earlier system on the same setup, or measure it with a short load test.
4. When you stay below it, the question is settled. Write down the numbers and what would change them. When you reach it, run a load test at ten times the estimate.
5. Look for a row that everybody waits for. An average hides it, and the waiting grows long before the setup is full. Work it out from how often requests arrive and how long each one holds the row (queuing theory).

**Build: a failure on purpose.** For a job that could stop without anybody noticing.

1. Write down the job's states. Ask of each one: what happens when the other side fails, when the job stops halfway, and when the work was done but the reply got lost? Who finds out?
2. Switch the other side off in a test. Nothing that is due may get lost, and one person gets one alert.

**Build: a trace.** For the question who reads what.

1. Follow every path to the protected fields. Search for them in the code.
2. Send them all through the one part that checks who is asking and writes the log entry.
3. Add a test that fails when any other module reads those tables.

**Build: real examples.** For a doubt whether we understood the business.

1. Ask the architect for real cases from the owner, picked where people could disagree.
2. Keep them as tests.
3. When a case comes out wrong although the code does what the design says, take it to the architect. Then the understanding is wrong, not the code.

**When the result is in**

| What came back | What you do |
| --- | --- |
| The question is settled | Stop checking. Write it down, and build |
| The check found a break | Save the case. Take it to the architect. More checks of the same failure add little |
| The check can't tell the options apart | Stop it, and name one that can |
| No clear answer at the time limit | Say so. Bring the fallback, and don't extend the check on your own |
| Something is missing, such as access or an answer from the owner | Tell the project manager. Hold what depends on it, and go on with the rest |

**Hand over**

1. Put the report on the design ticket.

```text
Risk: two buyers get the last free seat
Question: can any order of two sales sell it twice? (to prove)
Model, every order: look-then-sell breaks in 4 of 6, sell-if-free in none
Race, two connections, 200 rounds: one sale got through in every round
Commands: <the exact commands, so that somebody else can rerun them>
Writers: web shop, box office, refunds. All of them go through sales
Taken for granted: this database, these settings, today's writers
Not shown: two databases that decide together
Left over: a new tool could write tickets directly
```

2. Commit the model, the race and the structure test with the code. The judgment rests on them, and the next change can reuse them.
3. Tell the design engineer about every writer and reader that you added or removed.

## Tests that prove it

**The model: every order of the steps.** Write each design as a function that yields wherever another caller can get in. `steps` is the number of yields.

```python
from itertools import combinations
from typing import Callable, Iterator

Design = Callable[[list[str], str], Iterator[None]]


def look_then_sell(sold: list[str], buyer: str) -> Iterator[None]:
    """Look first and sell later. Another buyer can get in at every yield."""
    seat_is_free = not sold
    yield
    if seat_is_free:
        sold.append(buyer)
    yield


def sell_if_free(sold: list[str], buyer: str) -> Iterator[None]:
    """Look and sell in one step that nobody can split."""
    if not sold:
        sold.append(buyer)
    yield


def broken_orders(design: Design, steps: int) -> list[list[str]]:
    """Run two buyers in every order, and return the orders that sell the seat twice."""
    broken: list[list[str]] = []
    for turns_of_ann in combinations(range(2 * steps), steps):
        order = ["Ann" if turn in turns_of_ann else "Ben" for turn in range(2 * steps)]
        sold: list[str] = []
        buyers = {name: design(sold, name) for name in ("Ann", "Ben")}
        for name in order:
            next(buyers[name])
        if len(sold) > 1:
            broken.append(order)
    return broken


assert len(broken_orders(look_then_sell, steps=2)) == 4
assert broken_orders(sell_if_free, steps=1) == []
```

The first design passes every test that runs one buyer after the other. Each broken order that comes back is a proof that you can show. The model is this small, so "a model is too much work" is no reason to leave the question to tests. Extend it to what the rule really covers, such as a second database, by changing the state and the check at the end.

**The race: two real connections.**

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from typing import Callable

def accepted_in_a_race(sales: list[Callable[[], bool]]) -> int:
    """Start all sales at the same moment, and count how many got through."""
    start = Barrier(len(sales), timeout=10)

    def run(sale: Callable[[], bool]) -> bool:
        start.wait()
        return sale()

    with ThreadPoolExecutor(max_workers=len(sales)) as pool:
        return sum(pool.map(run, sales))
```

Give each sale its own open connection. With `sqlite3`, open it with `check_same_thread=False`, because each sale runs in a thread of the pool. Use a fresh seat in every round, and run many rounds. Exactly one sale gets through each time, and the other one gets the answer "taken".

**The structure: only one part writes.**

```python
import re
from pathlib import Path

WRITES = re.compile(r"\b(insert\s+into|update|delete\s+from)\s+tickets\b", re.IGNORECASE)

def modules_that_write(source: Path) -> set[str]:
    """Name every module that changes the tickets table."""
    writers = [path for path in source.rglob("*.py") if WRITES.search(path.read_text(encoding="utf-8"))]
    return {".".join(path.relative_to(source).with_suffix("").parts) for path in writers}

def test_only_sales_changes_tickets() -> None:
    assert modules_that_write(Path("src")) == {"box_office.sales"}
```

The pattern and the folder have to cover every way in which this system writes, including jobs, scripts and admin screens. The test compares with the exact set, so it also fails when the search finds nothing.

**What each check leaves open**

| Check | It shows | It doesn't show |
| --- | --- | --- |
| The model | No order of two callers breaks the design | That the real database works that way, or that everybody uses it |
| The race | The real database refuses the second one | Another database, other settings, or a writer that goes around the guard |
| The structure test | No other module writes | A way of writing that the pattern doesn't know |
| The prototype | The outside system can do it | That the live system answers like the test environment |
| The switched-off test | A failure reaches a person | A reply that got lost after the work was done |
| The owner's real examples | The rules give the right answer to them | Cases that nobody has told you about |

## What a break looks like

- A `SELECT`, an `if` and an `INSERT` in three separate steps.
- More than one module inserts, updates or deletes the guarded rows. One bulk tool that writes directly is enough.
- A second database or a copy decides the same rule.
- A job changes what the rule depends on, and leaves sold tickets pointing at seats that are gone.
- Protected fields are read in a dozen places.
- A job catches the provider's error, writes it to a log file and goes on.
- Something is called "provisional" or "best effort", and it still happens.
- The structure test is switched off, or its set of names has grown.

Each of these is a reason to look, and not yet a proof. When the failure happens although its risk was reduced, start with what was left over and with "holds while". Look for the assumption that is no longer true, such as a writer that was added later.

## When to push back

Argue in the same form as the design: this scenario, this check, this result.

| What you found | The proof to bring | What to ask for |
| --- | --- | --- |
| An order of steps that breaks the design | The order, step by step, and the model that found it | A design without the gap |
| The real database lets both through | The commands, the settings and the output | A guard that works on this database |
| The guard covers less than the rule | One case that gets past it, such as two bookings that overlap by half an hour | A guard on the whole rule |
| Two places decide one rule | An order in which each one is right and the rule breaks | One place that sees everything |
| The outside system can't do it | The call, the answer and the time | The fallback |
| The design relies on tests, or on a diagram, for a rule that has to hold in every case | The case that they would miss | A model or a structure |
| A check or a model that no risk asks for | The risk list, with nothing on it that fits | To name the risk, or to drop the work |
| The risk is smaller than the design thinks | The calculation and its assumptions | The owner's agreement to accept it as it is |
| The prototype costs more than it can save | The four numbers: direct, safe, prototype, chance | The safe way or the direct way at once |

Two things aren't pushback. Code that goes around a rule that the design already has is a defect, so repair it. Missing access or a missing answer is a project risk, so tell the project manager.

## Watch for

- **A race that isn't one.** Both callers share a connection, or the second one starts when the first has finished.
- **A race on a stand-in database.** It shows what the stand-in does.
- **A slow screen with little load.** Look for another reason, such as a missing index, before you design for load.
- **The check that you used last time.** Ask first whether it can answer this question.
- **A big restructuring because there is a better idea now.** It is expensive, so name the failure that the present structure risks. A small refactoring needs no such reason.
- **A deadline as an argument.** A deadline changes what you can do. It doesn't change what is true. Say which risk is still open.
- **"Should be fine" in the report.** Write what you ran and what came back.

## Done when

- Every check on the ticket has its question, its command and its result.
- A rule that has to hold in every case sits in one place. The database refuses a break, and a test fails when anybody goes around it.
- Its race ran for many rounds, on the same kind of database with the same settings.
- Its list of writers came from a search. It includes the jobs, the scripts and the writers of the data that the rule depends on.
- Every retry or fallback that you added has a failure scenario of its own.
- The report says what you took for granted, what the check didn't show, and what is left.
- The architect has the result, and the owner has accepted what is left.

## Then open

- `cache/risk/formal_specification.md` when a rule has to hold in every case, and a small model of the steps isn't enough.
- `cache/risk/threat_modelling.md` when the risk is about who can read or misuse data.
- `cache/describing/state_machines.md` to write down the states of a job.
- `cache/failure/retries.md` and `cache/failure/idempotency_keys.md` before you add a retry.
- `cache/judging/conformance.md` to keep a structure rule with automated checks.
- `cache/construction/test_driven.md` for the parts that no risk touches.
- `subjects/rules_that_must_never_break.md` when you build the guard itself.
