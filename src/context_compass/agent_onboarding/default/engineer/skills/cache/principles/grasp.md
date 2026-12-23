# GRASP: coding version

Purpose
- Put each rule in the one place that has its facts, so that the next change is one edit and no copy is forgotten.

Use it when
- You are about to write a business rule, and the easiest place is the file that you already have open.
- The design entry or the design ticket names GRASP.
- The same condition already exists somewhere else.
- You add a second channel, a new kind of something, or a call to an outside provider.
- A business rule can only be tested with a database, a network client or a web framework running.
- You want to add a layer, an interface or a "service", and you don't know whether it earns its place.

## Don't use it when

- **One request has a few rules, and no other request needs them.** Write one procedure for it (Transaction Script). That is a pattern with a name, not a mistake. It stops being enough when a second request needs one of its rules.
- **A check is one line and has one user.** Leave it where it is.
- **The code runs once, or it is a small tool that one person keeps.**
- **You are looking for speed.** Layers usually cost nothing that you can measure. Where one request makes many small reads, keep the rule in its home and load everything it needs with one query. Measure first.

When the design names the home of a rule, that choice is made. Build it there, or push back with proof.

## What it looks like in code

GRASP is nine principles for deciding which code gets which job. A "part" is the code that has a job. It can be a class, or a module of functions over values that never change. The "home" of a rule is the part that holds it.

| Role | In code |
| --- | --- |
| **Channel** | A web handler, a counter screen, a message from a provider, a timer. It reads its own input, makes one call and shows the answer. |
| **Controller** | One function or method for each request. It finds the parts, calls them in order and returns the outcome. What belongs to one request stays in arguments. |
| **Information Expert** | The facts and the rule in one place. Others ask it a question. They don't read its fields to work out the answer themselves. |
| **Creator** | One operation that checks the rules and then builds the thing. |
| **Store** (a Pure Fabrication, an invented part) | One transaction, with a constraint, or with a lock that it takes before it checks. It accepts or refuses. |
| **Gateway** (an Indirection, a part in between) | The only code that imports the provider's client and knows its codes. |
| **Versions** (Polymorphism) | Classes with the same operation. Or plain functions in a dictionary, when each version is one operation. |
| **Selector** | The one place that chooses the version. The dictionary can be that place. |

A shop takes items back, on the web page and at the counter. This is all the structure that it needs:

```python
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Callable, Optional

RETURN_DAYS = {"standard": 30, "food": 2}  # policy: the shop manager decides it


@dataclass(frozen=True)
class Return:
    order_id: str
    item: str


@dataclass(frozen=True)
class Order:
    """Has the facts about its items, so it decides what can come back and creates returns."""

    order_id: str
    delivered: date
    kind_of: dict[str, str]
    returned: frozenset[str] = frozenset()

    def propose_return(self, item: str, today: date) -> Optional[Return]:
        last_day = self.delivered + timedelta(days=RETURN_DAYS[self.kind_of[item]])
        if item in self.returned or today > last_day:
            return None
        return Return(self.order_id, item)


def return_item(order: Order, item: str, today: date, accept: Callable[[Return], bool],
                refund: Callable[[Return], str]) -> str:
    """Controller. The web page and the counter both call it, and it decides nothing."""
    proposed = order.propose_return(item, today)
    if proposed is None or not accept(proposed):
        return "refused"
    return refund(proposed)  # "paid", "declined" or "unknown"
```

- A kind of item without a row in the table is an error. Nobody has decided thirty days for it.
- `item in self.returned` is only the quick check. This copy of the order can be old, so the store makes the promise.
- `accept` is the store and `refund` is the gateway. In a test, each one is a small function.
- "refused" stands for "too late" and for "already returned" here, to stay short. Keep the two apart when the caller says something different for each.

The store makes the promise "once". Its key does the work, so two counters can't both succeed:

```python
import sqlite3


def accept_return(db: sqlite3.Connection, order_id: str, item: str, request_id: str) -> str:
    """Say "new", "repeat" or "refused". The table's key is (order_id, item)."""
    try:
        with db:  # one transaction for the return and its request id
            db.execute("INSERT INTO returned VALUES (?, ?, ?)", (order_id, item, request_id))
    except sqlite3.IntegrityError:
        saved = db.execute("SELECT request_id FROM returned WHERE order_id = ? AND item = ?",
                           (order_id, item)).fetchone()
        return "repeat" if saved == (request_id,) else "refused"
    return "new"
```

- The controller above leaves repeats out, to stay short. With them it needs all three answers. Start the refund only on "new". Save together with the return that a refund is owed, or a crash between the two loses it. On "repeat", give the first answer again, so save that answer beside the identifier. When none is saved yet, the answer is "unknown".
- Look the identifier up before you ask the order. After the first request the order says "already returned", and a customer who clicked twice would be told that it failed.
- When the store refuses, throw the proposal and the old copy of the order away, and report the refusal.
- When the store gives a new thing its number, it does so when it accepts. The creator still decides what is proposed.

The gateway is the only code that knows the provider's codes:

```python
from typing import Callable

ANSWERS = {0: "paid", 51: "declined", 54: "declined"}


def refund_to_card(post: Callable[[str, int], int], card: str, cents: int) -> str:
    """Say "paid", "declined" or "unknown"."""
    try:
        code = post(card, cents)
    except TimeoutError:
        return "unknown"
    return ANSWERS.get(code, "unknown")  # a code that nobody has seen is not a refusal
```

**The lightest protection that is enough,** in this order:
1. Values in a table.
2. A plain value instead of a whole object.
3. A function that is passed in.
4. A small interface with several versions.
5. A gateway in front of an outside party.
6. A published interface between teams. It costs the most, because it has to stay the same.

## Rules

The architect's version has the same rules in the same words. Use the numbers when you argue.

1. **One way in** (Controller). Every request from outside has one controller, the first part behind the screens. Every channel goes through it. It coordinates the work and decides nothing itself. With one channel and one part to call, leave the controller out until a second channel appears.
   - Why: when each channel has its own order of calls, a rule gets fixed in one channel and stays wrong in the other.
   - What breaks: the counter accepts what the web page refuses, for the same order on the same day.
2. **A rule lives with its facts** (Information Expert). The part that has the facts for a rule holds the rule, and no other code repeats it. When the facts are spread, each part answers for its own facts, and the controller puts the answers together. A tiny rule with one user can stay where it is used.
   - Why: every copy has to be found when the rule changes. And code that unpacks another part's data has to change when that data is stored in another way.
   - What breaks: one copy forgets a condition. Read alone, each copy looks right.
3. **Some jobs don't follow the facts** (Pure Fabrication). A part with business rules doesn't get a job that would tie it to a database, a provider or a framework, or that would give it an unrelated reason to change. It says what has to happen and when. Another part does it.
   - Why: otherwise the part with the most important rules changes whenever the provider, the tables or the framework change.
   - What breaks: you have to patch a network client to test a rule about dates.
4. **Only the one true record can promise "once".** When several people can act at the same moment, the store that holds the one true record makes the promise. It checks and saves in one step, so that no other writer gets in between. A check in memory may stay, for a quick and helpful answer. Everything in memory is a proposal until the store accepts it.
   - Why: every request can hold its own copy, loaded before the other one saved. Both copies say yes.
   - What breaks: one lamp is refunded at two counters. Both requests did the check, and both checks passed.
5. **A repeat changes nothing.** When a request can arrive twice and a repeat would do harm, it carries an identifier, and the store saves that identifier in the same transaction as the change. A repeat gets the first answer, and nothing else happens.
   - Why: the controller and the part with the rule see one call at a time. Only the store can know that this request was here before.
   - What breaks: a double click, or a message that a provider sends again, pays twice.
