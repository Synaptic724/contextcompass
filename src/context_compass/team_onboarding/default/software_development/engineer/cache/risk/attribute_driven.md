# Attribute-driven design: coding version

Purpose
- Build a part so that the goals behind its structure really hold, and push back with the goal that fails.

Use it when
- The design ticket says attribute-driven design (ADD), or the design entry of your part names goals with measures and ranks.
- You want to add a mechanism that the design doesn't name, such as a cache, a queue, a retry, a lock or another service.
- A test or a measurement shows that the design can't reach a goal.
- You find a mechanism in the code, and nobody can say what it is for.

## Don't use it when

- The choice stays inside your part and touches no goal. Decide it yourself, and let your tests guide you.
- The change alters no goal and breaks no recorded decision. Build it.

Often, simpler code will do. The measure decides how much you build:

- There is no goal behind it: no cache, no queue, no extra layer, and no interface with a single implementation.
- A restart brings the service back inside the limit: no second process.
- The busiest minute uses a few percent of the capacity: nothing to speed up.
- A goal can be important and still carry little risk. One scheduled job or one query may be all it needs.

## What it looks like in code

The code looks ordinary. The difference is that each mechanism sits where a goal needs it, and you can follow it back to that goal.

A **goal** here is anything that shaped the structure. The method says "driver": a measured quality goal, a main use, a constraint, or a concern such as logging. A quality goal comes as a **scenario**: who does what, under which conditions, what has to happen, and how that is measured. In a rank such as (H, M), the first letter is the importance, from the owner. The second is the technical risk, from the architect. The top goals are (H, H), (H, M) and (M, H). The architect keeps a board on which each goal is open, partly met or met.

| The goal says | What you find in the code | Where it sits |
| --- | --- | --- |
| A rule holds, even when two requests come at once | The data store refuses the second one. The caller gets a normal answer with a reason | At the write |
| Some data is protected, and every access is recorded | One operation that returns it. It checks, records the attempt, and only then refuses or answers | In the part that owns the data |
| The main use goes on when an outside system stops | The work is saved with the change. A background process sends it later, with a time limit, retries with growing waits, and a second way | Off the main path |
| Someone hears about a failure in time | An alert on work that is due and not done | Next to that work |
| The service is back within some minutes | A health check, an automatic restart, and a standby for what can't restart in time | Around the process and the store |
| A new kind is added without new code | The kinds, and what they need, are data | In the part that owns the kinds |
| A release loses no work, and can be undone | Database changes that the release before it can still work with | In every migration |
| Parts can change separately | Other parts import only the public interface | At every import, checked in the build |

In this example, a parcel service runs pickup lockers. One operation serves two goals.

```python
import sqlite3
from dataclasses import dataclass
from typing import Union

SCHEMA = """
CREATE TABLE placement (compartment TEXT PRIMARY KEY, parcel TEXT NOT NULL);
CREATE TABLE notice (parcel TEXT NOT NULL, handed_over INTEGER NOT NULL DEFAULT 0);
"""


@dataclass(frozen=True)
class Placed:
    compartment: str


@dataclass(frozen=True)
class Refused:
    reason: str


def looks_free(store: sqlite3.Connection, compartment: str) -> bool:
    """A hint for the screen. It can be wrong by the time anyone writes."""
    query = "SELECT 1 FROM placement WHERE compartment = ?"
    return store.execute(query, (compartment,)).fetchone() is None


def place(store: sqlite3.Connection, compartment: str, parcel: str) -> Union[Placed, Refused]:
    """Give a compartment to a parcel.

    Goal "one parcel per compartment": the table refuses a second one, for every writer.
    Goal "recipients are told": the notice is saved with the placement. A worker sends it.
    """
    try:
        with store:
            store.execute("INSERT INTO placement VALUES (?, ?)", (compartment, parcel))
            store.execute("INSERT INTO notice (parcel) VALUES (?)", (parcel,))
    except sqlite3.IntegrityError:
        return Refused("compartment taken")
    return Placed(compartment)
```

