# Pipes and filters: coding version

Purpose
- Build a job as filters that share nothing but the records they pass, so that no item vanishes, goes out twice or waits unseen.

Use it when
- The design entry or the design ticket says that the part uses pipes and filters.
- You add, move, merge or replace a step in an import, an export, a message flow or a send job.
- You put a queue between two steps, run a step in copies, or change the format of a record.
- An item vanished or went out twice, or one bad row stopped the whole job.

## Don't use it when

- **The steps always ship together, and nothing waits, retries or runs in parallel between them.** One routine is enough. Write it as a chain of named pure functions. Queues would only add ways to fail.
- **A rule has to hold across several steps at every moment.** No transaction spans the filters, so there is always a moment in between. Put the rule into one guarded write.
- **It's one flat file, and one routine loads it.** Open `cache/data/files_in_and_out.md`.
- **A caller waits for the combined answer.** Use a request and a reply.
- **Items wait for days for a timer, a reply or a person.** Each wait becomes one more table and one more scheduled query. That job needs stored progress for each item.

If the design asks for the style anyway, don't build around it. Push back, as described below.

## What it looks like in code

- Each pipe has one record type, typed and immutable.
- Each filter is a function that takes records and gives back records. It doesn't know its neighbors.
- One function puts the filters together. No other place knows their order.
- Items that can't go on, or aren't needed, go to a lane as data, with a reason.
- Every run checks that the outcomes add up to the input.

A shop loads a price file. A parser that rejects bad rows is a route, and a check that drops rows is a select:

```python
from typing import Iterable, Iterator, List, NamedTuple, Set

class Row(NamedTuple):          # from the reader to parse: text, as it came
    line: int
    supplier: str
    sku: str
    cents: str

class Price(NamedTuple):        # from parse onward: typed
    line: int
    supplier: str
    sku: str
    cents: int

class Dropped(NamedTuple):      # the lane for everything that doesn't go on
    line: int
    supplier: str
    outcome: str
    reason: str

def parse(rows: Iterable[Row], lane: List[Dropped]) -> Iterator[Price]:
    for row in rows:
        try:
            cents = int(row.cents)
        except ValueError:
            lane.append(Dropped(row.line, row.supplier, "rejected", "cents is not a whole number"))
            continue
        yield Price(row.line, row.supplier, row.sku, cents)

def in_our_range(prices: Iterable[Price], skus: Set[str], lane: List[Dropped]) -> Iterator[Price]:
    for price in prices:
        if price.sku in skus:
            yield price
        else:
            lane.append(Dropped(price.line, price.supplier, "not selected", "not in our range"))
```

The run puts them together. One bad row holds back the whole supplier, because a set is priced from its parts:

```python
from collections import Counter
from typing import Tuple

def run(rows: List[Row], skus: Set[str]) -> Tuple[List[Price], Counter[str]]:
    lane: List[Dropped] = []
    kept = list(in_our_range(parse(rows, lane), skus, lane))
    held_back = {item.supplier for item in lane if item.outcome == "rejected"}
    accepted = [price for price in kept if price.supplier not in held_back]
    totals = Counter(item.outcome for item in lane)
    totals.update({"accepted": len(accepted), "not applied": len(kept) - len(accepted)})
    if sum(totals.values()) != len(rows):
        raise RuntimeError(f"{len(rows)} rows read, but the outcomes are {dict(totals)}")
    return accepted, totals
```

- Generators pull. Putting them together reads nothing, and the source moves only when the sink asks. So there is no buffer to limit.
- The lane fills only while the sink pulls. Read it after the last item, as `run` does with `list(...)`. Before that, it looks empty, and nothing is held back.
- An exception that leaves a generator ends it. The rows behind the bad one are never read. That is why `parse` catches the one error it expects, and nothing else.
- The lane is a pipe and not shared state: filters only add to it, and nothing reads it before the end. Here the file limits its size. In a stream, it is a store with its own limit.

## Rules

The architect has rules 1 to 20 with the same numbers and the same words. Argue about them by number.

**What makes it pipes and filters.** Code that breaks one of these four is something else, whatever it is called.

