# Agent-oriented design: coding version

Purpose
- Build participants that choose, commit and recover, so that nothing happens twice and nobody gets a wrong answer about it.

Use it when
- The design entry or the design ticket names agent-oriented design, Tropos, Gaia, Prometheus, BDI or Contract Net.
- You build something that waits for a party that can refuse, answer late or never answer.
- You build the holder of a case, an award or an inquiry.
- A language model picks an action, and your code carries it out.

## Don't use it when

- The step has no choice in it. Write a function.
- One policy decides everything. Write a state machine and save its state. It can still ask several providers at once and handle a refusal.
- You were about to add an agent framework. The design doesn't call for one. An event handler can carry out a plan, and a saved row can hold an intention.
- The design names roles and says nothing about processes. Then don't add processes. Several roles can live in one application. They can share a class when their data, their duties and their rights are the same.

## What it looks like in code

| In the design | In the code |
| --- | --- |
| Role | A module with its own saved records, and only the rights in its role schema |
| Authority for a fact | One operation that checks, changes and records in one transaction |
| Case and holder | A row with the holder and a version. Each update names both |
| Protocol | Typed messages with the key, the exact terms and the version of the policy |
| Local plan | A handler: one trigger, a check of the condition, one action, one saved result |
| Belief | A saved claim, with who said it, what it's about, when it took effect and when it was seen |
| Intention | Saved fields: the current plan, the holder, and what reopens the plan |
| Award | A row with the key, the party, the terms, the cutoff and the outcome |
| Safety (what must never happen) | A guard inside the write. A check in the agent alone is no guard |
| Liveness (what has to happen in the end) | A saved timer, and a named next holder for when it runs out |

The samples come from a parcel service. A coordinator asks couriers who can bring a parcel this evening, and awards the trip to one of them. The handout desk is the authority for one fact: who has the parcel.

The award carries the key and everything that a repeat has to match:

```python
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Award:
    key: str
    parcel: str
    courier: str
    cutoff: datetime

    def terms(self) -> str:
        """Everything that a repeat has to match."""
        return f"{self.parcel}/{self.courier}/{self.cutoff.isoformat()}"
```

The desk has two tables. `parcel` has an id and a courier. `award` has a key, a parcel, the terms and the outcome. The order inside the transaction is what matters here:

```python
import sqlite3
from datetime import datetime
from typing import Callable, Optional


def hand_out(db: sqlite3.Connection, clock: Callable[[], datetime], award: Award) -> str:
    """Hand the parcel over once, or return what was decided before."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        outcome = recorded(db, award)
        if outcome != "live":
            return outcome or "not registered"
        if clock() >= award.cutoff:
            return settle(db, award, "expired")
        change = "UPDATE parcel SET courier = ? WHERE id = ? AND courier IS NULL"
        changed = db.execute(change, (award.courier, award.parcel)).rowcount
        return settle(db, award, "handed out" if changed == 1 else "refused")


def close(db: sqlite3.Connection, award: Award) -> str:
    """Return the recorded result, or bar this award for good, even if the desk has never seen it."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        outcome = recorded(db, award) or "live"
        return settle(db, award, "closed") if outcome == "live" else outcome


def recorded(db: sqlite3.Connection, award: Award) -> Optional[str]:
    """Return what this key has on record. Other terms under the same key are a conflict."""
    row = db.execute("SELECT terms, outcome FROM award WHERE key = ?", (award.key,)).fetchone()
    if row is None:
        return None
    return row[1] if row[0] == award.terms() else "key conflict"


def settle(db: sqlite3.Connection, award: Award, outcome: str) -> str:
    """Save the result in the same transaction as the change."""
    save = "INSERT INTO award VALUES (?, ?, ?, ?) ON CONFLICT (key) DO UPDATE SET outcome = excluded.outcome"
    db.execute(save, (award.key, award.parcel, award.terms(), outcome))
    return outcome
```

- The caller's right to ask is checked before this code runs.
- `BEGIN IMMEDIATE` takes the write lock before the first read. On another store, take a lock there too. A transaction alone can still decide on an old read.
- The recorded result comes before the cutoff.
- The clock is the desk's own, and the code reads it inside the transaction.
- Results stay as long as a repeat or a question can still come. After a cleanup, a repeat counts as a new request.
- **`close` turns silence into an answer.** A lookup settles the case only when it finds a final result. "Live" or "nothing found" says what was visible at that moment, and the delayed request can arrive a second later. After `close`, that request fails.
- `close` also ends an award that was going well. So look first. Close when you need the task back for somebody else.

Registering makes an award the only one. A unique index allows each parcel only one award with the outcome "live" or "handed out":

