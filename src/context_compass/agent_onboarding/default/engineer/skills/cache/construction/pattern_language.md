# Pattern language: coding version

Purpose
- Helps you build a pattern for the problem it solves, settle the problem it creates, and prove it when it doesn't fit.

Use it when
- You plan or build a piece whose design entry names a pattern language, or a pattern from one.
- Your piece settles a problem that an earlier choice created, such as matching an answer to its question.
- You find code that guesses, or that makes up for an earlier decision.
- You are about to add a class because a pattern has that name.
- You solved a problem that will come back elsewhere.

## Don't use it when

A pattern is a problem that keeps coming back, with the core of a solution. A pattern language links patterns, so that each choice leads to the next question. You don't need the links when:

- **Your piece has one known problem with a known solution.** Look that one pattern up, and build it.
- **The framework, the database or a package already gives you the arrangement.** Check that it really does. Then go on to the next question.
- **Plain code settles it.** A loop that runs next to the database needs no pattern for reading in batches.
- **The design left the pattern out.** Read the reason. While it holds, don't bring the pattern back.

## What it looks like in code

A pattern fixes a relationship and leaves the form open. "Every refund goes through one part, which checks and records in one step" can be a transaction, a constraint in the database or a single writer. You choose the form.

| In the pattern | In your work |
| --- | --- |
| Context: when the problem comes up | Facts that you check in the code: who calls, from where, how many at once, over a network or not |
| Forces: the needs that pull against each other | The reason in the docstring, and the cases in the tests |
| Solution | One relationship that holds on every route |
| Resulting context: the new questions that it creates | The next tests, and the next questions on the ticket |
| Necessary link | Code that settles the new problem, or a written reason why it needs none |
| Optional link | Nothing, until somebody confirms that it is worth its cost |
| Competing link | One choice for this operation. Another operation may choose differently |

**One element for patterns that share a reason.** An online shop takes items back. Its design names two patterns: Single Refund Desk, and Refusal With a Next Step. Both exist because a return may be refunded only once. So one function carries both. The function has the business's name. The docstring names the pattern and its problem.

```python
import sqlite3
from typing import Optional

def record_refund(db: sqlite3.Connection, return_number: str, cents: int) -> Optional[str]:
    """Record the refund of a return, once. Give back None, or a refusal with a next step.

    Single Refund Desk: the warehouse and support can both ask at the same moment.
    """
    save = "INSERT INTO refunds (return_number, cents) VALUES (?, ?) ON CONFLICT (return_number) DO NOTHING"
    with db:
        saved = db.execute(save, (return_number, cents))
    return None if saved.rowcount == 1 else "Already refunded. Tell the customer the date of the refund."
```

`return_number` is the primary key of `refunds`. So the check and the record are one step, and the second request changes nothing.

**The context decides about the form.** A customer scrolls through 160 old orders on a phone. Each request is a trip over the network. Two patterns compete, and a third combines them:

| Pattern | Requests for the first 20 | Requests for all 160 | What it gives up |
| --- | --- | --- | --- |
| Iterator: one order at a time | 20 | 161 | A round trip for every order |
| Batch Method: all at once | 1 | 1 | Nothing shows until everything has arrived |
| Batch Iterator: a position, and a stride of 20 | 1 | 9 | More questions, see below |

Next to the database, where each access is cheap, the first one is fine. For the phone, this design chose the third:

```python
from typing import Callable, Iterator

def past_orders(fetch: Callable[[int, int], list[str]], stride: int) -> Iterator[str]:
    """Read orders over the network. Batch Iterator: each request costs a round trip."""
    position = 0
    while batch := fetch(position, stride):
        yield from batch
        position += len(batch)
```

The name hides open questions. What does a position mean when an order gets added while the customer scrolls? An order may be missed or shown twice. How large is a stride on a slow connection? What happens when one page fails? Settle them, or put them on the ticket.

## Rules

The architect has the same rules in the same words.

1. **The design names its language, the language's revision and the entry pattern.**
   - Why: these tell you which links guided the work, and whether you read an old version.
   - What breaks: you follow a link that a later revision took out. Write the revision on the ticket beside your plan.
2. **Each design move names the pattern it applies, and shows that the pattern's context holds here.**
   - Why: a pattern outside its context is a guess with a name.
   - What breaks: you get the cost of the pattern without the problem, such as batches and positions for a cheap local loop.
3. **Each move states its forces, and says which it settles and which it gives up.**
   - Why: the forces separate the right solution from a near miss.
   - What breaks: a check in each of two screens looks fine, until you read the force "a copied rule drifts apart".
4. **Every necessary link is followed, or closed with a written reason.**
   - Why: the choice created that problem. Nobody else will settle it.
   - What breaks: it comes back as a defect. Replies come in, and nothing matches them to a question. Something that you already have may settle it. Then write that down.
