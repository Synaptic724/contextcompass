# Structured analysis and design: coding version

Purpose
- Turn process specifications and a data dictionary into modules that can be changed one at a time, and prove every rule that the specifications state.

Use it when
- The design gives you data-flow diagrams (DFDs), a data dictionary or process specifications, or the ticket names structured analysis and design.
- You divide a program into modules, and have to show that the division is a good one.
- An action depends on several conditions together.
- A function takes a flag that picks the branch inside, or several functions share data at module level.

## Don't use it when

- **The whole job is one function with one purpose.** Write the function. A chart of one box says nothing.
- **The program follows the groups in a stream.** Derive its loops from the data instead.
- **The rules belong to a thing with a long life,** such as an order that gets placed, paid, changed, sent and returned. Then every process holds a piece of its rules. An object or a state machine keeps them together.
- **The hard part is a search or a balance of wishes.** The specification gives you the hard rules, and nothing for the search.
- **The hard part is two requests at the same moment.** This method shows where the rule has to hold. It doesn't show how.

Rules 10 to 13 below are worth keeping in any case. They keep coupling low (how strongly modules depend on each other) and cohesion high (how strongly the parts of one module belong together). They hold for object-oriented code too.

## What it looks like in code

**From the model to the code**

| In the model | In the code |
| --- | --- |
| Flow | Data that goes in or out of a call. Never the call itself |
| The same value before and after a check | Two names, or two types. They mean different things |
| Dictionary entry | Fields, their legal values, and a check where the data comes in from outside |
| Store | Data that waits between events. The DFD doesn't say whether it is one table or several |
| Primitive process, which is one that isn't split further | One or more modules. One module can also serve several processes |
| Precondition that isn't met | A refusal, with the reason that the specification names |
| Postcondition | Something that is true in the whole store after every success |
| Event of type T, set off by time | A scheduled job |
| Outside service | One module that knows its interface |

**Get, compute, put** (transform-centered design). This is the shape for one main flow of data. A shop writes to customers whose returned item is late. The owner has settled what that means: more than seven days after the promised day.

```python
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
class Return:
    item: str
    email: str
    promised: date
    reminded: bool = False


def get_late_returns(today: date, returns: list[Return]) -> list[Return]:
    """Source branch. It delivers the input in its most abstract form: a late return."""
    limit = today - timedelta(days=7)
    return [r for r in returns if r.promised < limit and not r.reminded]


def compose_notice(late: Return) -> str:
    """Central transform. Data in, data out: it reads no store and sends nothing."""
    return f"We are still waiting for the {late.item} that you promised by {late.promised}."


def put_notice(late: Return, text: str, send: Callable[[str, str], None]) -> None:
    """Sink branch. The only module that knows how a notice leaves."""
    send(late.email, text)
    late.reminded = True


def send_late_notices(
    today: date, returns: list[Return], send: Callable[[str, str], None]
) -> None:
    """Top module. It calls the others and passes data between them."""
    for late in get_late_returns(today, returns):
        put_notice(late, compose_notice(late), send)
```

To find the middle, follow the input until it is as far from its raw form as it gets and still counts as input. Here that is "a late return", not "a row". Follow the output back to the point where it first counts as output, here the text of a notice. What lies between is the central transform. You can test it with plain values, and another mail service only changes the sink branch.

**One dispatcher, one handler for each kind** (transaction-centered design). This is the shape for several kinds of requests. One module recognizes the kind and calls the handler for it. That is its only decision. It refuses an unknown kind. Each handler can again be get, compute, put. The name has nothing to do with a database transaction. It promises nothing about all-or-nothing updates.

**The dictionary at the edge.** Check data from outside once, where it comes in. Look for what is missing, what is illegal and what nobody defined.

```python
from collections.abc import Mapping

LEGAL = {"return-reason": {"faulty", "wrong item", "changed mind"}, "opened": {"yes", "no"}}
REQUIRED = {"order-id", "item-id", "return-reason", "opened"}
OPTIONAL = {"entered-by"}

def problems(packet: Mapping[str, str]) -> list[str]:
    """return-request = order-id + item-id + return-reason + opened + (entered-by)"""
    found = [f"missing {name}" for name in sorted(REQUIRED - packet.keys())]
    found += [f"undefined {name}" for name in sorted(packet.keys() - REQUIRED - OPTIONAL)]
    found += [f"illegal {name}: {packet[name]}" for name, legal in LEGAL.items()
              if name in packet and packet[name] not in legal]
    return found
```