- A row means "taken". Collecting a parcel deletes it.
- `looks_free` can be out of date. That does no harm, because the write still refuses.
- With these arguments, only the key can refuse. When a table has more rules, find out which one refused before you answer "compartment taken".
- Both rows are saved together, or neither is. So there is no placement without a notice, and no notice for a refused placement.
- `place` never calls the text provider. When the provider stops, placing goes on.

## Rules

These rules have the same words in the architect's version. When you disagree, argue about them. "What breaks" is what you will see in the code.

1. **Every choice of structure names the goal it serves.** The goal can be any driver: a measured quality goal, a main use, a constraint, or a concern such as deployment. The rule is for choices that reach beyond one part and matter to a driver. Inside one part, the developer chooses freely. *Why:* without the goal, nobody can tell whether the thing can go, or whether something simpler would do.
   - What breaks: a message broker that nobody dares to remove.
2. **Goals first, then the parts that they touch, then the mechanism.** A technology comes first only when it is a real constraint: someone else set it, and the team can't change it. *Why:* a mechanism that is named first wins before anything is compared.
   - What breaks: you build the tool that you know, and nobody checked whether it reaches the measure.
3. **A quality goal has a measure that can fail.** A promise about every case needs a limit for every case, not an average. *Why:* "fast" can't fail, so nobody can say whether a release met it. An average hides the one case that broke the promise.
   - What breaks: nineteen answers in 0.3 seconds and one in 8 seconds average less than 0.7 seconds. The promise was 2 seconds, and the test is green.
4. **A rule that must always hold is enforced in the one place that every writer passes.** This matters as soon as two requests or two writers can touch the same data. *Why:* what a caller read a moment ago can already be wrong, and the next writer can forget the check.
   - What breaks: the check sits in one screen, and the nightly import skips it.
5. **Each kind of protected data has one way in, with the check and the record inside it.** This matters when access has to be limited or logged. Refused reads are recorded too. *Why:* a second way in skips both the check and the record.
   - What breaks: a new report reads the table directly, and the log knows nothing about it.
6. **A pattern counts only when it is filled in: how many, where, with which jobs, and what watches it.** *Why:* the name leaves those choices open, and everyone fills them in differently.
   - What breaks: layers that get bypassed, and servers that aren't set up the way the design says.
7. **Every failure that a goal depends on has a planned answer: what still works, who is told, and how soon.** *Why:* otherwise the failure stays silent until someone misses the result.
   - What breaks: the background worker stops, and customers find out first. A count of provider errors doesn't show what people are missing.
8. **An operation is repeated only when a repeat does no harm.** When another system acts on each request, every try carries the same request key, and someone has checked that the other side honors it. *Why:* a lost reply looks just like a failed request.
   - What breaks: a customer is charged twice. When you can't know what happened, save the item as pending, and let a scheduled job ask the other system.
9. **"Met" on the board isn't "proven".** Each top goal names a check that runs on the real technology. *Why:* a calculation or a prototype shows the logic. It doesn't show how the real database or the real provider behaves.
   - What breaks: the rule holds in memory, and fails in production under load.
10. **A new goal must not quietly weaken an old one.** When a change touches a part, the old scenarios of that part run again, with the new states in them. *Why:* an old test can still pass while the old rule ignores the new case.
    - What breaks: a "reserved" compartment that the one-parcel rule doesn't count.
11. **A measure changes only in the open, with its owner.** *Why:* a measure that is lowered quietly turns a failure into a pass.
    - What breaks: the limit in a test goes from 5 to 15 minutes in the same commit as the code.
12. **When a check of a design decision fails, the code gets fixed or the design gets changed. Never only the check.** *Why:* otherwise code and design drift apart while the build stays green.
    - What breaks: the import check gets one more exception with every release.
13. **A pushback names the goal that fails, or something simpler that serves the same goals, and shows it.** *Why:* the structure was chosen for its goals, so they decide whether it stands.
    - What breaks: an argument about taste that nobody can settle.

## Steps

**Plan**

1. Read the design entry, what its line "Details" names, and the design ticket. List the goals that your part carries, with their measures, conditions and ranks.
2. Write one row for each goal, and name the check before there is code:

   | Goal | Mechanism, and where | Check |
   | --- | --- | --- |
   | One parcel per compartment (H, H) | The table refuses a second one. `place` turns that into an answer | Simultaneous requests against the real database |
   | Recipients are told (H, M) | The notice is saved in `place`. A worker sends it, falls back to email, then to the call list | A provider that refuses, one that never answers, and one whose reply gets lost |