```python
import sqlite3


def register(db: sqlite3.Connection, award: Award) -> str:
    """Make this the one live award for its parcel, or say why not."""
    values = (award.key, award.parcel, award.terms())
    try:
        with db:
            db.execute("INSERT INTO award VALUES (?, ?, ?, 'live')", values)
    except sqlite3.IntegrityError:
        return recorded(db, award) or "the parcel has another award"
    return "live"
```

A case moves on only for its holder:

```python
import sqlite3


def move_on(db: sqlite3.Connection, case_id: str, holder: str, version: int, state: str) -> bool:
    """Move the case on, unless it has a new holder or has moved already."""
    with db:
        moved = db.execute(
            "UPDATE redelivery SET state = ?, version = version + 1"
            " WHERE id = ? AND holder = ? AND version = ?",
            (state, case_id, holder, version),
        )
    return moved.rowcount == 1
```

`False` means that somebody else has the case, or has moved it. Read it again, and don't force it. A handover is the same update with a new holder. The successor makes it when it accepts.

A handler asks three things before it believes a message. `sender` is the identity that the channel has checked, not a field in the message:

```python
FINAL = frozenset({"handed out", "expired", "refused", "closed"})


def settles(open_award: Award, sender: str, about: Award, outcome: str) -> bool:
    """Only the desk's final answer about this exact award settles the case."""
    return sender == "handout desk" and about == open_award and outcome in FINAL
```

The local plans of the coordinator. This table is also a small BDI agent: events, the plans that fit, and what stays:

| Event | Do | Keep |
| --- | --- | --- |
| A proposal arrives | Check that the party qualifies and that its times fit. If the rule is "the first that is good enough", award it now | The other proposals give no rights |
| An award is chosen | Save the key and the terms. Register the award. Then send it | No other award for this task |
| The program restarts, and a request has no answer | Ask with the same key. Send it again only to an authority that recognizes the key | The key and the terms |
| Reply deadline | Ask with the same key. Show "unresolved" | The goal, and the block on another award |
| The offer expires | Give up new attempts | The question about the old attempt |
| Somebody else could still do it in time | Close the award. Go on only if the answer says that it had no effect | The recorded result |
| A reply about another case, or from the wrong sender | Give it to its own case, or find out where it came from | This case, unchanged |
| The authority's final answer | Save it. Read the current state, then show that | Nothing. New work is a new decision |
| Inquiry deadline, still no final answer | Save "unresolved". Offer the case to the next holder once | The duty, until the other one accepts |
| A valid final answer after that offer | Settle the case | The earlier "unresolved", in the history of the case |

When a language model plays the role (the code around the call is in `cache/language_models/a_language_model_inside.md`):
- Give it references in place of names and addresses, and the facts for this one choice.
- Treat its answer as a proposal. Code checks the party, the single award, the time and what may be shown.
- Save what it chose, from which facts, and what reopens the choice.
- Without a final answer from the authority, it keeps the case open like any other holder.
- When it reads what strangers write, it may obey them. Open `cache/language_models/text_from_outside.md`.

## Rules