**A decision table as data.** Then a test can prove that it has no gaps and no overlaps.

```python
# The conditions: faulty, in time, opened. A dash means that the value doesn't matter.
RULES = {
    ("yes", "-", "-"): "refund in full",
    ("no", "yes", "no"): "refund in full",
    ("no", "yes", "yes"): "refund minus the opening fee",
    ("no", "no", "-"): "refuse",
}

def actions_for(case: tuple[str, ...]) -> list[str]:
    return [action for rule, action in RULES.items()
            if all(want in ("-", have) for want, have in zip(rule, case))]
```

**One writer for a rule that must always hold.** The specification says "no return is refunded twice". It doesn't say how. Here the table's primary key makes it hold, also when two requests arrive together. A look before the insert wouldn't, because both requests can pass it.

```python
import sqlite3

def record_refund(db: sqlite3.Connection, return_id: str, cents: int) -> bool:
    """The only writer of refunds. return_id is the primary key of the table."""
    try:
        with db:
            db.execute("INSERT INTO refunds (return_id, cents) VALUES (?, ?)", (return_id, cents))
    except sqlite3.IntegrityError:
        return False   # refunded before: a refusal that comes back as data
    return True
```

## Rules

The architect has the same rules in the same words. Argue with the reason, not with the rule. Rules 1 to 7 are about the model that you build from. Rules 8 to 13 are about your program.

1. **Fix the system's edge first, with a statement of purpose, a context diagram and an event list. The three must agree.**
   - Why: nobody in the project can change the parties outside. An input that is found late moves everything inside.
   - What breaks: something happens out there, and the code has no way to learn of it.
2. **Keep technology out of the essential model: no process named after a person or a machine, no store that only the technology needs, no check on data that the system made itself.** Data from outside does get checked, and a store that a law asks for stays.
   - Why: technology changes faster than the rules.
   - What breaks: you can't tell which details are rules, and which ones you may change.
3. **Balance every level against the one above it. The flows in and out of a process match the flows in and out of the figure below it.** One flow above can be several below, when the dictionary defines it that way.
   - Why: different people or agents draw different levels.
   - What breaks: your figure sends data outside, and nobody approved that where the edge is decided.
4. **Define every flow and every store in the data dictionary, and use every entry.**
   - Why: two readers give the same name two meanings.
   - What breaks: a field arrives that nobody defined, or you build one that nobody uses.
5. **Write exactly one specification for each primitive process, which is one that isn't split further. Write none for a process that has a figure below it.**
   - Why: the figure already says what that process does. A second text only repeats it.
   - What breaks: the two differ, and you can't tell which one counts.
6. **A rule that must always hold binds every process that writes any store the rule mentions.**
   - Why: a rule about two stores can be broken from both sides.
   - What breaks: an order is checked against the stock. Later a stock correction leaves it without stock, and nobody is told.
7. **Keep the essential model intact. Implementation decisions go beside it.** The model changes only when the rules or the outside parties change.
   - Why: it lets you say, for every failure, whether the rule, the way of working or only the program has to change.
   - What breaks: every change of technology turns into a change of the rules.
8. **A flow is not a call, and a process is not a module.**
   - Why: data often moves toward the caller. A module asks a store for orders, and the orders come back the other way.
   - What breaks: calls run the wrong way, and a job that two processes share is written twice.
9. **Draw the program as a structure chart, and judge it by coupling and cohesion before there is code.**
   - Why: the chart leaves out order and conditions, so you see what depends on what.
   - What breaks: the division follows the order of the steps, and one change of format reaches many modules.
10. **Pass data between modules, not switches that steer the other module.** A fact about the case is data, even when the module branches on it.
    - Why: with a switch, the caller takes part in the inner workings of the other module. It gets worse with every new value, and with every level that the switch passes through.
    - What breaks: a change for one caller lands in a function that all callers use.
