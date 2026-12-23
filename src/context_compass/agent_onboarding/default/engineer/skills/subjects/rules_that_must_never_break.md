# Rules that must never break: coding version

Purpose
- Keep a rule true when two writers, a repeat or a crash hit the same data.

Use it when
- Your code changes data that something else can change too.
- You're about to write "if it's free, save it".
- A caller may send the same request twice, or a reply may get lost.
- You save a change and have to tell someone about it.

Don't use it when
- The design says that the rule may catch up. Do the work after the save, within the delay it names.
- Simpler code is enough. Skip the key when a repeat changes nothing, sends nothing and moves no money, such as confirming the same version of a pickup twice. Skip the message table when the saved rows already show what's still to send.

What it looks like in code
- A guard stops a save that's based on old facts. Pick the plainest one that covers the whole rule:

| Guard | Fits when | What it misses or costs |
| --- | --- | --- |
| A condition in the change: `UPDATE ... WHERE id = ? AND status = 'booked'`, then check the row count | The rule reads only the row that it changes | Every other row |
| A constraint | The database can express the whole rule | A unique index on van and start time lets 9:00-10:00 and 9:30-10:30 both in |
| A lock, taken before the read, such as `BEGIN IMMEDIATE` in SQLite | Few save at the same moment, and the decision is quick | Everyone else waits |
| A version, checked and moved in the save | The rule reads many rows, and clashes are rare. Or a person decides on a page: then use the version that the page showed. It goes out with the form, and comes back with the save | The loser reads and decides again. A version read in the same request misses what changed while the page was open |
| One lock around the read and the write, or one thread that owns the value | Several threads change a value in memory | A second process. Neither helps there |

- One transaction holds the key, the guard, the change and the message:

```python
import sqlite3
from typing import Callable

class StaleRead(Exception):
    """Someone else changed these facts after we read them."""

def book(db: sqlite3.Connection, key: str, asked: str, day: str, decide: Callable[[], tuple[int, str]]) -> None:
    with db:  # all four are saved, or none
        db.execute("INSERT INTO request (key, asked) VALUES (?, ?)", (key, asked))  # the claim
        seen, pickup = decide()  # reads the facts and their version
        moved = db.execute("UPDATE depot_day SET version = version + 1 WHERE day = ? AND version = ?", (day, seen))
        if moved.rowcount == 0:
            raise StaleRead(day)
        db.execute("INSERT INTO pickup (id, day) VALUES (?, ?)", (pickup, day))
        db.execute("INSERT INTO outbox (event, pickup) VALUES (?, ?)", (f"{key}/1", pickup))
        db.execute("UPDATE request SET answer = ? WHERE key = ?", (pickup, key))
```

- The order inside one request:

1. Claim the key, with a unique constraint on it. A look-up alone lets two copies through. If the key is taken, return its answer for the same request. For another request, it's an error.
2. Read the facts, and the version that they belong to.
3. Decide.
4. A no rolls the claim back, so the key is free again. If the design says that a no is remembered, save it under the key instead.
5. Save. If the guard refuses that, roll back and start again at step 1. Stop after about three tries, and say so.

Rules

| Rule | Why | How it gets broken |
| --- | --- | --- |
| **Check and save in one step, where the data is saved.** | Between a check and a later save, someone else can change the facts | "Is it free?", then an insert. A transaction around both isn't enough by itself: at PostgreSQL's default isolation level, both callers can see it free. Nor is comparing the version in your own code |
| **The guard covers every fact that the rule reads and that can still change.** | It only notices changes to what it covers | A version for each driver lets two drivers take the last van |
| **Every writer of those facts goes through the guard.** | One that skips it is enough to break the rule | An import, a script or an admin screen writes straight to the table |
| **One key for each intention, when a repeat would do harm.** | The content can't tell a repeat from a second wish | The key is made inside the retry loop, so every try looks new. Make it before the first try |
| **Save a message together with the change it's about, when losing it would do harm.** | A crash between the two leaves one without the other | `publish()` next to `commit()`. Send it later, from the saved row |
| **A lost reply means that nobody knows. Ask, don't redo.** | The change may have been saved | A timeout is treated as a failure, and sent again with a new key |
| **Whoever comes second gets a true answer, in the words of the design.** | A refused save only says that the facts moved. The wish may still fit | Every database error turns into "already taken", even one about the key |
| **A late answer counts only for the offer it belongs to.** | The place may have gone to someone else | The code looks for the van and the time, not for the offer's ID |
| **Judge the rule by what was saved or paid, not by what was reported.** | Two callers can hear yes while one row is left | A test counts only the answers, or only the rows |

