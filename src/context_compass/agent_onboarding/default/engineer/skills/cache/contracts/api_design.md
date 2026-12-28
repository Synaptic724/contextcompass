# API design: coding version

Purpose
- Helps you build network operations that stay right when replies get lost, lists grow, and old callers keep calling.

Use it when
- You write or change a handler, a caller or a contract file for an HTTP, gRPC or GraphQL interface.
- You rename, remove or add a field, a value or an operation that a program outside your release uses.
- You call somebody else's API, and know how it behaves. When you don't, open `cache/contracts/connect_to_another_system.md` first.

## Don't use it when
- The parts call each other inside one program.
- One caller is released together with the provider, and the data isn't sensitive. Then keep only what you can't add later: methods keep their meaning (rule 1), the status tells the truth (rule 2), and lists are paged (rule 6).

## What it looks like in code
The samples use short error types. A real `type` is an absolute address that never changes.

**A create that is safe to repeat.**

```python
import hashlib
import json
import sqlite3
import uuid
from typing import Any, Dict, Tuple

Reply = Tuple[int, Dict[str, Any]]
TABLES = """
CREATE TABLE stock (product TEXT PRIMARY KEY, amount INTEGER NOT NULL);
CREATE TABLE orders (id TEXT PRIMARY KEY, customer TEXT NOT NULL, product TEXT NOT NULL);
CREATE TABLE answers (caller TEXT, key TEXT, fingerprint TEXT, status INTEGER, body TEXT,
                      PRIMARY KEY (caller, key));
"""

def place_order(db: sqlite3.Connection, caller: str, key: str, request: Dict[str, str]) -> Reply:
    """POST /orders. The effect and the answer are saved together, or not at all."""
    fingerprint = hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()
    with db:  # commits at the end, and rolls back after an exception
        db.execute("BEGIN IMMEDIATE")  # a second writer waits here
        earlier = db.execute(
            "SELECT fingerprint, status, body FROM answers WHERE caller = ? AND key = ?",
            (caller, key)).fetchone()
        if earlier is not None:
            if earlier[0] != fingerprint:
                return 422, {"type": "key-reused"}
            return earlier[1], json.loads(earlier[2])
        product = request["product"]
        reply: Reply = (409, {"type": "out-of-stock"})
        taken = db.execute(
            "UPDATE stock SET amount = amount - 1 WHERE product = ? AND amount > 0", (product,))
        if taken.rowcount == 1:
            order_id = f"order-{uuid.uuid4().hex}"
            db.execute("INSERT INTO orders VALUES (?, ?, ?)", (order_id, caller, product))
            reply = (201, {"id": order_id, "product": product})
        db.execute("INSERT INTO answers VALUES (?, ?, ?, ?, ?)",
                   (caller, key, fingerprint, reply[0], json.dumps(reply[1])))
    return reply
```

- You need both protections. The stored answer stops one customer's repeat. The guarded `UPDATE` stops two customers from getting the last item.
- Look the key up together with the caller. Without the caller, one customer can get another one's answer.
- Refuse an invalid request before this function. That refusal isn't stored.
- Where writers don't wait for each other, let the unique key decide. The second copy waits, or gets 409 because the first one still runs.
- As a caller, make the key when the user decides, and save it before the first send. Keep it for every repeat until you have the answer, also when the user presses the button again. What the user orders after that answer is a new order with a new key.
- The header is `Idempotency-Key`, with its value in double quotes. It is still a draft, so your contract has to state the rules: 400 without a key, 422 for the same key with other content, 409 while the first attempt runs, and how long keys are kept.

**A change on an old copy** (it prevents a lost update). Every reply that returns an order carries an `ETag`, a tag for its current state. The caller sends it back as `If-Match`.

```python
from typing import Any, Dict, Tuple

def change_address(orders: Dict[str, Dict[str, Any]], order_id: str, if_match: str,
                   address: str) -> Tuple[int, str]:
    """PATCH /orders/{orderId}. Read, compare and write in one transaction."""
    order = orders.get(order_id)
    if order is None:
        return 404, "not-found"
    if if_match != f'"{order["revision"]}"':
        return 412, "order-changed"
    if order["status"] == "shipped":
        return 409, "already-shipped"
    order.update(address=address, revision=order["revision"] + 1)
    return 200, "changed"
```