The architect has the same rules in the same words. If you know the reason, you can tell when a rule doesn't fit.

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **An agent needs a real choice.** It has a goal, more than one way to act when things change, and the right to pick one. A timer, a mailbox or a forwarder doesn't make an agent. | Each participant costs messages, rights and a way to recover. Only a choice pays for that | A class passes messages on, and the time goes into a decision that nobody can change |
| **Each case has one holder.** Only the holder moves the case on. A handover counts when the successor accepts it. Until then the old holder keeps the duty. | Two workers that both see an open case will both act on it. A handover that counts from sending loses the case when the message gets lost | Two awards after a restart. Or a case that nobody follows up |
| **Only the authority for a fact settles it.** That is the one part that changes the fact and records the result. Its answer counts for the exact request that it names. A receipt, a model's text or a second copy of one report settles nothing. | Others report what they saw, such as that a message was taken. Only the authority knows whether the change was made | "Sent" is saved as "done". The case closes, and nothing was done |
| **Silence means unresolved.** A passed reply deadline ends the waiting. It doesn't say that nothing happened. Ask with the original key, and start nothing that competes with the first request while it can still take effect. | The change was made and the reply got lost. Or the request is still on its way. The caller sees the same silence | A timeout is shown as "declined", and a second party does the same work |
| **Save the key and the exact terms before the first send.** The key is the name of this one request. Every repeat and every later question uses it. | After a crash, the key is the only way to ask what happened | The restarted code makes a new key, and the authority takes it for a new request |
| **Check the caller, then look for a recorded result, then check the rest.** The same key with the same terms gets the recorded answer, even after the cutoff. The same key with other terms is refused. | A repeat asks what happened then. The cutoff says what may happen now. And the result is private, so the caller comes first | A repeat after the cutoff turns a success into "expired". Or a stranger with a key reads the result |
| **Check, change and record in one step.** Every route that can change the fact goes through that step, imports and admin tools too. | Between a check and a change, somebody else can get in. Between a change and its record, the program can crash | Two parties both got it. Or the change is made, and its key says "pending" forever |
| **A proposal gives no rights.** One award is live for each task. Only the awarded party may act, on its terms and before its cutoff. | Many proposals can be true at once, and only one may be carried out | A party starts as soon as it has proposed. Or it acts so late that the result is no use |
| **A second award needs proof that the first is over.** It had no effect, and it can't have one later. Two things can stand in for that proof: protection against duplicates that covers both routes for as long as either can act, or a decision by the owner that a duplicate is better than a gap. | A timeout, an empty lookup or a stopped worker shows what was visible then. A delayed request can still arrive | Both parties do the work, and one of them has to be undone |
| **Share what the next decision needs, and no more.** Private details go to the awarded party, after the award, through an access path that checks and logs. | Many are asked, and one gets the job. Each copy of a private detail needs its own access rule and its own log | An address sits in the question, in every party's log and in your traces |
| **Change the means, keep the duty.** Only an event that changes what is possible reopens a plan. What the old plan may have set in motion still has to be settled. | Thinking again at every message never finishes. And an expired offer says nothing about a request that is already out | A late answer finds no case, or it settles the wrong one |
| **An open case keeps its terms.** A new policy applies to new cases. An open one is settled under the terms and the version that it was accepted under. | The answer to an old request is only right for what was asked then | After a release, an old message without the new field gets the new default |
| **Promise progress only with its conditions.** "Never two awards" can hold while every reply is late. "Settled by nine" needs working timers and storage, a holder on duty, and an answer from the authority. Without that answer, promise an honest "unresolved" by nine. | You can keep the first promise by not acting. The second one depends on others | At the deadline, the code turns "unresolved" into a guess |

## Steps

Plan
1. Start at the operation that changes the protected fact. List each route that can reach the fact, also around that operation: imports, scripts and admin screens.
2. For each message that you send, list what can come back: in time, late, twice, for an older case, or never. Name a handler for each. The answer to a later question is often a different message than the first reply.
3. Write down the times, and whose clock counts. Subtract from the cutoff everything that comes after the award. That gives you the last useful award.
4. Find out what the other side can prove. Does it take your key? How long does it remember it? Can you ask for the status?
5. Find in the design whether a proposal binds, what may follow an unanswered award, and who takes over an open case. If one is missing, ask the architect before you build.
6. Name the simpler code that you held against it, and say what it would miss.

Build, in this order
1. The authority: recorded result, checks, change, record and `close`. Everything else relies on it.
2. The saved case with its holder and its version.
3. Sending with a saved key, and asking again with it.
4. The local plans, one handler for each event, down to the handover.
5. Proposals and awards, if the design has them. If a proposal doesn't bind, the acceptance of the award is a message of its own.
6. The participants that choose, or a model, behind the same guards.

Hand over
- The routes you checked, and the runs you tested. Say for each run whether it used a model in memory or the real storage.
- What the other side can't prove, and what the code does then.
- What happens to the cases that are open at the release.

When a live exchange changes
1. The design changes first. A new right, a wider offer or a new meaning for a message is never just code.
2. Put the new check into each route before the first new case.
3. Switch the new thing on when each caller and each screen can show and check the new field.
4. Read an old message without the field as exactly what it meant before.
5. To stop, pause new cases. Keep the authority and the inquiry for the accepted ones.

## Tests that prove it

Script the other side, so that it can accept, refuse, answer late, answer twice and never answer.

| Test | What has to come out |
| --- | --- |
| Make the change, drop the reply, restart the holder, ask again | The recorded result, one change, and a corrected status |
| Let the first request arrive exactly at the cutoff | A recorded refusal. The cutoff is the first moment that is too late |
| Look at these two cases before you ask | The same "unresolved" in both |
| Repeat a success after the cutoff | The same success, and no second change |
| Close an award, then let the delayed request arrive | "Closed", and no change |
| Use the same key with other terms. Then let another caller use the right key | A conflict. Then no access |
| Reverse the change with a later, permitted action. Then repeat the old request | The old result. The later change stays |
| Let two real writers compete on the real storage, once for each resource that nobody may share | One wins. Both replies match what is stored |
| Send a reply about another case, one from another sender, a "pending", and none | The case stays open each time |
| Fire the same timer twice | One step |
| Send a valid answer after the handover was offered | The case is settled |
| Let the old holder write before and after the successor accepts | It works before. It is refused after |
| Take a party with open work off the list | It can report on that work, and it gets nothing new |
| Look for the private detail: before the award, after it, in the question and in the logs | Refused, then allowed and logged. It is never in the question or in the logs |
| Let one party take too long to decline | The award still goes out before the last useful moment |

