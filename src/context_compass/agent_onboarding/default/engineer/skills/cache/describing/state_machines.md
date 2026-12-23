# State machines: coding version

Purpose
- Build a lifecycle so that every request gets the answer that the design decided, even when requests cross, repeat or arrive late.

Use it when
- Your code has to know what already happened to a thing before it can answer a request about it.
- The design ticket names a state machine or a table of states and events.
- A record has several flags or dates, and some combinations of them make no sense.
- You add a status value, an event, a timer or an admin button that changes a status.
- Two requests can act on the same record at the same moment.

## Don't use it when

- It's a two-way switch, such as email or text messages. Use a field.
- It's a sequence of steps inside one request. Write a function. The thing that it creates may have a lifecycle.
- Every change is allowed whenever it comes, as with an address. Save the record.
- It's a job that runs its steps in order and waits for nothing. A small status for monitoring is enough.

## What it looks like in code

A flat machine is one table of states and events. A statechart adds groups of states that share transitions, regions that move independently, and history, which remembers where a group was.

**Take the lightest form that the machine allows:**

| The machine | Build it as | Because |
| --- | --- | --- |
| Flat, short and stable | Conditions in one function | You can read it in one sitting. It gets hard to check as it grows, because the table exists only in the reader's head |
| Flat, and it changes or has to be compared with the design | A table as data, and a small function that applies it | A check finds the gaps, and you can compare it with the design line by line |
| Flat, with a lot of behavior in each state | The State pattern: one object for each state | The behavior sits with its state. If a state only decides which state comes next, the classes scatter a small table over many places |
| With groups, regions or history, and changing often | An engine that runs the model, or a table interpreter that knows groups | These rules are hard to write by hand correctly every time. You take on the engine's own rules, so test its edge cases |

**From the design to the code:**

| In the design | In the code |
| --- | --- |
| State | One stored value. The database allows only the known names |
| Guard | A named function that only reads. You can test it alone |
| Change | The new state and one event record, saved in one transaction |
| Repeat | Success for the caller, and nothing is saved |
| Refusal | A specific exception with the reason. A log line when a timer or another system sent the event |
| Entry and exit actions | In the function that applies a change, never in a constructor or a loader |
| Group | One named set of states, used everywhere |
| Region | Its own column or table, in the part that owns it |
| History | A stored field, if it has to survive a restart |
| Timer | A job that looks for what's due and sends it as an event |

**A table as data.** This module is called `parcel`. A parcel waits in a pickup locker until the customer collects it, or the deadline passes and the courier takes it back.

```python
from typing import Callable, NamedTuple, Optional, Union

class Refused(Exception):
    """The event isn't allowed now. The message says why."""

class Parcel(NamedTuple):
    state: str
    revision: int  # goes up only when the deadline moves
    extended: bool

def not_extended_yet(parcel: Parcel, sent_for: Optional[int]) -> bool:
    return not parcel.extended

def timer_is_current(parcel: Parcel, sent_for: Optional[int]) -> bool:
    return sent_for == parcel.revision

class Change(NamedTuple):
    target: str
    guard: Optional[Callable[[Parcel, Optional[int]], bool]] = None
    otherwise: str = ""

REPEAT, LATE, TAKEN, GONE = "repeat", "the deadline has passed", "it was collected", "it went back"
EVENTS = ("collect", "extend", "deadline_passed", "take_back")
ROWS: dict[str, tuple[Union[Change, str], ...]] = {
    "waiting": (Change("collected"), Change("waiting", not_extended_yet, "it was extended before"),
                Change("expired", timer_is_current, "the deadline moved"), "the customer has time"),
    "expired": (LATE, LATE, REPEAT, Change("returned")),
    "collected": (REPEAT, TAKEN, TAKEN, TAKEN),
    "returned": (GONE, GONE, GONE, REPEAT)}

def decide(parcel: Parcel, event: str, sent_for: Optional[int] = None) -> Optional[str]:
    """Return the next state, or None for a repeat. It reads, and it changes nothing."""
    cell = ROWS[parcel.state][EVENTS.index(event)]
    if isinstance(cell, Change):
        if cell.guard is not None and not cell.guard(parcel, sent_for):
            raise Refused(cell.otherwise)
        return cell.target
    if cell == REPEAT:
        return None
    raise Refused(cell)
```

- Every state is a row, and every event is a cell in it, just like the table in the design. A row that's too short is a pair that nobody decided.
- An extension lands in `waiting` again, and still it's a change. So it returns "waiting", and a repeat returns None.
- The timer carries the revision that it was set for. An old timer is refused.
- The code that answers a person shows them the message of `Refused`. The code that sends timer events logs it.
- Keep the table in one place. When two agents change it, the conflict shows up there. Rules that are spread through the code conflict in silence.