- Keep this order: missing, old copy, conflict. A request without `If-Match` gets 428.
- Compare and write in the same transaction. Otherwise two requests both pass the check.
- The tag has to change whenever the reply changes. A revision number is cheaper than a hash.
- After a lost reply, the repeat carries the old tag. If its change is already in, you may answer with success instead of 412.

**A state that gets set.** Act on the change of state, not on the request. The first `PUT` creates the cancellation and answers 201. A repeat answers 200.

```python
from typing import Any, Dict, List, Tuple

def cancel(order: Dict[str, Any], by: str, outbox: List[str]) -> Tuple[int, Dict[str, Any]]:
    """PUT /orders/{orderId}/cancellation. A repeat changes nothing."""
    if "cancellation" in order:
        return 200, order["cancellation"]  # no second refund, and no second message
    if order["status"] == "shipped":
        return 409, {"type": "already-shipped"}
    order["cancellation"] = {"canceledBy": by}
    outbox.append(f"refund {order['id']}")
    return 201, order["cancellation"]
```

**A page of a list.** Continue after the last item, on a sort key without ties. In the database, this is a condition on the sort key, not a number of rows to skip.

```python
from typing import List, Optional, Tuple

Row = Tuple[str, str]  # (placed at, order id): the id makes every position unique

def page_after(rows: List[Row], after: Optional[Row],
               size: Optional[int]) -> Tuple[List[Row], Optional[Row]]:
    """One page, and where to continue. None means that this was the last page."""
    limit = min(size or 20, 100)  # a documented default, and a maximum
    rest = [row for row in sorted(rows) if after is None or row > after]
    page = rest[:limit]
    return page, (page[-1] if len(rest) > limit else None)
```

- Put the position into an encrypted token, or into a short-lived record on the server. Base64 alone isn't enough. People decode it, and then its format is a part of your API.
- Check on every page that this caller may see the list.
- As a caller, stop only when the token is missing. A page can be short before the end. Keep all other parameters the same. A new filter starts again at the first page.

**An error.** `title` stays the same for a type. `detail` helps this caller to fix this problem. Extra fields carry data, such as what else is available.

```python
from typing import Any, Dict, Tuple

def problem(status: int, type_uri: str, title: str,
            **extra: Any) -> Tuple[int, Dict[str, str], Dict[str, Any]]:
    """An error reply. Programs act on `type`, and people read `title`."""
    body = {**extra, "type": type_uri, "title": title, "status": status}
    return status, {"Content-Type": "application/problem+json"}, body
```

**Reading a reply.** Ignore fields that you don't know, have a default for values that you don't know, and never search in `detail`.

```python
from typing import Any, Dict

LABELS = {"home": "Home delivery", "locker": "Parcel locker"}

def order_line(order: Dict[str, Any]) -> str:
    """Reads only what it needs, and has a plan for what it doesn't know."""
    label = LABELS.get(order["delivery"], "Other delivery")
    address = order.get("address")
    return f"{label} to {address}" if address else label
```

**Which answer when.** Choose by what the caller should do next.

| The caller should | Answer |
| --- | --- |
| Fix the request, because it can't be read | 400 |
| Fix the request, because it can never work as sent | 422 |
| Log in | 401 |
| Stop, because it may never do this | 403. Where it is private that the thing exists: 404, the same as for something that doesn't exist |
| Choose something else, or wait until the state changes | 409 |
| Reload, and decide again, because its copy is old | 412 |
| Say which copy it changed | 428 |

**When it is gRPC**
- A deadline can pass after the server did the work. Treat `DEADLINE_EXCEEDED` as silence, and repeat with the same `request_id`. That field belongs to the request message, not to the thing itself.
- Choose the code by the next step. `UNAVAILABLE`: send this call again, with the same `request_id`. `ABORTED`: read again, and start the sequence over. `FAILED_PRECONDITION`: don't repeat until the state has changed. `INVALID_ARGUMENT`: wrong in every state. `UNAUTHENTICATED`: we don't know the caller. `PERMISSION_DENIED`: this user may not.
- Never change the number of a field that is in use. When you delete a field, reserve its number and its name.
- The first value of an enum is zero. Name it `..._UNSPECIFIED`, and give it no other meaning.

