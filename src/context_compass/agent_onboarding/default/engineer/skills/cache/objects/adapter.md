# Adapter: coding version

Purpose
- Make an existing component meet the contract that your callers use, without changing what a result means.

Use it when
- Several callers need the same translation of a supplier's replies, and the translation carries meaning, not only names.
- Callers branch on a supplier's codes, each in its own way.
- Every change at the supplier edits screens, jobs and handlers together.
- A second supplier does the same job with other fields or another order of calls.
- Replies have the right shape but belong to the wrong site or account.

## Don't use it when
- One caller converts one small, stable value. Use a function or a lookup table beside the call.
- The supplier already keeps the contract. Pass it in directly. A class that only forwards is one more place to look.
- A second supplier is only a guess. Keep the supplier's details in one function for now. When the meanings conflict already, don't wait: that boundary needs its translation with the first caller.
- Several codes look alike but mean different things. Keep the meanings apart.
- The supplier doesn't send a fact that the contract promises. No translation can fix that. Push back.

## What it looks like in code
The **Target** is the contract that callers use: the operation, what its results mean, and how it fails. The **Adaptee** is the existing component. The **Adapter** offers the Target and calls the Adaptee. In this shop the Target is one operation, `on_hand(sku)`. It answers in units, or fails in one of two named ways. The supplier counts in cases.

```python
from collections.abc import Mapping
from datetime import datetime, timezone
from typing import NamedTuple, Protocol

class StockCount(NamedTuple):
    sku: str
    units: int
    counted_at: datetime

class StockUnavailable(Exception):
    """The supplier could not answer."""

class UnusableReply(Exception):
    """The supplier answered, but the reply does not support a count."""

class FeedOffline(Exception):
    """The supplier's own error. It stops at the adapter."""

class SupplierFeed(Protocol):  # the Adaptee, as it already is
    def lookup(self, item_no: str) -> Mapping[str, object]: ...

class SupplierStock:  # the Adapter
    def __init__(self, feed: SupplierFeed) -> None:
        self._feed = feed

    def on_hand(self, sku: str) -> StockCount:
        try:
            row = self._feed.lookup(item_no=sku)
        except FeedOffline as error:
            raise StockUnavailable(sku) from error
        if row.get("item") != sku:
            raise UnusableReply("The reply is about another item")
        try:
            units = int(str(row["cases"])) * int(str(row["units_per_case"]))
            counted_at = datetime.fromisoformat(str(row["counted"]))
            if counted_at.tzinfo is None:
                raise ValueError("The time has no zone")
            return StockCount(sku, units, counted_at.astimezone(timezone.utc))
        except (KeyError, ValueError, OverflowError) as error:
            raise UnusableReply("The reply has no usable count or time") from error
```

- This is the object form: the adapter holds the Adaptee. You can give it a ready connection, a special version or a stand-in.
- The class form inherits from the Adaptee. It can override inherited behavior, but it is tied to that one class.
- For many small translations of the same shape, pass functions to one small object instead of writing a class for each.
- A two-way adapter serves callers on both sides through their own operations. Specify both translations, and test which meanings survive a round trip.

## Rules
1. **The target contract belongs to the caller.** Shape it around what the caller does with a result. Why: the caller acts on the meaning, and the supplier can change its words at any time. What breaks: one screen reads "L" as low and another reads it as late, and every supplier change reaches them both.
2. **Never invent a fact that the supplier didn't send.** Answer with the agreed "unusable" outcome, or get the fact from someone who has it. Why: the caller can't tell a guess from a fact. What breaks: a missing count time, filled with the time of the lookup, makes an old count look fresh. The time at which a middleman passed the count on isn't the time of the count either. A default for an unknown code hides a new state.
3. **Check that the reply is about what you asked.** Compare the item, and also the site or account when the supplier names it. Why: a reply can be valid and still belong to something else. What breaks: the right count for the wrong item.
4. **Keep the failures apart.** "Could not answer" and "answered with something unusable" are two outcomes. "Doesn't exist" is a third one, when the supplier has a documented reply for it. Why: the caller's next step is different for each. What breaks: an outage that becomes an empty reply looks like "sold out". And a lookup that timed out says nothing about the order that was sent before it.
5. **Convert a value without changing what it says.** Keep the supplier's own identifier and time. Turn a time into the same instant, and only when the reply names its zone. Why: the caller compares these values with others. What breaks: a guessed zone moves every count by hours.
6. **Bind a session to one site or account.** This matters when a supplier wants "select a site" and then "read" on the same session. Why: another caller can change the selection between the two calls.

   ```text
   job one: select("north")
   job two: select("south")
   job one: lookup("MUG-1")    a valid reply, from the wrong warehouse
   ```

   Use a separate session for each site, or make both calls one step for everyone who shares the session. A lock inside the adapter helps only when all code that uses the session takes the same lock.
