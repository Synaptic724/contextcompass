# Hexagonal architecture (ports and adapters): coding version

Purpose
- Build a part whose rules know nothing about frameworks, databases or providers, and prove that every adapter (the code behind a port) keeps its port's promise.

Use it when
- The design entry or the design ticket says that the part uses hexagonal architecture.
- You plan or build a port (an interface that the application defines), an adapter, a stand-in for tests or the wiring.
- You're about to import a framework, a driver or a client library next to a business rule of such a part.
- A rule of such a part can only be tested with a database or a web request running.
- A provider of such a part gets added or replaced.

## Don't use it when

- The part only stores, lists and edits records, and has few rules. Plain framework code is enough, with constraints in the database as the backstop.
- It's a calculation, or a decision on facts that you already have. Write a plain function, not a port.
- The port would have one adapter that passes values straight through, and no test would replace it. Wait for a second technology or a real test need.
- You wrap one outside API in a small package. The package is an adapter. Keep the API's types and errors inside it, and offer a few operations in plain terms. The port belongs to each application that uses the package.
- Somebody wants each adapter behind its own network service. A port is an interface in the code. One process is enough.

If the design asks for one of these anyway, see "When to push back".

## What it looks like in code

The layout is free. The directions aren't.

| Package | Holds | May import |
| --- | --- | --- |
| `domain` | Concepts and their rules | The standard library, except what reaches outside the program |
| `application` | Use cases, commands, outcomes, every port | `domain`, and the same part of the standard library |
| `adapters.driving` | Web handlers, jobs, file imports, callbacks | `application`, types from `domain`, its own framework |
| `adapters.driven` | Storage, providers, the clock, the stand-ins | `application`, `domain`, its own technology |
| `settings` | Reads the configuration | The standard library only. Nobody but `main` imports it |
| `main` | Builds and connects everything (the composition root) | Everything. Nobody imports it |

- Driving adapters call the application. The application calls driven adapters, through its ports. The two kinds never import each other.
- In Python, `os`, `socket`, `smtplib`, `sqlite3`, `subprocess` and `urllib` reach outside the program. Keep them out of `domain` and `application`.
- Let the build check the directions. In Python, import-linter does it: a `layers` rule for the direction, `forbidden` rules for technologies and settings, and an `independence` rule between the two kinds of adapters. In Java, ArchUnit does it. Read the tool's documentation for the exact keys. If your version can't forbid modules of the standard library, cover those with a small check of your own. Add each new framework or client library to the forbidden list.
- When the application gets crowded, split it by business capability first. Each module then has its own `domain`, `application` and `adapters`. Modules call each other only through ports.

**What you choose yourself:** a `Protocol`, an abstract class or a plain function signature for a port. Exceptions or result values for the outcomes, as long as the types belong to the application. With result values, a type checker can show that a channel handles every case. In a small codebase, the channels can be typed against the service class, without an interface of their own.

**A port carries its promise, not only its signature.** The unit of work is a port, too. It keeps all changes of one use case, or none of them.

```python
from typing import Protocol

class Stock(Protocol):
    """What the shop needs from the place that keeps its stock."""

    def reserve(self, sku: str, quantity: int) -> None:
        """Take units out of free stock.

        Promise: never reserves more than is free, even when two units of work
        ask at the same moment. The one that loses gets SoldOut, here or at the
        latest from commit(). StorageUnavailable means that the store didn't
        answer, and that nothing was kept.
        """
```

**A driven adapter keeps the promise at the write.** The check and the change are one statement. The adapter doesn't commit. The original error stays attached for the logs.

```python
import psycopg
from shop.application.outcomes import SoldOut, StorageUnavailable

class PostgresStock:
    def __init__(self, connection: psycopg.Connection) -> None:
        self._connection = connection    # the unit of work opened it, and commits it
    def reserve(self, sku: str, quantity: int) -> None:
        guarded_write = "UPDATE stock SET free = free - %s WHERE sku = %s AND free >= %s"
        try:
            cursor = self._connection.execute(guarded_write, (quantity, sku, quantity))
        except psycopg.OperationalError as error:
            raise StorageUnavailable() from error
        if cursor.rowcount == 0:
            raise SoldOut()
```

**One contract suite runs against every adapter of the port.** The stand-in gets a subclass, and so does `PostgresStock` on a test database.

