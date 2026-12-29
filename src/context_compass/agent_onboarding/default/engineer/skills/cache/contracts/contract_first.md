# Contract-first design: coding version

Purpose
- Helps you build either side of an interface so that it keeps its promises, and prove that before the release.

Use it when
- The design entry or the design ticket says that the part uses contract-first design.
- You change something that a caller outside your ticket relies on.
- You call something across a network, and have to handle a refusal, a repeat or silence.
- You replace a provider, or move to a new version of one.

## Don't use it when
- Every caller changes in your commit. A clear signature, a rich docstring and the tests that your role asks for are enough.
- It is a private helper with one obvious caller.
- You would only repeat a check that the other side already owns. Every check has one owner. The edge to the outside is different: there, all the checks are yours.

## What it looks like in code

**A routine inside the program** (Design by Contract). Write the docstring before the body. "Requires" is the precondition, and when it fails, the caller has the bug. "Ensures" is the postcondition, and when it fails, the bug is yours. An invariant is what always holds, such as "never two parcels in one locker". Your routine may break it halfway, but not when it returns. Assertions fit here, because both sides are your own code.

```python
from typing import Dict

def put_in_locker(lockers: Dict[str, str], locker: str, parcel: str) -> None:
    """Put a parcel into a free locker.

    Requires: the locker is free, and the caller holds the lock on `lockers`.
    Ensures: the locker holds the parcel, and every other locker is unchanged.
    """
    assert locker not in lockers, "caller's bug: the locker is taken"
    before = dict(lockers)
    lockers[locker] = parcel
    assert lockers == {**before, locker: parcel}, "our bug: something else changed"
```

**An operation for outside callers.** The caller doesn't have to know whether a locker is free. The provider checks the input, then checks and acts in one step, and reports a refusal as a normal outcome.

```python
from threading import Lock
from typing import Dict, List, Optional, Tuple

Reply = Tuple[int, Dict[str, str]]
SIZES = {"small", "large"}

class Lockers:
    """Reserves lockers in one process. The lock makes check and act one step."""

    def __init__(self, free: Dict[str, List[str]]) -> None:
        self._free = free  # size -> numbers of the free lockers
        self._receipts: Dict[Tuple[str, str], Tuple[Dict[str, str], Reply]] = {}
        self._lock = Lock()

    def reserve(self, caller: str, key: str, body: Dict[str, str]) -> Reply:
        """Ensures: 201 and one locker is reserved, or a refusal and nothing changed."""
        if set(body) != {"parcel", "size"} or body["size"] not in SIZES:
            return 422, {"reason": "invalid request"}  # not kept: the caller can fix it
        with self._lock:
            receipt = self._receipts.get((caller, key))
            if receipt is not None:
                first_body, first_reply = receipt
                if first_body != body:
                    return 422, {"reason": "key already used for another request"}
                return first_reply  # a repeat: the same answer, and no second locker
            free = self._free.get(body["size"], [])
            if free:
                reply: Reply = (201, {"locker": free.pop(0), "state": "reserved"})
            else:
                reply = (409, {"reason": "no free locker of this size"})
            self._receipts[(caller, key)] = (dict(body), reply)  # refusals are kept too
            return reply

    def look_up(self, caller: str, key: str) -> Optional[Reply]:
        """The first answer to this request, or None when no such request is known."""
        with self._lock:
            receipt = self._receipts.get((caller, key))
        return receipt[1] if receipt else None
```

With several processes, a lock in memory isn't enough:
- Claim the key in the database before you touch the lockers. Make it unique for caller and key.
- Save the claim, the effect and the answer in one transaction. A second copy then waits for it, and a process that dies halfway leaves nothing behind.
- When a repeat can't wait that long, save the claim by itself first, and its end together with the effect and the answer. A repeat or a look-up that finds an unfinished claim gets "still processing". Don't keep that answer. Settle how the claim is released when a process dies halfway, because until then it blocks every repeat.
- Delete old answers when the contract says so.

A kept answer is a receipt:
- A refusal stays a refusal, even if a locker gets free a minute later. When the user tries again, that is a new request with a new key.
- The answer of a third party counts too. When a payment provider declines a card, keep that with the key of this attempt. Another card is a new attempt.