6. **Having the facts is not the right to decide.** When a rule is somebody's policy, the code applies it the way that person decided it, and never fills a gap with a guess. The policy is kept as data or in one small place, and the design names the person.
   - Why: the facts say what happened. They don't say what the business wants.
   - What breaks: a reply that nobody planned for counts as a yes, because that looked sensible. Nobody agreed to it, and nobody knows about it.
7. **The part that keeps a thing creates it** (Creator). The part that contains or records a thing creates it, and refuses one that would break its rules. When creating it is complicated or depends on its kind, a factory does it. A plain value is made where it is used.
   - Why: that part knows the thing already, so no new dependency appears. And a thing that breaks the rules never exists.
   - What breaks: handlers, scripts and tests build the thing themselves, each with its own setup. A new field means finding all of them.
8. **Different behavior gets its own version, different numbers get a table** (Polymorphism). When kinds need different code in several places, each kind has its own version behind one operation with one promise, and one place chooses the version. When kinds differ only in values, they are rows in a table. One condition in one place stays a condition.
   - Why: with the same condition in many places, a new kind means finding all of them. With a class for each number, there is more to read and nothing to gain.
   - What breaks: one place is missed, and it fails when the first item of the new kind gets there. Or one version raises an error where the others return an answer.
9. **An invented part has one job and takes no rule with it** (Pure Fabrication). A part that doesn't come from the business, such as a store or a gateway, has one job that fits in one sentence. It never reads another part's data to decide something for that part.
   - Why: you invent a part to keep technical work away from the rules. A "rules service" does the opposite. It takes the rules away from their facts.
   - What breaks: the part with the facts becomes a bag of data. Any code can use that data and skip the rule.
10. **Unknown stays unknown** (Indirection). A gateway turns an outside party's answers into our own words. No answer, or an answer it has never seen, becomes "unknown". It never becomes a success, and it never becomes a refusal.
    - Why: a gateway can translate an answer. It can't know what the provider didn't say.
    - What breaks: a timeout that counts as "paid" leaves a customer without money. A timeout that counts as "declined" can pay the customer twice.
11. **Protect what varies now** (Protected Variations). Put a stable promise around what varies today, and around what isn't under our control. The promise includes what each failure means. Leave a change that is only a guess unprotected, unless preparing for it costs almost nothing now and a lot later.
    - Why: you can see the shape of what varies today. With a guess, you guess twice: whether it comes, and what it looks like.
    - What breaks: the wrong interface has to be read, tested, and then torn out. And an interface whose signature stays the same while an answer changes its meaning protects nobody.
12. **Keep a rule whole** (Low Coupling, High Cohesion). Cut a dependency on something that changes for outside reasons. Accept a dependency on something that is stable and in the same hands. Never split one rule over parts that would then always have to change together.
    - Why: the number of dependencies isn't the point. The point is what else you have to edit and test when something changes.
    - What breaks: half of the rule changes, and the other half doesn't.
13. **Structure earns its place.** Take out a layer that only forwards. Take out an interface that has one version, no stand-in in any test, nothing outside our control behind it, and no other team on the other side.
    - Why: each layer is one more file to open and one more place for a bug, and these remove no dependency.
    - What breaks: nothing, and that is why they stay. Look for them on purpose.
14. **When the facts move, the rule moves with them.** A part that has to fetch most of its facts from other parts is no longer the right home for the rule.
    - Why: it has become a caller, and it depends on every part that it asks.
    - What breaks: a change in any of those parts reaches a rule that isn't about them.

## Steps

**Plan**
1. Take the homes from the design entry and the ticket. Put the other jobs in a table: job, home, reason.
2. Write the contract of the request: what has to be true before, what has changed after, and every refusal. If a correct caller can still run into a case, because someone else changed the facts in the meantime, it is a refusal. If only a broken caller can cause it, it is an error.
3. Give every new thing a creator. For every refusal, name the part that has the facts behind it.
4. Search for copies of each rule that you touch. Say which ones will be gone.
5. Write the calls in their order, for one success and for one refusal. Each call is a dependency. Cross out what isn't needed.
6. Say what happens when two people ask at once, when the request arrives twice, and when an outside party doesn't answer. If the design doesn't say it, ask before you build.

