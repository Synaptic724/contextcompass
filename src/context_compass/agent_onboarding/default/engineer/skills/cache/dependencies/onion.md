# Onion architecture: coding version

Purpose
- Build a model of the business that runs without its screens and storage, and adapters that keep every promise it relies on.

Use it when
- The design entry or the design ticket of your part names onion.
- You write or change a mapper, a store or a provider behind a contract that the core owns.
- The rules of such a part are right and the result is wrong. Then a wrong fact often came in before the rule ran.
- In such a part, you are about to give the model a library type, or to write rows from a job or a script.

## Don't use it when

Simpler code is one module: the rule in one function, the store called directly, and one guarded transaction, which checks the rule again while it saves. It is enough for one channel, one store and few rules. Keep the same promises and the same tests.

- A list or an overview gets a query of its own. Decide nothing from its result.
- Leave out a step that only passes a call on. An outer part may use any ring further in.
- When the design names onion and it doesn't pay here, don't drop it on your own. Collect the proof and push back.

## What it looks like in code

| Place | What it holds | May depend on |
| --- | --- | --- |
| Domain model | Business objects, values, states and the rules on them | The model, and plain language features |
| Application | Requests, answers, operations, and contracts such as the store | The model |
| Screen and job adapters | Reading the input, sign-in, wording | The operations and their types, and their own technology |
| Storage adapter | Queries, the mapper, the transaction | The contract, the model and the driver |
| Startup, also called the composition root | Configuration, building and connecting | All of these |

The model and the application together are the core. You can sort the files by feature instead. The direction of the dependencies counts, and the folder doesn't. Rule 1 would let a screen use the model as well. This layout keeps it to the operations, so that no screen goes around one.

The samples build on each other. A parcel service plans delivery runs, and a driver and a van are each on one run per shift.

**The model** holds state and answers business questions. It has no base class from a library and no connection.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Run:
    run_id: str
    uses: frozenset[str]  # the driver and the van
    shift: str
    canceled: bool

    def clashes_with(self, other: "Run") -> bool:
        if self.run_id == other.run_id or self.canceled or other.canceled:
            return False
        return self.shift == other.shift and bool(self.uses & other.uses)
```

**The application** owns the request, the facts for one decision, the contract and the operation. A revision is a number that goes up with every change. There are two: one for the run that the caller saw, and one for the whole plan that the decision used.

```python
from collections.abc import Callable
from dataclasses import dataclass, replace
from typing import Literal, Protocol, Union

Answer = Literal["moved", "taken", "plan changed", "run changed", "key conflict", "not allowed",
                 "not found", "incomplete", "out of date", "unavailable", "not saved", "not known"]

@dataclass(frozen=True)
class MoveRequest:
    actor: str
    key: str
    run_id: str
    seen_revision: int
    shift: str

@dataclass(frozen=True)
class Snapshot:
    run: Run
    run_revision: int
    others: tuple[Run, ...]
    plan_revision: int

class RunStore(Protocol):
    def load(self, request: MoveRequest) -> Union[Snapshot, Answer]: ...
    def save(self, request: MoveRequest, moved: Run, plan_revision: int) -> Answer: ...

def move_run(request: MoveRequest, store: RunStore, may_move: Callable[[str, str], bool]) -> Answer:
    if not may_move(request.actor, request.run_id):
        return "not allowed"
    facts = store.load(request)  # an earlier answer for this key comes back here
    if not isinstance(facts, Snapshot):
        return facts
    if facts.run_revision != request.seen_revision:
        return "run changed"
    moved = replace(facts.run, shift=request.shift)
    if any(moved.clashes_with(other) for other in facts.others):
        return "taken"
    return store.save(request, moved, facts.plan_revision)
```

`load` gives back the facts, or an answer that ends the request. After "plan changed", run the operation again with the same request. This version doesn't store the answer "taken". If the design says that a repeat gets the same refusal, decide and store the refusal inside the guarded write. This version also moves a canceled run. If the design rules that out, refuse it before you look for clashes.

**The mapper** is strict. The store's `load` turns this error into "incomplete".

```python
from collections.abc import Mapping

class IncompleteRecord(Exception):
    """A stored record lacks a fact that the decision needs."""

def run_from_row(row: Mapping[str, object], wanted_id: str) -> Run:
    driver, van, shift = row.get("driver"), row.get("van"), row.get("shift")
    code = row.get("status_code")
    if row.get("run_no") != wanted_id or code not in ("P", "C"):
        raise IncompleteRecord(wanted_id)
    if not (driver and van and shift and isinstance(driver, str) and isinstance(van, str) and isinstance(shift, str)):
        raise IncompleteRecord(wanted_id)
    return Run(wanted_id, frozenset((driver, van)), shift, canceled=code == "C")