**The caller, after silence.** Make the key when the user decides, and save it before the first send. After silence, look it up before you send anything again.

```python
from datetime import datetime, timedelta

REPEAT_WITHIN = timedelta(days=1)  # the provider keeps its answers for seven days

def after_silence(look_up_status: int, first_sent: datetime, now: datetime) -> str:
    """The next step, once the look-up by key has answered."""
    if look_up_status == 200:
        return "use the first answer"
    if look_up_status == 409:
        return "still processing: wait, then look it up again"
    if look_up_status == 404 and now - first_sent < REPEAT_WITHIN:
        return "send it again with the same key"
    return "tell the user that it isn't confirmed, and who can check"
```

**The caller, with an answer.** Give each outcome its own next step. A value that you don't know gets a careful text, never the good news.

```python
from typing import Dict

def screen_text(status: int, body: Dict[str, str]) -> str:
    """What the courier app shows after it asked for a locker."""
    if status == 201 and body.get("state") == "reserved":
        return f"Locker {body['locker']} is yours."
    if status == 201:  # a state that this version doesn't know
        return "We have your request. Wait for our message before you drive."
    if status == 409 and body.get("reason") == "still processing":
        return "We are still working on your request. One moment, please."
    if status == 409 and body.get("reason") == "no free locker of this size":
        return "No free locker of this size. Please choose another size."
    return "Something went wrong. Please ask at the counter."
```

**What a caller expects** (its pact, for consumer-driven contract tests). Each entry has a name, the state that the provider starts from, the request, the status, and only the fields that this caller reads. Every extra field that you list stops the provider from changing it, for nothing.

```python
from typing import Any, Callable, Dict, List, Tuple

Body = Dict[str, Any]
Interaction = Tuple[str, str, Body, int, Body]  # name, state, request, status, fields it reads

def broken(replay: Callable[[str, Body], Tuple[int, Body]], pact: List[Interaction]) -> List[str]:
    """Names the interactions that the provider no longer keeps."""
    found = []
    for name, state, request, status, fields in pact:
        got, body = replay(state, request)  # replay builds the state itself, every time
        if got != status or any(body.get(f) != value for f, value in fields.items()):
            found.append(name)
    return found
```

**What must never appear.** The check above passes a reply that also leaks a phone number. So search the whole reply.

```python
import json
from typing import Any, Dict, Iterable, List

def leaked(reply: Dict[str, Any], private_values: Iterable[str]) -> List[str]:
    """Private values that show up anywhere in the reply."""
    text = json.dumps(reply, ensure_ascii=False).lower()
    return [value for value in private_values if value.lower() in text]
```

**A new provider.** Ask two questions. Which valid calls would it refuse? Which promised results could a caller lose? One yes is a break, even if every type matches. Here are four offers for the part that sends pickup messages:

| Offer | Verdict |
| --- | --- |
| A cheaper supplier that sends only text messages | A break. It demands more, and refuses customers who chose email |
| Every text also explains how to reply | Fine. It promises more, and nothing got lost |
| Everything goes out by email while the text supplier is down | A break as it stands. It promises less, because customers chose the channel. It can still be right, but then it changes the contract, and the owner decides |
| The message also says what is in the parcel | A break. It only adds text, so every check for "contains at least" passes. The line about what must never appear is broken |

**A message on a queue.** Keep the identity of each message that you handled, so a second copy changes nothing. A message tells what happened, not what is true now. Ask for the current state before you act on it. Don't count on the order, unless the contract promises it.

## Rules
The design version has the same rules, with the same numbers and the same words.

