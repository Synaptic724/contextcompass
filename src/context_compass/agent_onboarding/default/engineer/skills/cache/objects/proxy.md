# Proxy: coding version

Purpose
- Control when, how or whether callers reach an object, without letting its answers claim more than they can prove.

Use it when
- Several callers reach the same thing, and each repeats the permission, loading or connection logic in its own way.
- Permission can change while an answer is on its way.
- A load is costly, and many callers never need it.
- The real object is on another machine, and its failures have to become named outcomes.

## Don't use it when
- One operation already controls the object, and every caller goes through it. A check followed by a direct read keeps the same contract with less code.
- The object is local and cheap to reach. It needs no cache and no delayed load.
- Every caller always needs the costly thing. Load it at a known point, and handle the failure there.
- The class would only forward. Ask which outcome changes when you delete it. If none does, delete it.

Don't use these as a reason to put off a required permission check. It belongs in the first route that reads the data, long before a third caller shows up.

## What it looks like in code
The **Subject** is the operation that callers use. The **RealSubject** does the work. The **Proxy** offers the same operation and decides how the RealSubject is reached. Here only some people may see a delivery photo.

```python
from collections.abc import Callable
from typing import NamedTuple, Protocol

class Photo(NamedTuple):
    parcel: str
    image: bytes

class AccessDenied(Exception):
    """This caller may not see this photo."""

class PhotoUnavailable(Exception):
    """No usable photo could be obtained."""

class PhotoStore(Protocol):  # the Subject
    def fetch(self, parcel: str) -> Photo: ...

class ProtectedPhotos:  # the Proxy, made for one signed-in caller
    def __init__(self, real: PhotoStore, may_see: Callable[[str], bool]) -> None:
        self._real = real
        self._may_see = may_see

    def fetch(self, parcel: str) -> Photo:
        self._require_permission(parcel)
        photo = self._real.fetch(parcel)
        self._require_permission(parcel)  # it can be withdrawn while the photo loads
        if photo.parcel != parcel:
            raise PhotoUnavailable("The store answered for another parcel")
        return photo

    def _require_permission(self, parcel: str) -> None:
        if not self._may_see(parcel):
            raise AccessDenied(parcel)
```

| Kind | What it controls | What is easy to get wrong |
| --- | --- | --- |
| Protection | Whether this caller may reach the real object | A second route, or a stored answer, that nobody checks |
| Virtual | When a costly object gets loaded | The failure moves to the first use. The full result has to match the version that was asked for, and a rough preview needs an operation of its own |
| Remote | How a call crosses the network | A lost reply isn't a "no". The action may have happened |
| Caching | Whether a stored answer can serve this request | The key, the age, and permission at the moment of use |
| Smart reference | What happens while someone holds it, such as freeing it after the last holder | Holding a reference proves neither permission nor that the content is current |

## Rules
1. **A proxy protects only what can't be reached around it.** Why: an underscore in front of a name stops nobody. What breaks: a report job holds the real store and never meets the check.
2. **Check permission before the read and again before the answer is released, on stored answers too.** The second check matters wherever permission can change during the call. Why: it can be withdrawn while the answer is on its way. What breaks: a cached photo goes to someone who lost access an hour ago. When the contract allows no gap at all between check and release, two checks aren't enough. The permission system itself then has to tie the release to the check.
3. **Check that the answer is about what was asked.** Compare the reference, and for a delayed load also the version. Why: an answer can be valid and still belong to something else. What breaks: a valid photo of another parcel.
4. **A stored answer is never evidence of what is current.** Why: the same stored answer fits a source that has changed and one that hasn't. The exception: the source itself confirms that this stored answer is still its latest one. When the contract says "current" and the source can't be reached, answer "unavailable".
5. **Give older answers their own operation.** Do this only when the design allows an older answer at all. Name it for what it gives, such as `recent_scan`. Set an age limit, and show the age and where the answer came from. Count the age from the moment the fact was observed. Why: callers of the "current" operation would act on something else than they think. What breaks: the time of the lookup is stored over the time of the observation, and an old fact looks new.
6. **A lost reply means "unknown".** Find out what happened before you repeat an action that has an effect outside. Why: a timeout, giving up your own wait and undoing the action are three different things. What breaks: the parcel is booked twice.
7. **Log a protected read where it happens.** This is for data whose reads have to be logged. Why: a refusal just before the release still leaves a read that happened, and reading a stored copy is a read too. See the order below.
8. **Say who owns a shared load.** When several callers wait for one load, settle when they may join, who may cancel it and who cleans up. Why: the load no longer belongs to the caller that started it. What breaks: one caller gives up, and the load stops for all of them.