1. **Filters share nothing but the records they pass.** With shared state, a filter that is moved, replaced or run in copies reads old or missing data. Three things are fine: reference data that has its own owner and is named in the contract, a source that reads the record of finished items when a run starts, and an error lane that filters only add to and that is read only at its end.
2. **A filter depends on the record it receives, not on the filter that produced it.** Otherwise a change to one filter breaks its neighbor. If it needs checked input, the contract says "the price is above zero", not "comes after validate".
3. **Every filter has a written contract: its input, its output, what it does with input it can't handle, its state and its effects.** Matching types aren't enough. Two filters can take the same record, and only one of them writes to a table.
4. **A pipe carries records and never changes what they mean.** When a queue adapter converts a time zone or drops duplicates, a value changes and no filter did it. Make it a named filter.

**What keeps it whole.** Without these, the job works only while nothing goes wrong.

5. **Every item ends in exactly one counted outcome.** Without the count, a `continue` in the wrong place makes items vanish, and every test with good items still passes. In a stream, check at intervals: everything received equals the finished items, by outcome, plus those waiting and those in progress. An item that is still waiting at a later check is stuck.
6. **Every buffer has a limit, and a written policy for when it is full.** Without a limit, nothing slows the source down, and the memory or the disk fills up.
7. **Effects come after every filter that stops bad items, and are idempotent or guarded by a key.** Otherwise a canceled order gets a message, or a retry sends it twice. Idempotent means that doing it again changes nothing. The key is the item's identity (rule 18).
8. **The order that the reader needs is written down: none, per key or global.** Copies and retries finish items out of order. Each update is right, and the old one still wins when it comes last. Per key means, for example, for each customer.
9. **Every item carries a tracking identifier that every filter logs.** Without it, nobody can tell which step lost an item. It must say nothing about the person. For a file, its name and the line number are enough.

**When filters move.** Adding a filter is a move too.

10. **Two pipelines are equal only when they give the same accepted output, the same rejections with the same reasons, and the same effects.** A shared interface makes a move possible, not right. A test with clean items checks only the first of the three.
11. **Two pure selects can swap.** An item has to pass both anyway. Put the cheaper or the stricter one first. A select and a validation can't swap: the output stays the same, but bad items show up as "not selected", and nobody hears that they are bad.
12. **A filter that reads a field comes after the filter that produces it.** The types may still fit after a wrong move, so only a test of the whole pipeline shows it.
13. **Sort by the key before you group neighbors.** `itertools.groupby` only merges neighbors, so a key that comes back later gets a second group. A sort reads all its input before it gives anything out, so a stream needs a window for it.
14. **Keep values typed until the sink, and format them for people only there.** Text sorts by character, so "10:15" comes before "9:00". The formatter and the sorter each pass their own test.
15. **Read protected data as late and as narrowly as you can, in the same filter as its access log.** An early read touches the data of items that get dropped. In one filter, no read can happen without its log entry.

**When something goes wrong.**

16. **A bad record is data: it goes to the error lane with a reason. A failure of the pipeline itself stops the run.** Raising for every bad row turns a routine problem into a stopped job. Catching everything turns a defect into missing data. A defect, a lost database and an incomplete file are failures of the pipeline. So is a broken structure: the input as a whole can't be trusted, so it's refused. A wrong value in its right place concerns only that item, and goes to the error lane.
17. **A checkpoint moves only after the work it covers has a durable result.** A checkpoint is the stored record of how far the job got. A durable result is an output, a stored rejection or a stored set-aside. If the checkpoint moves first, a crash loses the work without a trace. With copies, it stops at the first item that isn't done, even when later ones are.
18. **An item's identity includes whatever makes a change a new fact.** For an arrival notice, it is the parcel and the day. Without the day, a new date looks like a repeat, and the customer never hears of it. Dropping "duplicates" because their values match loses real changes.
19. **A batch is published as a whole: write it aside, check it, and switch in one step.** Rows that go straight into the live table leave half of the new result and half of the old after a crash. When each item is useful on its own, publish item by item.
20. **Every input declares its format version, and an unknown version is refused.** A field can keep its name and change its unit. Code that guesses from the values reads cents as euros, and nothing complains.