| # | Rule | Reason | What breaks without it |
| --- | --- | --- | --- |
| 1 | Nobody builds either side before the contract is agreed. | Code that comes first decides the promise, accidents included | The other side is built on a guess. A description made from your code turns accidents into promises |
| 2 | Say what each outcome lets the caller do next, not only its shape. | A type can't tell "handed over" from "arrived" | Two callers read the same field in two ways, and both parse it without an error |
| 3 | Demand from the caller only what it can make true and keep true until the call. | Someone else can change shared state between the check and the call | A caller that checked properly still fails. Now and then, two parcels get one locker |
| 4 | Say what stays unchanged, and what must never appear. | "Contains at least" sees neither a side effect nor an extra field | An update wipes a neighbor's record, or a reply leaks a phone number, and every test is green |
| 5 | Give every kind of refusal its own answer. | The next step differs: fix the request, stop, or choose again. Where it is private that a thing exists, "not yours" and "doesn't exist" get the same answer | The caller can only say "please try again", and that is wrong advice in most cases |
| 6 | Silence means unknown, not failed. | The request never arrived, or it still runs, or it is done and the reply got lost | The caller repeats blindly, or says that it failed when it worked |
| 7 | One request key for each thing the user means to do, and the same key on every repeat. | The provider knows a repeat only by its key. An operation that only sets a state doesn't need one, as long as its side effects follow the change and not the request | With a new key, the caller's own first request holds the last locker. The user reads "no free locker", and reserves a second one elsewhere |
| 8 | Keep "accepted" apart from "done". | Somebody else finishes the work later, or never does | Reports say "sent" during an outage, and nobody can tell which messages never went out |
| 9 | Check outside input at the edge, with code that always runs. | `python -O` removes every `assert`. A bad request is an ordinary event, not a bug of yours | The checks are gone in production, or the caller gets a crash instead of an answer |
| 10 | A replacement may not demand more, and may not promise less. | The caller still holds the old contract | Calls that used to work get refused, or a promised result goes missing, while all the types match |
| 11 | Refuse request fields you don't know. Ignore reply fields you don't know, and have a safe default for values you don't know. | An ignored request field hides a typo, and the caller believes that it chose something. A reply has to be able to grow. The price: a new optional field can't be sent before the provider accepts it | A typo passes in silence, or a new value in a reply crashes an old caller |
| 12 | Never give an old name a new meaning. | Old callers act on the old meaning, and no check of the shape sees it | An installed app shows "reserved" for a locker that is only held until someone pays |
| 13 | Only whoever answers for a caller changes what that caller expects. | The expectation is the warning | The test is green again, and the release breaks that caller |
| 14 | Say in the first version which lists of values can grow. | For values in replies. Callers then build a default from the start | One more value breaks every caller without a default, and costs a new version |

## Steps

Plan
1. Read the contract, its version and its list of callers. The design entry says where they are. If there is no contract, or it doesn't say what you need, ask the architect before you build. Don't fill the gap with what seems likely.
2. Sort your change (the table is below the steps). **Inside:** every promise is kept. **Compatible:** a new promise, and no weaker one. **A break:** a promise gets weaker, or an old name gets a new meaning. A compatible change needs a line in the design, and a break needs a decision. Both come before the code.
3. Write into the plan: the contract version, the operations that you touch, the callers that you checked with what each one decides, and the tests.

Build
4. Write one test for each outcome, from the agreed examples. As a caller, build against a stand-in that answers with exactly these examples.
5. On the provider's side, work in this order: check the input at the edge, check and act in one step, and keep the answer together with the effect.
6. On the caller's side, handle every outcome, silence, and a value that you don't know.
7. Put an outside provider behind one adapter. Test there what you assume about it. Read its terms on repeats before you write a retry.

Hand over
8. Run the expectations of every caller, for every version in use, without editing them. Keep them in one shared folder, named by caller and version, and let the provider's build replay them all. Remove a set only when nobody uses that version anymore, or when its agreed end date has passed.
9. Write into the handover: which promises you touched, the contract version, which callers you checked, which callers you found that aren't on the list, and what no test shows.

What keeps callers working (backward compatibility):

| | Fine | A break |
| --- | --- | --- |
| In requests | A new optional field. A required field becomes optional. One more accepted value | A new required field. A field or value is no longer accepted. Stricter checks |
| In replies | A new field. An optional field is now always sent. One value fewer | A field is removed or renamed, or may now be missing. One more value, unless the contract said that the list can grow |
| Anywhere | | A new meaning for an old name |

- A rename isn't forbidden. Send the old and the new name side by side, move the callers, and remove the old name when nobody reads it anymore.
- When two versions run side by side, a request that names no version gets the old behavior.
- As a caller, send your own version with every request. Otherwise nobody can tell when the old one is gone.

## Tests that prove it

