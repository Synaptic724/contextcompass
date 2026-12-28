# Architecture conformance: coding version

Purpose
- Build checks that really see the rule they guard. When one fails, fix the code or ask for a design change, and never loosen the check.

Use it when
- A conformance check fails on your change.
- You turn a design rule about structure or data ownership into a check.
- Your change adds a use of another part, a write to another part's data, a scheduled job, or a file in a shared folder.
- Checks come into code that already breaks the rules.
- A check is green, and you are about to take that as proof.

## Don't use it when
- Nobody agreed on a rule. Ask the architect. Until then a difference is a discovery, not a violation.
- The design is still moving. Run the check and report, but don't fail the build.
- The compiler refuses the use already, through private members or a module system. That is free and always on. It can't say which public part may use which, though, and in Python a leading underscore is only a convention.
- One or two people or agents review every change together, and the rule protects nothing more than tidiness. The review is enough.
- The question is whether the code works. That takes a test of the behavior.

## What it looks like in code

Every check has three inputs. A surprise can come from any of them.
- **The model:** which part may, must or must not use which. It comes from the design.
- **The map:** which code belongs to which part. A naming convention is a map too, and code can land in the wrong package.
- **The extracted uses:** what was found in the code, of one kind, such as imports.

Put both ends of every use through the map, and compare the result with the model. This is called a **reflexion model**. It gives **convergences** (in both), **divergences** (only in the code) and **absences** (only in the design). Keep the **witnesses**: the file and line behind each one.

```python
import re
from collections import defaultdict
from typing import Iterable, NamedTuple, Optional

Use = tuple[str, str]  # (part, the part that it uses)
Import = tuple[str, str, int]  # (importer, imported, line)
ALLOWED: set[Use] = {("orders", "stock"), ("orders", "access_log"), ("returns", "orders"), ("returns", "stock")}
REQUIRED: set[Use] = {("orders", "access_log")}
MAP: list[tuple[str, Optional[str]]] = [  # the first match decides, so a specific rule comes first
    (r"shop\.shared\.stock_rules\b", "stock"),
    (r"shop\.(shared|main)\b", None),  # not compared: technical helpers and start-up code
    (r"shop\.(\w+)", r"\1"),
]

class Report(NamedTuple):
    not_allowed: dict[Use, list[Import]]  # divergences, with their witnesses
    missing: set[Use]  # required uses that no import shows
    not_compared: list[Import]

def part_of(module: str) -> Optional[str]:
    """Return the part that a module belongs to, or None when it isn't compared."""
    for pattern, target in MAP:
        match = re.match(pattern, module)
        if match:
            return match.expand(target) if target else None
    return None

def compare(imports: Iterable[Import]) -> Report:
    """Put both ends of each import through the map, and compare the uses with the design."""
    uses: dict[Use, list[Import]] = defaultdict(list)
    not_compared: list[Import] = []
    for importer, imported, line in imports:
        source, target = part_of(importer), part_of(imported)
        if source is None or target is None:
            not_compared.append((importer, imported, line))
        elif source != target:
            uses[(source, target)].append((importer, imported, line))
    not_allowed = {use: lines for use, lines in uses.items() if use not in ALLOWED}
    return Report(not_allowed, REQUIRED - set(uses), not_compared)
```

Run it as a test in the build, over every import between your own modules. Leave outside packages out, or they fill up `not_compared`. The test fails unless `not_allowed` and `missing` are both empty. Always report `not_compared` as well. A new folder becomes a part of its own here, so a use of it fails until the design allows it.

This sample knows parts, not what is private in them. An import of Stock's private code counts as a use of Stock. To catch it, map the interface and the inside of a part to two names, or add a rule for it.

**Check the table before you check the code.** A table that contradicts itself makes every result worthless.

