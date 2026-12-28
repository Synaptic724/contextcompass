# Business rules and the owner's words: coding version

Purpose
- Write each rule once, in the owner's words, so that it can be tested alone and no save gets around it.

Use it when
- You plan a piece that decides something, such as a price, a permission or a status.
- A second screen, job or import needs a check that already exists.
- You're about to set a status in a handler, an import or a script.

Don't use it when
- The piece reads or changes one record, with a few checks of its own. Write one named function with a direct query. Keep the permission check and the guarded save.
- A helper would need the whole object, or would only repeat its caller. Leave the code where it is.

What it looks like in code

A value object is a small value. It's compared by its content, it never changes, and a wrong one can't be made.

```python
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Period:
    start: datetime  # included
    end: datetime  # not included

    def __post_init__(self) -> None:
        if self.end <= self.start:
            raise ValueError("a period must end after it starts")

    def contains(self, moment: datetime) -> bool:
        return self.start <= moment < self.end
```

A pure function holds the decision. It reads nothing by itself, changes nothing, and returns a named answer. This one uses the `Period` above.

```python
from datetime import datetime
from enum import Enum

class VoucherAnswer(Enum):
    ACCEPTED = "accepted"
    ALREADY_USED = "already used"
    NOT_RUNNING = "not running"

def decide_voucher(runs: Period, used: bool, asked_at: datetime) -> VoucherAnswer:
    if used:
        return VoucherAnswer.ALREADY_USED
    if not runs.contains(asked_at):
        return VoucherAnswer.NOT_RUNNING
    return VoucherAnswer.ACCEPTED
```

One procedure reads the facts and their version, asks the function, and saves with a guard like this one. It holds no rules.

```python
import sqlite3

def save_use(db: sqlite3.Connection, code: str, version: int, order_id: str) -> bool:
    """Save only if nobody changed the voucher since this version was read."""
    with db:
        saved = db.execute(
            "UPDATE vouchers SET used_by = ?, version = version + 1 WHERE code = ? AND version = ?",
            (order_id, code, version),
        )
    return saved.rowcount == 1
```

On False, someone was faster. Read again and decide again, a few times at most.

A rule's home is the one place that decides it.

| The rule is about | Its home |
| --- | --- |
| One value, such as a period or an amount | The value itself |
| One lasting thing, such as an order | That thing, with a method like `cancel`, not `set_status` |
| Several things that are saved as one | The object that stands for the group (the aggregate root) |
| Several things that are saved apart | A function named in the owner's words |

Rules
1. One word has one meaning inside a part. When two meanings lead to different actions, use two words. When they always lead to the same action, one word is enough.
   - Why: code with one word for two things needs a branch to find out which one is meant, and someone picks the wrong one.
2. Use the owner's words as names in the design, the code and the tests. An outside system's words stop at the edge, unless they fit here as they are.
   - Why: the owner can tell you that `voucher.cancel()` is wrong, but not that `update_entry(3)` is. Private names get translated in every head, and the translations drift apart.
3. Each rule has one home, and every save goes through it, even one from an import, a job or a script. Two checks are one rule only when they answer the same question from the same facts.
   - Why: copies drift, and one writer that skips the check breaks the data for everyone.
4. When a rule must hold at every save (an invariant), save its facts as one piece. Let nothing change them between the check and the save.
   - Why: two requests can both pass the check before either one saves. Care inside one request can't fix that. A version, a lock or a constraint can, if it covers every fact that the rule reads.
5. When a rule may catch up (eventual consistency), say how late, and who notices when it's later.
   - Why: less is saved at once, so unrelated saves don't block each other. Save the follow-up task together with the change, or a crash loses it. Expect it to arrive twice.
6. When a decision has several cases, or has to be explained later, hand it its facts, including the time. When the next fact depends on an earlier answer, make two decisions. When several conditions decide together, give each combination exactly one result (a decision table).
   - Why: you test it with plain values, and explain an old answer from the facts you kept. A clock passed in as a function isn't enough. The same call can still give two answers. Hand over only what the rule needs. A big bundle gets old, and spreads private data.
   - Keep a decision table as data, and test every combination: exactly one row fits. In a chain of ifs, the case that nobody thought of gets some price from the last `else`.