**The write that keeps requests in order.** This one is in a module called `saving`.

```python
from sqlite3 import Connection

def save_change(db: Connection, parcel_id: int, seen_version: int, target: str, record: str) -> bool:
    """Save the new state and its event record together. False means that the parcel has changed."""
    with db:
        updated = db.execute(
            "UPDATE parcel SET state = ?, version = version + 1 WHERE id = ? AND version = ?",
            (target, parcel_id, seen_version)).rowcount
        if updated == 0:
            return False
        db.execute("INSERT INTO event_record (parcel_id, name, version) VALUES (?, ?, ?)",
                   (parcel_id, record, seen_version + 1))
    return True
```

- `with db` is one transaction. Both writes happen, or neither does.
- After False, read again and decide again. Don't just repeat the write, because the answer may be different now.
- An extension also has to write the new deadline and raise the revision, in the same update.
- The version and the revision are two numbers. The version goes up with every change, and protects the write. The revision goes up only when the thing that a reply or a timer answers has changed. If you check replies against the version, you refuse good ones.

## Rules

The words: the subject is the one kind of thing that the machine describes. An event is something that happens to it. A transition is what an event does in a state. A guard is a condition that has to be true for a transition. Entry and exit actions are work that's done whenever a state is entered or left. A terminal state is an end that nothing leads out of.

1. **Only transitions change the state.**
   - Why: the table is worth nothing when a script or a button can go around it.
   - What breaks: a "restore" button writes the old status back. Nobody decided who may press it, or what happens to a box that already holds something else.
   - So: one function writes the state, and everything else calls it.
2. **Every pair of a state and an event is decided: a change, a repeat or a refusal.** A change moves the state or the data, and saves one event record. A repeat asks for what is already true: nothing changes, and nobody sees an error. A refusal changes nothing and says why. Timers and messages from other systems are events too. Nobody waits for their answer, so their refusals go to a log.
   - Why: a pair that nobody decided gets decided by whatever the code happens to do.
   - What breaks: a second tap on a link shows an error, or a late timer disappears without a trace.
3. **Every state has a written meaning, including what it doesn't mean.**
   - Why: other code acts on the name.
   - What breaks: someone reads `sent` as "arrived", and nobody follows up. Or the code needs a second field to find out what the state means.
4. **Guards only read, and for one event in one state at most one of them is true.**
   - Why: a guard can be tried without its transition being taken. And when two are true, the order of the `if` statements decides.
   - What breaks: a guard that also reserves something keeps it reserved after a refusal.
5. **A terminal state stays terminal until the design changes.**
   - Why: others have acted on the end. The money went back, or the box was given away.
   - What breaks: an old link brings something back that's over.
   - So: give terminal states a full row, so that a late event gets an answer.
6. **The events of one subject are processed one at a time, each to its end.**
   - Why: two requests can read the same state, decide on their own, and both write.
   - What breaks: one parcel is both collected and returned.
   - So: write only if the version is still the one that you read.
7. **Both orders of two competing events have an outcome that the owner accepts.**
   - Why: nobody controls which one arrives first.
   - What breaks: a "yes" to the old date confirms the new date.
   - So: every reply, link and timer carries the revision that it was sent for, and a guard checks it.
8. **A rule that spans many subjects is enforced across them. A guard may only check it early.**
   - Why: a guard sees one subject, so two guards can both say yes at the same moment.
   - What breaks: two parcels get the same box.
   - So: use a database constraint, or a lock that's taken inside the same transaction. Keep the guard for the friendly message.
9. **Entry and exit actions run on transitions, never on loading.**
   - Why: loading puts a subject back in its state. It doesn't enter the state.
   - What breaks: every restart starts the timers and sends the notices again.
   - But: creating many things at once isn't loading. Each one goes through the first transition, so there the actions do run.
10. **An unknown outcome is a state of its own. Asking settles it, not guessing.**
    - Why: after a crash between the request and the answer, two histories fit. Either the other system never got it, or it did the work and the answer was lost.
    - What breaks: if you always send again, it happens twice. If you never do, it may not happen at all.
    - So: use one key for all the attempts. Ask the other system what it knows about that key. If it did the work or failed, move on to that state. If it knows nothing, send again with the same key.
11. **The order of events, the clock and the fate of a late event are written down.**
    - Why: tools order waiting events differently, and a limit means nothing without a clock.
    - What breaks: the tests pass, and production behaves differently.
    - So: pass the time in as a value, taken from the clock that the design names.