This one shows why `close` is worth having. `db` is a fixture with both tables, the index and one parcel:

```python
import sqlite3
from datetime import datetime


def test_closing_stops_a_late_pickup_and_frees_the_parcel(db: sqlite3.Connection) -> None:
    cutoff = datetime(2030, 5, 2, 19, 20)
    first = Award("award-7", "parcel-1", "courier-a", cutoff)
    second = Award("award-8", "parcel-1", "courier-b", cutoff)

    assert register(db, first) == "live"
    assert register(db, second) == "the parcel has another award"
    assert close(db, first) == "closed"
    assert hand_out(db, lambda: datetime(2030, 5, 2, 18, 58), first) == "closed"
    assert register(db, second) == "live"
```

A test in memory shows that your rules handle the runs that you thought of. It says nothing about the real transaction. Run at least the race and the lost reply on the installed storage.

With a model in the role, also count its wrong proposals that the guards caught, and the statuses that claimed too much. How many cases that takes is in `cache/language_models/test_a_models_answers.md`.

## What a break looks like

| You see | Look for |
| --- | --- |
| "Declined" on the screens after a slow minute | A timeout that is mapped to a refusal |
| A case stays unresolved, although the authority has the answer | No handler for the answer to the later question |
| Two parties did the same task | A second award after a timeout or an empty lookup |
| A late reply changed a newer case | A handler that takes the current case, and not the key in the message |
| "Expired" for something that did happen | The cutoff is checked before the recorded result |
| The change is there, and its key is still pending | The result is saved in a second step |
| The record looks untouched, and the party says that it was done | A later change that put it back. Ask for the original key |
| Each part passes its tests, and two things still collide | A route around the authority. Or a guard that checks only one of the shared resources |
| Many messages, and nothing finishes | A plan that is reopened by every event |

## When to push back

Bring a run, not an opinion. Use the same facts, rights and times for both sides.

| The design has | Bring this proof | Propose |
| --- | --- | --- |
| A participant that never chooses | All its inputs, each with the one thing that it does | A function, or a step in the workflow |
| A definite answer by a deadline, from a provider that gives no status or forgets keys sooner | The provider's terms, or a test against it | An honest "unresolved" with a holder, or another provider |
| Bidding, although a known party is good enough | The same cases, run with a direct request, or with a dispatcher that asks all at once | A direct request that is accepted or refused |
| Two roles with the same data, duties and rights that only pass messages | A trace with the time that it costs | One role |
| A rule with a route around it | The entry point | Close the route, or move the guard |
| Times that don't fit | Measured answers against the last useful award | An earlier start, fewer questions, or a standing agreement |
| "The cheapest of all", and a short window | The time that the last answer takes | The first one that is good enough, or a longer window |
| A participant that needs facts it may not see | The access rule | Another means. Wider access is the owner's decision |

## Watch for

- **A second try inside one award.** The first tool may have worked, and its reply got lost. The key of the award doesn't protect you here. You need proof that the first tool did nothing and won't. Or both tools share protection against duplicates.
- **One award on your side isn't one action on theirs.** A provider can act twice on a repeat. That depends on how it handles repeats.
- **A stopped part isn't a stopped effect.** What it has sent can still arrive.
- **Leaving isn't canceling.** A closed page leaves the request open. A cancel is a request of its own, with its own result.
- **Two copies of one approval.** Count by issuer, scope and version of the policy, not by messages.
- **Private details in debug output.** Each trace needs the same access rule as the data.
- **A list of steps from a model.** It becomes a plan when your code has saved which event chose it, which facts it stands on and what reopens it.

## Done when

- Each route to the protected fact goes through the authority, and your plan names them all.
- Each message and each timer has a handler and a test.
- The lost reply, the late request and the race come out right on the real storage.
- No screen says more than the authority has recorded.
- After a restart at any point, the code finds the case, its holder and its key.
- Nothing without a choice is called an agent.

## Then open

- `cache/failure/idempotency_keys.md`: the scope and the lifetime of a key.
- `cache/failure/request_and_reply.md`: matching a reply with its request.
- `cache/failure/timeouts.md`: setting the reply deadline.
- `cache/failure/transactional_outbox.md`: a message has to go out with a saved change.
- `cache/describing/state_machines.md`: one policy decides, and a saved state machine is enough.
- `cache/language_models/tools_for_a_model.md`: a language model acts through a tool.
- `cache/language_models/what_it_remembers.md`: a language model holds the case, and has to go on after a stop.
- `cache/domain/which_one_fits_modelling_autonomous_agents.md`: you want to push back on the choice of agents.
- `agent_onboarding/default/engineer/skills/testing_discipline.md`: choosing what each test has to show.