5. **Every pattern that was left out has its reason: its condition doesn't hold, a competing pattern was chosen, the problem doesn't arise, or it is an open question.**
   - Why: the next developer has to know whether it was turned down, didn't apply or was forgotten.
   - What breaks: somebody adds the broker "because it was missing". The reason also tells you what would bring it back.
6. **A local pattern is written in the standard form and marked as local. A published pattern keeps its published name.**
   - Why: people have to see what has proved itself elsewhere, and what is the team's own first try.
   - What breaks: a first try gets trusted like a proven solution, or somebody looks for a name that doesn't exist.
7. **A later finding may reopen an earlier decision. The fix goes where the cause is, and the reopening is written down.**
   - Why: a late case can show that an early premise was wrong.
   - What breaks: workarounds pile up behind the decision that causes them.
8. **The whole is checked, not only each move.**
   - Why: each part can be right, and they can still fail where two features meet.
   - What breaks: the warehouse works, support works, and together they refund twice.
9. **Patterns that share a reason share one element. A named pattern isn't a reason for a part of its own.**
   - Why: every extra part is one more place to look, and it spreads one rule over several files.
   - What breaks: a `RefundChecker`, a `RefundLock` and a `RefusalFormatter` for one rule. The condition is the shared reason. Don't cram unrelated jobs together.

## Steps

**Plan, on the design ticket**

1. Read the whole entry of the pattern: context, forces, solution, and what it leaves open. If the design gives you only a name, ask the architect for the rest.
2. Check the context in the real code. Write down what you saw: the callers, the routes, the numbers.
3. List the necessary links that your piece touches. Say what settles each one.
4. Look for something that already does the job. Look for an element that already has the same reason.
5. Find the premise that everything rests on, and the case that would break it. For anything that gets matched, ask: can this identifier have more than one open request?
6. Write down the numbers that the pattern leaves open, and how you will measure them.

**Build, one pattern at a time**

1. Write a test for the problem that the pattern creates, and see it fail.
2. Build the relationship before the rest: the one route, the one number, the one step.
3. Search for every other route that does the same job, such as scripts, nightly jobs and admin screens. Send them through the pattern's part, or tell the architect.
4. See what the pattern does to the system before you start the next one. If it makes things worse, take it out again, and tell the architect.

**When the design changes a pattern**

1. Take the patterns downstream of it from the design. Their context may have changed too.
2. Check the code and the tests of each one, not only of the pattern that changed.
3. If you run into a part that depends on it and isn't on the list, a link is missing. Tell the architect.

**Hand over, on the design ticket**

- The pattern, and the facts that show that its context holds.
- What settles each necessary link, and which test shows it.
- New questions that came up, and the numbers that you measured.
- Any two features that turned out to meet without a link between their patterns.

**Keep what you learned**

When a problem has come back and you know what settles it, write a candidate pattern and give it to the architect:

1. Collect the cases. Include one in which it failed, or in which something simpler was enough.
2. Write the context, the problem, the forces, the solution, what it gives up, and what it leaves open.
3. Name it after the key idea of its solution, not after your project.
4. Say how sure you are, and why. One use by yourself makes it a candidate.
5. If you can't think of another place where the problem would come up, it is a note for this design, and not a pattern.

## Tests that prove it

- **Test what the pattern leaves open.** Each new question names a test.
- **Test the awkward case for each identifier.** One customer can have two open returns. One phone can belong to two people. When one identifier can have several open requests, it doesn't tell you which one is meant:

```python
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Return:
    number: str
    customer: str
    item: str

def match_by_customer(waiting: list[Return], customer: str) -> Optional[Return]:
    """First design: the latest return that this customer announced."""
    found = [entry for entry in waiting if entry.customer == customer]
    return found[-1] if found else None

def match_by_label(waiting: list[Return], number: str) -> Optional[Return]:
    """After going back: the shop prints the number of the return on the label."""
    found = [entry for entry in waiting if entry.number == number]
    return found[0] if len(found) == 1 else None

LAMP = Return("R-1", "Kim", "lamp")
KETTLE = Return("R-2", "Kim", "kettle")

def test_the_customer_does_not_tell_which_return_it_is() -> None:
    in_the_parcel = LAMP
    assert match_by_customer([LAMP, KETTLE], "Kim") != in_the_parcel

def test_the_label_does() -> None:
    assert match_by_label([LAMP, KETTLE], "R-1") == LAMP
    assert match_by_label([LAMP, KETTLE], "R-9") is None  # goes to a person, never to a guess
```

The matching code wasn't the cause. The repair was one step earlier, where the return gets announced and gets its number. Some answers can't carry a number, such as a one-letter text message. Then keep at most one open question for each address. Put what would overlap into one message, and say there what an answer does to each request in it. Send unclear answers to a person.