```python
import pytest
from shop.adapters.driven.in_memory import InMemoryStock
from shop.application.outcomes import SoldOut
from shop.application.ports import Stock

class StockContract:    # each subclass supplies `stock`, with 3 lamps free
    def test_refuses_more_than_is_free(self, stock: Stock) -> None:
        with pytest.raises(SoldOut):
            stock.reserve("lamp", 4)

class TestInMemoryStock(StockContract):
    @pytest.fixture
    def stock(self) -> Stock:
        return InMemoryStock({"lamp": 3})
```

**One place connects everything.** Each process calls it once, when it starts. Test and demonstration variants differ only here.

```python
from functools import partial
import httpx
from psycopg_pool import ConnectionPool

from shop.adapters.driven.payments import HttpPaymentProvider
from shop.adapters.driven.postgres import PostgresUnitOfWork
from shop.application.cancel_orders import CancelOrders
from shop.settings import Settings

def build_cancel_orders(settings: Settings) -> CancelOrders:
    pool = ConnectionPool(settings.database_url, open=True)
    client = httpx.Client(base_url=settings.payment_url, timeout=5)
    return CancelOrders(partial(PostgresUnitOfWork, pool), HttpPaymentProvider(client))
```

**An outside effect whose result the caller needs at once sits between two units of work.** Permission checks are left out here.

```python
from typing import Callable

from shop.application.outcomes import PaymentOutcomeUnknown, PaymentProviderUnavailable
from shop.application.ports import PaymentProvider, UnitOfWork
from shop.domain.orders import RefundState


class CancelOrders:
    """Cancels a paid order and gives the money back."""

    def __init__(self, new_unit_of_work: Callable[[], UnitOfWork], payments: PaymentProvider) -> None:
        self._new_unit_of_work = new_unit_of_work    # a factory: each use gets a fresh one
        self._payments = payments

    def cancel(self, order_id: str) -> RefundState:
        """Return DONE, DUE or UNKNOWN. A job settles DUE and UNKNOWN later."""
        with self._new_unit_of_work() as work:       # 1: the decision and the intention
            order = work.orders.get(order_id)
            refund = order.cancel()                  # state DUE, with a new request key
            work.orders.save(order)
            work.refunds.save(refund)
            work.commit()
        try:                                         # no transaction is open here
            self._payments.refund(refund.request_key, refund.payment_reference, refund.amount)
        except PaymentProviderUnavailable:
            refund.state = RefundState.DUE           # certainly nothing happened
        except PaymentOutcomeUnknown:
            refund.state = RefundState.UNKNOWN       # money may have moved
        else:
            refund.state = RefundState.DONE
        with self._new_unit_of_work() as work:       # 2: what happened
            work.refunds.save(refund)
            work.commit()
        return refund.state
```

- The first commit saves the decision before any money moves. If the process stops before the second commit, the record still says DUE. That is safe, because the job asks first.
- The job takes every refund that is DUE or UNKNOWN and asks the provider by request key (an idempotency key: a unique value that stays the same for every try). "Done" gets recorded. "Still working" waits for the next run. "No record" is sent again, with the same key.
- DUE and UNKNOWN both read "Your money is on its way". Never say that the refund failed.
- If the caller can wait, don't call here at all. Save the intention in the same unit of work, and let a job make the call (an outbox).

**A driving adapter works in this order:**
1. Find out who is asking, from the login or the signature. What that person may do is a rule, so the application decides it.
2. Check the format. Refuse a broken request before the application sees it.
3. Build a command in the application's types, and call the port.
4. Turn every outcome into the channel's own words. Two channels may say it differently.

**Data has three shapes.** JSON, forms, rows and provider payloads stay in their adapter. Commands and results are plain types of the application. Domain objects have behavior. Storage adapters load and save them, and no channel gets one.
- Map in one function for each adapter. A changed table then changes one function.
- Give a driving adapter read-only results, not live domain objects. Otherwise a screen can change an order without a use case.

**Names show the side and the purpose:** `ForPlacingOrders` (driving port), `PlaceOrder` (command), `SoldOut` (outcome), `Stock` (driven port), `PostgresStock` (real adapter), `InMemoryStock` or `RecordingMessageSender` (stand-in). Follow the project's own pattern if it has one. No port has a technology in its name.

