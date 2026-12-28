# Prototype: coding version

Purpose
- Copy a configured object so that each copy is independent exactly where it has to be

Use it when
- People pick a saved, configured example while the program runs, and start from it
- An edit in one copy shows up in another
- The same long constructor sequence is repeated to rebuild one rich arrangement
- You write or change code that clones an object with nested parts

## Don't use it when
- A few fixed values describe the starting point. Pass them to a constructor. That shows which settings are used, and each new object gets its own lists
- The copy needs more rules than the construction
- The only example is a live object with an identity and real data. Make a draft type first

## What it looks like in code

```python
from copy import deepcopy
from dataclasses import dataclass
from typing import Optional

@dataclass
class Wrap:
    paper: str

@dataclass
class Line:
    sku: str
    notes: list[str]
    wrap: Wrap

@dataclass
class BasketDraft:
    customer: Optional[str]
    lines: list[Line]

    def clone_for(self, customer: str) -> "BasketDraft":
        return BasketDraft(customer, deepcopy(self.lines))
```

- `BasketDraft` is the ConcretePrototype, and `clone_for` is its copy operation. The caller picks the example and never reaches into its fields
- The lines of one basket share one `Wrap` on purpose. One `deepcopy` of the whole list keeps that, because it remembers what it has already copied. A `deepcopy` for each line makes a new `Wrap` each time, and the lines stop agreeing
- The customer comes in with every copy. The draft has no order number and no payment, so a copy can't take them along

The copy policy says what the copy gets for each part:

| Part | What the copy gets | Why |
| --- | --- | --- |
| Fixed values, such as names and times | The same values | They describe the starting point |
| Lists and other parts that can change | Its own copies | An edit stays in this copy |
| One part that several others share inside the object | One new part that all of them share | They stay connected, without a link to the original |
| What differs every time, such as the date or the customer | It is passed in | It is only known when the copy is made |
| Identity, real orders, personal data | Nothing. Use a draft type without these fields | The operation that publishes the draft gives it an identity and runs the real rules |
| Connections, streams, locks | Nothing. The copy opens its own, under a named owner | They live as long as the job that uses them |
| Reference data that never changes | The same object | It means the same for every copy |
| Derived data, such as an index | It is built again | It belongs to the new parts |

The plain way, with the classes from above:

```python
@dataclass(frozen=True)
class BasketSettings:
    skus: tuple[str, ...]
    paper: str

def new_basket(settings: BasketSettings, customer: str) -> BasketDraft:
    wrap = Wrap(settings.paper)
    return BasketDraft(customer, [Line(sku, [], wrap) for sku in settings.skus])
```

Other ways to copy:
- Explicit clone: the class copies chosen fields, creates new identities and rebuilds what is derived. Take it when much of the object points to things outside
- Registry: a table of approved examples, picked by name. It hands out copies, or examples that can't change
- Copy on write: share the parts that can't change, and copy a part when it is edited. It saves memory in large objects. Replace a shared part everywhere inside the copy, or one line has the new version and another has the old one
- Your own copy of a graph with links back to a parent: register each new object before you follow its references. A link back then finds the new object

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Write the copy policy first. Say for each part what the copy gets | "Copy" means something else for a value, a list, a shared part, an identity and a connection | Parts are shared by accident |
| Copy everything that the object owns in one operation | Only then does the copy know which parts were shared | Parts that belonged together drift apart |
| Copy from a draft, never from a live or published object | A live object carries an identity, real commitments and personal data | The copy keeps an old identity, or someone else's data |
| Leave out what is open or running | It belongs to the job that uses it | A copied worker shares a stream or a lock with the original |
| Copy from something that can't change meanwhile. Read one fixed version, or hold off the edits | Copying takes time | The copy holds facts from two versions |
| Let a registry hand out copies, or examples that can't change | Whoever edits the example changes the start for everyone | One user's edit shows up in every new draft |
| Validate the copy before anyone relies on it | The rules may have changed since the example was saved | An old example gets past a new rule |
| Decide about each new field that can change | The policy only covers the fields that it knew | A new list is shared by all copies |

