# Repair wrong data: coding version

Purpose
- Put right what wrong data did, case by case, without undoing what people have changed since and without doing anything twice.

Use it when
- Wrong values were stored, charged, sent or exported for a while, and people still have them.
- Somebody asks for one `UPDATE` on the live database.
- Requests got lost or ran twice while something was broken.
- A backup was put back, and work from after the backup is missing or could run again.

## Don't use it when

- **It still goes wrong.** Stop that first (`subjects/when_it_breaks.md`).
- **One record is wrong, and the software has a way to correct it.** That's a request (`cache/running/requests.md`).
- **The values are right, and only their form changes.** That's a backfill (`cache/data/schema_evolution.md`).
- **Two numbers differ, and nobody knows whether a row is wrong.** Open `cache/data/numbers_that_disagree.md`.
- **There are only a few cases, and a screen can correct each one.** Then leave out the program. The list, the owner's yes and the check stay.

## What it looks like in code

**First comes a list, with one line for each case.** Here, a shop forgot the members' discount from 12:04 on:

| Order | Should be | Is now | Has left the shop | State | Proposal |
| --- | --- | --- | --- | --- | --- |
| 812 | 27.00 | 30.00 | Charged 30.00, mail sent | Wrong | Correct the order, pay back 3.00, send a new mail |
| 815 | 18.00 | 18.00. The shop desk changed it at 14:10 | Charged 20.00 | Wrong | Leave the order alone, pay back 2.00 |
| 820 | 45.00 | 45.00 | Charged twice | Doubled | Pay back one charge |
| 823 | 9.00 | 10.00 | Asked for 10.00, no answer | Unknown | Ask the card company. Nobody charges it again |
| 826 | 12.00 | 12.00. Canceled since then | Not charged | Missing | Nothing. It isn't owed any more |
| None | | | Charged 40.00 | Wrong | Pay it back. Only the card company's side shows it |

Above the list stand the hours that it covers, the ways in, such as the website and the phone, and the record that it came from. It has order numbers, and no names.

**Compare by identity, for every order on either side:**

```python
from typing import Sequence


def state_of(due: Sequence[int], found: Sequence[int], sure: bool) -> str:
    """Compare the charges that one order should have, in cents, with the ones that the card company shows."""
    if not sure:
        return "unknown"
    if sorted(found) == sorted(due):
        return "right"
    if len(found) < len(due):
        return "missing"
    return "doubled" if due and len(found) > len(due) else "wrong"
```

Call it for each of `due.keys() | found.keys()`. A charge without an order is only in `found`.

**Correct each order once, and only while it still has the wrong price:**

```python
import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    """One order on the list that the owner agreed to."""

    order_id: int
    wrong_cents: int
    right_cents: int


class NeedsAPerson(Exception):
    """The order has another price than the list says, or an earlier run gave it another one. Nothing was changed."""


def correct_price(db: sqlite3.Connection, repair: str, line: Line, agreed_by: str) -> bool:
    """Correct one order, and keep its old price. Return False when an earlier run has done it already."""
    with db:  # the new price and its history are saved together, or neither is
        done = db.execute(
            "SELECT old_cents, new_cents FROM price_correction WHERE repair = ? AND order_id = ?",
            (repair, line.order_id),
        ).fetchone()
        if done == (line.wrong_cents, line.right_cents):
            return False
        changed = db.execute(
            "UPDATE orders SET price_cents = ? WHERE id = ? AND price_cents = ?",
            (line.right_cents, line.order_id, line.wrong_cents),
        ).rowcount
        if done or not changed:
            raise NeedsAPerson(line.order_id)
        db.execute(
            "INSERT INTO price_correction (repair, order_id, old_cents, new_cents, agreed_by) VALUES (?, ?, ?, ?, ?)",
            (repair, line.order_id, line.wrong_cents, line.right_cents, agreed_by),
        )
    return True
```

- This is the shop's own operation for correcting a price. The screen for one order calls it, too.
- The check and the change are one statement, so nobody gets in between. Add whatever else must still be true, such as "not canceled".
- `price_correction` takes one row for each repair and order. It also holds the time and the reason.
- After `NeedsAPerson`, the order goes back on the list, and the run goes on. Anything else that nobody expected stops the run.

**Some cases need more than a corrected row:**