7. **Make no decisions in the adapter.** It doesn't check permission, and it doesn't choose what happens next. Why: a translated reply proves nothing about who may see it. What breaks: the next adapter behind the same contract doesn't have the rule.
8. **Leave the supplier's other fields behind.** Why: a field that passes through ties callers to the supplier, and it can show more than the caller may see.

## Steps
**Plan**
1. Write down what the caller does first with a result, and what it does with each failure.
2. Get one accepted and one refused reply from the real supplier. When nobody here knows that supplier yet, open `cache/contracts/connect_to_another_system.md` first. Put every fact that the contract promises beside the field that supplies it.
3. Go through the arguments, the order of the calls, the fields and units, and the known failures.
4. Put the callers' own code tables side by side. Where two of them differ, ask the architect which meaning is right before one adapter replaces both.
5. If a promised fact has no field, stop and push back.

**Build**
1. Write the contract cases so that every adapter and every stand-in can run the same ones.
2. Create the adapter where the program is put together, and pass it in.
3. Move one group of callers at a time, and delete their own code tables.

**Hand over**
1. Give the table of supplier codes and failures, with the outcome that each one becomes.
2. Say what ran against a stand-in, and what ran against the real supplier.

## Tests that prove it
- Every code that the supplier documents gives the outcome that the contract names.
- Each of these gives "unusable" and never a result: an unknown code, a missing field, a wrong type, a time without a zone, a reply about another item.
- An outage gives "unavailable", and never an empty or zero result.
- A time from another zone comes out as the same instant.
- When a session is shared: two overlapping calls for two sites, through the real entry point, each get their own site's reply.
- The same contract cases pass for every adapter behind this Target.
- One separate check uses the real supplier. Made-up replies can't show that the connection works or that the real format is what you think.

## What a break looks like
- A supplier's code, field name or exception appears outside the adapter.
- A default stands in for a missing fact: the current time, a zero, or "pending" for every unknown code.
- An `except` clause returns an empty list or "not found" for an outage.
- Two callers have their own tables for the same codes.
- The adapter asks who the caller is, or decides what to do with the result.
- Several callers share a session that remembers a "current site".

## When to push back
- The design promises a fact that nobody sends. Bring a real reply and name the missing fact. The ways out are another supplier, a weaker promise, or "unavailable".
- The session can't be bound to one site, and the replies don't name the site. Bring the overlapping calls. This interface can't keep the promise.
- The design asks for an adapter around one small conversion, or around a supplier that already fits. Show a function, or the supplier itself, passing the same contract cases.

## Watch for
- **Removing it.** A new operation at the supplier with the right name proves nothing yet. Run the old contract cases against it first: references, meanings, failures and times. Then switch one route at a time.
- **Old records.** Keep the old lookup for as long as things that the old supplier issued are still being asked about.
- **A change in the Target.** It reaches every adapter behind it.
- **Half a translation.** New labels on one screen don't help when the rest of the program still treats "accepted" as "done".

## Done when
- No caller knows the supplier's names, codes or errors.
- Every fact in a result comes from a field in the reply.
- An outage and an unusable reply reach the caller as different outcomes.
- The contract cases pass for every adapter, and one check ran against the real supplier.

## Then open
- `cache/objects/which_one_fits_adding_behavior_around_an_object.md` when you aren't sure that translation is the job.
- `cache/objects/facade.md` when several calls have to become one simpler operation.
- `cache/dependencies/hexagonal.md` when every outside system has to sit behind a contract like this.
- `cache/domain/domain_driven.md` when another system's whole model would leak in. The translation is then called an Anticorruption Layer.
- `cache/failure/timeouts.md` when the supplier answers late or not at all.