A stored answer keeps the time of the observation, and every use checks it again:

```python
from datetime import datetime, timedelta
from typing import NamedTuple

class StoredScan(NamedTuple):
    parcel: str
    place: str
    seen_at: datetime  # when the carrier saw the parcel, not when this was stored

    def may_serve(self, parcel: str, allowed_now: bool, now: datetime, limit: timedelta) -> bool:
        return allowed_now and parcel == self.parcel and now - self.seen_at <= limit
```

When every protected read has to be logged, keep this order, with or without a proxy:
1. Check permission. Then write a pending log entry with its own key. No entry, no read.
2. Read, and mark the entry as complete. If you can't tell whether the read happened, leave the entry pending and withhold the answer.
3. Before the release, make sure that the entry is complete, and check permission again.
4. If the confirmation of a log write gets lost, look the entry up or repeat the write under the same key. A second read gets a key of its own.

## Steps
**Plan**
1. Name the one thing that it controls: access, loading, distance, stored answers or lifetime. If you can't, don't build it.
2. List every route to the real object, including jobs and stored copies.
3. Write what the caller gets for a refusal, an outage, a wrong answer, a lost reply and a stored answer.

**Build**
1. Offer the same operation as the real object. Hand callers the proxy where the program is put together.
2. Close the other routes, or give each of them the same check.
3. Test from the real entry points, not only from the class.

**Hand over**
1. Name the boundary that really enforces the rule, and the routes you closed.
2. Say what the tests don't show. A test that withdraws permission at a chosen moment proves that one order of events. It doesn't prove that there is no race.

## Tests that prove it
- A refused caller: the real object is never called.
- Permission withdrawn during the read: the real object was called, and nothing is returned.
- The source is down: "unavailable", and no stored answer that passes as current.
- An answer about something else: it's never released.
- A stored answer after permission was withdrawn: refused.
- An age exactly at the limit, and one just past it.
- From every real entry point: try to get to the real object another way.
- Take the proxy out: at least one test fails. If none does, the proxy does nothing, or nobody tests what it does.

## What a break looks like
- Something other than the setup and the proxy holds the real object.
- A cache returns before the permission check runs.
- The current time is written over the time of the observation.
- A timeout is reported as "failed" and then tried again.
- An older answer comes back from an operation whose name says "current".
- Every method only forwards.

## When to push back
- The design says "current" and also allows a cache. Bring two histories that leave the same stored answer, one of them out of date. The ways out are "unavailable" or a separate recent operation.
- The design trusts the proxy, but another part needs the real object. Bring the list of routes.
- The design asks for a delayed load of something that everyone opens. Show the direct load at a known point, with the failure handled there.
- The contract allows no gap between check and release, and the permission system can't give that. Bring the order of events that gets through.

## Watch for
- **A Decorator looks the same.** It adds something to a call. A Proxy decides whether, when or how the call gets through. A log entry that was written says nothing about permission at release.
- **An Adapter changes the interface.** A Proxy keeps it. An Adapter can sit behind a Proxy, so that a supplier meets the contract first.
- **Removing it.** Move the rule before you delete the class. For protection: send all callers through the operation that owns the check, and close the other routes first. For a delayed load: load when the program is put together and move the cleanup there, or load when the optional view opens if the main screen has to work without it. For a cache: run the same cases with direct reads, and compare the load on the source.

## Done when
- The rule holds on every route, and a test tries to get around it.
- Refusal, outage, wrong answer and lost reply are different outcomes for the caller.
- Nothing older is served as current, and every stored answer shows its age.
- You can name the outcome that would change without the proxy.

## Then open
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md` when direct code or another wrapper might do.
- `subjects/security.md` when the proxy carries an access rule.
- `cache/storage/lazy_load.md` when the delayed load is about stored data.
- `cache/storage/stored_answers.md` when it keeps answers for a while.
- `cache/failure/timeouts.md` when the real object is remote.
- `cache/failure/idempotency_keys.md` when an action may have to be repeated after a lost reply.
