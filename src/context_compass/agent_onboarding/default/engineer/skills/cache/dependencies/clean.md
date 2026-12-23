# Clean architecture: coding version

Purpose
- Build a task so that its rules and its results stand on their own, while every screen, store and provider only translates.

Use it when
- The design entry or the design ticket of your part names clean architecture.
- You add or change a use case, a controller, a presenter or a storage adapter in such a part.
- Two channels of such a part give different answers to the same request.
- A use case is about to return a status code, a page text or a database row.

## Don't use it when

Simpler code is one service per task, also called a transaction script. It runs from the request to the transaction, uses the framework's storage directly, keeps each rule in one function, and returns a plain result. It is enough for one channel, one store, few rules and a thin screen. Keep the same obligations: one service for every channel, the same permission, one guarded save, which checks the rules again in the same transaction, and a way to look up a lost reply.

- A screen that only stores and shows records needs no circles. Wrapping every database call protects little there.
- Leave out a port that only passes a value on.
- When the design names clean architecture and it doesn't pay here, don't drop it on your own. Collect the proof and push back.

## What it looks like in code

| Place | What it holds | May depend on |
| --- | --- | --- |
| Entities | Things and rules that hold across the business | Entities, and plain language features |
| Use cases, whose code is also called the interactor | One task each: request, result, permission, steps, and contracts such as a gateway to storage | Entities and use cases |
| Screen adapters | Controllers, presenters and the data for a view | The public types of the use cases, entities, and their own code. Not the storage |
| Storage adapter | The gateway's implementation, and the mapping of rows and errors | The public types of the use cases, entities, and its own code |
| Drivers | The web framework, the database driver, provider clients | The adapters, and the public types of the use cases |
| Startup, also called the composition root | Configuration, building and connecting for each entry point | All of these |

Rule 1 says nothing against a screen that uses the storage, because both are adapters. This layout forbids it, so that no controller takes a shortcut.

The samples build on each other. A school lets students join clubs. A student is never in two clubs at the same hour, and a club has a fixed number of places.

**The use case** owns its request, its result and the contracts that it calls. The rule about hours is an entity rule, because joining, swapping and moving a club all respect it. A plain function is enough for it.

```python
from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal, Optional, Protocol

Hours = frozenset[str]
Outcome = Literal["joined", "club full", "hour clash", "not allowed", "key conflict", "not saved", "not known"]

def hours_clash(first: Hours, second: Hours) -> bool:  # an entity rule
    return bool(first & second)

@dataclass(frozen=True)
class JoinRequest:
    actor: str
    student: str
    club: str
    key: str

@dataclass(frozen=True)
class JoinResult:
    outcome: Outcome
    place_ref: Optional[str] = None

class JoinGateway(Protocol):
    def earlier_result(self, request: JoinRequest) -> Optional[JoinResult]: ...
    def student_hours(self, student: str) -> Hours: ...
    def club_hours(self, club: str) -> Hours: ...
    def save_place(self, request: JoinRequest) -> JoinResult: ...  # checks hours and places again

def join_club(request: JoinRequest, gateway: JoinGateway, may_join: Callable[[str, str], bool]) -> JoinResult:
    if not may_join(request.actor, request.student):
        return JoinResult("not allowed")
    earlier = gateway.earlier_result(request)
    if earlier is not None:
        return earlier
    if hours_clash(gateway.student_hours(request.student), gateway.club_hours(request.club)):
        return JoinResult("hour clash")
    return gateway.save_place(request)
```

The check before the save only gives a quick answer. The save decides, and it checks both rules again. This version doesn't store its quick "hour clash". If the design says that a repeat gets the same refusal, let the save decide and store that one too.

**The controller** turns a form into a request. Who is asking comes from the sign-in, never from the form. A gap stops here.

```python
from collections.abc import Mapping

class BadForm(Exception):
    """The form lacks something that the request needs."""

def request_from_form(form: Mapping[str, str], signed_in_as: str) -> JoinRequest:
    fields = {name: form.get(name, "").strip() for name in ("student", "club", "key")}
    missing = [name for name, value in fields.items() if not value]
    if missing:
        raise BadForm(f"Missing: {', '.join(missing)}")
    return JoinRequest(actor=signed_in_as, **fields)
```

**The presenter** turns every result into a view model, which is what one screen needs to show: here the words and the next step. Students get another presenter, with their own words.

