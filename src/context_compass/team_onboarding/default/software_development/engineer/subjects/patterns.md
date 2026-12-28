# Patterns: coding version

Purpose
- Add a pattern only for what really varies, build it so that its promise holds, and tell one decision from two that look alike.

Use it when
- Your plan adds an interface, a base class, a factory or a wrapper.
- You're about to copy a rule, or to merge two pieces of code that look alike.
- The design names a pattern, and a function might do.

Don't use it when
- There's one case and one caller. Write the function, and call it.
- The second case is a guess. Keep the code direct. The next real change shows where to open it up.
- The other side is stable and in the same hands. An interface there only adds reading time.

What it looks like in code

Ask what really varies. Start in the second column, and move on only when the third holds today.

| What varies | Start with | The pattern, and when it earns its place |
| --- | --- | --- |
| Values in one formula | A table | None. A missing value is "not configured", not a default |
| How an answer is worked out | A function, passed in | **Strategy** object: a variant needs checked setup of its own |
| Who hears about a change | A direct call | **Observer**: listeners come and go on their own |
| What one control does to the others | One form handler | **Mediator**: reused controls each carry a copy of the same rule |
| Which object gets made | A constructor, in the setup code | **Factory Method**: a framework already selects subclasses |
| Which objects get made together | One function that returns a checked set | **Abstract Factory**: independent suppliers each bring a whole set |
| How a result gets built | One function over the complete input | **Builder**: one long sequence feeds different results, or input arrives in stages |
| A step around a call | A call in the function | **Decorator**: optional steps, combined differently on several objects |
| Who reaches an object, or when it loads | One guarded function | **Proxy**: several callers need the same gate, or most never open a costly object |
| What a supplier calls things | A mapping function next to the call | **Adapter**: several callers need it, or it takes a session or several calls |
| One step in a fixed order | A function, passed in | **Template Method**: a framework selects the subclass and owns the order |
| What a thing may do next | A field and a condition | **State machine**: the answer depends on what already happened, and several callers ask |

The others start plain too: a lookup before a Chain of Responsibility, a direct call before a Command, one instance that's passed in before a Singleton.

Two policies without an interface. The check that both must obey sits outside them, and "none" is an answer:

```python
from typing import Callable, NamedTuple, Optional

class Depot(NamedTuple):
    km: int
    stock: int

RANK: dict[str, Callable[[Depot], int]] = {"nearest": lambda d: d.km, "fullest": lambda d: -d.stock}

def choose(depots: list[Depot], policy: str) -> Optional[Depot]:
    """Choose a depot that has the item, or None. An unknown policy raises KeyError."""
    stocked = [depot for depot in depots if depot.stock > 0]
    return min(stocked, key=RANK[policy], default=None)
```

Rules

For building one:
1. **A pattern needs a case that exists today.** A requirement that's already agreed counts as one. A guess costs code, tests and reading time now. What breaks: every change goes through an interface with one class behind it, and no test uses another.
2. **A check that every variant must obey stays outside the variants.** A new variant forgets it, and an override skips it. What breaks: one policy offers what nobody may have.
3. **Variants share one contract, failures included.** A matching signature promises nothing. Say what comes back when nothing fits, a fact is missing or a reply is lost. What breaks: "failed" from one provider means "maybe sent", and the caller sends it twice.
4. **Parts that must match are chosen together, once, and checked.** Each can be fine on its own. Choose where the input is known, and keep the choice for the whole run. What breaks: a reader with another supplier's code list gives a result that looks right and is wrong.
5. **The order of the wrappers is part of the contract.** `count(cache(read))` counts requests. `cache(count(read))` counts real reads. Say whether a wrapper's own failure stops the call. What breaks: a log that never sees a cached answer.
6. **A proxy protects only what can't be reached around it.** Check cached answers too, and again before you hand one over, because permission can end while you wait. What breaks: a second way to the real object skips the check.
7. **Never invent a fact that the supplier didn't send.** "Accepted" never becomes "delivered". What the source doesn't say is "unavailable", because the caller can't tell a guess from a report. What breaks: people act on the guess.
8. **A listener only hears what it can afford to miss.** Its call isn't saved anywhere. **Work that's owed is saved together with the change that caused it.** What breaks: the program restarts, and the work is gone.
9. **Unfinished work stays private, and a finished result owns its data.** Input can stop early, and a builder gets used again. What breaks: half a file is published, or a result that's already out changes.
10. **A rule about many records is kept where they are saved,** by a constraint, or by a lock or a version that covers all of them. Two requests can both pass an earlier check, and a singleton only knows its own process. What breaks: the last seat is sold twice.
11. **Only transitions change the state.** Any other writer goes around every rule. What breaks: an import ships an order that was canceled.