- **Count what the pattern is meant to save.** For Batch Iterator that is requests:

```python
from itertools import islice

def test_the_first_screen_takes_one_request() -> None:
    requests: list[int] = []

    def fetch(start: int, count: int) -> list[str]:
        requests.append(start)
        return [f"order {number}" for number in range(start, min(start + count, 160))]

    assert len(list(islice(past_orders(fetch, stride=20), 20))) == 20
    assert requests == [0]
```

A count like this shows the shape. Whether the pattern is worth it takes a measurement on real data.

- **Walk one case through everything.** Choose one that crosses several patterns, and enter where people enter. For example: two returns of one customer, one of them broken, while the warehouse and support work at the same moment.
- **Take the relationship away for a moment.** Let one route write by itself. A test has to fail. If none does, the test is blind, or nothing needs the relationship.
- **Check the list, if the design keeps it as data.** This finds a necessary link that nobody answered. It can't tell whether an answer is right.

```python
def open_links(
    necessary: dict[str, list[str]], applied: set[str], left_out: dict[str, str]
) -> list[str]:
    """Name each necessary link that is neither followed nor closed with a reason."""
    return [
        f"{pattern} needs {needed}"
        for pattern in sorted(applied)
        for needed in necessary.get(pattern, [])
        if needed not in applied and not left_out.get(needed)
    ]
```

## What a break looks like

| What you see | What went wrong | What to do |
| --- | --- | --- |
| A script or a job that writes refunds by itself | The code went around the pattern. The pattern is still right | Send it through the one part. The design doesn't change |
| Code that guesses which return a parcel belongs to | An earlier decision no longer fits, and somebody patched its effect | Follow the link back. What made the guess necessary? |
| Replies are accepted, and nothing matches them | A necessary link was left open | List the necessary links of each pattern in the piece |
| Code that waits for an answer on the same call, after the design chose messages | The branch changed, and the code still follows the old one | Let the answer arrive by itself, and match it by its number |
| A `RefundBroker`, and nobody knows which problem it settles | Somebody collected a name | Ask what it made necessary next. If there is no answer, ask what a caller would lose without it |
| A broker inside one program | A well-known example was copied with every step | Check the condition of each step here |
| Three classes for one rule | One part was built for each name | Merge the ones that share a reason |
| An old class that looks like an iterator | Perhaps nothing. It may have another reason | Look for the decision. The shape proves nothing |
| "Standard pattern" as the only reason | A name was taken for proof | Ask for the forces, and for places where it has worked |

## When to push back

| What you found | What to show the architect |
| --- | --- |
| The pattern's context doesn't hold here | The callers, the routes and the numbers from the code |
| A necessary link is open | The case in which the new problem hurts |
| A premise is wrong | One identifier with two open requests, and the wrong result |
| The cause sits in an earlier decision | The workaround, the decision that makes it necessary, and both repairs side by side: here with a fallback, or there |
| A pattern that was left out is needed now | Its written reason, and the fact that has changed |
| Two features meet, and no link joins their patterns | The one case that crosses both |
| The design wants a part for each name | The reason that they share, and that no caller would lose anything if they were one |

If a repair changes what people were promised, say so. That one goes to the owner.

## Watch for

- **A worked example that you know by heart.** You may rebuild its steps without its problem. Check the condition of each step here.
- **Forces that you made up.** You can read the code. You can't read what a packer sees every day. Ask, and don't guess.
- **A link that was answered on a wrong premise.** Every box is ticked, and the wrong return gets refunded. Only the awkward case shows it.
- **Two patterns that wait for each other.** Look for a premise that both rest on. Ask for that decision first.
- **Pattern names all over the code.** They are the weakest sign that the design was followed. Name code after the business, and keep the pattern's name for the reason.
- **A stride, a limit or a queue without a measurement.** The pattern names the trade-off. It doesn't give you the number.

## Done when

- The ticket names each pattern in the piece, and the facts that show that its context holds.
- Each necessary link is settled in the code and by a test, or has a written reason.
- The awkward case for each identifier has a test.
- No other route goes around the relationship.
- No class exists only because a pattern has that name.
- Every finding that touches an earlier decision went to the architect, with its proof.

## Then open

- `subjects/patterns.md`: when you look for one pattern for one problem.
- `cache/objects/which_one_fits_when_an_object_pattern_earns_its_place.md`: when you doubt that a class is worth it.
- `cache/objects/iterator.md`: when you walk through a collection.
- `cache/failure/request_and_reply.md`: when an answer arrives by itself and has to find its question.
- `cache/failure/idempotency_keys.md`: when an outside service can get the same request twice.
- `cache/construction/test_driven.md`: to start from the awkward case.
- `cache/principles/refactoring.md`: when you merge parts that share a reason.
- `subjects/changing_what_exists.md`: when a pattern has to go into code that already runs.
