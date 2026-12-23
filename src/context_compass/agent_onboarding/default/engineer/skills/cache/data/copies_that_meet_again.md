# Copies that meet again: coding version

Purpose
- Save on the device, send later, and join what has changed apart, so that nobody's work goes without a word.

Use it when
- "The tablet was offline for three days, and now it sends 400 changes."
- "It said saved, and now my change is gone."
- "We deleted that record last week, and it's back."
- Your piece stores something on a phone or in a browser, and sends it when there's a connection.
- The design entry or the ticket names a sync service, a CRDT (data that always joins), or a way to join two changes.

## Don't use it when
- The device only reads. Then it's a stored copy: `cache/storage/stored_answers.md`.
- Everybody writes to one database: `cache/storage/two_changes_at_once.md`.
- The design doesn't say who decides, how two changes join, or how long a device may be away. Ask the architect first.
- The other copy is a report. Nobody changes it, so it only follows: `cache/data/which_one_fits_one_report_from_several_systems.md`.

## What it looks like in code

What the server said and what is still unsent stay apart. In this parcel service, each delivery has one driver:

```sql
-- on the device
CREATE TABLE accepted (id TEXT PRIMARY KEY, fields TEXT NOT NULL);  -- written only from the server's news
CREATE TABLE unsent (number INTEGER PRIMARY KEY AUTOINCREMENT, record TEXT NOT NULL, change TEXT NOT NULL);
-- on the server
CREATE TABLE device (id TEXT PRIMARY KEY, person TEXT NOT NULL);  -- access ended: the row stays, with person ''
CREATE TABLE answer (device TEXT, number INTEGER, change TEXT, answer TEXT, PRIMARY KEY (device, number));
CREATE TABLE delivery (id TEXT PRIMARY KEY, version INTEGER NOT NULL, fields TEXT);  -- no fields: deleted
CREATE TABLE log (epoch TEXT NOT NULL, version INTEGER NOT NULL, oldest INTEGER NOT NULL);  -- one row
```

The screen shows one laid over the other. A refusal then needs no undo:

```python
import json
import sqlite3

def shown(db: sqlite3.Connection, record: str) -> dict[str, str]:
    row = db.execute("SELECT fields FROM accepted WHERE id = ?", (record,)).fetchone()
    fields = json.loads(row[0]) if row else {}
    for (change,) in db.execute("SELECT change FROM unsent WHERE record = ? ORDER BY number", (record,)):
        fields.update({name: new for name, (saw, new) in json.loads(change).items()})
    return fields
```

A change holds, for each field, what the person saw and what they typed:

```python
def save_here(db: sqlite3.Connection, record: str, saw: dict[str, str], new: dict[str, str]) -> None:
    """`saw` is what the form showed when it was opened. `new` has all fields that belong together."""
    change = {name: [saw.get(name), value] for name, value in new.items()}
    with db:
        db.execute("INSERT INTO unsent (record, change) VALUES (?, ?)", (record, json.dumps(change)))
```

The server takes the changes of a device in their order, and saves each answer with its effect:

```python
MAY_CHANGE = {"street", "town", "phone", "note"}  # never "driver": a device could give itself any delivery

class OutOfStep(Exception):
    """A number before this one is missing, a copied device used this one, or the server went back to a backup."""

def receive(db: sqlite3.Connection, device: str, number: int, record: str, change: str) -> str:
    with db:
        db.execute("BEGIN IMMEDIATE")  # the lock comes before the first look
        key = (device, number)
        before = db.execute("SELECT change, answer FROM answer WHERE device = ? AND number = ?", key).fetchone()
        if before and before[0] == change:
            return before[1]  # sent again, because the answer got lost
        last = db.execute("SELECT coalesce(max(number), 0) FROM answer WHERE device = ?", (device,)).fetchone()[0]
        if before or number != last + 1:
            raise OutOfStep(last)
        person = db.execute("SELECT person FROM device WHERE id = ?", (device,)).fetchone()[0]
        answer = decide(db, person, record, json.loads(change))
        db.execute("INSERT INTO answer VALUES (?, ?, ?, ?)", (device, number, change, answer))
        return answer

def decide(db: sqlite3.Connection, person: str, record: str, change: dict[str, list[str]]) -> str:
    row = db.execute("SELECT fields FROM delivery WHERE id = ?", (record,)).fetchone()
    if row is None or row[0] is None:
        return "refused: it was deleted"
    now = json.loads(row[0])
    if now["driver"] != person or not change.keys() <= MAY_CHANGE:
        return "refused: it isn't yours to change"
    if any(now.get(name) not in (saw, new) for name, (saw, new) in change.items()):
        return "refused: somebody else changed it"
    now.update({name: new for name, (saw, new) in change.items()})
    db.execute("UPDATE log SET version = version + 1")  # every writer raises it, also an import
    db.execute("UPDATE delivery SET version = (SELECT version FROM log), fields = ? WHERE id = ?",
               (json.dumps(now), record))
    return "accepted"
```