## Rules

They hold for each part that the design calls hexagonal. The design version has the same words.

1. **The inside depends on nothing outside.** It imports no framework, driver, client library, adapter, settings or wiring. Why: a change of technology must not reach a rule, and a rule must be testable alone.
   - Breaks: somebody reuses the web request's model as the command, "just this once". Now the rules import the web framework.
   - An import check can't see a call such as `datetime.now()`. If a rule depends on the time, pass in a clock.
2. **Every conversation with the outside goes through a port.** Why: a path around the application also goes around its rules, its permission checks and its log.
   - Breaks: a printable list reads the database straight from the screen. It's read-only and looks harmless, but nobody logs who saw the data.
3. **The application owns every port: its operations, its data types and its outcomes.** Why: the technology has to fit the need. The other way around, each change of the technology reaches the rules.
   - Breaks: the use case is typed against the provider's own client class.
4. **A port is named and shaped by its purpose, never by a technology.** Why: a port that mirrors a table or a provider's API carries their changes inside.
   - Breaks: `send_sms(phone, text)` puts the channel and the length of the text into the rules. `send(message)` leaves both to the adapter.
5. **A driving adapter only translates.** It checks format and identity, calls a port and maps every outcome. Why: a rule that sits in one channel is missing in the others, and the tests of the application don't cover it.
   - Breaks: the web handler works out the discount, and the counter screen works it out differently.
6. **A driven adapter only implements.** It makes no business decision that its port's contract doesn't state. Why: nobody finds a rule that hides in a query, and the tests of the application don't cover it.
   - Breaks: a `WHERE` clause quietly leaves out orders after closing time. If the database has to enforce a rule, the contract says so and a test shows it.
7. **Only the application's own data crosses a port.** No row, request, response or object of a database mapper crosses, and nothing that still needs an open connection. Why: whoever receives it depends on the technology, even when no import shows it.
   - Breaks: a port takes `dict[str, Any]` in the shape of a row. The import check stays green, while every caller has to know that status 2 means "canceled".
8. **The adapter that sees a technology's error translates it.** "Not now", "never" and "unknown" stay different outcomes. Why: the use case acts differently on each, and "failed" instead of "unknown" invites a second payment.
   - Breaks: `None` means both "not found" and "down". Or a mistake in your own request is reported as an outage. Let your own mistakes surface.
9. **Adapters are chosen and connected in one place outside the application, once, at startup.** Why: scattered wiring hides the whole, and a choice for each request is a path that nobody reviews.
   - Breaks: a service builds its own adapter, asks a container or reads the environment. Or a test header picks a stand-in in production.
   - A container or the framework's own dependency system is fine at the edge, as long as the inside never sees it. For a dozen objects, connecting them by hand is shorter.
10. **Every use case can run with no real adapter at all.** Why: only then can a test produce every outside failure on demand.
    - Breaks: a test of a rule has to start a server or a database.
11. **Adapters that stand in for one another pass the same contract tests.** Why: a test with a stand-in proves something only if the stand-in behaves like the real thing.
    - Breaks: the stand-in stores everything it gets. All tests pass, and production sells the last lamp twice.
12. **One use case is one unit of work, and only the use case commits it.** Two exceptions: an outside effect whose result the caller needs at once has one unit of work before the call and one after it, and a job that works off many items has one for each item. Why: only the use case knows what belongs together.
    - Breaks: the repository commits inside `add`. The next step fails, and an order exists without its confirmation.
    - Give the service a factory, not a unit of work. Each use needs a fresh one.
    - One operation of a port can also save everything that belongs together, with the answer to the request and the messages. Then that call is the commit, and the adapter runs one transaction for it.
13. **No transaction stays open during a call to another system.** Why: the call can take seconds while the transaction holds a connection and locks, and its effect can't be rolled back anyway.
    - Breaks: the message goes out, then the transaction rolls back. The customer has a confirmation for an order that doesn't exist.
14. **A promise about simultaneous requests is kept at the moment of the write.** Why: two requests can both check, both find nothing wrong and both write.
    - Breaks: a `SELECT` that looks for a conflict, then an `INSERT`.
    - Three ways to keep it: a constraint in the database, a lock that every writer takes in the same order, or a check and a change in one conditional write. Only the constraint also stops another program that writes to the same table.

