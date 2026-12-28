# Domain-driven design: coding version

Purpose
- Build a part so that its code reads the way the owner talks, and so that no screen, import or second request can save a state that the design forbids.

Use it when
- The design entry or the ticket names this method, an aggregate (what one rule ties together) or an invariant (a rule that has to be true at every save).
- Two requests can change the same thing at the same moment.
- You're about to write to data from a new place: an import, a job, an admin screen.
- You need a word that the glossary doesn't have.
- Data comes in from another context or from an outside system.

## Don't use it when

- The part is supporting, and its rules are simple. Write a transaction script: one procedure for each operation, in one transaction. Keep the part's public interface, the glossary's words and the access checks. That's still within the method.
- One rule is hard, everybody understands it, and the database can enforce it for every writer. One procedure and a constraint can pass the same race test. If the design asks for more, push back with that test.
- A plain constructor already checks every rule. A factory on top of it adds a name and nothing else.
- The design doesn't name this method. Don't bring it in on your own. Suggest it in your plan, and show the word with two meanings, or the rule that the scripts can't keep in one place.
- You'd add a pattern because the method has it. Aggregates, factories and domain services appear only where a rule needs them.

Move a part from scripts to a model when a request needs a distinction that the scripts can't express in one place, such as "is this still the same order?" The size of the code isn't the signal.

## What it looks like in code

Make one top-level package for each context (the area where one model applies and each word has one meaning). Name it after its part of the business. Its glossary holds its ubiquitous language: the words that the owner, the design and the code all use. Other contexts import from its top, and never from below it. Each context has its own tables, and one database with a schema for each context is enough.

| Piece | What it is | Package inside the context |
| --- | --- | --- |
| Entity | A thing that stays the same while its details change | `domain` |
| Value object | A description without an identity, such as a time range or an amount of money. A teacher is an entity where their hours are planned, and only a name in a message | `domain` |
| Aggregate, with its root | The things that one rule ties together. They change as one unit, through one object: the root | `domain` |
| Domain event | Something that happened, that the owner cares about | `domain` |
| Domain service | A rule that has no home on one object | `domain` |
| Factory | Creates a whole, valid aggregate when that takes more rules than a constructor can hold | `domain` |
| Use case (application service) | Runs one operation from start to finish | `application` |
| Port | An interface for what the model needs, named after its purpose. The repository, which loads and saves whole aggregates, is one | `application` |
| Adapter | A web route, database code, an import, an event consumer, a translation of an outside model | `adapters` |

`domain` imports no framework, no database package and no adapter. One module at the start of the program builds the adapters and hands them to the use cases.

The samples build on each other. An evening school puts students in groups, and a group's room has a number of seats.

Identifiers have their own types, and the event says what happened:

```python
from dataclasses import dataclass
from datetime import datetime
from typing import NewType

GroupId = NewType("GroupId", str)
StudentId = NewType("StudentId", str)

@dataclass(frozen=True)
class StudentEnrolled:
    group_id: GroupId
    student_id: StudentId
    at: datetime
```

The root holds the rule. The nightly room import asks it for a change, like everybody else:

```python
from dataclasses import dataclass, field
from datetime import datetime

class NoFreeSeat(Exception):
    """Every seat in the group is held."""

class SeatsStillHeld(Exception):
    """The new room has fewer seats than students hold."""

@dataclass(eq=False)
class Group:
    """Root. Every save keeps: no more seats are held than the room has."""

    id: GroupId
    seats: int
    holders: set[StudentId] = field(default_factory=set)
    version: int = 0
    new_events: list[StudentEnrolled] = field(default_factory=list)

    def enroll(self, student_id: StudentId, now: datetime) -> None:
        if student_id in self.holders:
            return
        if len(self.holders) >= self.seats:
            raise NoFreeSeat(self.id)
        self.holders.add(student_id)
        self.new_events.append(StudentEnrolled(self.id, student_id, now))

    def move_to_room(self, seats: int) -> None:
        if seats < len(self.holders):
            raise SeatsStillHeld(self.id)
        self.seats = seats

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Group) and other.id == self.id

    def __hash__(self) -> int:
        return hash(self.id)
```

The repository is a port. Its promise about a competing save is part of the interface:

```python
from typing import Protocol

class ConcurrentChange(Exception):
    """Somebody saved this group after this copy was loaded."""

class Groups(Protocol):
    def get(self, group_id: GroupId) -> Group: ...

    def save(self, group: Group) -> None:
        """Store the group and its events together, or raise ConcurrentChange."""
```

The use case loads, asks and saves. After a refused save it loads again and decides again:

```python
def enroll_student(groups: Groups, group_id: GroupId, student_id: StudentId, now: datetime) -> None:
    for attempt in range(3):
        group = groups.get(group_id)
        group.enroll(student_id, now)
        try:
            groups.save(group)
            return
        except ConcurrentChange:
            if attempt == 2:
                raise
```

If the seat went to somebody else, the second `enroll` raises `NoFreeSeat`, and the student hears the truth.

This is what makes the boundary real. The version check, the change and the events commit together, or not at all:

```python
import json
import sqlite3

def save_group(db: sqlite3.Connection, group: Group) -> None:
    with db:  # one transaction
        changed = db.execute(
            "UPDATE school_group SET seats = ?, holders = ?, version = version + 1 WHERE id = ? AND version = ?",
            (group.seats, json.dumps(sorted(group.holders)), group.id, group.version))
        if changed.rowcount == 0:
            raise ConcurrentChange(group.id)
        db.executemany("INSERT INTO outbox (type, body) VALUES (?, ?)",
                       [(type(e).__name__, json.dumps(vars(e), default=str)) for e in group.new_events])
    group.version += 1
    group.new_events.clear()
```

If you keep the answer to a request for a repeat (rule 12), save it in this transaction too. When a unit of work owns the operation, as with ports and adapters, leave out `with db:` here. Then only the use case commits.

An aggregate can also be a value that never changes, with functions that check the rules and return the next value. The rules below stay the same.

## Rules

Rules 1 to 10 are in the design version in the same words, so that you and the architect can argue about them by number.

1. **The people who know the work shape the model, and their corrections change it.** Why: nobody can work out the owner's policy from the code. What breaks: a guess passes the demonstration and fails on a busy day. So take a missing word or rule to the architect, and don't invent one.
2. **Every model has a named context, and inside it each word has one meaning.** Why: people act on a word. What breaks: the code fills with branches that decide what a word means here, and one of them gets it wrong.
3. **The code uses the glossary's words, in the names of modules, classes, methods, events and tests.** Why: with other names every reader translates in their head, and the translations drift apart. The owner can hear `group.enroll(student_id, now)` and correct it. What breaks: nobody can check `update_row(id, {"status": 3})` against the design.
4. **Contexts meet only at the links on the context map. No context uses another one's internals or tables.** Why: a table that others read becomes an interface that nobody agreed to. What breaks: a renamed column breaks a screen in another part, and private data reaches places that don't need it.
5. **The domain model is kept apart from screens, storage and outside systems.** Why: every way in gets the same rule, and the rule can be tested fast, without a database. What breaks: the website refuses what the import lets through.
6. **The modeling effort goes to the core. Supporting parts stay simple, and generic parts are bought or kept thin.** Why: every pattern costs reading and upkeep, and that pays only where rules interact. What breaks: an address book with ports and factories, and no time left for the core.
7. **An aggregate changes only through its root, and its invariants hold at every save.** Why: only the root sees everything that the rule is about. But calling a class "root" stops nobody. Two requests load the same version, both checks pass, and both save. Something has to stop the second one: a version (optimistic concurrency), a constraint, or a lock that's held from the read to the save. What breaks: two people hold the last seat.
8. **An aggregate points to another aggregate by its identity, and never holds the object.** Why: a held object gets loaded, changed and saved along with it. What breaks: one save changes two aggregates without anybody noticing. Lazy loading across the border does exactly that.
9. **A rule that spans aggregates catches up within an agreed delay, unless the design records an exception.** Why: with everything in one save, aggregates get huge and changes collide. Catching up is called eventual consistency. What breaks: several aggregates change in one transaction out of habit, or a rule that may never break gets left to an event.
10. **The model and the code change together. A changed invariant, border, published event or meaning is agreed in the design before the code changes.** Why: others build on that promise. What breaks: an event changes its shape, and another context fails later. Ordinary work needs no agreement: a bug fix that restores a rule, an index, a private helper, or a sharper name for the same meaning that only this context uses.

Inside one context:

11. **Give every entity an ID that never changes, and compare entities by it.** Why: a thing that moved is still the same thing. What breaks: an ID made from an hour, a phone number or an email changes with it. A move turns into delete and insert, and whatever pointed to the old one now points to nothing.
12. **Give a request its own ID, apart from the ID of what it creates.** Why: one intention can arrive several times. What breaks: a double tap on a slow phone places two orders. The same ID with the same details returns the first result. The same ID with other details is refused.
13. **Use value objects for times, lengths, money and IDs. They never change, and they check themselves when they're created.** Why: raw numbers get the same arithmetic in five places, and each place does it a little differently. A shared value that can change moves two things at once. What breaks: one copy says that a lesson until 8 clashes with a lesson from 8. So let one value hold the rule: a time range includes its start and excludes its end.
14. **Change a state only through a method that's named after the domain's verb.** Why: the method knows which change is allowed from which state. What breaks: `enrollment.status = "present"` in a route marks a student who left.
15. **Keep the rules of the business out of use cases. A use case loads, asks and saves.** Why: every way in has to get the same rule. What breaks: the next entry point forgets the check. What holds for one task only can stand in its use case: who may do it, in which order and until when. Rule 2 of `cache/dependencies/clean.md` draws the same line.
16. **Put a rule on the object that it's about. Use a domain service only for a rule that has no home on one object.** Why: who gets a freed seat is such a rule. The group doesn't know the waitlist, and a waitlist entry knows only itself. What breaks: with every rule in services, the objects are only data (an anemic model), and anybody can change them. A domain service has a name from the glossary, takes and returns domain objects, and keeps nothing.
17. **Make one repository for each aggregate type. Whole aggregates go in, and whole aggregates come out.** Why: the root can check its rule only when it sees everything. What breaks: a repository for each table, or a general `find_by(**filters)`, is table access under another name. Screens get a read model (a view that's built only for reading), because loading every aggregate to fill a list is slow and ties the screen to the model.
18. **Name an event after something that happened, in the past tense.** Why: a command can be refused, and an event can't. What breaks: "Enrollment updated" tells nobody what happened, and "Send invoice" is a command in disguise.
19. **Save events in the same transaction as the change, and publish them after the commit.** Why: otherwise the change is saved and the event gets lost, or others react to something that never happened. This is a transactional outbox: a separate process sends what the table holds. What still breaks: events can arrive twice, so a second copy has to change nothing.
20. **Put only what others need in a published event, and give its format a version.** Why: others depend on its shape, and what travels can leak. What breaks: a private note about a student turns up in a message. Read contact details at the moment of sending.
21. **Translate an outside model in one place, at the border.** Why: its words would bend yours. What breaks: the vendor's client gets called from the core "just this once", and its field names spread. Take a model as it is only when the map says conformist.

## Steps

Plan:
1. Read the design entry, the glossary of its context and the map. List the words that your change needs. A missing one goes to the architect before you plan further.
2. Name the root for each write. Then list everything else that writes the same data: imports, jobs, admin screens, one-off scripts.
3. Say for each invariant what makes the second of two saves fail.
4. Count the aggregates in each save. With more than one, name the recorded exception, or use an event and the agreed delay.
5. List every field that crosses a border.
6. Write the names of the tests, one for each rule, in the owner's words.
7. Say at the top of the plan if it changes an invariant, a border, a published event or a meaning. That part waits for the design.

Build:
1. Write the model and its tests, without a database.
2. Write the save with its version check, and run the race test on the real database.
3. Write the use cases, and then the adapters.
4. Send every old writer through the root. The import is a writer too.
5. Put the translation of each outside model in its own module, and test it there and back.

Hand over a list of:
- new and changed words, and links on the map that changed
- each rule with its test
- each exception that you used, with its reason
- every place where the code still disagrees with the design

When you're fixing code that breaks many of these rules, keep this order:
1. Stop the harm that's happening now. That's an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`), and it takes the smallest change: take the private field out of the message, or add the version check or the constraint.
2. Get the words agreed. You can't split a model before people agree on what its words mean.
3. Move each rule to one place, with a test, and send every way in through it.
4. Put a translation around each outside model, and add the import check, so that new code doesn't make it worse.
5. Split shared classes and tables last, one context at a time, with a parallel change. Expand: add the new table, and write to both. Migrate: move the readers and the old data, and check that both tables agree. Contract: remove the old table and the double write.

## Tests that prove it

| What has to be true | The test that shows it |
| --- | --- |
| Each rule in the design entry | One test each, with a name that the owner understands: "a group never has more students than seats". No database |
| Two independent limits | A test that keeps the first limit and breaks the second |
| Two changes at once | The race test below |
| Every writer goes through the root | Run the import against a group that holds more students than the new room has seats. It's refused, and nothing is half written |
| A repeated request | The same ID twice gives one result. The same ID with other details is refused |
| A repeated event | The second copy changes nothing |
| A translation | Two outside states that need different actions stay two. Fields that you don't need don't come through |
| Private data | Neither a published event nor a message contains it |
| The borders | A check that no package imports from below another context's top, and a search for other contexts' tables in the SQL |

```python
from datetime import datetime
import pytest

MONDAY = GroupId("pottery-monday")
NOW = datetime(2030, 1, 7, 9, 0)

def test_two_students_cannot_both_take_the_last_seat(groups: Groups) -> None:
    """The fixture `groups` holds one group with one seat."""
    first, second = groups.get(MONDAY), groups.get(MONDAY)
    first.enroll(StudentId("ana"), NOW)
    second.enroll(StudentId("ben"), NOW)
    groups.save(first)
    with pytest.raises(ConcurrentChange):
        groups.save(second)
```

Run it on a repository in memory that checks the version like the database does, and on the real database too. The one in memory is fast, and shows that your code uses the version. It says nothing about the database.

A rule in the design without a test is a finding. Report it.

## What a break looks like

| You see | It breaks rule |
| --- | --- |
| "Is there a free seat?" as a query and then an insert, with no version, lock or constraint | 7 |
| `group.holders.add(student_id)` or a status that's set from outside the root | 7, 14 |
| An import, an admin screen or a repair script that writes the tables itself | 7 |
| A check of one limit when there are two, such as the group's seats and never the teacher's hours | 7 |
| A check that still counts students who left. The rule sits in a query, and not in the model | 7 |
| `enrollment.student.phone` | 8 |
| A use case that saves two aggregates, and no exception in the design | 9 |
| SQL that names another context's tables, or an import from below another context's top | 4 |
| A vendor's field names in the core | 21 |
| A framework or a database package that's imported in `domain` | 5 |
| Objects with only fields, and services with every rule | 16 |
| A move that's written as delete and insert | 11 |
| A publish call before the commit | 19 |
| A comment that explains a status number, or names like `Manager`, `Processor`, `Data`, `Info` and `utils` | 3 |
| Top-level packages named `models`, `services` and `controllers`, or one `models` module for all contexts | 2, 4 |
| Ports, factories and aggregates around simple forms | 6 |

## When to push back

| You found | Bring this |
| --- | --- |
| A rule that the aggregate can't see | A test that saves the forbidden combination |
| Saves that collide, or loads that got slow | How often a save is refused, and how long a load takes |
| One word for two cases | Two real cases that need different actions |
| A rule that existing data already breaks | How many records, and a few of them |
| A part that's simpler than the design says | The same tests passing on a script with a constraint, with the race test among them |
| A good reason to hold an object, or to save two aggregates at once | The reason: no way to send messages, one transaction is required, a query is too slow, or a screen gets much simpler. Ask for a recorded exception |

Breaking a rule can be right. Breaking it without writing down why isn't. "It's more code" is no proof: a model is more code at first. Ask instead how many places the next change of the rule has to touch.

## Watch for

- **A retry that saves the old copy again.** After a refused save, load again and decide again.
- **A move from one aggregate to another.** Take the new place first, and then release the old one. The ID stays the same. For a moment both places are held, so check that the design allows it. If the second step fails, repeat it. The other way is one transaction for both, as a recorded exception.
- **An import that fails halfway, or brings less than before.** It may not take away what people hold. Let the root refuse, and list the refused changes for a person.
- **A screen that needs two contexts.** Call both public interfaces and combine the answers, or keep a small copy of what the screen shows, updated from events. Never join their tables. Copy a name, and no contact details.
- **An import check with holes.** A simple one lets `from school.enrollment import domain` and relative imports through. No import check sees a query on another context's table, or a message that prints a private field.
- **Active Record in the core.** An object that is one row ties the rules to the table. Keep such objects in an adapter and map them. In a simple supporting part, use them directly.
- **A meaning that changes.** Old records keep the old meaning. Store the date from which the new one counts, and don't rewrite history.
- **Rules that differ by product or region.** Name each variation in one place, such as a policy object or a table of values. Don't scatter conditions over the code.

## Done when

- Every new name is in the glossary.
- Every rule in the design entry has a test, and every invariant also has a race test that ran on the real database.
- Every writer goes through the root.
- Each save changes one aggregate, or names its recorded exception.
- No code imports or queries another context's internals.
- Events go out through the outbox, and carry no private field.
- The handover lists the words, the links, the exceptions and the open differences.

## Then open

- `cache/storage/transaction_script.md`: the part turns out to be simple.
- `cache/storage/domain_model.md` and `cache/storage/repository.md`: you write the core model and its storage.
- `cache/failure/transactional_outbox.md`: events leave the context.
- `cache/failure/idempotency_keys.md`: a request can come twice.
- `cache/dependencies/hexagonal.md`: the design puts ports around the model.
- `cache/storage/cqrs.md`: screens need read models.
- `cache/data/schema_evolution.md`: you split a table that others still read.
- `cache/judging/conformance.md`: you want these checks to run on every change.