12. **The table and the code say the same, and a check shows it.**
    - Why: tests that are made from the table don't notice a write that goes around it, because the table didn't change.
    - What breaks: an admin button revives a canceled order, and every test stays green.
    - So: you need both. Test every cell, and let a check find every write to the state.

These three apply only to a statechart:

13. **A change that has to start a group over leaves the group and enters it again.**
    - Why: the group's exit and entry actions stop the old timer and start the new one.
    - What breaks: the deadline moved, and the old timer still fires. Or an old confirmation counts for a date that nobody confirmed.
    - So: run the exit actions from the inside out, then the change, then the entry actions from the outside in. Then the entry action already sees the new date.
14. **Each region has its own table and its own data.** An event that isn't one of a region's own leaves that region where it is.
    - Why: when two regions write the same field, the last one wins, and the order of the code decides which one that is.
    - What breaks: the same events give another result after someone moves a line.
    - So: when you need a combined value, work it out from both.
15. **History restores a position, not its validity.**
    - Why: the facts can change during the interruption.
    - What breaks: a customer comes back to the last step of a form, and the item that they chose is gone.
    - So: check again on the way in, and again in the guard of the final step. In the end, the constraint decides.

## Steps

**Plan**
1. Take the version of the table that the design entry names. List the cells that your piece adds or changes. A new state needs a cell for every event. A new event needs a cell in every state, the terminal ones too.
2. If a cell is empty, or a guard isn't decided, stop and ask the architect. If you fill it in by guessing, you make a business decision that isn't yours.
3. List every place that writes the state today, with admin tools, scripts and imports. Say how each one will go through the machine.
4. Say how you'll build it, what keeps the events of one subject in order, and which clock you read.
5. Name the constraint or the lock behind every rule that spans subjects.
6. Say what happens to what's stored. Is every stored state still valid? Do the new rules apply to old things? What does a timer do that was started under the old rules?

**Build**
1. Write the table as data, or keep the conditions in one function.
2. Make every guard a named function, and pass in what it reads.
3. Write the one function that applies a change: read, decide, save the state and its event record together, only if nothing has changed.
4. Put the entry and exit actions there too.
5. Let a job find what's due and send it as an event, with the revision that it was set for.
6. Check the state again right before you hand something to another system. What's handed over can't be called back.

**Hand over**
- Show the difference between the old table and the new one: the cells that were added, changed and removed, and that no pair is undecided.
- Tell the design engineer which code writes the state, where each region is stored, what loading does, and what stops each timer.
- Name every race that's left, and where the design accepts it.

## Tests that prove it

| Prove that | Test |
| --- | --- |
| Every pair is decided | Every state has an outcome for every event. The build fails when a cell is missing |
| Every cell does what the design says | Put the subject in the state, send the event, and check the new state and the saved record. A repeat saves nothing and shows no error. A refusal changes nothing and gives the reason |
| Guards hold at their limits | Try just before, at and just after each limit, for each kind of caller |
| Guards don't overlap | Try combinations of what they read. At most one may be true |
| The shape is right | Every state can be reached, and no terminal row holds a change. This assumes that every guard can be true, so test that too |
| Races end well | Both orders of every pair that can cross |
| Writes stay in order | Read twice, then write twice. The second write changes nothing. Deciding again gives the answer for the new state |
| Loading starts nothing | Load a stored subject. No timer starts, and no message goes out |
| Nothing goes around the machine | A check finds every write to the state, and allows only the one function |
| A rule across subjects holds | Two requests at the same moment, against the real database |
| A lost answer is handled | Stop between handing over and the answer. After the restart, the code asks before it sends again |
| A group changes nothing by itself | Write out every shared transition for each state in the group, and compare the result with the flat table |
| Regions and groups hold together | Go through every combination that can be reached, try every event in each, and check the rule on every step. Keep the shortest history that breaks it as a test |

A search that stops at a certain depth proves only that no break is shorter than that. And a check of the table says nothing about the code, so you need the tests of the cells as well.

```python
from parcel import EVENTS, ROWS, Change

def test_every_pair_is_decided() -> None:
    assert all(len(row) == len(EVENTS) for row in ROWS.values())

def test_every_state_can_be_reached() -> None:
    seen, todo = {"waiting"}, ["waiting"]
    while todo:
        for cell in ROWS[todo.pop()]:
            if isinstance(cell, Change) and cell.target not in seen:
                seen.add(cell.target)
                todo.append(cell.target)
    assert seen == set(ROWS)
```

Both orders of one race:

```python
import pytest
from parcel import Parcel, Refused, decide

def test_extension_first_then_the_old_timer() -> None:
    assert decide(Parcel("waiting", 1, False), "extend") == "waiting"
    with pytest.raises(Refused, match="the deadline moved"):
        decide(Parcel("waiting", 2, True), "deadline_passed", sent_for=1)

def test_timer_first_then_the_extension() -> None:
    assert decide(Parcel("waiting", 1, False), "deadline_passed", sent_for=1) == "expired"
    with pytest.raises(Refused, match="the deadline has passed"):
        decide(Parcel("expired", 1, False), "extend")
```

## What a break looks like

| In the code or the data | What's wrong |
| --- | --- |
| Several yes-or-no columns or dates on one record, and rows that make no sense | There's no single state |
| The status is written in more than one place | Rule 1 |
| A handler does nothing in some states, and says nothing | Rule 2 |
| Code reads the state and a second field to find out what the state means | Rule 3 |
| A condition calls a service, writes or sends. Or the result changes when two `if` statements swap places | Rule 4 |
| One subject has two endings | Rule 5 or 6 |
| A message goes out about something that was canceled | A timer outlived its state |
| Two subjects share what only one may have | Rule 8 |
| Messages or timers double after a restart | Rule 9 |
| After a lost answer, the code always sends again, or never does | Rule 10 |
| Something was moved, and still has its old timer or its old confirmation | Rule 13 |
| The last writer wins on a field that two regions share | Rule 14 |
| The same set of states is tested in many places, or the same cancel code sits in several branches | A group without a name. Name it once |

When you find a lifecycle that nobody designed, don't add one more check to it. List every place that writes the status and every condition that reads it. Give the list to the architect, with each case where the code is silent.

## When to push back

Bring a history: the state at the start, the events in order, and the wrong result. The architect can check it, and so can the owner.

- **One order gives a wrong result.** Show both orders, and the guard that would make both right.
- **Two states answer every event the same way.** They're one state, and the difference is data.
- **One state has two futures.** Show two histories in the same state that need different answers.
- **Only a guard keeps a rule across subjects.** Show two subjects whose guards are both true at once.
- **A region outlives its subject.** Show the history in which the subject has ended and the region still has work to do. It needs a machine of its own.
- **A state claims more than the system knows.** Show what the system really receives.
- **An old state gets a new meaning.** List the guards, reports and tests that rely on the old one.
- **The machinery is heavier than the table.** A flat table without repeated rows needs no groups, no engine, and no class for each state.
- **Nothing depends on the past.** If every request gets the same answer whatever happened before, a field or a function is enough.

An empty cell is a question, not a pushback. That cell waits until the owner has answered.

## Watch for

- **Stopping a timer can fail.** An event that's already on its way can't be recalled. That's why the terminal states need a cell for it. A small race stays, even after the last check. The design has to say that it's accepted.
- **An error halfway doesn't undo the actions that already ran.** Keep a change and its records in one transaction.
- **An entry action can't change the state by itself.** If a check on the way in fails, let it raise an event that names the reason, and handle that event before anything new from outside. Then the reason shows in the logs and the tests.
- **A transition without an event, whose guard stays true, fires forever.** So do events that keep raising each other. No other event gets a turn. Every such step has to change something that ends it.
- **The State pattern gives you none of these rules.** You still have to write the order of events, the priority between inner and outer states, history and regions.
- **An inner state answers before its group.** Keep a rule in one of the two, never half in each.
- **A transition straight into an inner state skips the group's default,** with any action on it.
- **Engines and notations differ.** SCXML's `internal` transition, from a group to one of its own states, is what UML calls local. When a result depends on such an edge, test the engine that you use.

## Done when

- The table in the code has the same cells as the one in the design.
- Every cell has a test. Every guard has tests at its limits. Every race has a test for both orders.
- One function writes the state, and the build fails when anything else does.
- A write with an old version changes nothing, and the code decides again.
- Loading a stored subject starts nothing.
- No cell and no guard was made up.
- The design engineer has what the context docs need.

## Then open

- `cache/objects/state.md` when each state has a lot of behavior of its own.
- `cache/failure/transactional_outbox.md` when other parts react to the saved event records.
- `cache/failure/idempotency_keys.md` for repeats, and for lost answers from another system.
- `subjects/rules_that_must_never_break.md` for a rule that spans many subjects.
- `subjects/work_in_the_background.md` for the job behind a timer.
- `subjects/changing_what_exists.md` when stored things have to move to new states.
- `cache/storage/event_sourcing.md` when the events themselves are what you store.
- `cache/risk/formal_specification.md` when there are too many orders to test by hand.