## Steps

**Plan**
1. Read the design entry and the contracts of the ports you touch. Walk through the use case, and write down each thing it needs from outside. If a need has no port, ask the architect before you build.
2. List every adapter of each port you touch: the real ones, the stand-ins and the channels. A new outcome has to reach all of them.
3. For each promise, write down what keeps it and which test shows it.
4. Write down what one unit of work covers. Mark each call to another system, and what the user hears when its outcome is unknown.

**Build**
1. Start with the thinnest real path: entry point, use case, real storage. Test it through the entry point. Tests that call the objects inside can all pass while nothing works that a user can reach.
2. Write the port, with its outcomes and its promise.
3. Build the use case against stand-ins.
4. Write the contract suite. Run it against the stand-in, and build the real adapter until it passes too.
5. Add a race test for each promise about simultaneous requests.
6. Build each driving adapter against a stub application, with the exact input that real clients send.
7. Connect everything in the composition root. Run one harmless operation through the real entry point.

**Hand over**
- Tell the design engineer which ports, outcomes and adapters are new or changed, and what keeps each promise.
- Name each rule that sits in two places on purpose, such as in the code and in a constraint.
- When the context docs are updated, check the list of ports and the place where each promise is kept.

**Pull a port out of existing code**
1. Find every place where the inside calls the technology.
2. Write down what the use cases need from it, in the application's words. That is the port, with its outcomes.
3. Move the existing calls behind the port, and don't change what they do. That is the first adapter.
4. Write a stand-in and a contract suite. Run the suite against both.
5. Pass the adapter in from the composition root, and delete the direct import.
6. Delete its line from the list of recorded breaks. Then it can't come back unnoticed.

**Turn the import check on in old code:** record today's breaks one by one, each with an owner and a reason. Never leave out a whole module. A break that comes back after its repair is a new one.

**Change a port, after the design has changed:** if everything is released together, change the port and all its adapters in one commit. If some callers are released separately, add the new form beside the old one, move the callers one by one, and then remove the old form.

## Tests that prove it

| Kind | It runs | It proves | It doesn't prove |
| --- | --- | --- | --- |
| Domain | Functions and objects | The logic of a rule | Ports, adapters, wiring |
| Application | Use cases through driving ports, with stand-ins | Rules, outcomes, what happens in each failure | That the real adapters behave like the stand-ins |
| Contract | One suite for each driven port, against every adapter | That they agree on the listed cases | Cases that aren't listed, simultaneous calls |
| Integration | One real adapter against the real technology | SQL, constraints, error translation, the race | Wiring |
| Driving adapter | One channel against a stub application | Right command, right answer for every outcome, broken formats refused | What the application does |
| End to end | The whole system through its real entry point | That everything is connected | Every branch |

- **The race test.** Open two units of work in two threads. Hold both until both are open. Let each take the last lamp and commit. Expect one success and one `SoldOut`, on the real database.
- An adapter that checks first and writes later passes every contract test, because those make one call at a time. It can even pass the race test by luck. To expose it, pause it between its check and its write, so that both checks happen before either write.
- **A stand-in** keeps the port's promise, one call at a time. It stores copies and returns copies. If it returns the stored object itself, a test passes even when the code forgets to save. It can also fail on demand.
- Use a fake (it really works, in memory) for a port with state. Use a spy (it records what it was asked to do) for a port that only sends something out.
- Put refusals and failures into the contract suite, not only the good case.
- Replace only ports that you own. A mock of the provider's client only proves that you call it the way you think it works. Test the real adapter against the provider's test mode.
- Don't check the exact order of repository calls when nobody depends on it. Such a test breaks with every harmless cleanup.
- Keep integration and end-to-end tests few. Give each one a job that only it can do.

## What a break looks like