**Batch and stream**
- Check that the input is complete before you publish anything: a row count, a checksum or a last line with a number. To a parser, a file that was cut off ends like any other.
- Let totals, sorts and duplicate checks answer only at the end of the input. Before that, they haven't seen everything. In a stream, the end of a window takes its place.
- Send a corrected total the way the design says: in place of the old one, as a correction, or only once it is final. A reader who adds up every report counts items twice.
- Select what is due and not yet done, not what falls into the last hour. An item that turns up between two runs slips through such slices. The same query also catches up after an outage.
- Group by the time that the design names. Event time is when it happened, processing time is when you saw it. They differ as soon as something is late.
- Start a run only after the last one has finished. Otherwise both pick up the same open items.
- Load reference data once, when the run starts, and log which version it was. A rerun can then give the same answer.

**Queues**
- A queue lets each filter hand on its result as soon as it is ready. Nothing slows the faster one down except the limit.
- A backlog grows by arrivals minus completions. A bigger queue only fills later. The last item in a full queue waits about the limit divided by the completion rate.
- Know what your limit counts. `asyncio.Queue(maxsize=40)` frees a place when a worker takes an item, not when it finishes. With one worker, 41 items are open. Count the ones in progress yourself when memory or a provider's limit depends on them.
- The brake has to reach something that can wait. A query can stop reading. A sender outside can't, so store its item first and process it later. Storing adds no capacity, so build the alert that the design names.
- After an outage, keep the limit. It paces the catch-up.
- Watch the waiting items, the age of the oldest one, the items in progress and the completion rate. An empty queue proves nothing. A filter that throws everything away empties it too.

**Copies and order**
- Copies help only when the work divides, everything they share can take the load, and no items have to run one after the other. Two senders under one account limit send no faster, and twice as many items are in progress.
- **Every change of one key, in order:** give all items of a key to the same copy (partition by key). A missing change stops that key.
- **Only the latest state:** let the sink take an update only when its version is newer, as in `WHERE version < :new_version`. Every writer has to respect it. Steps in between are skipped, so it is no good for a history.
- **An effect that fits the state of this moment:** read the current state just before the effect, and skip an outdated item. A short gap stays.
- **One order for everything:** use one instance. Copies would need a step that holds early items back (Resequencer), and one slow item then blocks everything behind it.
- Pass a reference to a large item, not the item (claim check). Every copy and every queue holds what is in progress. Clean up what the reference points to.

**Retries and outages**
- Retry only what fails for now. Let the delay grow, set a limit, and don't wait after the last attempt. A refusal for good never gets better.
- A timeout doesn't mean "not sent". Treat it as an unknown outcome, unless the provider's contract makes a repeat harmless.
- Handle an outage as one event (circuit breaker). Count the temporary failures in a row across all items, and start again at zero after any other answer. When the count reaches its threshold, stop sending, tell somebody, and end the run with the rest still due. Later runs begin with one trial send. If it goes through, the run sends the rest. If not, the run ends at once.
- Set that threshold above the attempts for one item. With three attempts and a threshold of five, one bad item can't trip it alone.
- Record "still failing" only when the provider has given another answer since, or the run has ended without a trip. Otherwise the first items of every outage are set aside for good.
- Sort out items past their cut-off before the trial send. Otherwise they wait for the provider too.

**Crashes and repeats**
- Expect every item twice, even when the queue product removes duplicates. A filter can hand on its result and fail before it says so.
- Store "set aside" as a final result, like "sent". Otherwise every later run finds the item and sets it aside again.
- When a rejection can't be stored, stop the run. An item without a stored outcome has vanished.
- When a result starts work in another part, store the change and the message in one transaction (transactional outbox). The relay can send it twice, so the receiver has to cope.
- Going back to the old code takes nothing back that is out. Store the run and the tracking identifier with every result, so that the affected items can be found.

An effect that can't be undone gets three steps: claim, call, record. `key` is the primary key of `notice`. It holds the parcel and the arrival day.