## Steps

Plan
1. Take the first real example that people reuse. Compare it with fixed settings and a constructor. Go on only if the parts are nested and connected, and somebody picks the example while the program runs
2. Fill in the copy policy, one row for each field
3. Say which version of the example gets copied, and what stops edits meanwhile
4. Say who validates the copy, and when

Build
1. Write one copy operation on the class. Callers use it, and never copy fields themselves
2. Pass in what differs every time, and check it, such as a date that has to be a Monday
3. Keep the draft type free of identities, personal data and open resources
4. Test a changed nested part, and not only equal values

Hand over
1. Write on the design ticket: the copy policy, where the examples live, who may edit them, and when a copy gets validated

To take it out
1. Turn the examples into fixed settings, with one named function that builds from them
2. Plan how old saved drafts are read
3. Run the same tests for independence on the new way

## Tests that prove it
- Change one nested part. Then read the other copy and the original
- Change a part that is shared inside one copy. The other parts of that copy see it
- The copy has the new identity, the new date and the new owner, and none of the old ones
- No open resource and no personal data came along
- The example is unchanged after a copy, and after an edit of that copy
- A copy of an old example is checked against today's rules

```python
def test_a_copy_is_independent_and_stays_connected() -> None:
    plain = Wrap("plain")
    template = BasketDraft(None, [Line("tea", [], plain), Line("cup", [], plain)])
    first, second = template.clone_for("c-1"), template.clone_for("c-2")

    first.lines[0].wrap.paper = "gold"
    first.lines[0].notes.append("no bag")

    assert first.lines[1].wrap.paper == "gold"
    assert second.lines[0].wrap.paper == "plain"
    assert template.lines[0].wrap.paper == "plain"
    assert second.lines[0].notes == template.lines[0].notes == []
```

## What a break looks like

| What you see | Where to look | Repair |
| --- | --- | --- |
| An edit shows up in another copy | Follow both references to the list. It is the same object | Copy the nested lists that the draft owns. Test with one edit |
| Two parts of one copy stop agreeing | A loop copied their shared part twice | Copy the whole graph in one operation |
| A copy has an old identity, date or store | The example was a live object, or old numbers were taken for new ones | Copy from a draft type. Pass in the new date and store. Give the identity at publication |
| A copy fails or disturbs the original when it writes or closes something | The copy took a stream or a lock along | Give the copy operation a rule for resources, and open new ones |
| Half of the copy is older than the other half | The example changed during the copy | Read one fixed version first |

## When to push back
- The design says to start from the last real order or booking. Bring the fields that would come along: numbers, status, personal data
- The design asks for a copy, but a few values describe the start. Bring the settings and the constructor, and compare their length with the copy policy
- The design shares one part between copies. Bring one edit that shows up in the wrong place, and ask which of the two is meant
- The design copies between two places, such as two stores. Bring one code that means something else in the second place

## Watch for
- Equal isn't independent. Two copies can be equal and still hold the same list
- A shallow copy is a new outer object with the same inner objects
- A copy doesn't translate. When references mean something else in the new place, map them one by one, and check the result
- A function that always builds from the same fixed values is a factory function, and that is fine
- A copy that still needs real assembly steps. Copy first, then let a builder do the rest

## Done when
- Every field has a row in the copy policy
- A test edits a nested part, and checks the other copy and the original
- A test checks a part that is shared on purpose
- Nothing live came along, and the copy is validated before use

## Then open
- `cache/objects/builder.md`: real assembly steps follow the copy
- `cache/objects/abstract_factory.md`: copied examples have to match each other
- `cache/objects/which_one_fits_creating_objects.md`: it is still open whether you need a pattern
- `subjects/data.md`: saved examples outlive the code that wrote them
