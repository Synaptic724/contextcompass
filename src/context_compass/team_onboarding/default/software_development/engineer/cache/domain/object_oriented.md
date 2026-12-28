# Object-oriented analysis and design: coding version

Purpose
- Build objects that guard their own life, put each shared limit behind one step, and give every path the same answer.

Use it when
- You build or change something that has states, and more than one path can change it.
- The design entry or the design ticket says that this part uses object-oriented analysis and design (OOAD).
- Two requests can want the same last thing.
- You find the same test on the same state in a second file.
- You replace something that other code already calls.

## Don't use it when
- The operation edits one record, with simple checks. Write one procedure with one transaction.
- A rule needs the facts of only one thing. One check in one place is enough. Remove classes that only pass the call on.
- The result depends only on the inputs, such as an overlap or a price. Write a function. A class for each calculation adds little.
- The rules already sit in a few procedures, with one shared function for each rule. Keep them. That is closer to this method than many classes that each save on their own.
- The design doesn't name this method. Don't bring it in on your own. Suggest it in your plan, and show the paths that repeat the rule.
- Simpler code keeps the same promises. Rules 4 to 9 hold for a plain procedure, too.

## What it looks like in code

| In the design | In the code | Not like this |
| --- | --- | --- |
| Something with an identity | A class with a fixed reference, private state, and one operation for each event | A record with a public status |
| A value | An immutable type that is valid from the moment it is made | Fields that are edited one by one |
| A state with its guards (what has to be true before an event may happen) | Every guard runs inside the operation, before the first change | An `if` at each caller |
| The owner of the shared facts | One object or module that sees all current claims, loaded inside the step | A "taken" flag on each single thing |
| The shared write step | One transaction that takes the lock, reads, decides and saves. Every writer of these facts takes the same lock first | A read in one function, and a save in another |
| The coordinator | A small function or class that asks, saves, commits and then reports | The place where conditions collect |
| News for others | A notice that is saved in the step, and sent by a worker later | A message sent from inside the step |

**The order inside the step.** The order matters as much as the parts.
1. Take the lock. Then read. Nothing that was read before counts.
2. Check permission. If it depends on whose delivery this is, load that first. A caller without permission learns nothing, not even a stored answer.
3. Look for a stored answer to this request. If there is one, return it and stop. Do this before you check the revision. A repeat of a successful move carries a revision that is old by now.
4. Ask the object whether its life allows the change. If not, stop. Store the no first where rule 9 asks for it.
5. Ask the owner of the shared facts for a place. Leave out only the claim that this object already has. If there is no place, stop in the same way.
6. Change the object. Save the change, the answer and the notice together.
7. Commit. That also frees the lock. Only now say "done".
8. Send messages later, from the saved notices.

**Something with an identity.** `check_open` is the only home of the rule. The website, the call center and the reply handler all meet it.

```python
from dataclasses import dataclass

class Refused(Exception):
    """This delivery's own life does not allow the change."""

@dataclass(frozen=True)
class Place:
    """A value. A move replaces it whole."""
    run: str
    leaves_at: int

class Delivery:
    """Stays the same delivery when its place changes. Decides what its life still allows."""

    def __init__(self, reference: str, place: Place) -> None:
        self.reference = reference
        self._place, self._revision = place, 1
        self._state, self._leave_at_door = "planned", False

    def check_open(self, seen_revision: int, now: int) -> None:
        if self._state != "planned" or now >= self._place.leaves_at:
            raise Refused("It has left, or it was canceled")
        if seen_revision != self._revision:
            raise Refused("It has moved since you looked")

    def allow_door(self, seen_revision: int, now: int) -> None:
        self.check_open(seen_revision, now)
        self._leave_at_door = True

    def move(self, place: Place, seen_revision: int, now: int) -> None:
        self.check_open(seen_revision, now)
        if now >= place.leaves_at:
            raise Refused("The new run has already left")
        self._place, self._leave_at_door = place, False
        self._revision += 1

    def cancel(self, seen_revision: int, now: int) -> None:
        self.check_open(seen_revision, now)
        self._state = "canceled"
```

