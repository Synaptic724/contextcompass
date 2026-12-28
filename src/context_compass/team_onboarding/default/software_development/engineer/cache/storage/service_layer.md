# Service Layer: coding version

Purpose
- Give all callers the same named operations, with the same results and the same follow-up.

Use it when
- Several kinds of callers, such as a website, a service desk and incoming messages, need the same operation.
- The design entry or the design ticket names Service Layer for this part.
- One operation has several effects that belong together, and callers arrange them one by one.
- There is one kind of caller today, and the plan already has the next one.

## Don't use it when
- One kind of caller gets a simple answer from one local query. Call a named query function directly.
- The layer would only pass calls on, with the same entry and the same guarantees as the code behind it.
- The goal is to make a call remote. That is a separate decision, and it changes what can fail. Start with local calls.

## What it looks like in code
An operation looks things up, asks for the decision, arranges what follows, and answers with one of its results.

```python
import sqlite3
from enum import Enum


class CancelResult(Enum):
    CANCELED = "canceled"
    ALREADY_CANCELED = "already canceled"
    STALE = "changed since you saw it"
    UNKNOWN = "unknown order"
    REFUSED = "too late to cancel"


def decide_cancel(status: str) -> CancelResult:
    """The shop's rule. It knows no caller and no table."""
    if status == "canceled":
        return CancelResult.ALREADY_CANCELED
    return CancelResult.CANCELED if status == "open" else CancelResult.REFUSED


def cancel_order(db: sqlite3.Connection, reference: str, revision: int) -> CancelResult:
    """Cancel, free the stock and leave the refund as work to do. All of it commits together."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT status, revision FROM orders WHERE reference = ?", (reference,)).fetchone()
        if row is None:
            return CancelResult.UNKNOWN
        if row[1] != revision:
            return CancelResult.STALE
        result = decide_cancel(row[0])
        if result is CancelResult.CANCELED:
            db.execute("UPDATE orders SET status = 'canceled' WHERE reference = ?", (reference,))
            db.execute("DELETE FROM holds WHERE order_ref = ?", (reference,))
            db.execute("INSERT INTO refund_tasks (order_ref, revision) VALUES (?, ?)", (reference, revision))
    return result
```

The results are the contract with the callers. Write them down with their conditions:

| Result | When | What is saved |
| --- | --- | --- |
| Canceled | The revision is the current one, and the order is open | Status, stock and refund task, together |
| Already canceled | The revision is the current one, and the order was canceled before | Nothing |
| Stale | The order exists, with another revision | Nothing |
| Unknown | No order has this reference | Nothing |
| Refused | The revision is the current one, and it's too late to cancel | Nothing |

- `decide_cancel` holds the rule. `cancel_order` coordinates.
- The money doesn't move here. The operation records the refund as work to do, and a worker reports how it went.
- Canceling leaves the revision as it is. So a repeated request gets `ALREADY_CANCELED` and not `STALE`.
- Plain functions can be the whole layer. Make a class when it has a responsibility of its own.
- The sample leaves out who is asking. A real operation also gets the verified user, and no channel may skip that check.

Each channel has an adapter. It translates the input on the way in and the result on the way out.

```python
def cancel_from_website(db: sqlite3.Connection, reference: str, revision: int) -> str:
    """Every refusal gets the same answer, so the page never shows which order numbers exist."""
    result = cancel_order(db, reference, revision)
    if result in (CancelResult.CANCELED, CancelResult.ALREADY_CANCELED):
        return f"Your order: {result.value}."
    return "We can't cancel this order online. Please reload the page or call us."
```

The adapter of the service desk can show all five results, because its staff may know them. The operation is the same.

The layer comes in two forms:
- **Domain facade.** The layer is thin, and a Domain Model has the behavior.
- **Operation script.** The layer holds more of the procedure, and asks the model for the business decisions.

While the rules are small, the operation can simply be a Transaction Script.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Each operation is named after what the caller wants, and lists every result the caller can get. | Callers build on the results. | A late request and an unknown order look the same, and the caller guesses. |
| The layer coordinates. The rules stay in the component behind it. | A rule that stands in two places gets changed in one. | The service and the model give different answers. |
| When the design promises several effects together, they commit in one transaction. | A failure can come between two writes. | The order is canceled, and its stock stays on hold. |
| Each rule has one owner, and every path that writes the data goes through it. | A channel that sets the status itself does one part of the operation. | The order looks canceled, and nobody arranged the refund. |
| When a request can arrive late, it carries the revision that its sender saw. | The order may have changed since. | An old "cancel" hits an order that the customer has changed since. |
| Report success after the commit, and leave deliveries to a worker. | The commit is all that the operation can promise. The provider can still fail. | The caller hears "refunded", and no money ever moves. |
| Formats and disclosure belong to the adapter. | Each channel has its own format, and its own limits on what it may reveal. | A change to the website changes the operation for everybody. |

## Steps
Plan:
1. List who asks for the operation, what each of them sends, and what has to follow.
2. Write the results in a table, each with its condition and what is saved. Include the late, the repeated, the unknown and the refused request.
3. Say what commits together, and what a worker does afterward.
4. Find the paths that write the same data around the operation.

Build:
5. Write the operation. Ask the component behind it for the business decision.
6. Write one adapter for each channel.
7. Move the paths from step 4 onto the operation.

Hand over:
8. Put the table of results on the design ticket. Say which channels use the operation now.

## Tests that prove it
- For each result: the answer, and then the order, the stock and the refund task in storage.
- A late revision and an unknown reference change nothing at all.
- The same request twice: the second one adds no second refund.
- A failure in the last write: nothing of the operation is saved.
- The accepted and the refused results again, through each adapter. A public adapter must not give away more than it may: compare its answers for an unknown, a stale and a refused order.

## What a break looks like
- A channel sets the status itself. The order looks canceled, the stock stays on hold, and no refund is waiting.
- There is one service for each table, with an operation called `update`. The callers have to put the use case together.
- One large service holds the rules, the SQL and the parsing of requests. Unrelated changes collide in it.
- The service repeats a check that the model behind it already makes.
- The operation calls a provider and then commits.

## When to push back
The design fixes the operations, their results, and that coordination happens at this boundary. The framework, the layout of classes and the way the transaction is made are yours to choose.

- A result is missing. Show the request that has no honest answer, such as one that arrives after the order changed.
- The layer only passes calls on. Show that the operation behind it has the same entry and the same guarantees. Before you remove the layer, test the real entry paths and what they save.
- The design promises an outside effect as part of the answer, such as "the money is back". Show that the provider can fail after the commit.

## Watch for
- **A domain service is something else.** It decides a piece of business policy that no single object owns, such as which customer gets a freed item first. The Service Layer knows the operation, its results and its follow-up.
- **A success that is only half true.** Test the follow-up as well as the status.
- **An old answer to a new state.** Compare revisions before you decide, not after.

## Done when
- Every caller of the use case goes through the same operation.
- Each result has a test that looks at the stored effects, not only at the answer.
- No rule stands in both the layer and the component behind it.
- The table of results is on the design ticket.

## Then open
- `cache/storage/transaction_script.md`: the operation is a short procedure.
- `cache/storage/domain_model.md`: the decisions behind the operation have grown.
- `cache/storage/unit_of_work.md`: one operation changes many objects.
- `cache/failure/transactional_outbox.md`: you record outgoing work in the same transaction.
- `cache/failure/idempotency_keys.md`: the same request can arrive twice.
- `cache/dependencies/hexagonal.md`: the design asks for ports and adapters around the operations.