```python
from graphlib import TopologicalSorter

def test_the_table_does_not_contradict_itself() -> None:
    """Every required use is allowed, and the allowed uses contain no cycle."""
    assert REQUIRED <= ALLOWED
    graph: dict[str, set[str]] = {}
    for part, used in ALLOWED:
        graph.setdefault(part, set()).add(used)
    TopologicalSorter(graph).prepare()  # raises CycleError, which names the cycle
```

An extractor for Python. It finds imports inside functions, and relative ones. It doesn't see a module that is loaded by a name built at run time. It also reports imports that exist only for type hints.

```python
import ast
from importlib.util import resolve_name
from typing import Iterator

def imports_in(module: str, package: str, source: str) -> Iterator[tuple[str, str, int]]:
    """Yield (importer, imported, line) for every import statement, wherever it is written."""
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            for alias in node.names:
                yield module, alias.name, node.lineno
        elif isinstance(node, ast.ImportFrom):
            base = resolve_name("." * node.level + (node.module or ""), package)
            for alias in node.names:
                yield module, f"{base}.{alias.name}", node.lineno
```

**Use a tool where there is one.**
- **Python:** Import Linter checks imports between modules. Its rules are contracts in the configuration, and `lint-imports` runs them.
- **Java:** ArchUnit checks compiled classes inside unit tests, with ready rules for layers, onion architecture and cycles. Spring Modulith checks the modules of a Spring application: no cycles, only through the API packages, and only the allowed dependencies, if you list them.
- **Read the direction.** Import Linter says what a module may not use. ArchUnit's layers say who may access a layer. Both can hold the same table, read from opposite ends.
- **These tools mostly forbid.** Don't count on them to require a use. Keep the comparison above beside them for that.
- **Each can live with old violations.** ArchUnit freezes a rule: it stores today's violations and reports only new ones. Import Linter lists exact imports. Spring Modulith can filter what it found before the test fails.
- **No tool for your language?** The comparison above is enough. Whoever owns the check then answers for the extractor and the map, and has to prove both.

**What Import Linter really does:**

| You write | It does this | So |
| --- | --- | --- |
| A layers, forbidden or independence contract | Counts indirect imports by default. If A imports B and B imports C, then A depends on C | For a rule about direct use, set `allow_indirect_imports` on the forbidden contract. Keep counting them in the layers, because "never upward" means indirect too |
| A layers contract, highest part first | Forbids every upward import, and so every cycle. Allows every downward import | It is looser than the table of allowed uses. List every downward pair, take away the allowed ones, and forbid the rest one by one |
| A forbidden contract for "only through the interface" | Protects only the modules that you list | Write one for each part with private code, and list everything except the interface. Add every new module |
| `exclude_type_checking_imports` | Skips imports that exist only for type hints | Decide whether those count, and write it down |
| `include_external_packages` | Lets a contract name an outside package | You need it for "only Payments uses the provider's client" |
| `ignored_imports` (`ignore_imports` before version 2.18) | Lets exact imports through. An entry that matches nothing is an error by default | Leave that default on. It tells you when to delete the entry |

**Some rules never show in imports:**

| Rule | Check | What it misses |
| --- | --- | --- |
| Only Stock writes stock levels | Search the code for write statements, and map each to its part | Statements built from pieces, writes through an object-relational mapper, scripts outside the package |
| Nothing runs that the design doesn't know | List every scheduled job, configured handler and script, with what starts it and which part owns it. Compare the list with the scheduler's configuration at every release | Scripts that somebody runs by hand |
| Parts react to each other's events only as designed | Pair whoever publishes a topic with whoever subscribes to it. Compare the pairs like imports | Topic names that are built at run time |
| A required use really happens | Do the thing and check its effect: read an address, and look for the log entry | Paths that the test doesn't run |
| The right path is also correct | Test the behavior: two orders for the last item at the same moment | Timings that the test doesn't produce. The guard at the write covers those |