```python
def office_view(result: JoinResult) -> tuple[str, str]:
    """Give the school office its text and its one button."""
    views: dict[Outcome, tuple[str, str]] = {
        "joined": (f"Done. Read back {result.place_ref}.", "Print"),
        "club full": ("This club is full.", "Search other clubs"),
        "hour clash": ("The student has another club then.", "Show the week"),
        "not allowed": ("You can't sign this student up.", "Close"),
        "key conflict": ("This request came with other details before.", "Show the first one"),
        "not saved": ("Nothing was saved.", "Send again"),
        "not known": ("We don't know yet whether it worked.", "Look up this request"),
    }
    return views[result.outcome]
```

"Send again" and "Look up this request" both use the first request key. A request key, also called an idempotency key, is an identifier that stays the same when the same request is sent again. The client keeps it from before the first try, so it can also ask when no reply came at all.

**Returned or handed over.** This use case returns its result, and the controller gives it to a presenter. With an output port it calls `present(result)` instead, and the use case owns that type, such as `Callable[[JoinResult], None]`. Use the port when callers bring different presenters, when the presentation has behavior worth testing by itself, or when the result goes through a mechanism that is useful by itself. The dependencies point inward either way.

**Storage in one module or two.** With one database technology, one outer module can do the mapping and call the driver. It then sits with the drivers. Split them when the mapping is shared or useful by itself.

**The save,** when the design says that a refusal is final for its request:

1. Start a transaction and claim the request key first, under a uniqueness rule, in the scope of this caller. A second delivery waits, or hears "not known".
2. If the key already has a result, give it back for the same content. Answer "key conflict" for other content. Compare what the caller asked for, and not what the system worked out, such as a room.
3. Check that the club is on offer, under the same protection that its editors and the nightly import use. If it isn't, store that refusal, such as "not offered", with the key and commit.
4. Set a savepoint, which is a mark inside the transaction to go back to. Then try the change and its follow-up work. Have a database rule for each shared thing.
5. If a rule refuses the change, go back to the savepoint. The key is still claimed. Store the refusal with it, and commit.
6. If the change works, store the result with the key, and commit everything together.
7. Answer only after the commit is confirmed. A proven abort is "not saved". A connection that drops during the commit is "not known".

The database rule has to refuse at step 4. A rule that is checked only at the commit takes the stored refusal down with it.

**The results** have the same meaning in the design. Build the ones that the design names for your use case.

| Result | What is true | Safe next step |
| --- | --- | --- |
| Done, such as "joined" | The save is confirmed, and the result carries a reference | Show the reference |
| Refused by a rule | Nothing changed. When a refusal is final, it is stored with the request key | A new request with a new key |
| Not allowed | Nothing was decided, and nothing is revealed | Sign in differently, or get help |
| Key conflict | The same key came with other content. The earlier request stands | Look at the earlier one, or start a new one |
| Not saved | The store proved that nothing was written | The same request again, with the same key |
| Not known | It may be saved, and the confirmation got lost | Look it up with the same key |
| Received, only when the design accepts work for later | The request is stored, and nothing is decided | Come back for the decision |

What is fixed, and what you can choose yourself where the design leaves it open:

- **Fixed:** dependencies that point inward, business-wide rules apart from task rules, a request and a result for each use case in business words, contracts that the use case owns, and changes only through use cases.
- **Free:** the number and names of the circles, functions or classes for the ports, a returned result or an output port, one storage module or two, and one process or several.

## Rules

The architect has the same rules, with the same numbers and the same words.

1. **Let every dependency point inward.** This is the Dependency Rule. An outer part may use anything further in. An inner part never names anything further out, and never takes data in its shape. Arguments, results, errors and shared helpers all count.
   - Why: a new form or a new database then changes a translation, and the rules run without it.
   - What breaks: a dictionary with the column names of a table passes every import check, and the use case still knows the table. So does a type that only gives a driver's row a new name.
2. **Place a rule by the reason it would change.** A rule that holds across the business goes with the entities. A rule about how one task is done goes with its use case.
   - Why: a change to one task then leaves every other task alone.
   - What breaks: a rule moves to the entities because two screens share it. Now one task can't change without the others. Sharing is a reason to share the code, and no proof that the rule holds everywhere.
   - When domain-driven design keeps rules out of use cases (rule 15 of `cache/domain/domain_driven.md`), it means the rules of the business. Who may do a task, in which order and until when still goes with its use case.
3. **Each use case owns its request and its result, in business words.** No result speaks of web pages or database rows.
   - Why: the same answer then serves every channel, and its meaning can't change with a screen.
   - What breaks: the result copies a web status and a page text. The import check is green. Somewhere a 200 for "still free" is read as "joined".