**Build**
1. Test each rule in its home, without a database or a provider.
2. Keep each channel to three things: read its input, make one call, show the answer.
3. Pass outside work in as a function first. Write an interface when several callers share it.
4. Choose between versions in one place, as early as possible. The rest of the code never asks which version it has.

**Build, when the rule already exists in several places**
1. Pick one rule. Write tests for what it does today.
2. Compare its copies. When two differ, don't choose. Ask the architect which one was meant.
3. Move the rule to the part with the facts, behind one operation.
4. Point every copy at that operation. Then delete the copies.
5. Take provider calls out of the parts with rules, one provider at a time.

**Hand over**
- Say which part holds each rule now, which copies are gone, and which are still there.
- Say which answers or failures have a new meaning.
- A move that changes no home and no promise in the design needs no change to the design. A move that changes one goes to the architect before you build it.
- Name the layers and interfaces that you took out.

## Tests that prove it

| What has to hold | The test |
| --- | --- |
| Every channel gives the same answer | Send the same facts through each channel, with at least one refusal. |
| The rule needs nothing from outside | Call its home directly. No database, no network, nothing patched. |
| Nothing that breaks the rules gets created | Ask for it. It is refused, and nothing is left behind. |
| "Once" holds against an old copy | Send two requests that both passed the check in memory. The store takes one and refuses the other. |
| A repeat changes nothing | Send the same identifier twice. Same answer, one change, one refund. |
| Every version keeps the promise | Run one set of cases on every version, failures included. |
| Unknown stays unknown | Give the gateway a success, a refusal, a code that nobody has seen, and a timeout. |
| The pieces fit together | Run one request through all the real parts. |
| Parts with rules stay clean | Check their imports in the build. |

The store against an old copy and a double click, with `accept_return` from "What it looks like in code":

```python
import sqlite3


def test_an_item_comes_back_once() -> None:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE returned (order_id TEXT, item TEXT, request_id TEXT,"
               " PRIMARY KEY (order_id, item))")
    assert accept_return(db, "A1", "lamp", "web-1") == "new"
    assert accept_return(db, "A1", "lamp", "web-1") == "repeat"  # the customer clicked twice
    assert accept_return(db, "A1", "lamp", "counter-9") == "refused"  # the counter had an old copy
```

- This test sends one request after the other. It shows where the check is, not a real race.

The import check:

```python
import ast

FORBIDDEN = {"sqlite3", "flask", "card_provider"}


def forbidden_imports(code: str) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Import):
            names |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return names & FORBIDDEN
```

- Test the check itself, on clean code and on each way to write a forbidden import. A check that passes says something only about the spellings that it was tested on.
- It misses relative imports and names that are given to `importlib`.

## What a break looks like

| In the code | What it breaks | Repair |
| --- | --- | --- |
| The same condition in two channels, and one of them differs | Rule 2 | Move it to the part with the facts. Point both at it. |
| `order.kind_of` or `order["kind_of"]` read outside the order to decide something | Rule 2 | Give the order an operation that answers the question. |
| A business rule in a web handler | Rule 1 | Move it behind the controller, to its home. |
| A controller that computes, or that every change edits | Rule 1 | Move the rules to their homes. Split it by use case. |
| `Return(...)` built in handlers, scripts and tests | Rule 7 | Build it in one operation that checks the rules. |
| A provider's client imported by the part with the rules | Rule 3 | Pass the work in, or put a gateway in between. |
| SQL that reads, then a condition in code, then SQL that writes, with no constraint and no lock | Rule 4 | A constraint, or a lock that is taken before the read. A transaction alone can let both writers through. |
| `if kind == "card"` in several files | Rule 8 | One operation, a version for each kind, one selector. |
| `isinstance(refund, CardRefund)` in the caller | Rule 8 | Put the case into the operation or its answers. |
| The choice of version made in three places | Rule 8 | One selector, called from all three. |
| A timeout reported as "paid" or as "declined" | Rule 10 | Report "unknown". |
| A `ReturnRules` class that reads an order's fields and decides | Rule 9 | Move the rule back to the order. |
| A manager class whose every method only calls the same method on another class | Rule 13 | Call the other class. |
| An interface with one version and no stand-in, in front of our own code | Rule 13 | Use the class. |