**When it is GraphQL**
- "Never null" is a promise. Taking it back is a break. When such a field fails, the null moves up to the next field that may be null, and more of the reply is lost.
- Return an expected refusal as typed data in the result. Outages and invalid queries belong to `errors`. Monitoring has to read `errors` too, because the HTTP status alone doesn't show them.
- Resolvers, the functions that fill the fields, ask the business layer who may see a field. A check in one resolver misses every other path to it.
- Loading the details of each item one by one turns one request into hundreds (the N+1 problem). Collect the identifiers, and load them in one call.
- Limit how deep and how broad a query may go, and page every list.

## Rules
The design version has the same rules, with the same numbers and the same words.

| # | Rule | Reason | What breaks without it |
| --- | --- | --- | --- |
| 1 | A read never changes anything. | Mail scanners, crawlers and caches follow links on their own. An entry in the access log doesn't count as a change | An order gets canceled because a mail program checked the link |
| 2 | A failure never travels as a success. | Retries, monitoring and caches read only the status | A nightly import gets 200 with `"imported": false`, and reports success. In the morning, the prices are wrong |
| 3 | Name things with nouns, and let the method say what happens to them. | For HTTP. Every new verb would need a new address. The one exception is a custom method such as `:cancel`, if the design chose that way for actions. Callers rely on any structure that they can read in an identifier, so keep identifiers opaque (nothing to read in them) | One-off addresses, and callers that take identifiers apart |
| 4 | A thing has one shape, in every reply that returns it. | Callers can use one model for it. Leave a field out only for callers who may not see it | Code that reads the list fails on the single order |
| 5 | Every error has a stable type. Programs act on the type, and people read the text. | Wording changes, and gets translated (`cache/screens/several_languages.md`) | A better sentence breaks every caller that searched the text |
| 6 | Page every list from the first release. | An old caller reads one reply, and never learns that there is more | Paging arrives later, and old callers show the first 50 as if that were all |
| 7 | A page token says where to continue. It never gives access. | Tokens get copied into other sessions | Someone reads page two of a list that they may not open |
| 8 | Everything that a caller may have to repeat is safe to repeat, by its method or by a key. | After a lost reply, the caller can't know whether it worked | Two orders, or "sold out" for the customer who just bought the last one |
| 9 | Refuse a change that was made on an old copy. | Where two people can have the same thing open | The second one to save wipes out the first one's change, and nobody notices |
| 10 | Keep private data out of addresses, errors, page tokens and logs. | Addresses end up in logs, in bookmarks and on screens | Names and phone numbers in the log of every proxy. Exception texts that tell strangers how the server works |
| 11 | Where it is private that a thing exists, "not yours" looks the same as "not found". | A refusal would confirm it. Where a refusal tells nothing new, say "not allowed" | Someone tries order numbers, and learns which ones exist |
| 12 | Check access on every path that reaches the data. | A new entry or query can reach the same field | A private field gets out, though nobody wrote a new endpoint |
| 13 | Nothing breaks within a major version without a recorded decision. | Programs that were written yesterday still run | A tidy-up renames a field. Every server test is green, and phones show "invalid date" |
| 14 | Say in the first version which lists of values can grow. | For values in replies. Callers then build a default from the start | One more value crashes every caller without a default |
| 15 | One description is the reference, and the build checks the code against it. | With a generated one beside a hand-written one, nobody knows which one holds | Code and contract drift apart, and callers believe the wrong one |

## Steps

Plan
1. Read the contract, and find the operations that you touch. If it is silent on an answer, a repeat or who may call, ask the architect.
2. Change the contract file first, before the handler. Write what a schema can't say into the descriptions: who may see a field, what a repeat does, how long keys are kept, which lists can grow.
3. Sort the change with the table below, and put the result into the plan. An addition belongs in the design too, even if it breaks nobody.

| Fine within a major version | A break |
| --- | --- |
| A new operation, a new thing, a new optional field | Anything removed or renamed. A rename is a removal and an addition |
| One more accepted value in a request | A new required field in a request |
| One more value in a reply, if the contract said that the list can grow | A field in a reply that may now be missing |
| | A new type or format for a field, even if it still parses |
| | A new default, or a new option whose default changes what happened before |
| | Paging on a list that had none |

Build
4. Build the handler against the contract, refusals first.
5. Save the effect, the key and the answer in one transaction.
6. Send the details of a crash to the server's log. The reply gets a fixed type.
7. For a break that was agreed: add the new form beside the old one, move every caller, watch until nobody uses the old form, and only then remove it. Announce it in the replies. `Deprecation` takes `@` and the seconds since 1970. `Sunset` takes an HTTP date, and can't be earlier.
8. When a supplier sends you messages (a webhook), check who sent them. Then store each one under the supplier's identifier. A known identifier changes nothing. `cache/failure/endpoints.md` has the whole order.