- "Leave it at the door" for Tuesday arrives with revision 1. After the move, the delivery is at revision 2. The answer is refused, and Thursday stays as it is.
- `move` trusts that the place was given out in this same step. A place that was read earlier may be taken by now. So only the shared write step may call `move`.
- Inside the part, a guard may raise. At the edge of the part, a refusal is an ordinary reply with a reason.

**A shared limit.** The check and the save sit behind one lock. The old claim is given up only when the new one is there.

```python
import sqlite3
from contextlib import closing

def take_place(path: str, run: str, delivery: str) -> str:
    """Check the limit and save the claim as one step. Every writer calls this."""
    left = """SELECT places - (SELECT count(*) FROM claim WHERE run = name AND delivery != ?)
              FROM van_run WHERE name = ?"""
    with closing(sqlite3.connect(path, timeout=5, isolation_level=None)) as db, db:
        db.execute("BEGIN IMMEDIATE")  # the lock: other writers wait here, before they read
        row = db.execute(left, (delivery, run)).fetchone()
        if row is None or row[0] < 1:
            return "no place"  # the old claim still stands
        db.execute("REPLACE INTO claim(delivery, run) VALUES (?, ?)", (delivery, run))
        return "booked"  # leaving the block commits, and only then the caller hears it
```

- Here `delivery` is the key of `claim`, so the new claim replaces the old one. The full step also asks the delivery itself, and saves the answer and the notice.
- With another store, the lock can be an exclusive lock on one fixed row that every writer takes. If the store still shows you the facts from before you got the lock, read again, or fail and retry.

## Rules
- These twelve rules have the same words in the architect's version, so that you can argue about the same sentence. Under each one is the reason, and what breaks without it.

1. **Each decision has one owner.** Everyone else asks that owner and acts on the answer. Nobody repeats the check.
   - Why: copies drift apart. One gets the fix, and the others keep the old rule.
   - What breaks: the website lets a customer move a delivery that the call center refuses.
2. **Only an object changes its own state,** through an operation that first checks whether its life allows the change. Nobody sets another object's state.
   - Why: the check and the rest of the change live in the operation. A setter goes around both.
   - What breaks: someone sets the status to "canceled", and the place on the van stays taken.
3. **An object's own life and a limit that it shares are two decisions with two owners.** Both have to say yes, and neither one answers for the other.
   - Why: a delivery can't see who else wants the van. The list of claims can't see that this delivery was canceled a moment ago.
   - What breaks: there is room on the run, so a canceled delivery gets moved and drives out.
4. **A shared limit is checked and saved in one step.** Every writer goes through that step, and it reads the facts after the step has begun.
   - Why: between a check and a later save, someone else can save. A transaction alone doesn't help. It can save an old decision, all at once.
   - What breaks: two paths read "one place left", and both save.
5. **A replacement and the release of what it replaces are saved together.** When the replacement fails, the old state stands. If the two are in different aggregates (groups that are each saved as a whole), and the owner accepts that both are held for a moment, take the new one first, and then release the old one.
   - Why: a failure in between leaves the customer with nothing, or with two places. In two steps, repeat a release that fails.
   - What breaks: Thursday is full, and Tuesday was already given away.
6. **A refusal changes nothing,** apart from the record of the refusal.
   - Why: the caller goes on as if nothing had happened. So run every guard before the first change.
   - What breaks: a refused move has already raised the revision, and the customer's next answer is turned away.
7. **"Done" is said only after the save.** "Received" and "no reply" mean something else, and they get their own words.
   - Why: people act on "done". They tell the customer, and they stop looking.
   - What breaks: the message goes out, and then the save fails.
8. **An answer from outside names the revision that it answers.** When the thing has changed since then, the answer is refused.
   - Why: the reference says which delivery it is. It doesn't say which day the customer had in mind.
   - What breaks: the "cancel" that was meant for Tuesday cancels Thursday.
9. **The same request gets the same answer.** A refusal is stored when a repeat is promised the same answer. Otherwise a refused request is decided again. The same key with other details is refused.
   - Why: a caller without a reply can't know whether the save happened. Asking again has to be safe.
   - What breaks: the repeat takes a second place. Or it gets a yes where the same no was promised, and two answers to one request contradict each other.