4. **The use case owns the contracts that it calls.** The outside implements them. This is dependency inversion.
   - Why: the call can go outward while the dependency points inward.
   - What breaks: the contract sits in the web package and takes a web response. The concrete presenter is hidden, and the use case still needs the web framework.
5. **The presenter chooses the words and never changes the outcome.** It adds no facts, and it offers no action that the outcome doesn't support.
   - Why: channels differ in words and next steps, and never in what is true.
   - What breaks: "Please join again" after "not known" starts a second request. "The chess club has a place" is a guess, until a fresh search that this person may do has found one.
6. **Report success only after the save is confirmed.** Work that was only accepted for later gets a result of its own.
   - Why: a free place on a screen is an offer. Only the confirmed save gives it to someone.
   - What breaks: a queue confirms that it has the request, and the screen says "joined". Later the request is refused.
7. **Keep refused, not saved and not known apart.** Each one has its own safe next step.
   - Why: a refusal is a decision. A failure that is proven can be tried again. Anything else has to be looked up first.
   - What breaks: one "error" for all three. The caller starts a new request after "not known", and two places are taken.
8. **Check permission first, then look for an earlier result, then decide.**
   - Why: a caller without permission learns nothing, and a repeat gets its own answer even when the place is taken by now.
   - What breaks: the use case looks at the places first. The repeat of a success hears "club full".
9. **The use case states the guarantee, and the store enforces it when it saves.**
   - Why: two callers can both see the last free place before either of them saves.
   - What breaks: a check, and then a separate insert. It passes every test in which the first caller finishes first.
10. **Send every change through its use case, whichever route it comes from.** A read of private data needs its permission check and its log as well.
    - Why: the use case is where the permission, the rules and the log are.
    - What breaks: a general admin screen updates the table. The change is saved, and none of the three has run.
11. **Choose the concrete parts at startup.** Shared setup may live as long as the process. A transaction and the data of a presenter live for one request.
    - Why: a transaction needs its connection for itself until it ends, and a view belongs to one person.
    - What breaks: a presenter is built once and keeps its last view. The next person sees it.
12. **Add a boundary only when it protects a separate reason to change, or a test that can find a real problem.** Return the result directly unless an output port has a job of its own.
    - Why: every boundary has to be translated, owned and tested.
    - What breaks: an interface, an implementation and a mapping for a value that passes through unchanged. Everyone reads them in every review.

## Steps

Plan:

1. Read the design entry, and what it points to: the request, the results, the guarantee and the order of the checks.
2. Follow the real route as it is today: entry point, startup, controller, use case, storage adapter, presenter. Folder names prove nothing.
3. Give every new rule a place, and write down why it would change.
4. Collect the forms that real clients send today, older versions included.
5. Say for every result what each screen shows and which next step it offers.
6. Say how the guarantee will be proven on the real store.

Build:

1. Take one route from end to end first. Add the others when it works.
2. Write the entity rules with their tests.
3. Write the use case with its own types. Test it with a stand-in that gives every storage answer, "not known" included.
4. Write the storage adapter with the guarded save, and test it on the real database.
5. Write the controller and the presenters. Test them with the real forms and with every result.
6. Connect the parts at startup, and run the real route.

Hand over:

- The request and the results, and what changed in them.
- Which entry point runs with which presenter and which store.
- What the store held after a real request, beside what the screen said.
- What is still unproven, and every dependency that still points outward, with its reason.

## Tests that prove it

| Test | What to look for | What it proves |
| --- | --- | --- |
| Entity rules | The edges, such as hours that only touch, and each shared thing alone | The rule, for the facts that you gave it |
| Use case with a stand-in | Each storage answer gives the right result. Nothing unconfirmed becomes "joined" | The order of the steps and the results |
| Controller | Real forms, older versions too. A missing or unclear value stops before the use case runs | The translation of the input |
| Presenter | Every result has words and one safe next step | The words, and the action that the screen offers |
| A refusal stays, if the design makes it final | Store a refusal. Free the place. Send the same request again: the same refusal, and nothing new is stored | Repeats are stable |
| Key with other content | Once after a success, once after a refusal: a key conflict each time, and nothing changed | A key belongs to one request |
| Real store | Two connections. Both read before either of them writes. Once for every shared thing. Then abort a whole transaction: no result stays, and no work to send | The guarantee |
| Real route | Each entry point with the real startup. Lose the reply after the save, and find the result again with the key | The wiring |

- Show that the race test can fail. Run it once against a version without the guard.
- Count what is stored as well as the replies: one place, one message, and one stored result for each request.
- Change the offer while a save is running. The save has to notice.