11. **Share data only with the modules that need it. Pass the rest as parameters.**
    - Why: shared data couples every module that sees it to all the others. N values and M modules make N x M x (M - 1) paths for a change to spread. Ten settings and four modules make 120. Two settings and the two modules that need them make 4.
    - What breaks: a change in one module causes an error in another one that has nothing to do with it.
12. **Give each module one function that one short sentence can name.** Two steps can stay together when the second one uses the result of the first.
    - Why: a module with one job can be understood, tested and replaced alone.
    - What breaks: one caller needs a change, and the module stops working for the others.
13. **Keep the effect of a decision inside the module that decides and the modules below it.**
    - Why: otherwise a flag has to travel back up, or the decision is made twice.
    - What breaks: two modules have to agree on a flag, and nothing makes sure that they do.

Free to choose: the symbols, the form of each specification, how deep each branch goes, the shape of the program, and the tools.

## Steps

**Plan**

1. Read the specification of each process in the piece, and hold it against its figure and the dictionary. Every incoming flow is read. Every outgoing flow is produced. Every noun has an entry, or is defined right there.
2. Decide which modules carry out which processes. A job that two processes share becomes one module. They don't have to match one to one.
3. Choose the shape: get, compute, put for one main flow, or a dispatcher for several kinds of requests. You can mix the two.
4. Draw the structure chart: a box for each module, a line for each call, and a table with what goes in and out of each call. Leave out order, loops and conditions.
5. Judge it. Write one sentence for each module, and read it with this table.

   | The sentence has | The module probably |
   | --- | --- |
   | "and", a comma, or two verbs | does more than one job |
   | "first", "next", "then", "after" or "when" | is held together by order or by time |
   | a verb without one specific object, such as "process all data" | is a collection of similar jobs, often with a switch |
   | "initialize" or "clean up" | is held together only by the moment when it runs |

   From weak to strong, the ties inside a module are: coincidental, logical, temporal, communicational, sequential, functional. The first two are much weaker than the rest, and the last one is much stronger. Sequential is acceptable: `put_notice` above sends and then marks. Move the marking out when a second sender appears.
6. Give each module a short specification: what goes in, what comes out, and what it refuses. Start from the process specification, and add what only the program needs.
7. For each rule that must always hold, name the one module that writes each store it mentions, and how the rule holds when two requests arrive together.
8. When you can't decide, divide more finely. Two modules are easy to put back together. A function that exists twice is hard to spot.

**Build**

1. Write the tests from the specifications: one for each column of a decision table, each refusal and each postcondition.
2. Check outside data where it comes in, and don't check it again inside.
3. Keep stores and sending out of the central transform.
4. Use the names from the dictionary.

**Hand over**

1. Name the process specifications that you carried out, and the modules that do it.
2. List what the model lacked: a flow, an entry, a combination, a refusal reason.
3. Give the design engineer the chart as you built it.

## Tests that prove it

| Test | What it proves |
| --- | --- |
| The central transform with plain values | It has no hidden inputs |
| One test for each column of a decision table, and one that looks for gaps and overlaps | Every combination is settled, once |
| Each precondition broken alone, and two of them broken together | The right refusal, in the order that the specification gives |
| The postcondition over the whole store after a success | The rule holds, not only for the new row |
| Two requests for the last item at the same moment | Exactly one of them succeeds |
| Every other process that writes a store of the rule, on data that would break it | The rule binds all of its writers |
| A packet with a missing part, an illegal value and an undefined part | The check at the edge |
| A request of an unknown kind | The dispatcher refuses it |
| An outside service that refuses, and one that never answers | The events that the way of working defines for this |

```python
from itertools import product

def test_every_combination_has_exactly_one_rule() -> None:
    for case in product(("yes", "no"), repeat=3):
        assert len(actions_for(case)) == 1, case
```

**The models can be tested too.** Keep the flows as text or data, and check them on every change.

```python
Flow = tuple[str, str, str]   # name, from, to

def crossings(flows: list[Flow], inside: set[str]) -> set[Flow]:
    """The flows that cross the edge of a figure: name, direction, outside party."""
    found: set[Flow] = set()
    for name, giver, taker in flows:
        if giver in inside and taker not in inside:
            found.add((name, "out", taker))
        elif taker in inside and giver not in inside:
            found.add((name, "in", giver))
    return found
```

