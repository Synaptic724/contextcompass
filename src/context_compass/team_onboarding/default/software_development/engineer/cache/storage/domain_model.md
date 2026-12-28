# Domain Model: coding version

Purpose
- Give each business decision to the object that has the facts, so that every caller gets the same answer.

Use it when
- The same decisions about states and relations come back in several operations, and the rules combine.
- The design entry or the design ticket names Domain Model for this part.
- Handlers check a status and then set the fields themselves.

## Don't use it when
- The work is a few simple checks and calculations. A procedure, or a named function with a query, is easier to read than several classes that work together.
- The data is plain and only gets passed along. A data class is an honest fit.
- The tools around the part work on rows. Converting to objects and back costs something, even for a small model.
- The rules are hard in one place only. Use a model in that place, and the plain way everywhere else.

## What it looks like in code
There are two kinds of objects. A value is only its content, such as an address or a period. An entity is one thing over time, such as a parcel. It stays the same parcel when its address changes.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Address:
    """A value: two addresses with the same content are the same address."""

    street: str
    postcode: str
```

```python
from enum import Enum
from typing import Container


class Redirect(Enum):
    DONE = "redirected"
    UNCHANGED = "unchanged"
    ON_THE_VAN = "already on the van"
    NOT_SERVED = "address not served"


class Parcel:
    """An entity: the same parcel for its whole life. Only its own operations change it."""

    def __init__(self, reference: str, address: Address, on_van: bool, day_agreed: bool) -> None:
        self.reference = reference
        self._address = address
        self._on_van = on_van
        self._day_agreed = day_agreed

    @property
    def address(self) -> Address:
        return self._address

    @property
    def day_agreed(self) -> bool:
        return self._day_agreed

    def redirect(self, target: Address, served: Container[str]) -> Redirect:
        """Decide on the facts that were passed in. A refusal changes nothing."""
        if self._on_van:
            return Redirect.ON_THE_VAN
        if target == self._address:
            return Redirect.UNCHANGED
        if target.postcode not in served:
            return Redirect.NOT_SERVED
        self._address = target
        self._day_agreed = False
        return Redirect.DONE
```

- `redirect` gets the served postcodes passed in. The operation around it loads the parcel and the postcodes, asks the model, and saves when the answer is `DONE`.
- A new address clears the agreed delivery day. The same address again changes nothing, so the agreed day stays.
- The fields are closed. Anyone can read them. Changing them goes through an operation.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| Each decision lives on the object that has the facts for it. | Every caller gets the same answer, and there is one place to look for the rule. | Each handler decides for itself, and the answers drift apart. |
| Nothing changes a protected field except a supported operation. | A direct assignment skips the rule. Imports and admin jobs do it as easily as screens. | The data says that a parcel was redirected, although the rules refused it. |
| Load the facts first, and pass them to the model. | The operation chooses when to read and when to save. The rule can be tested without a database. | A rule hides a query, and no test runs without storage. |
| A check before the write is only a preview. The write itself refuses the conflict. | The model's answer is only as current as the facts it was given. | Two operations each make a valid decision, and together they break the rule. |
| A refusal changes nothing, and neither does a change to the same value. | Other facts hang on the old value, such as an agreed day. | A repeated request clears something that still holds. |
| Compare an entity by its reference, and a value by its content. | An entity stays the same thing when its details change. | After an edit, the code takes the parcel for a different one. |

## Steps
Plan:
1. List the rules that the website, the staff and the imports have to share. Note where their intent differs.
2. Name the entities, and the values that explain the rules.
3. Put each rule on the object that has its facts. Write down which other facts have to be loaded for it.
4. Find every path that sets these fields today, imports and admin jobs included.
5. Name the write that settles a race.

Build:
6. Write each operation with all of its results. Close the fields.
7. Write the code around it: load, ask the model, save, answer.
8. Move the other writers onto the operations.

Hand over:
9. List on the design ticket which rules moved into the model, and which paths still write around it.

## Tests that prove it
- Give the object its facts and ask it to change. No database is needed. Check a refusal, a change, and a change to the same value.
- After a refusal, every field is as it was. After a change, whatever depended on the old value is cleared.
- The same refusal through two entry points, such as the website and an import.
- The saved result, in a separate test: reload it, and then let two real connections compete.

```python
def test_a_parcel_on_the_van_keeps_its_address() -> None:
    home = Address("Mill Lane 4", "1010")
    parcel = Parcel("P-7", home, on_van=True, day_agreed=True)
    assert parcel.redirect(Address("Quay 2", "1020"), served={"1020"}) is Redirect.ON_THE_VAN
    assert parcel.address == home and parcel.day_agreed
```

## What a break looks like
- A handler, an import or a job assigns a field of the object directly.
- The classes hold only fields, and every decision sits in handlers or in classes called service or manager. The name says Domain Model. The code is a set of procedures.
- A rule runs a query in the middle.
- Two handlers refuse the same change on different conditions.
- A group of classes carries fields through one operation that never decides anything.

## When to push back
The design fixes that the model owns the behavior of this part. How the objects are stored, whether there is a repository and how the system is deployed are separate decisions.

- The model has nothing to decide. Show one procedure or a few functions that pass the same cases. Do the same when a policy was dropped and the classes only carry fields. Keep the cases that show what still has to work.
- The design spreads the model over simple parts as well. Show the operations there that only read and write.
- The tools around the part work on rows, and each step converts. Show the conversions, and propose a Table Module for that workflow.

## Watch for
- **Domain-Driven Design by accident.** It adds a language agreed with the experts and explicit boundaries around each model. A Domain Model doesn't need either of them to be useful.
- **The wrong storage for the shape.** A simple model that mirrors the rows can store itself, as Active Records. A model with its own relations needs a Data Mapper.
- **Entities as Python data classes.** By default a data class compares all of its fields. For an entity, use `eq=False` and compare the references.
- **A second workflow on the same data.** It may go on working with rows. Then settle which of the two owns each rule.

## Done when
- Every decision of this part sits on an object. The code around it loads, asks, saves and answers.
- No path sets a protected field directly, imports and admin jobs included.
- The rules are tested without a database. The saved result is tested on its own, with two competing connections.

## Then open
- `cache/storage/data_mapper.md`: the objects and the tables have different shapes.
- `cache/storage/active_record.md`: the objects mirror the rows.
- `cache/storage/transaction_script.md`: the model has nothing to decide.
- `cache/storage/table_module.md`: the tools around the part work on rows.
- `cache/storage/repository.md`: several callers ask for the same objects.
- `cache/storage/service_layer.md`: you write the operation around the model for several kinds of callers.
- `cache/domain/domain_driven.md`: the design asks for an agreed language and boundaries.
- `subjects/rules_that_must_never_break.md`: you choose the guarded write.