| What it is | What to do |
| --- | --- |
| Money | Pay it back, or collect it, under a key that names what it answers, such as `refund/order-820/charge-2`. Save the try before the call. It's done when the other side confirms it |
| A message | Pause the sender and its retries. List who got it, by order. Send a new message that says what the first one got wrong. Start the sender again after one message was checked the way a customer gets it |
| Something that never happened | Look first whether it's still owed. Somebody may have canceled it, or done it another way |
| One thing that two people now count on | Take nothing away until the owner has decided |
| A report or a total | Compute it again from the corrected rows. Don't correct the copy |

**When nobody knows whether a try got through:**

| What you can see | What you may do |
| --- | --- |
| No saved try, and every try gets saved before it starts | Do it |
| A saved try, and no answer | Ask the other side about the key. When it promises to recognize keys, the same key with the same values brings back the first result, and does nothing twice. That holds only while it remembers the key |
| The other side finds nothing, but its records can lag | Keep it open, and ask again later |
| The other side is sure that there is nothing, and that nothing can still arrive | Do it, with the same key |
| It's there | Write down that it's done. Send nothing |

Find out how long the other side remembers a key. Afterward, the same key is a new request.

## Rules

1. **See that every writer of the wrong value has stopped, before you count.** Think of retries, waiting jobs, old copies that still run, and pages that somebody opened earlier. Hold what falls due meanwhile, and don't throw it away. Why: a list of something that still changes is out of date when it's finished. Breaks: a retry writes the wrong value over your correction.
2. **The window opens when the fault first reached people, and not with the first complaint.** It closes when somebody has seen the stop work. When nobody knows the start, the list says so. Why: people complain late, and an order to stop isn't a stop. Breaks: the cases from the first hours belong to nobody.
3. **Take the cases from a record that the fault didn't touch.** Why: a broken part doesn't note all of its failures. Breaks: ten minutes that are missing from an export look like ten quiet minutes.
4. **Compare by identity, and not by count.** Go from each request to its result, and from each result back to a request. Why: one lost and one doubled give the same total. Breaks: "41 of 41", and one customer has paid twice. Once the identities match, a total is a good second check.
5. **Ask the side that owns the result.** Why: the card company knows what it charged, and your log only knows what you asked for. Breaks: "asked for" is taken for "done".
6. **No answer and no entry mean "unknown". An unknown case stays on the list, and nobody does it again.** Why: a lost request and a lost answer look the same from your side. Breaks: the second try charges a second time.
7. **Work out the right value from what was true at that moment,** such as that day's price list. Why: today's rules give another answer. Breaks: the repair is the second mistake.
8. **Write only where the wrong value still stands.** The rest goes to a person. Why: people have gone on working. Breaks: the repair undoes what the shop desk had put right.
9. **Add a correction, and keep the old value,** with the reason, the time and who agreed. Call it "price corrected", and not "price changed". Why: somebody saw the old value and acted on it. Breaks: nobody can explain Monday's receipt.
10. **Each correction has a key, and a second run changes nothing.** The same key with another value is refused. Why: a run can stop halfway. Breaks: the money goes back twice.
11. **The repair is code in version control, and goes through the operation that the screens use.** Where there is none, it's a data migration (`cache/data/schema_evolution.md`). Nobody types it into the live database. Look first at what else the operation sets off, such as a mail for each order. Why: the operation's checks and its log then cover the repair too. Breaks: rows that the software itself would have refused.
12. **What has left the system needs an action of its own, with a yes of its own.** Why: a corrected row brings no money back. Breaks: the database is right, and the customer still waits.
13. **The yes names the version of the program, the place and the list. When the list grows, it takes another yes.** Why: the owner agreed to what they saw. Breaks: 41 agreed cases turn into 300.
14. **Stopping is urgent. Repairing waits for the list and the yes,** unless a line in `special_instructions/live_system.md` names this repair and its conditions hold. Why: a repair in a hurry is a second fault in the same rows.
15. **New work starts first. What was held back waits for a decision on each case.** Why: some of it has happened by now, and some isn't wanted any more. Breaks: the whole queue goes out, two days late.

## Steps

**Plan**