Figure 1 balances when `crossings(upper, {"1"})` equals `crossings(figure_1, {"1.1", "1.2"})`. First replace each composite flow with its parts from the dictionary. A store that the upper figure shows is not inside. This finds a flow that is missing at the edge. It doesn't find one that 1.2 forgot and 1.1 has, so check each specification against the figure too.

## What a break looks like

| In the code | What it is | What to do |
| --- | --- | --- |
| `list_orders(orders, for_packing)` with `if for_packing:` inside | A switch (control coupling) | Two functions, `paid_orders` and `first_batch`. The caller decides by what it calls |
| Settings or a `global` at module level that many functions use | Shared data (common coupling) | Pass each function what it needs |
| A module that sets a variable inside another one, or replaces its function at run time outside of tests | A grip on the inside of a module (content coupling, the tightest) | Make it a parameter |
| `last_error`, set deep down and read by a module far above | A decision whose effect escapes | Return the reason as data |
| `startup`, `cleanup`, `process_all`, `handle_misc` | Jobs that only share a moment or a likeness | One function for each job |
| Module names that match the processes one to one, with the same job in two of them | A DFD copied as modules | One shared module |
| Two places that write the same store | A rule with two doors | Send both through the one writer |
| The same input check in three places | Checks on the system's own data | One check at the edge |
| A branch, a limit or a wait that no specification mentions | A rule that someone made up | Ask, and get it into the specification |

Not a break:

- A parameter in an `if`, when it is a fact about the case. A function that words a message by the customer's channel decides on its own data. A switch is set by the caller to steer the other module.
- An error or an end-of-data signal as a return value. It says what happened. It must not tell the caller what to do.
- Modules that don't match the processes one to one.
- A dispatcher that calls many handlers. Other modules should call about half a dozen at most.

## When to push back

| You find | Bring this as proof | Ask for |
| --- | --- | --- |
| A specification that can't be built from its inputs | The line, and the flow or entry that is missing | A corrected model. Building tests the model too |
| A combination without a rule | The combination, from the test for gaps | The owner's answer |
| A value that is still open | The dictionary entry | The owner's answer. Don't fill it in |
| A rule with no word about simultaneous requests | A test in which both requests succeed | A decision: a database constraint, a lock or a single writer |
| One module asked for each process | The job that would exist twice | One shared module |
| Rules about one thing in many processes | The list of places that the last change of a rule touched | An object or a state machine for that thing |
| A format that many modules know | The modules that one change of format reaches | One module that hides the format |
| Data that leaves the system without a flow on the context diagram | The field, and where it goes | Approval of the changed edge, before you build it |

## Watch for

- **A DFD that you read as a call chart.** It looks like a diagram of parts, and it isn't one. Draw the structure chart first.
- **Code that only looks alike.** Remove duplicate functions, not duplicate code. Two rules that read the same today can change apart tomorrow.
- **Modules with a memory.** The same input gives another result the next time, and callers have to know the inside. Keep the state outside, or say clearly that there is some.
- **Size as a rule.** Look closer at a module with fewer than five or more than 100 statements. That is a sign, not a verdict.
- **Speed too early.** Many small modules cost a little. Measure first, and then work on the few that matter.

## Done when

- Every process specification in the piece has its modules, and every module has a one-sentence purpose.
- The chart was judged before the code, and the code still matches it.
- No switch, no shared data and no reach into another module, or the plan says why.
- Every decision table is complete, and a test proves it.
- One module writes each store that carries a rule. Every rule that must always hold has a test with two requests at once.
- Outside data is checked where it comes in, against the dictionary.
- The gaps that you found are back with the architect.

## Then open

- `subjects/rules_that_must_never_break.md` when two requests can break a rule.
- `cache/data/data_centered.md` when a program follows the groups in a stream.
- `cache/principles/information_hiding.md` when a format or an outside service is likely to change.
- `cache/data/functional.md` to keep the central transform free of side effects.
- `cache/describing/state_machines.md` or `cache/domain/object_oriented.md` when rules pile up around one thing.
- `agent_onboarding/default/engineer/skills/testing_discipline.md` to build the tests.