## When to push back

| What you find | The proof to bring |
| --- | --- |
| The home in the design has to fetch most of its facts | The facts that the rule needs, and the part that has each one |
| "Once" or "not taken" is only checked in memory | A test with two old copies that both say yes |
| The home in the design would have to import a database, a provider or a framework | The import, and the rule that can't be tested without it anymore |
| One rule is split over two parts | The changes that had to edit both |
| The design asks for a layer that only forwards, or for an interface with one version and nothing outside behind it | The number of versions, of stand-ins in tests, and of planned changes that need it |
| The design treats a case as a precondition, and a correct caller can run into it | The order of events that gets there |
| A layer is too slow | A measurement, and a version that keeps the rule in its home |
| One plain procedure would do | That no other request needs its rules |

- **A gap needs no proof.** When the design doesn't say what "unknown", a repeat or an unexpected input means, ask. The owner decides it. Don't fill it yourself.
- **Not a reason: you would have chosen another home.** The principles pull against each other, so two careful designs can both be right. When the rules hold, follow the design.

## Watch for

- **The file that you have open.** A rule goes to its facts, not to the place where you happen to work.
- **Too much of it.** Structure is cheap for you to write and expensive to read. For each new layer or interface, say which dependency it removes. If you can't, take it out.
- **Dependencies without an import.** Code that relies on an order, on timing, or on what another part's answer means depends on that part. No import check shows it, and it often costs the most.
- **"Controller" in a web framework.** That one belongs to the screen, so it is a channel. It calls the controller and holds no rules.
- **State in a shared controller.** "The current customer" in an attribute gets mixed up when two people use it at once.
- **A class named Manager, Helper or Utils.** List which of its own fields each method uses. Methods that share none, not even through other methods, do separate jobs. That is a hint, not a verdict. Split only where the reasons for change differ too.
- **Size as a reason to split.** Twenty methods with one purpose belong together.
- **A way around a duty.** When one path skips the access log, everybody still believes that every read is logged.
- **Structure that outlived its reason.** Fold back an invented part with one caller and one short job, a creator that checks nothing and only passes the thing on, and an interface with one version left (rule 13). Keep the tests until that is done.

## Done when

- Every channel calls the same operation, and gives the same answer for the same facts.
- Every rule that you touched exists once. The only double is a quick check in memory in front of the store's promise.
- The rules are tested without a database, a network or a framework.
- Two requests at once, a repeat, and no answer each have a test.
- Every version passes the same cases, failures included.
- The import check runs in the build, and it was tested on code that breaks it.
- You can say in one sentence which job each new part has.
- The table in the plan matches the code. What differs is on the design ticket.

## Then open

- `subjects/rules_that_must_never_break.md`: when two requests can collide. It has the test with two at once.
- `cache/principles/which_one_fits_duplication_and_coupling.md`: when two conditions look alike, and you aren't sure that they are one rule.
- `cache/principles/refactoring.md`: when you move a rule out of code that already works.
- `cache/principles/information_hiding.md`: when you write what a part's interface says and hides.
- `cache/principles/solid.md`: when a review argues about interfaces and the direction of dependencies.
- `cache/storage/transaction_script.md`: when one plain procedure for each request is enough.
- `cache/storage/functional_core.md`: when the rules can be functions over values that were loaded before.
- `cache/failure/idempotency_keys.md`: when a request can arrive twice.
- `cache/objects/adapter.md`: when you write a gateway to an outside party.
- `cache/objects/strategy.md`: when kinds behave differently in several places.
- `cache/objects/which_one_fits_creating_objects.md`: when creating a thing depends on its kind.
- `cache/judging/conformance.md`: when the build should check that the code still follows the design.