```

**The load** is one statement, so that all facts come from one moment. PostgreSQL promises that. Look up what your database promises. Start it from the row that holds the plan revision, and collect the run, its own revision and the possible clashes with subqueries. The revision then comes back even when nothing clashes. Ask for clashes on the driver and on the van.

**The save** is one transaction. A request key, also called an idempotency key, is an identifier that stays the same when the same request is sent again.

1. Look for the request key, in the scope of this caller. If it has an answer, give that answer back for the same content, and "key conflict" for other content. A uniqueness rule on the key covers two deliveries at once.
2. Take the guard: raise the plan revision, but only if it still is the one from the load. This update also holds that row until the transaction ends. When it changes no row, answer "plan changed".
3. Check that the run still has the revision that the caller saw. If not, undo everything and answer "run changed".
4. Write the run with its next revision, the answer under its key, and the follow-up work, such as a message to send.
5. Commit, and only then answer "moved". If the connection drops here, answer "not known".

Everything that can change the decision has to take the same guard. That includes the nightly import, and edits of vans and shifts. Database rules that refuse the same van or the same driver twice in a shift are a second net. They can't see a fact outside those rows, such as a van that was withdrawn.

**The answers** have the same meaning in the design. Build the ones that the design names for your part. In the samples, "moved" is saved and "taken" is refused. "Plan changed" means that the surroundings changed, and "run changed" that the object did.

| A load answers | It means | Then |
| --- | --- | --- |
| The facts, with their revision | Everything that the decision needs, from one moment | Decide, and hand the revision to the save |
| Not found | The store that decides looked for this identity and has nothing | Tell the caller, if they may know |
| Incomplete | A needed fact is missing, broken or contradictory, or nobody checked that the facts cover the question | Decide nothing. Find a source that can be trusted |
| Out of date | The facts describe an older state | Load again from the store that decides |
| Unavailable | The store can't answer now | Say so |

| A save answers | It means | Then |
| --- | --- | --- |
| Saved | The change, its answer and the follow-up work are confirmed together | Report success |
| Refused | The rule forbids it, checked inside the protected write | The old state stays. A stored refusal is the answer to every repeat |
| Surroundings changed | Someone changed a fact that the decision used | Load again and decide again, with the same request |
| The object changed | Someone changed the very thing that the caller wanted to change | Stop. Show the current state, and let the caller decide |
| Answered before | This request key already has an answer | Give that answer again, and do nothing twice |
| Key conflict | The same key came with other content | Refuse. A new request needs a new key |
| Not saved | The store can prove that nothing was written | The caller may send the same request again |
| Not known | It may have been written, and the confirmation got lost | Look it up under the same key. Never call it a failure |

What is fixed, and what you can choose yourself where the design leaves it open:

- **Fixed:** an independent object model, dependencies that point inward, contracts that the core owns and the outside implements, and a core that runs without the real storage. Also which operations may write, and what the store has to supply and guarantee.
- **Free, as long as the promises hold:** the number of rings, the package names, wiring by hand or with a container, how the transaction is built, and whether a result is shown at once or later.

## Rules

The architect has the same rules, with the same numbers and the same words.

1. **Let every dependency point inward.** An outer part may use anything further in. An inner part never names anything further out, and the model names no storage or framework type. Imports, base classes, types in signatures, shared helpers and objects that still hold a connection all count.
   - Why: a new library or table then changes one adapter, and the rules run without it.
   - What breaks: a shared helper passes on the time type of a library. Every file in the core looks clean, and the core still can't load without that library.
2. **Define a contract on the side that needs it, in the core's own types.** The outside implements it. This is dependency inversion.
   - Why: the core says what it needs, and the technology adapts to that.
   - What breaks: a contract sits in the core and returns a cursor. Its address is right, and its content still belongs to the database library.
3. **Put a rule on the object when it belongs to one concept.** Use a domain service only for a policy that spans several concepts and belongs to none of them.
   - Why: there is one place to read, test and change the rule. A service that only passes the call on adds a step.
   - What breaks: the rule moves into screens and jobs, and each copy checks a little less.
4. **A fact missing from storage is an error, never a default.** Nothing gets decided from it. The one exception is an old format that never had the field: there the design says what the gap means, and the mapper checks that the record has that format.
   - Why: a new object may start with a default, because you decide that now. A stored object carries an earlier decision, and a default replaces it. The model can't notice, because the made-up value is a valid one.
   - What breaks: "canceled" as the default gives the same van away twice. "Planned" as the default refuses a van that is free, and gives the caller a wrong reason.
5. **Load the facts and their revision in one consistent read.** Cover everything that the decision depends on.
   - Why: the revision proves that the facts are current only when both come from the same moment.
   - What breaks: two queries can see two moments, even inside one transaction. That is so at read committed, the default isolation level of PostgreSQL. The first query finds the van free. Someone takes it. The second query reads the new revision. The save then accepts a decision from facts that are gone.
6. **The model decides, and the store makes the decision stick.** The write itself checks that the decision still holds, for every writer and every shared thing.
   - Why: two callers can both see a free van before either of them saves.
   - What breaks: a check, and then a plain write. A lock inside one program, while a second program writes too. A revision on each run alone, because two different runs can still take the same van.
7. **Send every ordinary write through an application operation.** Imports, jobs, admin screens and scripts too.
   - Why: the operation checks the permission and saves the follow-up work. Rule 1 doesn't stop an adapter from skipping both.
   - What breaks: a script updates the row. Nobody checked the permission, and the customer gets no message.
8. **Keep "saved", "not saved" and "not known" apart.** Report success only after the save is confirmed.
   - Why: when the connection drops during a commit, the change may exist.
   - What breaks: "failed" after a lost reply. The caller starts again with a new key, and the change happens twice.
9. **When the surrounding facts changed, load again and retry. When the object itself changed since the caller saw it, stop and tell the caller.**
   - Why: the caller agreed to change what they saw. A change elsewhere in the plan leaves that agreement alone. A change of this run doesn't.
   - What breaks: a retry takes over the new revision of the run, and moves something that the caller never saw.
10. **Choose and connect the concrete parts in one place, at the outer edge.**
    - Why: you can see what each process really runs with, and a test can hand in a stand-in.
    - What breaks: one process still builds the old mapper. Both screens agree in the tests and disagree in use.
11. **Add a ring, a service or a contract only when you can say what it owns and why that changes on its own.**
    - Why: each one costs reading, mapping and tests.
    - What breaks: a new field has to be copied through four layers that decide nothing.

## Steps

Plan:

1. Read the design entry, and what it points to: the rules, the answers of load and save, and who may write.
2. Follow the real path as it is today: the entry point, the place that builds the parts, the mapper, the write. Folder names prove nothing.
3. Collect raw records from the real storage: complete ones, canceled ones, old formats, records with gaps.
4. List every type in the signatures of the contract, and check each one against rule 1.
5. Say for every answer what the caller sees, and which test covers it.
6. Name the entry points that will run with the change.

Build:

1. The model, tested with plain objects.
2. The contract and the operation, tested with a stand-in that can give every answer.
3. The mapper, fed with the raw records.
4. The guarded save, tested on the real database.
5. The startup, and then each entry point with its real input.

In existing code, first put a test on the real database over the old write. Then pull the rules into the model, and make the old storage code the first implementation of the contract. Compare the entry points before and after. You can stop there.

Hand over:

- Which process runs with which store, and how you saw it.
- Which raw records you used.
- What is still unproven, such as what a provider does after a lost reply.
- Every dependency that still points outward, with its reason.
- For a trace that failed, the first step that went wrong.

## Tests that prove it

| Test | How | What it proves | What it can't prove |
| --- | --- | --- | --- |
| Model | Plain objects. Every state, periods that only touch, an object against itself, each shared thing alone | The rule, for the facts that you gave it | Where real facts come from |
| Core alone | Load the core where the database library isn't installed. Let a stand-in give each answer | No hidden technology, and every answer handled | What the real store does |
| Mapper | Raw records: complete, canceled, missing field, empty field, unknown code, another identity, an old revision | The facts keep their meaning | That live reads come from one moment |
| Contract | The same tests for the old store, the new store and the stand-in, as far as each one claims to cover them | They give the same answers | Two callers at once |
| Real store | Two connections. Both read before either of them writes. Once for every shared thing | Who won, what the loser heard, and that rows and answers agree | How each process is wired, and whether the rows are true |
| Entry points | The real startup and real input, with a good record and a broken one | The parts that really run | A later change of the configuration |

The race test has to force the order read, read, write, write. Two requests at about the same time can run one after the other, and the test passes by luck. Here the store holds two runs that use the same van in different shifts.

```python
def test_two_runs_want_one_van(open_store: Callable[[], RunStore]) -> None:
    desk, app = open_store(), open_store()  # two real connections
    first = MoveRequest("planner", "key 1", "run 1", 1, "Monday early")
    second = MoveRequest("driver", "key 2", "run 2", 1, "Monday early")
    facts_1, facts_2 = desk.load(first), app.load(second)  # both see a free van
    assert isinstance(facts_1, Snapshot) and isinstance(facts_2, Snapshot)
    moved_1 = replace(facts_1.run, shift=first.shift)
    moved_2 = replace(facts_2.run, shift=second.shift)
    assert desk.save(first, moved_1, facts_1.plan_revision) == "moved"
    assert app.save(second, moved_2, facts_2.plan_revision) == "plan changed"
    assert desk.load(first) == "moved"  # a repeat gets the first answer
