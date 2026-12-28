# Backup and recovery: coding version

Purpose
- Put a backup back so that people can work again, without sending, paying or selling anything twice

Use it when
- "The backup runs every night", and nobody has ever put one back
- The data is gone or damaged, and only the backup still has it
- "Last night's backup is back. Can we switch the jobs on again?"
- The first go-live is near, the last rehearsal was a year ago, or the way of storing has changed

## Don't use it when
- Only the new version is at fault, and the data is whole. Go back to the old version (`cache/practices/release.md`).
- Only some records are wrong. A backup would also wipe out everything that was right since then. Repair those records (`cache/incidents/repair_wrong_data.md`).
- Only one customer needs old data back, and others share the database. Copy theirs out of the backup (`cache/access/many_customers_in_one_system.md`).

## What it looks like in code
A rehearsal gives two numbers. Here is one at a cinema that sells its seats online:

| Time | What happened | What it means |
| --- | --- | --- |
| 9:20 | The newest order that came back | 40 minutes of orders are lost |
| 10:00 | The database is gone | The clock starts |
| 10:45 | The restored database answers | Nothing yet. Nobody can order |
| 11:10 | A test customer orders, and sees the order saved | Gone for 70 minutes |

The restored data has gone back in time, and the outside world hasn't. A refund that was paid after the backup looks open again. So every open row waits until the provider has been asked:

```python
from dataclasses import dataclass, replace
from enum import Enum


class Status(Enum):
    OPEN = "open"  # the job may send it
    ASK_FIRST = "ask first"  # it may have been sent after the backup
    DONE = "done"


class Answer(Enum):
    DONE = "done"
    NOT_FOUND = "not found"  # the provider's records may lag
    NEVER = "it never came, and no earlier try can still arrive"


@dataclass(frozen=True)
class Refund:
    key: str
    cents: int
    status: Status


def hold_open_rows(rows: list[Refund]) -> list[Refund]:
    """Run this after the restore, while every job is still off."""
    return [replace(row, status=Status.ASK_FIRST) if row.status is Status.OPEN else row for row in rows]


def settle(row: Refund, answer: Answer) -> Refund:
    """Only a definite answer moves a row that waits."""
    moves = {Answer.DONE: Status.DONE, Answer.NEVER: Status.OPEN}
    if row.status is not Status.ASK_FIRST or answer not in moves:
        return row
    return replace(row, status=moves[answer])
```

| The provider says | What to do |
| --- | --- |
| It was done | Close the row, with the provider's reference |
| "Not found", and its records may lag | Leave it on hold and ask again. Or send it again with the same key, while the provider still remembers that key |
| It never came, and no earlier try can still arrive | Give it back to the job, with the same key |
| Nothing, because it can't be asked | Leave it on hold. A person whom the owner names decides each case |

## Rules
The architect works by the same rules in the same words, except for number 6.

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **The clock runs from the loss until the first real order is saved.** | People can't use a database. The time until somebody notices and decides counts too | "Restored after 45 minutes", and nobody could order for 70 |
| 2. **What is lost is measured by the newest record that came back.** | Only the restored data shows it | "It's last night's backup", and nobody knows which orders are gone |
| 3. **What was open at the time of the backup may have been sent since.** Nothing that sends or pays runs before the provider has been asked. Only the owner may let cheap messages go sooner. | Every "sent" and "paid" that was noted after the backup is gone | Paid refunds go out again, and so do yesterday's mails |
| 4. **What was sold after the backup looks free again.** Nobody sells it before the lost orders are on a list. | The restored data doesn't know those orders. The customers do | One seat, two buyers |
| 5. **Old rights come back with old data.** Nobody gets in before the rights have been compared with today's. | A right that was taken away since is there again | Somebody who left last week can see everything |
| 6. **Lost orders get found, and never made up.** Take them from records outside, and enter them as what they are, with the time at which they happened. | A total or a report doesn't prove a single order | A history that nobody recorded |
| 7. **A backup counts once somebody has put it back.** | It can be built wrong, or fail on the day. Reading the script finds the first at best | The first rehearsal is the real loss |

## Steps
Set up the copies

- **How often** follows from how much may be lost. The time until the copy has arrived counts too. For minutes, the database's log is copied all the time (point-in-time recovery). PostgreSQL sends only full pieces of it, so set `archive_timeout` too.
- **With the database's own tool.** A file that is copied while somebody writes can be half old, half new. Check whether the rights and the settings are in it.
- **Three copies, on two kinds of storage, one of them elsewhere.** A second database that follows the first isn't one: it repeats every deletion.
- **Whoever runs the live system can't delete all of them.** Some services delete the copies together with the database. Keep the key that opens them elsewhere too.
- **Kept by age, and for longer than a mistake can go unnoticed.** With a fixed number, bad copies push out the last good one.

Rehearse it

One developer does it, and another agent watches and keeps the times. Whoever built it is the least likely to see its gaps.