7. Give a refusal its own name when it leads to a different next step. When two refusals can apply, the order of the checks is part of the rule.
   - Why: the screen has to say what to do next. Swap two checks, and a person hears another reason, although no check changed.
8. Take the smallest home that keeps the rule. Move to a bigger one when a question about meaning has no single place for its answer, not because the code got long.
   - Why: each type, interface and layer is one more place to read. But when several helpers rebuild the same state from flags, the rules need an object of their own.

Only in the code:

9. Compute what follows from other facts, unless you have to keep what was true then. A stored copy can contradict them.
10. When several places read a status, give each state its own type with only its own fields. A status text with blank columns allows combinations that mean nothing. A plain name needs no type.
11. Don't build an identity from details that change, such as an email address or a start time. The change would make it another thing.
12. When a request can arrive twice, give it its own identity, or a double tap orders twice. A repeat gets the first result. The same identity with other details is refused.
13. Turn outside input into a valid value or a named problem before a rule sees it. Then no rule has to check it again. Rows from your own database count as outside. Keep "not found" apart from "couldn't look". If both arrive as an empty list, a correct rule gives a wrong answer.

Steps

Plan:

1. Write the rule as one sentence in the owner's words. Ask the architect when the design lacks a word.
2. Search for every write to its facts, and list them. Imports, jobs and admin pages count.
3. List each fact that the rule reads, and what covers it in the save.
4. Name the home, and say where a plain function or procedure is enough.

Build:

5. Write the decision, and test it with plain values.
6. Write the procedure: read, decide, save. Don't call an outside service or wait for a person inside the transaction.
7. Send every writer on the list through it. Let search and preview ask the same function, so that they can't disagree with it.

Hand over:

8. Name the rule, its home, and any writer that still goes around it.

Tests that prove it
- One test for each rule, named like the owner's sentence: `test_a_used_voucher_is_refused`.
- Both edges of each period and limit. "At least" and "more than" differ only there.
- Two requests that read the same facts, on the real storage. One is saved, and the other is refused. Do this for each limit. A guard on one doesn't cover the other.
- A refused save, and a save that fails halfway, leave every record as it was.
- The same request twice gives one result.
- The import gets the same no as the screen.

What a break looks like
- `voucher.status = "used"` in a screen, a handler or an import. The status changes, and the work that belongs to it doesn't happen.
- A query for clashes and then an insert, without a version, a lock or a constraint.
- A helper that commits by itself inside a larger save.
- The same date arithmetic in several files.
- `if kind == ...` to find out what a word means, or a comment that explains a status number.
- Classes with only fields, and one service with every rule.
- When you find several, stop the harm first, with the smallest change. Then agree on the words, and give each rule one home with a test. Change the structure last.

When to push back
- The home in the design can't see a fact that the rule needs. Show the case that gets through.
- The design has one word, and the code needs two. Show two cases with different next steps.
- The design wants a rule at every save, and its facts are saved apart. Show what slips in between. Ask whether the rule may catch up, or whether a word is missing.
- One function with a guarded save passes the same tests as the larger design. Show both.

Watch for
- "Accepted" from a pure function is a proposal. Only the save makes it true.
- Which time counts: when the request came in, or now. If it's the first, keep that time for a retry, and read the other facts again.
- A cache on a function that also logs or saves. The second call leaves no log entry.
- In Python, `frozen=True` stops at the first level, so put a tuple inside, not a list. A `match` without a fitting case does nothing, so name each answer and raise at the end.

Done when
- You can point at one home for each rule, and a search for writes finds no way around it.
- The save covers each fact that the rule reads.

Then open
- `subjects/rules_that_must_never_break.md`, for the guard: versions, locks and constraints.
- `cache/storage/which_one_fits_keeping_logic_pure.md`, when you don't know how far to split reading from deciding.
- `cache/storage/transaction_script.md`, when one procedure is enough.
- `cache/storage/domain_model.md`, when the same rules come back in several operations.
- `cache/data/structured_analysis.md`, for a large decision table.
- `cache/domain/domain_driven.md`, when the design uses bounded contexts and aggregates.
- `subjects/changing_what_exists.md`, when the rule is already spread over old code.