```

- Check afterward that the second run still has its old shift, and that one change and one message were stored. A final row count can hide that two people heard yes.
- Let the two saves overlap in time as well. Add a case where both may win, because they share nothing.
- Stop the work after the row is written and before the transaction ends. The row, the answer and the message have to agree.
- Send the same request twice. There is one effect, and both get the same answer.

## What a break looks like

Follow one real case and stop at the first step that is wrong: the raw record, what the mapper made of it, what the model decided, what the store enforced, what the screen said.

| You see | Look at | Repair |
| --- | --- | --- |
| A taken van is offered as free, and the rule tests are green | The raw record, and what the mapper made of it | Report the missing fact as incomplete. Moving files between rings repairs nothing |
| Two screens agree in the tests and disagree in use | What each process builds at its start: version and configuration | Give every entry point the same operation and the same parts |
| A business object inherits from a database mapping class | Its base class and its fields | Keep the storage classes outside, and map to plain business objects |
| A shared package hands out a cursor, a row or a library's time type | The public types, through every package in between | Give the contract its own types |
| A handler or a script does "just update the row" | All writes, not only the imports | Call the operation that exists for it |
| Two people heard yes, and there is one row | The answers beside the rows | Guard the write, and store the answer with the change |
| A repeat hears "run changed", although the first try worked | The order of the checks | Look for the earlier answer before you compare revisions |
| The answer was "failed", and the change is there | What the adapter does when the connection drops during a commit | Answer "not known", and look it up |
| Times are off by whole hours | The real input of that client | Refuse a time without an offset at the edge. Never pick one |
| Private data shows up at a provider | What the adapter really sends | Send only the fields that the design names |

## When to push back

Bring the proof with it:

- **Most edits only pass through.** Take a real change. List the files that it touched and what each one decided. Propose to join layers, or one module with the same promises and the same tests.
- **The store can't keep a promise.** It can't guard both shared things, or it can't say what happened after a lost reply. Show the failing test. A weaker contract is a change of the design, and it isn't yours to make alone.
- **The design has no answer for something real.** Show the raw record or the input.
- **The decision needs a fact that the load doesn't cover.** Show the case where the answer changes with that fact.
- **The guard makes unrelated changes wait.** Show the waiting. Propose a narrower guard, and list what it has to cover: every shared thing, the old and the new place of a move, and the facts that allowed the request.

The things under "Free" need no pushback where the design leaves them open. Choose, and say what you chose.

## Watch for

- **The round trip that proves little.** Your own save always writes the field. Then the load finds it. Feed the mapper with raw old records.
- **The stand-in that keeps the same object.** It hands back what you gave it, so a test passes without any save. Load a fresh copy, or use objects that can't change.
- **A stand-in and a test with the same mistake.** Both say that missing means canceled, and everything is green. Take the expected result from the design and from a raw record.
- **A database rule that trusts false rows.** It refuses only what its rows show. When an import saved "canceled" for a missing status, the van looks free to every guard.
- **Today's settings on yesterday's records.** Read the stored value. Don't work it out again from a setting that may have changed since.
- **Periods.** Include the start and exclude the end, so that two periods can touch. Let the load also find a period that began before the one you ask about.
- **"Nothing found" in a copy that lags behind.** It doesn't prove that the save failed. Ask the store that decides. Send the same request again only when it can rule out a commit that is still running.
- **Work outside the transaction.** A provider can't join your commit. Save the intention together with the change, and send it afterward. This is a transactional outbox. A message with a lost reply is "not known" too.
- **An import that changed nothing.** The file couldn't be read, the rule refused the change, or the job never ran. Give each one its own answer, and record when the job ran.

## Done when

- The core loads and its tests run where the database library isn't installed.
- The mapper reports every needed fact that is missing, empty or unknown.
- Every answer that the design names has a test.
- The race test ran on the real store, once for every shared thing.
- Every entry point ran with the real startup.
- No write goes around an operation.
- The handover says what is still unproven.

## Then open

- `cache/storage/repository.md` to build the store behind the contract
- `cache/storage/data_mapper.md` to map between rows and objects
- `cache/storage/unit_of_work.md` when several changes have to be saved together
- `cache/storage/transaction_script.md` when simpler code wins
- `cache/failure/idempotency_keys.md` when a request can arrive twice
- `cache/failure/transactional_outbox.md` when a message has to follow a save
- `cache/judging/conformance.md` to check the direction of the dependencies in the build
- `subjects/changing_what_exists.md` to pull rules out of existing code