The news brings the answers along. `waiting` is the lowest unsent number, and `seen` is the last version that the device has:

```python
class StartOver(Exception):
    """This device may have missed deletions, or the server went back to a backup."""

def whats_new(db: sqlite3.Connection, device: str, epoch: str, seen: int, waiting: int) -> tuple[list, list]:
    """The answers from `waiting` on, each with its change, and each changed record. One without fields has to go."""
    with db:
        db.execute("BEGIN")  # all reads see the same moment
        find = "SELECT epoch, oldest, person FROM log, device WHERE id = ?"
        now, oldest, person = db.execute(find, (device,)).fetchone()
        if epoch != now or seen < oldest:
            raise StartOver
        answers = db.execute("SELECT number, change, answer FROM answer WHERE device = ? AND number >= ?",
                             (device, waiting))
        rows = db.execute("SELECT id, version, CASE json_extract(fields, '$.driver') WHEN ? THEN fields END "
                          "FROM delivery WHERE version > ? ORDER BY version", (person, seen))
        return answers.fetchall(), rows.fetchall()
```

- **On the device, one transaction** stores the rows and the new `seen`, and takes every answered change out of `unsent`. A refused one moves to a list that the person sees. A waiting change that isn't the answered one stays: a copy of this device has used the number.
- **A new record** gets a random identifier on the device, and a branch of its own in `decide`, which inserts it.
- **An amount** goes out as what was taken, such as three. The server subtracts, and says no below zero.
- **The clean-up** needs the day of each deletion, by the server's clock. It deletes marks that are older than the longest time away, and sets `oldest` to the highest version among them, in one transaction. Answers below the last `waiting` that a device named can go, but never its last one, because it holds the count.
- **To start over,** the device sends what is unsent, fetches everything, and swaps `accepted` in one step.
- **After a restore of the server,** give `log` a new `epoch`. Otherwise the version numbers come a second time, and nobody notices. The server has also forgotten its latest answers, so some devices get `OutOfStep` for good. Treat them like a copied phone (see "Watch for").

## Rules

| Rule | Why | What breaks |
| --- | --- | --- |
| **One place has the last word. A device decides alone only what can't break a rule, or what it has a share of.** | Two places can each be right, and break the rule together | The last part is used twice |
| **A change says what somebody did, and what they saw when they did it. It never sends the whole record.** | The server sees that somebody else was faster. An old app can't wipe out a field that it doesn't know | A new field is empty again after an old app has saved |
| **No device's clock decides which change counts.** | People set it, and it jumps | A phone that is a day ahead wins every time |
| **Fields that belong together are compared together.** | Each field is fine by itself, and the pair isn't | A street from one, a town from the other |
| **A value that loses is kept, and whoever typed it hears of it.** | It may be the right one | "It said saved" |
| **A deletion is remembered for as long as a device may be away.** | A device that missed it still has the record, and it looks new | The record is back |
| **Whoever was away for longer hands in the unsent work first, and then loads everything again.** | Its news has holes that no error shows | Records that are long gone stay on that device |
| **A no is an answer, and the next change goes on.** | The queue is in order. One change that never gets through holds up all others | 40 changes wait behind one |
| **A change is judged by the facts and the rights of the moment in which it arrives.** | Much can happen in three days | Somebody who has left changes today's data |
| **Unsent work exists only once. Nothing deletes it: no update, no sign-out, no fresh start.** | No server has it | An update empties the tables, and a day's work with them |