```python
import sqlite3
from typing import Callable
from uuid import uuid4

def send_once(db: sqlite3.Connection, key: str, send: Callable[[str], str]) -> None:
    """`send` gets the claim's id and returns a final result, such as "sent" or "refused"."""
    with db:  # claim, or keep the claim that an earlier run left open
        db.execute("INSERT OR IGNORE INTO notice (key, claim) VALUES (?, ?)", (key, uuid4().hex))
    claim, result = db.execute("SELECT claim, result FROM notice WHERE key = ?", (key,)).fetchone()
    if result is None:
        result = send(claim)  # a timeout raises here, and the claim stays open
        with db:
            db.execute("UPDATE notice SET result = ? WHERE key = ?", (result, key))
```

An open claim means that nobody knows whether the notice went out. In the totals, that item is "unsettled". This code sends again under the same id. That is right when the provider recognizes the id, or when the owner prefers two notices to none. Otherwise, as with a refund, stop at an open claim and ask the provider first.

A batch switches in one transaction. A supplier that is held back keeps its old prices, as copies in the new list:

```python
import sqlite3
from typing import Iterable

def switch(db: sqlite3.Connection, new: str, held_back: Iterable[str]) -> None:
    with db:
        db.execute("BEGIN IMMEDIATE")  # the copies, the checks and the switch belong together
        current = db.execute("SELECT generation FROM current_list").fetchone()[0]
        if current == new:
            return  # a rerun stops here, before it deletes the copies
        for supplier in held_back:
            db.execute("DELETE FROM price WHERE generation = ? AND supplier = ?", (new, supplier))
            db.execute("""INSERT INTO price SELECT ?, supplier, sku, cents FROM price
                          WHERE generation = ? AND supplier = ?""", (new, current, supplier))
        db.execute("UPDATE current_list SET generation = ?", (new,))
```

- Put the business checks before the last line, in the same transaction, and raise when one fails. Then nothing has changed.
- Without the early return, a rerun deletes the copies and finds nothing to copy back, because the current list is now the new one.
- The step that writes the new list aside needs the same early return. Otherwise a rerun adds the held-back rows to the live list.
- When you clean up old lists, never delete the current one. The next hold-back copies from it.

**Formats and logs**
- Pass on the fields that you don't use, unchanged. A later filter may need them.
- Give each version its own decoder. Old records can still wait in a queue, or come back in a rerun. So accept both versions first, then switch the senders, and remove the old one when nothing can need it.
- A reason names the field and the rule, never the value: "phone number not in service". Reasons get copied into dashboards, alerts and tickets.

## Steps

Plan:
1. Read the design entry, and the contracts, outcomes and limits that it points to. Write down the contract of each filter that you touch, and what changes in it.
2. Write one example item for every outcome. If a case has no outcome, ask the architect before you build.
3. List every buffer with its limit, every effect with its key, and every read of outside data with its owner.
4. If a filter moves, comes in or goes away, go through rules 10 to 15 and say what changes in the rejections and the effects.
5. Say what the next run does after a crash at each point.

Build:
1. Write the records first, then the pure filters, each with its contract test.
2. Add the lane and the totals check. From then on, every test runs with them.
3. Put the filters together, and send one item for every outcome through.
4. Build the sink last. Test it at every crash point.
5. Keep everything in one process, joined by function calls, unless the design names a queue or a separate host.

Hand over:
1. Give the design engineer the filters in order, the record at each pipe, the outcomes with their totals, the limits and the keys.
2. Say where the code differs from the two patches, and why.

## Tests that prove it

- **Contract of each filter:** input, output and bad input. A pure filter needs no clock, no provider and no database.
- **Every outcome:** one item for each, through the whole pipeline. Check the reasons, not only the numbers.
- **Totals:** the check runs in production too, and a mismatch fails the run.
- **Limits:** build the pipeline and assert that every queue has a maximum size above zero.
- **A move:** run the old and the new order with bad items in the input. The output, the rejections with their reasons, and the effects are the same.
- **A cut-off file:** remove its last lines. The run refuses it, and the old result stays.
- **A rerun:** run the same input twice, and once more after the switch with a group held back. Nothing changes.
- **A crash:** stop after the claim, after the call and after the record. Check what the next run sends.
- **Old after new:** let the older change finish last. The newer one stays.
- **A slow sink:** the source gets ahead by the limit plus the items in progress, and no further.
- **An outage:** let every send fail. Nothing is set aside, and everything is still due.
- **Formats:** an old and a new file with the same items give the same result. An unknown version is refused, and the previous release refuses the new one.