| You find | Rule | Do this |
| --- | --- | --- |
| A framework, driver or client import in `domain` or `application` | 1 | Make a type of your own, and translate in the adapter |
| A driving adapter that imports a driver or a driven adapter | 2 | Add an operation to a port, and go through the application |
| A technology's word in a port's name, parameter or outcome | 4 | Name the need, and move the word into the adapter |
| `dict`, `Any`, a row or a query object in a port, or a column name in a use case | 7 | Give the data a type, and map it in one place |
| A condition about policy in an adapter, or two channels that decide differently | 5, 6 | Move the rule inside |
| A driver's exception inside, or a return value with two meanings | 8 | Give each case its own outcome |
| `os.environ`, a container or a concrete adapter inside | 9 | Pass it in through the constructor |
| `commit()` in a repository or in a channel, or a provider call inside a unit of work | 12, 13 | Move the commit. Use an outbox, or two units of work |
| Service methods that only forward | - | Look for the rules in the adapters, and move them in. If there are none, push back |
| A new exception in the import check, or a contract test that is skipped | 1, 11 | Undo it. Fix the code, or ask for a design change |

## When to push back

| What you found | Bring this proof | Ask for |
| --- | --- | --- |
| One adapter passes values straight through, and no test replaces it | Its adapters, and the tests that use a stand-in | A plain function instead of the port |
| The real technology can't keep the promise | A contract or race test that fails against it, or the provider's documentation | Another promise, or another technology |
| Something happens that no outcome covers, such as a lost reply | The case, and what the user would wrongly hear | A new outcome, and what each channel says |
| A list loads its objects one by one | The number of queries for one screen | A read-only query port: one question, one query, plain results |
| Every service method only forwards | The methods, and that no rule sits in an adapter | Plain framework code for this part |
| The use case needs something that no port offers | The step of the use case | A new operation or a new port |

- Don't add or change a port on your own. Channels, stand-ins and other people's work depend on its contract.
- These aren't proof: "only this once", "it's read-only", "the build has to be green".

## Watch for

- **Which failure means unknown?**
  - The connection was refused, or it timed out before it opened: nothing happened. Report "not now".
  - The provider says "too many requests", or documents its answer as "not processed": nothing happened. Report "not now".
  - You waited for the answer and it timed out, the connection dropped after you sent, or the server reported an error of its own: it may have happened. Report "unknown" if a repeat does harm. If the port tolerates a repeat, as for a message, "not now" is fine.
  - The connection broke during a commit: "unknown".
  - Which answers prove that nothing happened depends on the provider. Look it up in its documentation.
- **A mapping that invents facts.** If a value is missing, refuse it or report it. Don't fill in a default. Refuse a time without a time zone, and don't guess one.
- **A new status that stops halfway.** It has to reach the rule, the stand-in, the constraint in the database, the contract suite and every channel. If the constraint doesn't know it, a released item can stay blocked forever.
- **A file with bad rows.** A row that can't be read is a format problem, and the adapter handles it. A row that the application refuses is a rule. Report the two separately. The design says whether the rest of the file still counts. If it doesn't say, ask.
- **A job that does it twice.** It sends, and stops before it saves "sent". The next run sends again. Accept that, or pass a key that lets the provider drop the repeat. Callbacks can come twice as well.
- **A stand-in and code with the same mistake.** If you write both, both can be wrong in the same way, and the tests pass. Run the suite against the real adapter. Have somebody else write or check what it expects.
- **A service that remembers.** One service object serves many requests. Keep nothing in it that belongs to one of them.
- **A green import check.** It proves only that no listed import is there. It doesn't see imports by name at runtime, rules in adapters, a broken promise or wrong wiring. Folder names prove nothing.

## Done when

- The import check and the type check pass, with no new exception.
- Every outcome of each port you touched has an answer in every channel, with a test.
- The stand-in and the real adapter pass the same suite, refusals and failures included.
- Every promise about simultaneous requests has passed a race test on the real technology.
- No call to another system happens inside a unit of work.
- One operation ran through the real entry point with the real wiring.
- The design engineer knows what changed.

## Then open

- `cache/storage/unit_of_work.md` and `cache/storage/repository.md` for the storage ports, and `cache/storage/data_mapper.md` for the mapping.
- `cache/failure/transactional_outbox.md` when an effect can wait, and `cache/failure/idempotency_keys.md` when a repeat does harm.
- `cache/storage/functional_core.md` when the inside is mostly calculation.
- `agent_onboarding/default/engineer/skills/testing_discipline.md` for the test plan, and `subjects/rules_that_must_never_break.md` for the race.
- `subjects/changing_what_exists.md` when you pull ports out of running code.
- `cache/judging/conformance.md` to set up the import check on old code.