Steps
1. **Plan.** Copy the rule from the design, word for word.
2. Find everything that writes the facts it reads, including imports, jobs, scripts and admin screens.
3. Fill in a guard table: one row for each fact that the decision relies on, and what protects it at the save. An empty cell is a hole.

| Fact | Protected at the save by |
| --- | --- |
| Booking: the other pickups of the driver and the van | The day's version |
| Booking: the driver's shift | The day's version. Changing a shift moves it too |
| Booking: this request is new | The key, saved in the same transaction |

4. **Build.** Write the test with the bad order first, and see it fail without the guard.
5. Add the guard, and send every other writer through it.
6. Put the key and the message into the same transaction, where the rules ask for them.
7. **Hand over.** Name the guard, every writer, the tested database and settings, and what's still open.

Tests that prove it
- Use the release's database and settings. A stand-in in memory can't show two real saves.
- Run two at once:

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from typing import Callable, Optional

def check_one_winner(ask: Callable[[str], Optional[str]], saved: Callable[[], list[str]]) -> None:
    start = Barrier(2)

    def caller(driver: str) -> Optional[str]:
        start.wait(timeout=5)
        return ask(driver)  # your real entry point, on its own connection. None means no

    with ThreadPoolExecutor(max_workers=2) as pool:
        winners = [answer for answer in pool.map(caller, ["Kim", "Lee"]) if answer is not None]
    assert len(winners) == 1 and saved() == winners  # one yes, and the saved pickup is theirs
```

- That test can pass by luck, if one caller finishes before the other one reads. So force the bad order too: both read, then both save. The second save has to be refused.
- With a lock, the second caller waits before it reads, so you can't force that order. Pause the first one just before its read, and try to take the lock from another connection without waiting. It has to be busy.
- Take the guard out once. The forced test has to fail.
- Test each limit alone: two drivers and one van, then one driver and two vans.
- A request that fits gets through, such as a pickup that starts as the last one ends.
- Send the same key twice, one after the other and at once. Expect one change and the same answer.
- Crash between the change and the commit. Expect no change, no key and no message.
- Deliver the same message twice. Expect one effect.
- Run the import and every other writer against the same rule.

What a break looks like
- Two callers heard yes, and one row is left. The second save overwrote the first.
- A customer hears "taken" about their own booking. A repeat wasn't recognized.
- A reminder for a booking that doesn't exist, or a booking that nobody heard about.

When to push back
- You find a writer that the design doesn't name. Show where it writes, and the order that breaks the rule.
- The part that decides can't see every fact. Bring a failing test, such as two drivers and one van.
- The facts are in two databases, or an outside service does half. One transaction can't cover that. Show the crash that leaves it half done.
- The words leave a case open, such as a pickup that ends when the next one starts. Ask, and don't choose.
- The guard keeps people waiting. Bring waits measured under the expected load.

Watch for
- Sending or charging before the save. After a refused save you decide again, so there must be nothing to undo.
- A key that's saved before the change, in its own transaction. After a crash it stops the retry, and nothing was done.
- A key without its details. Save what it asked for and what you answered, and keep it as long as anyone may retry.
- Keys that callers share. One could get another's answer. Check who's asking first, and keep each caller's keys apart.
- Repeats spotted by content. Go by the message's ID, and save it in the same transaction as the effect.
- Moving a version for a fact that you only read. Only check it, or others collide for nothing. But it can still change before you commit, on PostgreSQL at its default level too. Keep it locked until the commit, such as with `SELECT ... FOR SHARE`.

Done when
- Every row of the guard table is filled, and every writer goes through the guard.
- The tests for two at once, a repeat and a crash pass on the real database.

Then open
- `cache/storage/two_changes_at_once.md`: what your database really does, and how it refuses
- `cache/failure/idempotency_keys.md`: when a repeat can do harm
- `cache/failure/transactional_outbox.md`: when a change has to reach another part
- `cache/data/copies_that_meet_again.md`: when a device saves without a connection
- `cache/storage/functional_core.md`: to keep deciding apart from saving
- `cache/risk/formal_specification.md`: when there are more orders than you can test
- `subjects/what_happens_when_it_fails.md`: for lost replies and outside services