3. Read the table both ways. A goal without a mechanism is a gap. A mechanism without a goal has to go, or the design is missing a goal. Ask the architect which it is.
4. List every writer and every reader of the data under a rule: screens, background jobs, imports and scripts.
5. List the old scenarios that share the part. They run again.
6. Say which checks need the real technology, and which can use a stand-in.
7. Mark every choice that reaches beyond your part: a new state, a new way to write, a new call to another system. The architect sees those before you build.
8. The design covers the main uses. For the others, propose the operations yourself, in the pattern that the main uses set.

**Build**

1. Start with the highest-ranked goal. Write its check first. See it fail for the right reason, then build the mechanism.
2. Put the mechanism where the design says, with the numbers from the design.
3. Name the goal in the docstring of the mechanism and in the name of its test. A time limit, an alert or a constraint should lead back to its reason.
4. Build the inside of the part in small, tested steps. The inside is yours.
5. Turn decisions that someone could break by accident into checks that run with every build. Good candidates: which part may import what, that the constraint still exists, and that every protected read goes through the one way in.
6. When you change an interface that others use, go in three moves. Accept the old form and the new one. Move the callers. Drop the old form.
7. When a goal can't be met, stop and push back. Don't touch the measure.

**Hand over**

1. For each goal: the check, the result, the conditions, and what is still unproven.
2. For each mechanism: its goal and its place. The design engineer updates the context docs from this.
3. Every number that differs from the design, with the reason. Also every guess in the design that you can now replace with a measurement.
4. Every new issue, with what would close it.

## Tests that prove it

| The goal is about | What proves it | What looks like proof, and isn't |
| --- | --- | --- |
| Two requests at once | Every caller looks first, then every caller writes. Count what was saved. Then send simultaneous requests to the real database, through the real interface | One request after the other |
| Every writer | Write past your own interface on purpose. The store refuses | A test of the check in one screen |
| Coming back after a failure | Stop the process or the store while it is in use. Hold the worst recovery against the limit, and look for lost work | The average recovery |
| An outside system that stops | Let it refuse, let it hang, and lose its reply. Then account for every item that was due: sent, sent another way, or on someone's list | A stand-in that only returns errors |
| Protected data | One test for each way to the data, with an allowed role and a refused one. Both leave a record | A test of the list of roles |
| Load and time limits | Compare the estimated peak with the capacity. Then measure at the first real peak | Quick unit tests |
| An old goal, after a change | The old scenario, with the new state taking part in it | The old tests, unchanged |
| A new kind without new code | Add one as data, and run a main use with it | A settings file that nobody has added to |

An attempt with no record is unknown. Never count it as a pass.

The first test makes both callers look before either one writes. The second goes around the interface.

```python
from pathlib import Path


def test_one_parcel_per_compartment_when_two_couriers_ask_at_once(tmp_path: Path) -> None:
    first = sqlite3.connect(tmp_path / "lockers.db")
    second = sqlite3.connect(tmp_path / "lockers.db")
    first.executescript(SCHEMA)
    assert looks_free(first, "B7") and looks_free(second, "B7")
    assert place(first, "B7", "parcel 1") == Placed("B7")
    assert place(second, "B7", "parcel 2") == Refused("compartment taken")
    assert second.execute("SELECT parcel FROM notice").fetchall() == [("parcel 1",)]
    first.close()
    second.close()
```

```python
import pytest


def test_one_parcel_per_compartment_for_a_writer_that_skips_place() -> None:
    store = sqlite3.connect(":memory:")
    store.executescript(SCHEMA)
    place(store, "B7", "parcel 1")
    with pytest.raises(sqlite3.IntegrityError):
        store.execute("INSERT INTO placement VALUES ('B7', 'parcel 2')")
```

These show the logic. When they build their tables with your real migrations, they also fail on the day that a migration drops the rule. They don't show what the production database does with real simultaneous requests. That needs its own check in the build.