Hand over
9. Run both checks in the build: every reply against the contract, and the new contract against the last released one. The second one stops on every break, unless a recorded decision names exactly that change.
10. Write into the handover: what changed in the contract, which callers still use an old form, and what no check shows.

## Tests that prove it

| To prove | Do this |
| --- | --- |
| The code keeps the contract | Check what the server really sends, errors included: required fields, types, allowed values |
| A repeat is safe | Send the same key twice: one order, the same reply. Change the content: refused. Use the key as another customer: a new request. Send two copies at the same moment: one effect |
| A canceled order stays canceled once | Cancel twice, and count refunds and messages |
| No lost change | Two callers read, and both change. The second one gets 412 |
| Paging holds | Add and remove an item between two pages. Nothing shows up twice, and nothing is missing. Repeat it with two items that have the same time |
| A token gives no access | Take a token from someone who may see the list, and use it as someone who may not. The answer is a refusal |
| Errors are clean | Force a crash. The status is right, and the reply has no exception text and no private data |
| Reads are reads | Call every `GET`, and compare the stored state before and after. Only the access log may differ |
| Our caller survives growth | Give it a reply with an unknown field, an unknown value, and a missing optional field |
| GraphQL loads in batches | Count the calls to the store for one list |

What green doesn't show: a valid contract can describe a bad API. No check finds a new meaning, a default that changes a search, or an operation that goes around the part that guards a business rule. Read for these yourself.

## What a break looks like

| You see | Look for |
| --- | --- |
| "Invalid date" on phones after a release, with green tests | A reply field that was renamed in place |
| Something got canceled, and nobody pressed the button | A `GET` that changes something, behind a link |
| A job reports success, and the data is missing | A failure under a success status |
| An item shows up twice in a long list, or is missing | `offset` on a list that changes, or a sort key with ties |
| "Sold out" right after a lost connection | A retry without a key, or with a new one |
| Two refunds for one cancellation | Side effects on every request, not on the change of state |
| Someone's edit is gone | No `If-Match`, or a check outside the transaction |
| A customer sees another customer's reply | A key that is stored without its caller |
| A screen crashes after a new value | `LABELS[value]` without a default |

## When to push back
- **An outside provider ignores keys,** or keeps them for less time than the contract promises. Then your side can't make a repeat safe. Bring its terms.
- **The contract asks for something that an operation can't know,** such as "delivered" when the supplier only confirms "accepted".
- **The design wants to hide that a thing exists, and the API is gRPC.** When some users are refused and others not, the code has to be `PERMISSION_DENIED`.
- **A total on a large list.** It costs a second query, and can be out of date when it arrives.
- **A screen needs many requests, again and again.** Show the count. It is a reason to look at the style, or at the shape of that thing.
- **The full version for one caller that is released with you.** Propose the light one.
- **The check reports a break, and no decision names it.** Stop, and ask.

## Watch for
- A framework's habits: errors under status 200, exception texts in replies, a description that nobody reviews.
- A field that you rename while you tidy up. It is a break, even in a small commit.
- A retry loop that makes its key inside the loop.
- In an OpenAPI file, `openapi` is the version of the format, and `info.version` is the version of your document. Callers see neither. They see the major version of the API.

## Done when
- The contract file and the code changed together, and both checks run in the build.
- Every operation has a test for each answer that the contract lists.
- Every repeat, page and old copy has its test.
- No reply, address, token or log line holds private data that doesn't belong there.
- The handover says what the checks can't show.

## Then open
- `cache/contracts/contract_first.md` when you need the list of callers and what each one expects.
- `cache/failure/idempotency_keys.md` when several servers share the stored answers.
- `cache/failure/retries.md` and `cache/failure/timeouts.md` before you call someone else's API.
- `cache/objects/adapter.md` to keep a supplier's API in one place.
- `cache/construction/tests_that_make_up_cases.md` to check a running interface against its description.
- `cache/data/schema_evolution.md` when stored records change along with the contract.
- `subjects/security.md` when private fields or a login are involved.
- `cache/language_models/tools_for_a_model.md` when the caller is a language model, also through MCP.
