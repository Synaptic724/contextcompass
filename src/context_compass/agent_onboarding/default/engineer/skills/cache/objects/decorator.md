# Decorator: coding version

Purpose
- Add an optional responsibility around a call, while callers keep the same operation and can still rely on what it promises.

Use it when
- Optional additions, such as a record, a timer or a label, are chosen per object across several implementations of the same operation.
- The same addition is copied into subclasses, such as `RecordedMailQuoter` and `RecordedVanQuoter`.
- Different callers need different combinations of the same additions.

## Don't use it when
- Every path always does the step. Call it inside the operation, or in one helper that records and then asks. The promise is easier to check there.
- A parent class owns a stable hook, and the addition is the same for every object of that type. Fill the hook in a subclass.
- One caller needs one counter. Write the counter.
- The step decides who may call. That rule belongs at the access boundary, in the operation itself or in a Proxy.

## What it looks like in code
The **Component** is the operation that callers use. A **Decorator** offers the same operation, holds another Component, does its extra work and passes the call on. Here a parcel service asks a carrier for a price in cents.

```python
from typing import NamedTuple, Protocol

class QuoteRequest(NamedTuple):
    request_id: str
    parcel: str

class Quoter(Protocol):  # the Component
    def quote(self, request: QuoteRequest) -> int: ...

class JournalUnavailable(Exception):
    """The required record could not be made, so the carrier was not asked."""

class RequestConflict(Exception):
    """This request id already belongs to another parcel."""

class Journal(Protocol):
    def bind(self, request_id: str, parcel: str) -> str:
        """Keep the pair if the id is new. Return the parcel it belongs to, or raise JournalUnavailable."""

class RecordedQuoter:  # one record for each admitted request
    def __init__(self, inner: Quoter, journal: Journal) -> None:
        self._inner = inner
        self._journal = journal

    def quote(self, request: QuoteRequest) -> int:
        if self._journal.bind(request.request_id, request.parcel) != request.parcel:
            raise RequestConflict(request.request_id)
        return self._inner.quote(request)

class CountedQuoter:  # one count for each call that gets this far
    def __init__(self, inner: Quoter) -> None:
        self._inner = inner
        self.calls = 0

    def quote(self, request: QuoteRequest) -> int:
        self.calls += 1
        return self._inner.quote(request)
```

Put together as `RecordedQuoter(CountedQuoter(carrier), journal)`, this makes one record and two counted calls when a caller sends the same request twice. An admitted request has passed the checks on who may do this and whether the input is valid.

- For a single operation, a function that wraps a function with the same call shape is enough.
- A shared base class for the wrappers is optional.
- An addition can run before the call, after a successful answer, or on a failure that the contract names.

The order decides what you observe:

| Stack, from the caller inward | What the record or count means |
| --- | --- |
| Admission, recorder, cache, carrier | Every admitted request, including the ones that the cache answers |
| Admission, cache, recorder, carrier | Only the requests that get past the cache |
| Recorder, retry, carrier | One record for each request, however many attempts it takes |
| Recorder, retry, counter, carrier | One record for each request, and one count for each attempt that reaches the carrier |
| Retry, recorder, carrier, with a new id for each attempt | One record for each attempt. Right only when attempts are what you want to count |

A timer follows the same logic. Outside the retry it measures the caller's whole wait. Inside, it measures one attempt. Additions that change the result depend on the order too: cutting a text and then adding a label gives another text than adding the label first.