## What a break looks like

| In the code | What you see | Fix |
| --- | --- | --- |
| A module-level dictionary, a cache or a table that one filter writes and another reads | It works until a filter is moved or gets copies | Carry the data in the record, or give it to one filter |
| A broad `except` that goes on with the next item, or a select that counts nothing | The totals don't add up, or nobody checks them | An outcome and a reason for every item |
| A filter that raises for an ordinary bad row | The job stops, and the rows behind it are never read | Send the row to the lane |
| `asyncio.Queue()` or `queue.Queue()` without a maximum size, or a list that only grows | Memory climbs while the sink is slow. The queue never reports that it is full | The limit from the design, and what happens at the limit |
| A queue adapter or serializer that converts units, time zones or formats | A value differs between two filters, and neither changed it | A named filter |
| Text compared or sorted where dates or numbers belong | 10:15 is listed before 9:00 | Typed values until the sink |
| Inserts straight into the live table | After a crash, people see a mix of old and new | Write aside and switch |
| A message or a write before the filter that would have stopped the item | A canceled order gets a message | Move the effect to the end |
| A retry around a call with an effect, without a key | The same message goes out twice | Claim, call, record |
| A checkpoint or an acknowledgment when an item is taken | After a crash, one item is missing | Move it behind the durable result |
| Grouping by arrival time, when the question is when it happened | A late item shows up under the wrong day | Event time, and a rule for late items |
| Several filters that load the same rows | The database is busy with the same query | Merge the filters, or carry the data in the record |
| One large function behind a pipeline framework, or a loop over helpers that change one object | No step can be tested or moved alone | Cut where the rules have different owners. Or call it what it is: one routine |

## When to push back

Bring the proof, not the opinion.

- **An item has no outcome, or two.** Show the item, such as a bad row that doesn't say which supplier it belongs to.
- **A rule needs two filters to commit together.** Show the state between the two commits, and who can see it.
- **The design slows down a source that can't wait.** Show what the sender does when it is refused.
- **The numbers don't fit.** Show the measured rates. The limit divided by the completion rate is longer than the accepted wait, or arrivals stay above completions.
- **Copies won't help.** Show the shared limit, such as the provider's rate for the whole account.
- **The provider can't recognize a repeat and can't say what happened,** and the design doesn't say what to do then. The owner decides between twice and not at all. Don't choose it yourself.
- **A move changes the rejections or the effects.** Show both reports side by side.
- **A queue or a separate host has no named reason,** or the steps always change together. Show what one process or one routine would look like.

## Watch for

- **A quick fix that passes its own test:** a caught exception, a queue "until we size it properly", a faster order, a table read "to save a lookup". Run the test of the whole pipeline before you believe it.
- **A provider or a queue that drops duplicates on its own.** It has another contract than the one it replaces, even when the code fits.
- **A shared filter that gets one more field for one pipeline.** It must not change what it promises to the others.
- **A filter without a memory that still isn't pure.** It looks something up, and the answer changes before the rerun.

## Done when

- Every filter that you touched has a contract test with bad input.
- One test sends an item for every outcome through the whole pipeline.
- The totals check runs in every run, and a mismatch fails it.
- Every queue has a limit, and a test that proves it.
- Every effect has a key, and the crash points are tested.
- A rerun of the same input changes nothing.
- No reason and no log line holds protected data.
- The design engineer has the filters, the records, the outcomes, the limits and the keys.

## Then open

- `cache/concurrency/bounded_queues.md` before you add a queue
- `cache/concurrency/task_scopes.md` when filters run at the same time
- `cache/failure/retries.md` and `cache/failure/circuit_breakers.md` for a sink that calls a provider
- `cache/failure/idempotency_keys.md` for an effect that must not happen twice
- `cache/failure/dead_letters.md` for the store of set-aside items
- `cache/failure/transactional_outbox.md` when a result starts work in another part
- `cache/data/schema_evolution.md` when the format of a record changes
- `cache/storage/functional_core.md` to keep the filters pure
- `cache/running/monitoring.md` for the check that goes out together with a nightly job
- `cache/processing/which_one_fits_processing_and_coordination.md` when you think that the style itself is wrong