An import check for the direction of the dependencies:

```python
import ast
from importlib.util import resolve_name

def imported_names(package: str, source: str) -> set[str]:
    found: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found.update(item.name for item in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = resolve_name("." * node.level + (node.module or ""), package)
            found.update(f"{base}.{item.name}" for item in node.names)
    return found

assert "school.drivers" in imported_names("school.use_cases", "from .. import drivers")
```

Run it over every file, with the package that the file is in. Fail the build when a name starts with a package that this place may not use. Put your web and database libraries on that list too. It sees imports only. Check these yourself: a name that is loaded from a string, data in the shape of a row or a page, the parts that startup chooses, and a rule that exists twice.

## What a break looks like

Follow one real request and stop at the first step that is wrong: the form that arrived, the request that the controller made, the result, what the store holds, what the screen said.

| You see | What it means | Repair |
| --- | --- | --- |
| A use case builds a database adapter | A dependency points outward | Hand the contract in at startup |
| A controller imports the use case itself, where the design gives it only the input port, the contract for calling it | The dependency points inward, and skips the agreed contract | Let startup build the use case and hand its input port to the controller |
| The gateway returns a row, or a wrapper around a library type | The use case reads columns, or holds something that can load more | Map to a plain result of the use case, outside |
| A controller works out a limit or an end time | Two channels can decide differently | Move the rule to its entity or its use case. The controller only checks the form |
| A presenter says "try again" after "not known" | The next click starts a second request | Offer a lookup of the first one |
| An admin screen updates the table | It goes around the permission, the rules and the log | Give it a small use case with the same guarded save |
| Every test with a stand-in passes, and the real route loses a field | The tests start behind the controller | Send the real form through startup. Look at the request that comes out, and at what is stored |
| One client gets wrong times since the last release | A field got a new name, and a default filled the gap | Read the old form as long as it is supported. Never fill in a missing value |

Repair a path that can break a promise first, such as a place given twice or a private read without its log. Then turn the dependencies around. Write down what stays broken, with the path and the decision that it goes against.

## When to push back

Bring the proof with it:

- **A port only passes the result on.** Show the one caller and the thin wording. Propose a returned result. The direction stays.
- **The store or the provider can only say "received".** Show the reply. "Joined" would then be untrue, and changing that promise isn't yours to decide.
- **A rule sits with the entities and changes with one task.** Show the change that forced the other tasks to follow.
- **A result is missing.** Show the case that really happens.
- **Real clients send a form that the design forgot.** Show the request.
- **Loading one by one makes a list slow.** Show the calls and the times. Propose a focused read.
- **The circles don't pay.** Trace the last real changes through both designs, with the same obligations, and show which files and tests each one touches.

The things under "Free" need no pushback where the design leaves them open. Choose, and say what you chose.

## Watch for

- **"No record" while a save is still running.** It proves nothing yet. Look again under the same key before you call it "not saved".
- **A late reply from a provider.** It belongs to the version that it was asked for. Compare it with the current state before you use it.
- **A provider that ignores your key.** Then a second call can act twice. Find out whether it honors the key, and for how long. If it doesn't, and it can't tell you what happened to a call, the design has to choose between a possible repeat and a possible gap.
- **A stand-in and its test, edited together.** Both can agree on a mistake. Take the expected result from the design.
- **Two reasons at once.** The design says which one comes first, and what the caller may learn. Don't pick one yourself.
- **More fields than the task needs.** Ask an outside system only for the fields that the request uses.
- **Hours or periods that touch.** Include the start and exclude the end, so that one can follow the other.

## Done when

- No use case and no entity names a web or database type, and none takes data in that shape.
- Every result has a test in the use case, and words and a safe next step in every presenter.
- The real forms of all supported clients go through the controller in a test.
- The race test ran on the real store, once for every shared thing, and it can fail.
- A lost reply was found again with its key, through the real route.
- No change goes around its use case.
- The handover says what is still unproven.

## Then open

- `cache/storage/transaction_script.md` when simpler code wins
- `cache/storage/data_mapper.md` to map rows in the storage adapter
- `cache/storage/unit_of_work.md` when several changes have to be saved together
- `cache/failure/idempotency_keys.md` when a request can arrive twice
- `cache/failure/transactional_outbox.md` when a message has to follow a save
- `cache/screens/mvp.md` when a presenter grows
- `cache/judging/conformance.md` to check the direction of the dependencies in the build
- `subjects/contracts_between_parts.md` when the other side of a contract is somebody else's part