```python
import re
from typing import Iterator, Mapping

WRITES = re.compile(r"\b(?:INSERT\s+INTO|UPDATE|DELETE\s+FROM)\s+stock_levels\b", re.IGNORECASE)

def foreign_writes(sources: Mapping[str, str], owner: str) -> Iterator[tuple[str, int]]:
    """Yield (module, line) for every write to the table from outside the part that owns it."""
    for module, text in sources.items():
        if not f"{module}.".startswith(f"{owner}."):
            for match in WRITES.finditer(text):
                yield module, text.count("\n", 0, match.start()) + 1
```

**Make data ownership stronger than a search.** Give each separate process a database role of its own. Inside one process, the parts share one connection pool, and so one role. Three things help there:
- Keep the class that maps the table in the owning part's private code. A write through the mapper from elsewhere then breaks the import rule. Plain SQL still gets through.
- Give the owning part its own pool, with the only role that may write the table. The database then refuses every stray write, however it was built. Keep that pool private too.
- Run the tests of the other parts under a role that can't write the table. This sees only the paths that those tests run.

## Rules

The architect has these rules in the same words and under the same numbers. A rule about structure is the architect's. When it protects something that people rely on, it is the owner's too.

1. **Write each rule in the design, with its reason, before a check enforces it.**
   - Reason: a rule that lives only in a tool's settings has no owner. Nobody can decide about it.
   - What breaks: it blocks a change, nobody knows what it was for, and somebody deletes it.
2. **Say for each use whether it is allowed, required or forbidden, and whether indirect use counts.**
   - Reason: a missing allowed use is fine, and a missing required one is a finding. Tools also differ on indirect use.
   - What breaks: "A must not use C" fails on the legal chain from A through B to C.
3. **Say what every result covers: the view, the revision, the extractor and the map. Record what it can't see, and what covers that instead.**
   - Reason: imports, calls, data writes and running jobs are separate views. No check sees them all.
   - What breaks: "99% of the imports are mapped" sounds fine, until the rest is the code that writes the orders.
4. **Check the evidence before anything else. Until then a difference is a candidate, not a violation.**
   - Reason: a wrong name, a file in the wrong folder and an outdated design all give the same report as a shortcut.
   - What breaks: you delete a use that somebody had approved, or fix code because of a mistake in the map.
5. **Never edit the design to match the code, and never loosen a check to make it pass. Only whoever owns the rule decides that.**
   - Reason: the first turns an accident into an approval that nobody gave. The second hides the finding without deciding it.
   - What breaks: the design has changed, and the people who own it don't know.
6. **Compare known violations by name, never by count. The list only shrinks.**
   - Reason: the list is a memory, not a permission. An entry that was fixed is forgotten, so that a return counts as new.
   - What breaks: one is fixed, another is added, the count is the same, and the build passes.
7. **Make an exception narrow, named, approved and dated. It covers one use or one writer, and everything else still fails.**
   - Reason: it is a decision, not a gap. When the date comes, somebody has to decide again.
   - What breaks: a whole folder is excluded, and new violations hide exactly where the risk is highest.
8. **Show each check a deliberate violation of every form that it claims to catch.**
   - Reason: a check that has never failed has never been shown to work.
   - What breaks: the extractor skips imports inside functions, and the build is green for the wrong reason.
9. **Correct the map only for a reason that doesn't depend on the result. Never merge two parts to make a finding go away.**
   - Reason: the map is an interpretation. Changing it can hide or reveal a violation while the code stays the same.
   - What breaks: the finding is gone, and the forbidden import is still there.
10. **Keep the file and line behind every arrow.**
    - Reason: one arrow can stand for many imports.
    - What breaks: you fix one file, the arrow stays, and nobody knows why.
11. **When the design changes, change the rules, the map and the checks together with the code, after the design change is agreed.**
    - Reason: they are one decision.
    - What breaks: the build is red because the rules ran ahead of the code, or green because the code ran ahead of the rules.
