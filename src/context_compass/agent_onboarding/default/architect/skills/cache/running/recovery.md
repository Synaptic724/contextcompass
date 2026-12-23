# Backup and recovery: design version

Purpose
- Settle how long the service may be gone, how much may be lost, and what people do meanwhile, before it happens

Use it when
- The design keeps something that people would miss, and nobody has said what happens when it's gone
- "The database is gone, and people are standing at the counter"
- "Has anybody ever tried the backup?"
- The way of storing changes

## Don't use it when
- What is lost can be built again from other data, such as a search index. Write down from what.

The plain way is a backup every night, and somebody who puts it back once before the first customers and once a year after that. It's enough when people can wait, and can enter a day's work again.

## Ask first
| Ask the owner | What the answer decides |
| --- | --- |
| "How long may it be gone, until somebody can really order again?" That's the recovery time objective (RTO) | How fast noticing, deciding, putting back and checking have to be together |
| "How much of the newest work may be lost?" That's the recovery point objective (RPO) | How often a backup is made. One a night can lose a whole day |
| "What do people have to be able to do meanwhile?" | What is done by hand, and what waits |
| "Who does it by hand, and how many an hour?" | Whether it works at all. Put it next to how many come in an hour |
| "Who says that we switch to working by hand, and who says that we go back?" | One person for each, by name in the private folder |

Both limits are the owner's numbers, and no standard sets them. A law or a contract can. That isn't covered here, so ask the owner.

## How it shapes the parts
- **Every order can be found a second time,** outside the database, such as in the payment provider's list or in the log of confirmation mails. Otherwise nobody can say which ones are lost.
- **What was sent or paid is known where a restore can't erase it:** in another store, or at the provider, which can be asked about each case by its key.
- **Today's list of who may get in exists outside the backup.**
- **Working by hand doesn't need what has failed.** What both ways need, such as the sign-in service, is a failure of its own, and gets its own answer.

The two limits decide how to copy. Take the cheapest way that keeps both:

| Lost at most | Gone at most | The way |
| --- | --- | --- |
| A day | Hours to a day | A copy every night |
| Minutes | Hours | A full copy, and the database's log copied all the time |
| Seconds | Minutes | A second system that follows along and takes over. It repeats every deletion, so it needs copies too |

At least one copy is where nobody who runs the live system can delete it. The owner also says how long copies stay: longer than a mistake can go unnoticed. Until then, people who were deleted are still in them.

While it's down:

| People want | They get | Because |
| --- | --- | --- |
| Something scarce, such as a seat | Their wish is written down, with a way to reach them. It stays "pending" until somebody can look at the real list | Two lists sell the same seat twice |
| Something about their own case | Nothing without the usual check of who they are | A failure is no reason to show private details |
| A general answer | The answer, and when they hear more | It needs no data |

One person has the pending wishes, and works them off afterward.

## Rules
The developer works by the first six in the same words.

1. **The clock runs from the loss until the first real order is saved.** "The database answers" comes earlier, and helps nobody.
2. **What is lost is measured by the newest record that came back.** Its age at the moment of the loss is what the second limit is about.
3. **What was open at the time of the backup may have been sent since.** Nothing that sends or pays runs before the provider has been asked. Only the owner may let cheap messages go sooner.
4. **What was sold after the backup looks free again.** Nobody sells it before the lost orders are on a list.
5. **Old rights come back with old data.** Nobody gets in before the rights have been compared with today's.
6. **A backup counts once somebody has put it back.** Until then, nobody knows whether it works, or how long it takes.
7. **Nobody keeps a second list of something scarce.** When the real list can't be seen, nothing gets confirmed.

## What to write in the design
- In section 6 of the HLD: both limits, what they cost, and the day on which the owner agreed.
- What people do by hand, how many an hour, who starts it and who ends it.
- In the design entry of each part that sends or pays: "After a restore, it waits until the provider has been asked."
- Where the lost orders can be found.
- When it's rehearsed: before the first customers, once a year at least, and when the way of storing has changed. Working by hand gets tried too.

## What to look for in a plan
- It ends with "the database answers", and not with an order.
- The jobs start together with the database.
- No step lists what was lost.
- The backups are further apart than the loss that was agreed on.
- The mark "sent" stands only in the database that gets put back.

## Watch for
- More comes in than people can do by hand. Ten wishes an hour come in, and six get done: after three hours, twelve are waiting. Settle who goes first.
- Two failures at once. The same people can't work by hand for both.
- A plan that nobody has tried. It only shows that somebody has thought about it.

## Example
A small cinema sells its seats online. The owner says: gone for an hour at most, and 15 minutes of sales lost at most. The nightly backup can't keep the second limit, so the design asks for the database's log to be copied all the time, and the owner hears what that costs. While it's down, the box office writes down wishes and promises no seat. Afterward, the payment provider's list shows which sales are missing. Their seats are blocked before the sale opens again, and refunds wait until the provider has been asked.

## Done when
- The owner has named both limits, and knows what they cost.
- Whoever works by hand knows how, and has said how many an hour they can do.
- Each part that sends or pays says what it does after a restore.
- The first rehearsal is a piece in the plan, before the first customers.

## Then open
- `subjects/running_it.md`: for the rest of section 6.
- `subjects/what_happens_when_it_fails.md`: for what the software does by itself.
- `cache/running/monitoring.md`: for how anybody notices, also when the backups have stopped.
- `cache/data/deleting_personal_data.md`: because deleted data can come back too.