1. Check rule 1 yourself. Save the rows and the logs that could change, outside the repository, where nobody changes them.
2. Set the window, and choose the record to start from.
3. Make the list, by the version that handled each case, the way in and the time. Follow each case to everything that came out of it: the charge, the mail, the delivery, the report. Somebody who pressed twice is one case with two tries.
4. Give the people who never got in a line of their own. They left no record, so don't guess how many there are.
5. Move up what somebody is about to act on, such as a delivery tomorrow.
6. Write a proposal for each kind of case. The project manager takes it to the owner.

**Build**

7. Write the correction in a clean copy of the commit that is live. Have another agent read it.
8. Try it on made-up rows that have every odd case from the list. Don't copy people's data for that.
9. Let it show on the live system where it is and what it would do. Compare that with the agreed list (`cache/practices/scripts_run_by_hand.md`).
10. Wait for the owner's yes. The owner says it to you, and no other agent can pass it on. Then run one case, and look at it the way the customer sees it. Then run the rest.

**Hand over**

11. Another agent compares case by case, at the side that owns the result, and checks that nothing outside the list has changed. The program's own report only repeats what the program believes.
12. Put on the ticket: the window and how you know it, the record, the number in each state, who decided what, when it ran, what went to a person, and who has each open case.

## After a backup was put back

A backup isn't a repair for a few wrong rows. It also takes back everything right that came after it. When one had to be put back:

1. Keep every worker off that sends, pays or books. What was done after the backup looks open again, without a saved try. Treat all of it as "may have been done".
2. Ask the other side about each open piece, by its key. Write down the answer. Then start the workers. Reminders can start sooner, when the owner prefers a second one to none.
3. Look for entries that another system or a report has seen, and that your store doesn't have. They are lost.
4. Get them back from an independent record, such as the card company's list, with the time when they happened. Never turn a saved total back into entries.
5. Compute totals and lists again.
6. Check who can get in. Rights that were taken away after the backup are back.

## Tests that prove it

1. A second run changes nothing. A run that stopped halfway and started again ends the same way.
2. An order that somebody has changed stays as it is, and shows up as a case for a person.
3. The same key with another value is refused.
4. Orders outside the list are the same before and after.
5. The stand-in for the card company pays, and loses its answer. Afterward there is one payment, and the case is "unknown" until somebody has asked.

## What a break looks like

| You see | What it means |
| --- | --- |
| `UPDATE orders ... WHERE placed_at > '12:00'` | The window is a guess, and changes since then get lost |
| "41 wrong, 41 corrected" as the only proof | Nobody knows whether they are the same 41 |
| "Not charged", and behind it a timeout | "Unknown" was taken for "no" |
| A refund under a new key after a lost answer | Perhaps a second refund |
| A double charge that is gone from the history | Nobody can answer "Did we ever charge twice?" |
| Old mails go out right after the restart | Held work started together with new work |

## When to push back

- **Somebody wants one `UPDATE` over everything since noon.** Show three orders that it harms: one from before noon, one that was changed since, and one that was paid back already.
- **The software has no operation for this correction, and will need it again.** Show the case to the architect. It's a missing part of the design.
- **The other side knows no keys, and can't say what arrived.** Then no care on your side makes it happen exactly once. The owner chooses: wait and ask, or risk a second one.

## Watch for

- **"The next order works."** That says nothing about the ones before it.
- **Right today, and still harmed.** The customer has waited a week for the money. Keep the case on the list.
- **Two checks that read the same record.** They are one check.
- **Going back to the old release.** It doesn't repair a row that is already written.
- **A value that nobody can explain.** Don't guess. The owner says what it means.

## Done when

- Every case has a state, and it was checked at the side that owns the result.
- Nothing outside the list has changed, and a second run changes nothing.
- Every old value can still be read, with the reason for its correction.
- Somebody has taken each open case, with a date.

## Then open

- `cache/practices/scripts_run_by_hand.md`: to write the program that runs the repair
- `cache/data/schema_evolution.md`: the software has no operation for the correction
- `cache/failure/idempotency_keys.md`: money or a message has to go out again
- `cache/storage/audit_log.md`: nothing shows who changed what
- `cache/storage/event_sourcing.md`: the data is a store of events
- `cache/running/recovery.md`: a backup has to be put back
- `cache/incidents/security_incident.md`: somebody changed the data who shouldn't have
- `subjects/find_the_cause.md`: the data is right again, and nobody knows why it went wrong