10. **A value is replaced whole.** It is never edited in place.
    - Why: a value that is half changed is a state that nobody agreed to.
    - What breaks: the delivery has the new day with the old van.
11. **A subtype needs different behavior, not just different facts,** and it keeps every promise of the general type.
    - Why: callers rely on what the general type promises. A matching signature shows only a part of that.
    - What breaks: a pickup type returns no van, and every caller expects one.
12. **What was agreed, what someone said, what was sent and what someone saw are separate facts.** They never share one status.
    - Why: they come from different people at different moments. Each one can be true without the others.
    - What breaks: a `confirmed` flag, set when the message went out, counts as proof that someone was home.

## Steps

**Plan**
1. Read the design entry. Find what keeps its identity, its states, the owners, the limits and what each reply means. Ask the architect about what's missing. Don't fill it in yourself.
2. Search for every writer of these facts: screens, jobs, imports, reply handlers, admin screens and repair scripts. Put the whole list in the plan.
3. Name the owner of each rule that you touch, and the operation that you will call. A rule without an owner is a question for the architect.
4. Write the contract of each operation: what the caller brings, what is checked inside the step, what is true after yes, and what is true after no. Add what the caller knows when no reply comes.
5. Say what the lock is, who takes it, and how many processes write.
6. List the failing cases that you will test.

**Build**
1. Start with the values and the object with its guards. They need no storage.
2. Build the owner of the shared facts and the shared write step.
3. Build the coordinator last. It asks, saves, commits and reports.
4. Move every writer on your list to the step, and delete the old way. One that is left undoes the protection.
5. Follow one request from its entry to its save, and read every write on the way. Good class names prove nothing. Code can have all the right names and still go around the object that should decide.

**Hand over**
- Say what each part decides now, which writers go through which step, and which test proves which promise.
- Say what isn't proven, and where the code differs from the plan.

## Tests that prove it

| What must hold | The test |
| --- | --- |
| The life | Each listed event works from its state. Every other event is refused, and all the facts are the same as before |
| The identity | After a move, the reference is the same, the revision is one higher, and the old answer is gone |
| Late answers | Play the answer before the move, and after it. Before: accepted, and then cleared. After: refused |
| Each shared limit | Start two requests at the same moment, through two different entry points. One wins. Check the saved rows, not only the replies. Do it for each shared thing on its own |
| No false clash | Two windows that touch are both accepted. A move that overlaps its own old window is accepted |
| A failed move | Ask for a run that is full. The old place, the revision and the claim are as before |
| One step | Interrupt it just before the commit. There is no change, no notice and no stored answer. The same request then works |
| A repeat | Send the request again, twice at once, after something else has changed. Both get the first answer. Other details under the same key are refused |
| A stored no, if the design promises one | Free a place, and repeat the refused request. It is still no. A new request gets the place |
| Every writer | Run the import against a place that is in use. It reports the clash and drops nothing |

- This helper starts the race. `sorted(race([from_website, from_call_center]))` has to be one "booked" and one "no place", every time.

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from typing import Callable, List, Sequence

def race(attempts: Sequence[Callable[[], str]]) -> List[str]:
    """Start every attempt at the same moment, and return all the answers."""
    start = Barrier(len(attempts), timeout=5)
    def run(attempt: Callable[[], str]) -> str:
        start.wait()
        return attempt()
    with ThreadPoolExecutor(max_workers=len(attempts)) as pool:
        return list(pool.map(run, attempts))
