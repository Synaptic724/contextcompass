# Transaction Script: coding version

Purpose
- Write one procedure that takes a request from its input to its result, and see in time when the rules have outgrown it.

Use it when
- A request is a short line of checks, calculations and writes that a reader can follow from top to bottom.
- The design entry or the design ticket names Transaction Script for this part.
- The same branch shows up in two procedures, and you have to decide what to do about it.

## Don't use it when
- The work is one read or one update. A short named function with a direct query is enough.
- Rules about states, types and resources combine across several procedures. Give those rules to objects that own them. That is a Domain Model.
- The rules that repeat are all about one row. Put those on an Active Record, and let the procedures keep the sequence.

## What it looks like in code
The procedure checks the request, checks the current state, and then asks for a guarded write. A guarded write is a save that refuses a conflicting change, through a constraint, a condition in the statement, or a lock that's held from the read to the save.

```python
import sqlite3
from enum import Enum


class SignUp(Enum):
    DONE = "signed up"
    UNKNOWN_CLUB = "unknown club"
    WRONG_YEAR = "not open to this school year"
    FULL = "no places left"


def sign_up(db: sqlite3.Connection, pupil: str, year: int, club: str) -> SignUp:
    """Give a pupil a place in a club. The UPDATE settles who gets the last one."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT first_year, last_year FROM clubs WHERE name = ?", (club,)).fetchone()
        if row is None:
            return SignUp.UNKNOWN_CLUB
        if not row[0] <= year <= row[1]:
            return SignUp.WRONG_YEAR
        taken = db.execute("UPDATE clubs SET free = free - 1 WHERE name = ? AND free > 0", (club,))
        if taken.rowcount != 1:
            return SignUp.FULL
        db.execute("INSERT INTO places (pupil, club) VALUES (?, ?)", (pupil, club))
    return SignUp.DONE
```

- The condition `free > 0` is the guard. It holds even when two requests saw the same last place.
- A unique key on `places` refuses a second place for the same pupil. That raises an `IntegrityError`, and the rollback gives the counted place back. When a pupil can ask twice, give this refusal a result too.
- Each refusal has its own result, and leaves the data as it was.
- The website, the school office and an import each read their own input, call `sign_up` and turn the result into an answer. They decide nothing.
- Helpers and a thin layer around the queries are fine. The sequence stays in one place.
- A function is enough when callers know which operation they want. Wrap procedures in command objects only when something has to run all of them in the same way.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| One procedure owns the whole request, from its input to its result. | The order of the checks and the writes can be read in one place. | A caller runs half of the sequence and skips a check. |
| A check before the write is only a preview. The write itself refuses the conflict. | Two requests can read the same state before either of them saves. | Both get accepted. Every test with a single caller still passes. |
| Each rule has one owner, and every path that writes the data goes through it. | An import or a support script can write the row without the checks. | The data holds a state that the procedure would have refused. |
| Callers with the same intent call the same procedure. | A change of policy then lands in one place. | The website and the office slowly get different rules. |
| Share a helper only when every caller applies it in the same way. | Code that looks the same can answer different questions. | A change for one caller changes the policy of another. |
| Settle a rule that exists twice as soon as its meaning is clear. | Two copies can already disagree. A general tool can wait for a third real use, which shows what the uses have in common. | The website says yes and the import says no, to the same request. |
| Writes that have to succeed or fail together share one transaction. | A failure can come between two of them. | A place is counted as taken, and nobody has it. |

## Steps
Plan:
1. Write down the input, the result and every refusal.
2. Find every path that writes the same data: other channels, imports, jobs, support scripts. Follow each one that doesn't call the procedure, and note which check it skips.
3. Name the write that settles a race, and how it refuses.
4. Look for procedures that already answer the same question. With the same intent, call them. With only a calculation in common, plan a helper.

Build:
5. Write the sequence in one procedure. Put the writes that belong together in one transaction.
6. Let each channel translate its input and the result, and nothing more.
7. Move the direct writers onto the procedure.

Hand over:
8. Say on the design ticket which paths now call the procedure, which ones still write around it, and which copied branches you left apart and why.

## Tests that prove it
- Each refusal gives its own result, and the stored data stays as it was.
- The edges of each rule: the last request that fits, and the first one that doesn't.
- The same refusals, through every channel that leads here.
- The race. Two real connections ask for the last place. One gets it and one is refused. Read the final state on a fresh connection.

```python
from concurrent.futures import ThreadPoolExecutor
from typing import List


def race_for_the_last_place(path: str) -> List[SignUp]:
    def attempt(pupil: str) -> SignUp:
        db = sqlite3.connect(path)
        try:
            return sign_up(db, pupil, 5, "chess")
        finally:
            db.close()

    with ThreadPoolExecutor(max_workers=2) as pool:
        return list(pool.map(attempt, ["Ada", "Ben"]))
```

With one place left, the results are one `DONE` and one `FULL`, and `free` is 0. Run this test on the kind of database that the system uses. The guard is that database's promise, so a stand-in proves nothing about it.

## What a break looks like
- A handler, an import or a job writes the table itself.
- A check reads the state, and the save after it would succeed whatever happened in between.
- The same branch stands in two or three procedures, with small differences.
- A command class wraps every routine, and nothing needs to run them all in the same way.

## When to push back
The design fixes one thing: the procedure owns the sequence of its request. Helpers, row-shaped objects and a boundary above it are yours to choose.

- The rules have outgrown it. Show the procedures that decide the same question on the same facts, and a case where their answers differ. Propose objects that own those rules. Keep the input and the refusals of the operation, so that callers don't notice the move.
- The design asks for more than the work needs, such as a command class for each routine or a layer that only passes calls on. Show that callers get the same results without it.

## Watch for
- **Copied branches that aren't one rule.** First check if they answer the same question on the same facts. If they do, share the procedure. If only a calculation is the same, share a helper. If they just look alike, leave them apart.
- **A rule about a period that compares start times.** Compare whole periods: `start < other_end and other_start < end`. Comparing start times misses a long booking that is still running. It also misses two equally long bookings that start ten minutes apart.
- **A unique key that guards a period.** It works only when all times lie on a fixed grid. Claim every slot that the period covers, on every resource it needs. A claim for the first slot alone lets an overlapping booking in. Some databases can refuse overlapping ranges themselves.
- **Moving something that already holds a place.** Leave out only the thing that moves, by its reference. Leaving out by its old time or place can also hide somebody else's claim.
- **A change without its audit row.** When the design asks for an audit log, the row is one of the writes: who, when, why, and the values before and after. Write it in the same transaction, through one function that every path uses, imports and repairs included.
- **A person who takes minutes to fill in a form.** Keep that time outside the transaction. What they saw was a preview. One short transaction at the end reads the facts again and decides.

## Done when
- The whole sequence is in one procedure, and each refusal has its own result.
- Every path that writes this data calls it, or the design ticket says why not.
- The race test passes on the kind of database that the system uses.
- Every copied branch is merged, or has a reason to stay apart.

## Then open
- `cache/storage/domain_model.md`: rules about states and types combine across procedures.
- `cache/storage/active_record.md`: several procedures repeat the rules of one row.
- `cache/storage/service_layer.md`: several kinds of callers need this operation and its follow-up.
- `cache/domain/which_one_fits_structuring_business_logic.md`: you prepare a pushback about where the rules belong.
- `subjects/rules_that_must_never_break.md`: you choose the guarded write.
- `cache/storage/two_changes_at_once.md`: you build it, in the database that you have.
- `cache/storage/audit_log.md`: the design asks for an audit log.