1. Take both limits from the design: how long it may be gone, and how much may be lost. If they're missing, ask the architect.
2. Use a test system that can't reach anybody (`cache/practices/a_place_to_try_it.md`). Put stand-ins in place of the mail and payment providers, and let them count what arrives.
3. Make a backup while a refund and a reminder are still open. Then let both go out, place a few more orders, and take a right away from one user. Now take the database away, and write down the time.
4. Put the backup back by the steps in "Running It" (`src_architecture.md`), and note where they're wrong.
5. Order as a test customer, and look at the saved order. Write down the time, and add what noticing and deciding would take.
6. Find the newest record. Then list the orders that came after it, from a source outside the database. When there is no such source, that finding matters more than the times.
7. Start the jobs without the hold, and see what the stand-ins get a second time. Restore once more, set the hold, and start them again. Now it has to be nothing.
8. Let two test customers order the last seat at the same moment. Only one may get it.
9. Try to get in with the right that was taken away.

After a real loss

It's an incident, so `team_onboarding/default/software_development/general/team/incident_loop.md` says whose turn it is. Putting a backup back wipes out what is newer. It takes the owner's yes, or a line in `special_instructions/live_system.md`.

1. Switch off everything that sends, pays or runs by the clock, before the data comes back.
2. Save what the restore will wipe out, even when it's damaged.
3. Put the backup back. Set every open row to "ask first". Raise every counter for new numbers well above the last one that anybody has seen, or two orders get the same number. Find the newest record.
4. Compare the rights with today's list.
5. List what is missing, orders and refunds. Compare with records outside, such as the payment provider's list and the log of confirmation mails. Start some time before the backup, so that a hole in it shows too. Block the seats that those orders hold.
6. Let people order. Follow the first real order until it's saved and seen.
7. Ask the provider about each row that waits, and settle it.
8. Switch the jobs on, one after the other. The owner may let reminders go first, because a second one costs less than a second refund.
9. Show the owner the list of lost orders. Enter them after the yes, marked as entered afterward.

Hand over

- Give the design engineer the steps as they really went, both numbers and the date, for "Running It".
- Give the project manager each finding as a piece of work, the open cases, and the date of the next rehearsal.
- Say how strong the proof is: read, tested, rehearsed from end to end, or used after a real loss.

## Tests that prove it
```python
def test_a_refund_from_before_the_backup_waits_for_an_answer() -> None:
    held = hold_open_rows([Refund("refund/order-17", 2500, Status.OPEN)])[0]
    assert held.status is Status.ASK_FIRST  # the job takes only open rows
    assert settle(held, Answer.NOT_FOUND).status is Status.ASK_FIRST
    assert settle(held, Answer.DONE).status is Status.DONE
    assert settle(held, Answer.NEVER) == Refund("refund/order-17", 2500, Status.OPEN)
```

- After a restore, start every job with the hold in place. The stand-ins get nothing.
- A test user whose right was taken away after the backup is refused.

## What a break looks like
- The last line of the restore script starts the jobs.
- The report ends with "database restored", and names no first order.
- The mark "sent" stands only in the database that gets put back.
- A customer asks about an order that nobody can find.
- There are two refunds for one order, on the day of the restore.

## When to push back
- **The backup runs once a night, and the design allows an hour of loss.** Show the newest record in last night's backup.
- **The time can't be kept.** Show the rehearsal, and where the minutes went. The architect changes the design, or the owner changes the number.
- **Nothing outside the database knows the orders.** Show the list that you couldn't make.
- **A provider can't be asked, and doesn't remember keys.** Show an open row, and ask who decides about it.

## Watch for
- A rehearsal that finds nothing. Ask what it left out, such as the way of the alarm or the people who have to act.
- A passed rehearsal holds for its own conditions. It doesn't prove the next real one.
- What the normal way and the restored system both need, such as the sign-in service. When that fails, the backup doesn't help. It needs a rehearsal of its own.
- Real people's data in the test system. Whether that's allowed isn't covered here. Ask the owner before you copy it there.
- Stores that were fed from this one, such as a search index. They still know orders that the database has lost. Build them again from the restored data.
- Data about people that is lost, or that is back although they had it deleted. The law can ask for something, with a deadline. That isn't covered here. Ask the owner at once.
- Other safeguards, such as an alarm or a second way of sending. Try them the same way: set them off on purpose, with everybody who has to act.

## Done when
- An order was saved and seen, and the time since the loss is written down. In a rehearsal, it's a test customer's order.
- You know the age of the newest record, and every lost order is on a list.
- No job that sends or pays ran before its open rows were settled, unless the owner had let it.
- The rights are today's.

## Then open
- `cache/incidents/repair_wrong_data.md`: to enter the lost orders.
- `cache/failure/idempotency_keys.md`: for the keys, and how long a provider remembers them.
- `cache/failure/transactional_outbox.md`: for the rows that wait to be sent.
- `cache/storage/event_sourcing.md`: when the store holds events.
- `cache/data/deleting_personal_data.md`: when deleted data is back.
- `cache/running/monitoring.md`: for an alarm when the newest backup gets too old.