| To prove | Do this |
| --- | --- |
| Every outcome in the contract | One test each. Check the answer, and check that nothing else changed |
| Two callers, one last locker | Send both at the same moment, through the real store. One gets it, and the other gets the refusal |
| A lost reply | Let the work happen and drop the answer. Look it up, then repeat with the same key. You get the same answer, and one effect |
| A wrong key | The same key with other content is refused. The same key from another caller is a new request |
| A repeat during the first attempt | One effect. The repeat waits for the first answer, or gets "still processing". Then the look-up says that too, because "not known" would make the caller send it again |
| Nothing private gets out | Search the whole reply for what must not be there |
| No known caller breaks | Replay the expectations of every version in use. Each entry sets up its own state, and runs alone and in any order |
| A new provider fits | Run the old contract's tests on it, with calls that the old one accepted |
| Our caller survives growth | Give it a reply with an unknown field, and one with an unknown value |
| The edge doesn't rely on assertions | Start the service with `python -O`, and send it a bad request from outside. It still refuses |

What green doesn't show:
- Expectations say nothing about races, effects in other parts, extra data in a reply, or a caller that has none.
- A stand-in that always says yes proves nothing about the part that it replaces.
- A check of the shapes sees fields and values. It sees neither stricter checks nor a new meaning. Look at what each caller decides.

## What a break looks like

| You see | Look for |
| --- | --- |
| An error on the phone, though the change went through. All tests on both sides are green | A renamed reply field. Each side tested its own idea of the contract |
| "No free locker" for a caller that just got the last one | A new key on the retry |
| Now and then, two parcels in one locker | "Is it free?" and "reserve it" in two steps |
| The app says "reserved", and the locker is gone | A new meaning under an old status or name |
| The report says "sent", and nobody got a message | "Accepted" stored as "done" |
| Expectations that always equal the newest reply, changed in the same commit as the provider | Copied output. The warning is off |
| Contract tests that fail when they run alone | States that come from earlier tests |
| Checks that work on your machine and not in production | Assertions on data from outside |

## When to push back
- **The contract demands what a caller can't keep true.** Bring the race test that fails.
- **You can't keep the promise.** The contract says "reserved", and your side only knows "queued". Show where the work really ends.
- **An outside provider promises less than the contract does.** It recognizes a repeat for one hour, and the contract says a day. Bring its terms.
- **A caller isn't on the list.** Bring the call.
- **A change that counts as compatible makes a caller decide wrongly.** Name the caller, the answer and the decision.
- **The contract describes an accident of old code,** and no caller needs it.
- **A provider's new version leaves you with a choice.** One end date for the whole order has become one date for each item. Taking the first item makes the code run, and can be wrong. Which date counts is the owner's decision.
- **Every caller changes in your commit.** Then the method costs more than it gives. Say so, and propose the short form.

## Watch for
- Making a red expectation green by editing it. It is the fastest fix, and the one that hurts. Show the failing entry to whoever answers for that caller.
- "It still validates" as the reason why a change is safe.
- The same check in every layer. Find its one owner.
- Many entries for one business rule. Contract tests check the messages. Your own tests prove the rule.
- A rule that compares everything with everything on each call. Run the full check in development and in tests. If you switch checks off in production, keep the "requires" checks longest, because new mistakes come from callers.
- A time limit that was copied from another provider's terms.

## Done when
- Every outcome in the contract has a test, silence and repeats included.
- The expectations of every known caller pass, and you edited none that isn't yours.
- No assertion checks data from outside.
- You searched the whole reply for what must not be there.
- The contract's version moved if a promise was added or changed, and only then.
- The handover names the callers that you checked, the ones that you found, and what no test shows.

## Then open
- `cache/contracts/api_design.md` when the interface is HTTP, gRPC or GraphQL.
- `cache/failure/idempotency_keys.md` when request keys have to work across several processes.
- `cache/failure/retries.md` and `cache/failure/timeouts.md` before you write a retry.
- `cache/objects/adapter.md` when an outside provider needs its one place in the code.
- `cache/contracts/event_driven.md` when the interface is a message on a queue.
- `cache/data/schema_evolution.md` when stored data has to change along with the contract.
- `cache/construction/test_driven.md` when you want to find the operation through its first test.