12. **Once a rule is agreed, run its automated check on every change, and let a break fail the build. Give every check that needs a reader a trigger and a name.**
    - Reason: a check that waits until the code is clean lets new violations in meanwhile.
    - What breaks: the check exists, nobody runs it, and everybody believes that it holds.
13. **A passing check speaks for one view only. It says nothing about blurred structure, and nothing about behavior.**
    - Reason: the checks make the right path the only path. Only a test of the behavior shows that the path is right.
    - What breaks: the imports are clean, and a nightly job writes the table directly.

## Steps

**Plan**
1. List what your change adds: uses of other parts, writes, entry points, files in shared folders.
2. Hold that list against the table of allowed uses and the design entries, before you write code. If something isn't allowed, change the plan, or ask for a design change now.
3. For a new rule, ask where a break would show. Choose the check that looks there.
4. Write into the plan which checks, map rules and exceptions change, and which agreed decision stands behind each.

**Build**
1. Run the checks before every commit. A broken rule then costs seconds.
2. For a new check, write the deliberate violations first, one for each form. Watch each one fail. Then let a permitted case pass.
3. Have somebody else write some of the violations. Whoever writes both the check and its violations can miss the same form twice.
4. Break a rule on purpose in the pipeline once, and see that your installed version of the tool really stops the build.
5. If the code already breaks the rule, record each violation by name and fail on new ones. Don't leave out whole parts.

**When the design adds a part**
1. Add it to the map, in the right place in the order.
2. Put it into the layers. Each new line opens new downward imports. List those pairs again, and forbid the ones that aren't allowed.
3. Write the contract that protects its private code.
4. If it wraps an outside provider, forbid the provider's package everywhere else.
5. Add its tables to the search for writes, and its jobs to the list of entry points.
6. Put all of this into the same change as the code.

**When a check fails on your change**
1. Open the witness. Is it really that import? Does the file really belong to that part? If the check misread the code, repair the check or the map, and have whoever owns the rule look at that repair.
2. Read the rule and its reason in the design.
3. Look up the history: the commit, the pull request, any recorded decision.
4. If the code is wrong, fix it. Remove everything that came with the shortcut, such as a direct write beside the import.
5. If the design is wrong, push back. The code that depends on the answer waits.

**Hand over**
1. Name the rules that you touched, the checks that ran, the revision, and what the checks can't see.
2. List new entry points, new writers, new files in shared folders and changes to the map. The design engineer needs them for the context docs.
3. Delete the entries of violations and exceptions that are gone.

## Tests that prove it

One case for each form of the same forbidden import, against the extractor from above:

```python
import pytest

FORMS = {
    "plain": "import shop.stock.tables",
    "renamed": "from shop.stock import tables as t",
    "inside a function": "def load():\n    from shop.stock import tables",
    "relative": "from ..stock import tables",
}

@pytest.mark.parametrize("source", list(FORMS.values()), ids=list(FORMS))
def test_sees_every_form_of_import(source: str) -> None:
    found = [imported for _, imported, _ in imports_in("shop.returns.desk", "shop.returns", source)]
    assert found == ["shop.stock.tables"]
```

| Check | It must fail on | It must pass |
| --- | --- | --- |
| Allowed uses | One use that isn't in the table | A legal chain: A uses B, and B uses C |
| Only through the interface | A private import from each part that may use the interface | An import of the interface |
| Layers and cycles | One upward import | Every downward use that the design allows |
| Required use | The same code with that use taken away | The code as it is |
| Search for writes | Insert, update and delete, and a statement over several lines | The owning part's writes, and a table with a longer name such as `stock_levels_archive` |
| Database role | Plain SQL, SQL built from pieces, and a write through the mapper | The owning part's writes, and everybody's reads |
| Known violations | One that was fixed and came back | One that only moved to another line |

The last row, by name:

```python
def judge(found: set[str], known: set[str]) -> tuple[set[str], set[str]]:
    """Return the new violations, and the list of known ones to keep for the next run."""
    return found - known, found & known

def test_a_fixed_violation_that_returns_is_new() -> None:
    desk = "returns.desk -> stock.tables"
    _, known = judge(found=set(), known={desk})  # it was fixed
    new, _ = judge(found={desk}, known=known)  # it came back
    assert new == {desk}
```

Name a violation by the importer and the imported module, not by its line. A renamed file then looks new. That is the safe side: somebody looks, and confirms it.

## What a break looks like

| What you see | What it may be | What you do |
| --- | --- | --- |
| An import of another part's private code | A shortcut. Often the interface lacks an operation | Use the interface, or ask for the operation |
| A write to another part's table, and every import check is green | A second writer through the shared database session. It skips the owning part's guard, its log entries and its messages | Call the owning part's operation |
| A contract that fails on a legal chain | The rule means direct use, and the tool counts indirect use | Ask to have the contract say what the rule says. Don't delete it |
| A new finding, and no code changed | The extractor, its settings or the map changed. The use may be old | Run the old revision under the new setup before you say when it came in |
| A finding is gone, and no code changed | Somebody changed the map, merged two parts or added an ignored import | Look for the decision behind it |
| A required use is missing | The code doesn't do it, or the map left it out | Check the map first |
| A job or a handler that is on no list | An entry point that nobody decided on | Report it like any other finding |
| Business rules in a shared folder | Drift. No rule breaks, and every check passes | Move the code to the part that owns the rule. A contract around it doesn't help |

## When to push back

Bring the finding and the proof. Until there is an answer, the check stays red, or whoever owns the rule grants an exception. You don't write one for yourself.

- **The interface lacks an operation that you need.** Bring the call, and each place where somebody already reached around the interface. Ask for the operation. Both need repair: the shortcut, and the gap in the interface.
- **The rule is too strict to follow sensibly.** Bring the code that it forces on you, and what that costs. Ask what the rule protects, and show that your way still protects it.
- **The use was approved.** Bring the recorded decision, dated before the change. Then the design is out of date, and the code stays.
- **The obligation is met already.** You get private data only through a part that logs each look. Show that log entry. You don't need a second one.
- **The check can't see the rule.** Name the view in which a break would show, and what a check there takes.
- **The rule changes every week.** Show how often. Ask to report without failing until the design has settled.

A release that is due today is no proof. It is a reason to ask for an exception.

## Watch for
- **"Fix the failing build."** That means the code, or a design change. It never means an ignored import, a wider contract, a different map or an edited design.
- **The order of the map.** Where the first match decides, a specific rule behind a broad one never fires. Nothing tells you.
- **Code that belongs to two parts.** If one helper maps to both, one import becomes several arrows. Those come from the map, not from the code. Split the helper, or settle first who owns it.
- **Private objects that leave through the interface.** Every import is legal, and the caller still holds the inside of another part. Only a review sees it.
- **Cycles through callbacks and events.** No import shows them either.
- **A clean part that can't stand alone.** A package without a single violation can still crash when it runs by itself. Run it before you rely on it.
- **An import that is never called.** It satisfies the check for a required use, and nothing gets logged.

## Done when
- The design allows every use, write and entry point that you added.
- The checks ran on the revision that you hand over, and their deliberate violations still fail.
- Nothing was ignored, widened or mapped differently without whoever owns the rule.
- The list of known violations didn't grow.
- A test of the behavior stands behind each rule that protects data.
- The hand-over says what the checks can't see.

## Then open
- `cache/judging/evolutionary_architecture.md`: for checks of other promises, such as speed, privacy and correct data.
- `cache/principles/refactoring.md`: to take out a forbidden use without changing the behavior.
- `cache/principles/information_hiding.md`: when callers keep reaching for private code.
- `cache/storage/data_mapper.md`: when writes through a mapper have to stay inside one part.
- `cache/deployment/modular_monolith.md`: when the parts are modules in one process.
- `subjects/changing_what_exists.md`: when checks come into old code.