## What a break looks like

| In the code | What it means |
| --- | --- |
| A broker, a cache or an extra service, and no goal that needed it | Someone started from a technology |
| An interface with one implementation, and no goal for it | Built for a need that never came |
| The rule is checked in one caller, and other writers skip it | The rule sits where it was convenient |
| Each part handles errors and logs in its own way | Nobody wrote that need down |
| Imports that reach into the inside of another part | The reason for the boundary got lost |
| A goal with no test, no alert and no measurement | The first proof will come from production |
| Only averages on the dashboard | Nobody sees the case that broke the promise |
| A new state that an old rule ignores | A new goal weakened an old one |
| A call to an outside system on a path that the design keeps clear | The next outage stops the main use |
| A pattern whose numbers differ from the design | It was never filled in, or someone changed it quietly |

## When to push back

- The mechanism misses the measure, under the conditions in the scenario.
- It reaches its own goal and breaks another one. Name both.
- The design rests on a wrong assumption: a load, a failure rate, a recovery time, or how an outside system behaves.
- A goal can't be checked. It is an adjective, it has no conditions, or it uses an average for a promise about every case.
- A goal has no mechanism, or a mechanism has no goal.
- Something simpler reaches the same measure. Show it for every goal that the current mechanism serves.

Write it so that the architect can check it:

```text
Goal that fails    Recipients are told (H, M). When the text provider stops, every recipient gets
                   an email or is on the call list within 15 minutes.
The design says    The worker sends one notice at a time. It waits up to 30 seconds for the
                   provider, then sends an email.
What I saw         The provider took requests and never answered. With 400 notices waiting, the
                   last email went out after more than 3 hours.
Conditions         Morning peak, one worker, a stand-in provider that never answers.
What would do it   After five time limits in a row, send everything that waits by email. In the same
                   test, the last one went out after 9 minutes.
What it costs      If the provider comes back early, some recipients get an email where a text
                   would have worked. I found no goal against that.
```

- Liking another technology or pattern better isn't a reason. If nothing on the list above is true, build it as designed.
- If you expect a failure but can't show it yet, name the goal and the cheapest check that would show it. Ask to run that first.
- If you and the architect still disagree after trying it out, the owner decides.

## Watch for

- **A goal that you made up.** If you have to invent a goal to justify a mechanism, leave the mechanism out, or ask.
- **The tool that you know best.** You will reach for it first. Ask what the measure needs.
- **A check that every new operation has to remember,** such as a decorator. Someone will add a read without it. Pair it with a build check that finds such a read, and with one test for each way to the data.
- **A message that lives only in memory.** If the process stops at the wrong moment, it is gone. Save it with the change that caused it.
- **User sessions in the memory of one process.** They break on the day that a second process is added.
- **The access log.** It is protected data too.
- **A mechanism that nobody can explain.** Don't remove it on your own. Ask which goal it serves.
- **An estimate that turned into a fact.** Keep the assumption next to the number.
- **A choice that only looks local.** A buffer or a new state can touch a time limit, or lose data. Then it isn't yours alone.

## Done when

- Every mechanism that you added names its goal, in the code and on the design ticket.
- Every goal of the part has a check that ran under the conditions of its scenario. What only ran on a stand-in is listed as unproven.
- The old scenarios that share the part ran again, with the new states in them.
- Every writer and every reader of the data under a rule is accounted for.
- The numbers in the code are the numbers in the design, or the difference is on the ticket.
- No measure and no check got weaker on the way.

## Then open

- `cache/construction/test_driven.md`: the inside of the part.
- `subjects/rules_that_must_never_break.md`: a rule that two requests can break.
- `subjects/goals_that_can_be_checked.md`: a goal has no measure yet.
- `cache/failure/timeouts.md`, `cache/failure/retries.md` and `cache/failure/idempotency_keys.md`: a goal depends on an outside system.
- `cache/failure/transactional_outbox.md`: work has to follow a saved change.
- `subjects/security.md`: the part holds protected data.
- `cache/judging/conformance.md`: you turn design decisions into build checks.
- `cache/risk/risk_driven.md`: one open fact decides whether the design can work.