```

- Tests of one object in memory can all pass while two loaded copies both save. Run the race at the real store.
- A race test shows what happened in these runs. It doesn't prove every order. Say so when you hand over.

## What a break looks like

| In the code | What is wrong |
| --- | --- |
| "Is it free?" in one function, and the insert in the caller | The decision has two half-owners |
| `delivery.status = "canceled"` outside the delivery | The check is bypassed |
| A reply handler that updates by the reference alone | A late answer hits the new place |
| A job or an import that updates or deletes rows directly | It goes around the step |
| The same test on a state in two files | One rule has two homes. Look for the one that missed the last fix |
| A message sent beside the save, not from a saved notice | The message can go out without the change |
| `except TimeoutError: return "failed"` | The save may have happened. The answer is "unknown" until you look it up |
| A unique index on the van and the start time, as the only check | Windows with different starts still overlap |
| A version check on one object, used for a shared limit | Two new objects never meet in that check |
| A lock inside one process, while a job or a second server also writes | The lock doesn't bind them |

**A replacement that fits the signature and still breaks its callers.** The standard name for this test is behavioral subtyping. The new one has to accept every call that the old one accepted, and promise at least as much. It must never let something happen that old callers were told can't happen.

| What callers rely on | What the replacement does | Why it breaks them |
| --- | --- | --- |
| "Booked" means saved | It queues the request and returns "booked" at once | The worker can still fail. The customer was already told yes |
| A repeat with the same key gets the first answer | It also asks for a second reference | Old callers never sent one |
| A failed move keeps the old place | A new command releases the old place early | The signature of the move is the same, and its promise is gone |
| No reply means "unknown" | It reports every timeout as "no" | The caller books again and has two places |

- Test the first thing that a caller does with the reply. That is where a broken promise shows.

## When to push back
- Bring proof. A feeling that the design is heavy isn't proof.

| What you found | The proof to bring |
| --- | --- |
| The named owner can't know what it has to decide on | The step in the walk-through where it has to ask around, and what it would have to read |
| Two parts both decide the same thing | The two sentences side by side, and a case where they answer differently |
| The promise can't hold with this storage | The order of reads and writes that breaks it, or a race test that fails |
| One lock for all makes unrelated work wait | A measurement. Then offer narrower locks, always taken in the same order, or a database constraint that rejects overlaps. A constraint covers only the overlap, so say who checks the rest |
| An existing caller relies on something that the design takes away | The call, and what it does with the reply |
| A state or a subtype has no behavior of its own | Its operations, next to the ones it copies |
| A plain procedure would do | The last changes to this part. Each one landed in one place |

## Watch for
- **A list of free places.** It was true when it was read. Show it as a choice, and check again inside the step.
- **What you leave out of the check during a move.** Leave out the moving object and nothing else. Leave out more, and a real clash slips through. Leave out nothing, and it clashes with itself.
- **What you store with the key.** Store what the caller asked for, always in the same form: who, what, which day. Keep what the system chose, such as the van, in the answer. Otherwise a repeat looks like a different request as soon as the system would choose another van.
- **Two clock readings in one decision.** Read the clock once, and pass it in.
- **The end of a window.** It doesn't belong to the window. Two windows overlap when each one starts before the other ends.
- **Local time.** Show it to people, and compare on one timeline.
- **Trust in private fields.** They stop an accidental setter. They don't stop a second program that writes to the same table.
- **A slow call inside the step.** Everyone else waits with you. Call other services outside the step.
- **An outside record under the wrong key.** File it under the reference and the revision. Two customers can hold the same place one after the other, both at revision 1. Filed under the place, the second one gets the first one's access code.
- **A second "create" after a lost reply.** Ask the outside service under the old reference first. Create again only if it promises the first result for the same reference, or can show that the first request made nothing and can't still take effect.
- **Private details in notices and logs.** Record who looked at what, also when the answer was no. Leave the content out.

## Done when
- Every rule that you touched has one home, and every caller asks it.
- No code outside an object sets its state.
- Every writer on the list goes through the step, and the old ways are gone.
- Each shared limit has a race test through two entry points, and the saved rows were checked.
- A refusal, an interruption and a repeat were tested, and each one left the right facts behind.
- Every reply means what the design says.

## Then open
- `cache/failure/idempotency_keys.md` when callers can repeat a request.
- `cache/failure/transactional_outbox.md` when others have to hear about the change.
- `cache/storage/unit_of_work.md` when one step saves several objects.
- `cache/describing/state_machines.md` or `cache/objects/state.md` when the guards of a life get long.
- `cache/storage/transaction_script.md` when a plain procedure is enough.
- `cache/principles/grasp.md` when you look for the owner of a new rule.
- `cache/domain/responsibility_driven.md` when one class collects every decision.
- `subjects/rules_that_must_never_break.md` before you change a shared limit.
- `subjects/changing_what_exists.md` when old callers or old rows are in the way.