Three more, for the code only:
- **The news and the answers are read at the same moment.** If the device drops a change only because the server is past its number, a refusal whose answer got lost disappears with it. If it drops the change later than it stores the news, an amount counts twice.
- **Versions rise in the order of the commits.** A number from a sequence can show up late, and a device that is past it never asks again (`cache/storage/cqrs.md`). One row that every change raises avoids that.
- **Each change names the version of its form.** The server translates old ones in one place. When it no longer can, it says "update the app", and the change stays on the device. The update converts `unsent` too, but fetches the answers first. A change that comes back in other words passes for one from a copied device.

**In a browser and on a phone**
- IndexedDB can report a write as complete before it's on the disk. Ask for `durability: "strict"` for unsent work. Handle a full disk (`QuotaExceededError`), and ask to be spared from clean-ups (`navigator.storage.persist()`).
- Don't rely on `navigator.onLine`. A network without internet counts as online. Send, and see whether an answer comes.
- Send after each save, at the start, and when the app comes to the front. Sending in the background is an extra. Not every browser has it. iOS picks the moment for a refresh, and gives it up to 30 seconds. Android repeats it every 15 minutes at the most, and lets it wait while the phone lies unused (as of December 2026).

## Steps
1. **Plan.** Take from the design who decides, how each kind of record joins, and the longest time away. List every writer on the server: each has to raise the version.
2. **Build** the queue and the server's answer first, then the news, then the deletions, and the screen last.
3. **Hand over** the longest time away, the clean-up, how to give out a new `epoch`, and how many changes wait on how many devices. That goes into "Running It".

## Tests that prove it
- Two devices change the same field, in both orders. One is accepted, the other one hears of it, and both show the same afterward.
- Lose the request. Lose the answer. Lose the answer, and fetch the news before sending again. Each refusal still reaches the person.
- A few hundred random runs with two devices, losses, deletions and clean-ups. Each change has one answer, and each device ends with the server's records.
- Set a device's clock a year ahead. Nothing changes.
- Delete, clean up, and bring a device back from before. It starts over, and its unsent work got an answer.
- Put the server back to a backup, and copy a device. No unsent work vanishes, and none stays stuck.
- Install the new version over an old one that has unsent work. Take somebody's access away while their changes wait.
- On a real phone: flight mode in the middle of sending, and a night in the pocket.

## When to push back
- Two devices may decide something that they can break together. Show both saying yes.
- The way to join loses something that the owner hasn't heard of. Show the case.
- Devices stay away for longer than the design says. Bring the list of when each one was last there.
- The design wants a CRDT for records with rules. Show two copies that agree and break the rule.

## Watch for
- `AUTOINCREMENT`. Without it, SQLite starts at 1 again when the queue is empty, and new work passes for old.
- A phone that was set up from another one's backup. Both have the same ID. `OutOfStep` shows it, or an answer to a change that this phone never made. One of them fetches its answers, and then gets a new ID, and new numbers from 1 on for what is still unsent.
- A copied phone can still hand in one change twice, when both had it unsent. For an address, that's harmless. For an amount, give each change a random key, and let the server look for it across all devices.
- Taking an unsent change back by deleting its row. The gap in the numbers stops everything behind it. Send another change that undoes it.
- A tablet that two people share. Each of them needs an ID and a store of their own, or one sends the other's work.
- What a ready-made service does by itself. It copies, and your rules stay yours. Firestore keeps the last write. PostgreSQL writes over what is there, skips a change whose row is gone, and stops at a key that exists. CouchDB shows one version and gives no hint of the other (as of December 2026).

## Done when
- Every change ends as accepted, or in front of a person.
- The random runs pass, and fail when you take a guard out.
- An old device and an old version of the app have both come back in a test.

## Then open
- `cache/failure/idempotency_keys.md`: for everything about a repeat.
- `cache/data/schema_evolution.md`: when the form changes while old apps are out there.
- `subjects/structure_a_screen.md`: for what is typed, next to what is accepted.
- `cache/failure/transactional_outbox.md`: when an accepted change has to tell somebody.
- `cache/data/deleting_personal_data.md`: because a mark for a deletion may hold only the identifier, and `answer` keeps what people typed.
- `cache/running/recovery.md`: for the restore.