For code that looks alike:
- Ask: **if one changes, must the other change too?**
- Yes: it's one decision. Give it one owner, and send every write through it, or the next fix misses a copy. When two live paths already disagree on a rule that must hold, don't wait for a third.
- No: leave both, even when the lines are the same. A shop's screen rounds "days left to return" up. The refund needs the exact deadline. With one shared helper, a late return gets its money back.
- Partly: share only what means the same to both, such as the time between two dates. Rounding and limits stay with each caller.
- A helper with a flag for each caller was never one decision. Split it.
- Two guards for one promise aren't duplication. The code refuses early, with a reason. The database constraint holds when two people save at once. Keep both.

For who gets the job:
- Give a rule to the code that has its facts. Callers that unpack the same object, each with a version of the rule, show that it's in the wrong place.
- Not when it pulls in an outside dependency or another reason to change. An order knows the phone number, but a `send` function that's passed in does the sending.
- Look past the imports. Code also depends on timing, order, and what a result means.
- Split a class by who asks for changes to it, not by its size. Don't split one rule over two places.

Steps

Plan
1. Write in one line what varies, with the case that exists today.
2. Sketch the pattern and the plain version, with the same outcomes and failures.
3. Walk two changes through both: one to the shared rule, and one that only a single caller wants. One owner can help with the first and hurt with the second.
4. Put in the plan: what varies, the plain version, your choice, and what you left out on purpose, such as "no sender interface, there's one provider".

Build
5. Write the contract as tests, and run them against every variant.
6. Choose the variant in the setup code. Don't call an overridable method from a constructor: the subclass may not be ready.

Hand over
7. Say what would make the plain version win again, and which lookalikes you left apart and why.

Tests that prove it
- An input on which two variants give different valid answers. Where they agree, nothing shows which one ran.
- The real entry point. A test of the variant alone misses a wrong registration.
- Wrappers: a normal call, a retry, a cached answer and a failure, with the count for each.
- Parts that must match: a wrong pair, which has to be refused.
- Listeners: one that fails before the others ran, one that joins during a change, and one that closes with a message on its way.
- Builders: input that stops early, and a second build after the first result was handed out.
- A shared rule: the same case through every route, and two saves at the same moment.

What a break looks like
- An `if` on the variant's name, outside the place that chooses.
- One provider's status code in several files, or a business class that imports its client.
- A listener or a form that makes a business decision. An enabled button is only permission to try.

When to push back
- The design names a pattern, and a function keeps the same promise. Show both on the same inputs and failures.
- The design shares one rule between groups who change it for different reasons. Show the change that breaks one of them.
- The design promises a fact that the supplier doesn't give. Show the supplier's reply.
- The design keeps a rule about many records with an earlier check. Show two requests that both pass.

Done when
- Every interface, base class, factory and wrapper names the case that needs it today.
- A test fails when the wrong variant is wired in.
- Each rule that must hold has one owner, and every route goes through it.

Then open
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`, `cache/objects/which_one_fits_creating_objects.md`, `cache/objects/which_one_fits_adding_behavior_around_an_object.md` or `cache/principles/which_one_fits_duplication_and_coupling.md` when it's a close call.
- The pattern's own skill before you build it, such as `cache/objects/strategy.md`.
- `cache/describing/state_machines.md` for a status with rules.
- `cache/failure/transactional_outbox.md` for work that's owed.