## Rules
1. **Keep the contract, or say how you extend it.** That covers results, failures and what they mean. Why: callers can't see which stack they got. What breaks: a wrapper that can fail before the call brings a failure that no caller handles.
2. **The order of the wrappers is part of the contract.** Write it down where the objects are put together, and test the assembled stack. Why: the order decides what a record, a count or a timer sees. What breaks: every wrapper passes its own tests, and swapping two lines of setup changes the numbers.
3. **Say whether each addition is required or best effort.** A required one stops before the call, with a named failure. A best-effort one never stops the call. Why: the caller has to know which failures it can get. What breaks: a broken counter takes the whole lookup down, or a required record is missing and nobody notices.
4. **Count one kind of event.** An admitted request, an attempt and an answer from the carrier are three different events. Why: one number can't stand for two of them. What breaks: retries look like new requests.
5. **Bind a request id to what it was for, and refuse it for anything else.** This applies when the same request can arrive more than once. Put the shop or the account into the key as well, when ids are unique only inside one. After a lost confirmation, look the record up or repeat the write under the same id. Why: a repeat has to find its first record, and a mix-up has to show. What breaks: one request becomes two records. "Once for each request" needs storage that keeps the id unique even when two inserts compete. A dictionary in memory doesn't do that.
6. **Never make an access rule depend on someone attaching a wrapper.** Why: an optional piece can be left out of the next setup. What breaks: one route has no permission check, and every test of the wrapper still passes.
7. **Compare things by their own identifier, not by object.** Why: the wrapper is a different object from the one it wraps. What breaks: a dictionary that holds the inner object doesn't find the wrapper.
8. **Leave a shared resource to its owner.** A wrapper that borrows a connection stops its own work and leaves the connection open. Why: others are still using it. What breaks: shutting down one wrapper cuts off everyone else.
9. **Give the addition only the fields it needs.** Why: a journal that gets the whole payload also keeps the private parts of it.

## Steps
**Plan**
1. Say in one sentence what the addition does or proves, such as "one record for each admitted request".
2. Write the order of the stack. Go through a repeat, a cached answer and a failure at each place.
3. Check that the contract allows the addition to fail. If it doesn't, make the addition best effort or push back.

**Build**
1. Keep the call shape the same.
2. Set up the same entry point twice, once with the wrapper and once without.
3. Test the wrapper alone, then the stack that people really use.

**Hand over**
1. Name the setup that decides the order, so that the context docs can say it.
2. If the addition is a trial, say when it ends and what has to stay.

## Tests that prove it
- With and without the wrapper: the same result, and the same expected failure.
- The added effect, read from its own side. Read the journal, not the wrapper.
- One request sent twice: one record, two counted calls.
- The same id for another parcel: refused, and the carrier is never asked.
- A required journal that is down: the named failure, and the carrier is never asked.
- A best-effort addition that is down: the caller still gets an answer.
- For "once for each request": two inserts with the same id at the same time, against the real storage.

## What a break looks like
- Two entry points put the same wrappers in a different order, and nobody wrote down why.
- A wrapper catches the inner object's failure and returns something else.
- A permission check exists only in a wrapper that a setup can leave out.
- Classes are named for combinations, such as `RecordedTimedMailQuoter`.
- A wrapper closes a connection that it was given.
- A wrapper sits on every path, and nothing about it is optional any more. Move it into the operation.

## When to push back
- The design asks for "the number of requests" and doesn't say whether a retry counts. Bring both numbers for one request that was retried.
- The design makes a record required, but the contract has no failure for it. Bring the case: the journal is down, so what does the caller see?
- The design asks for a wrapper around a step that every route always does. Show one helper that passes the same cases.

## Watch for
- **What a record proves.** A record made at admission stays true when the answer is withheld later. It doesn't prove that the carrier answered. Refused attempts need their own record, made at the gate.
- **A Proxy looks the same.** It decides whether, when or how the call gets through. A Decorator adds something to a call. One object can do both jobs. Then test both.
- **Removing it.** When a trial ends, take the wrapper out of the setup, and rerun the lookup, permission and access-log checks. When the step has become mandatory everywhere, move it into one shared operation first. Check the same repeat and failure cases there before you delete the wrapper.

## Done when
- The order is written down, and the assembled stack is tested.
- Each addition is marked as required or best effort, and its failure is in the contract.
- Each record or count says which event it stands for.
- No access rule disappears when a wrapper is left out.

## Then open
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md` when you aren't sure that a wrapper is the answer.
- `cache/objects/proxy.md` when the extra step controls access, loading or stored answers.
- `cache/objects/template_method.md` when a parent class owns the steps and offers a hook.
- `cache/failure/retries.md` when a retry is one layer of the stack.
- `cache/failure/idempotency_keys.md` when a repeat must not repeat the effect.
