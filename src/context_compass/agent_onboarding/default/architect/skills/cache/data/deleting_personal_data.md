# Deleting personal data: design version

Purpose
- Decide how everything about a person can go again, and what stays, before the first detail is stored.

Use it when
- Something about people has to go one day, because somebody asks for it, or because it may only be kept for two years.
- The design stores something about people, and nobody has said how it goes away again.
- One duty says delete, and another one says keep.
- A detail about people would go into a history that is never edited, an export, a log or a supplier's system.

Don't use it when
- Nothing that is stored leads to a person. Look at the logs and at free text before you say so.
- One table holds the details, nobody copies them, and nothing that has to stay points at them. Then it's enough to delete the row, and to do it again after a restore.

Ask first

| Ask | What the answer decides |
| --- | --- |
| Which details lead to a person, alone or next to something else that is kept? | What has to go |
| What has to stay, until when, and who says so? | What a deletion leaves behind. **What a law asks for isn't covered here.** The owner asks somebody who knows, and the design names who answered, and when |
| When one duty says keep and another says delete, which details does each one need? | Often both can be met: the order stays, and the name goes. When both want the same detail, the owner decides |
| What do you still want to know afterward? | "How many orders" can stay. "Who ordered" can't |
| Where does each detail go after it's stored? | The list of copies |
| What happens to the record of who looked at the data? | Whether it stays as it is, stays with the person's identifier replaced, or goes after a set time. It's the proof that each look was proper, and the person's own complaint can need it |

What it costs

| Way | When it fits | What it costs |
| --- | --- | --- |
| **Keep it apart** (the plain way): one table holds the details, and everything else holds an identifier | Whenever what stays can do without the detail. That's nearly always | Whoever needs a name looks it up, and has to cope with finding none |
| **Seal it** (crypto-shredding): the detail is encrypted with a key for each person, and a deletion destroys the key | The detail is part of the fact itself, in a history that is never edited | The keys become critical. Lose them, and everybody is forgotten at once. A backup of them still has the destroyed ones. What was read and copied before stays readable |
| **Rewrite the history** without the detail | The last resort | A full migration each time. "Never edited" isn't true anymore, so the design says when it's allowed, and who approves it |

How it shapes the parts
- One part is the home of the details. The others hold a neutral identifier, and ask that part when they need a name.
- A neutral identifier means nothing by itself. An email address or an official number isn't neutral.
- Contact details keep no past, unless somebody needs it. Each old address is one more thing to delete. The record of changes says who changed which detail and when, without the old value.

Rules
- **Personal data has a deletion plan for every copy before it's stored.** A history that is never edited can't be cleaned up later, short of rewriting it.
- **Everything outside the home of the details holds only a neutral identifier, unless the design lists it as a copy.**
- **Records that must be kept never disappear with the thing they point at.** They keep the identifier, and the details go.
- **A mark that says "deleted" deletes nothing.** It asks readers to look away, and every copy stays readable.
- **A restore repeats the deletions made since the backup.** Until then, nobody gets in and nothing is sent.
- **The record of who looked stays when the person goes, unless the design says otherwise.**
- **A supplier gets only what its job needs.** What is there is out of your reach.

Steps
1. List the details about people. Free text belongs on the list, because people write anything into it.
2. Follow each one through the software, and write down every copy.
3. Settle with the owner what stays, why, and until when. For an end date, settle the day from which it counts.
4. Give each copy its own way to go, and say how long that takes.
5. Read the owner two sentences: what nobody can answer after a deletion, and which copies take longer.

What to write in the design
- In the SDD of the part that is the home of the details, or in the HLD, one row for each copy. In a shop:

| Copy | Holds | How it goes |
| --- | --- | --- |
| Contact table | Name, phone, address | Deleted at once |
| Packing list, made for reading | Name | Overwritten in the same step |
| Waiting messages | Identifier | Withdrawn. Finished ones are purged after a month |
| The supplier that sends them | Phone number, text | Out of reach. Its contract says how long it keeps them |
| Logs and error reports | Nothing, by design | Purged on a schedule |
| Exports, and reports that went out | Name | Purged on a date, by whoever holds them |
| Backups | Everything | Expire after 30 days. A restore repeats the deletions |
| Who looked at the data | Identifier | Stays until the date that the owner settled |
| Orders | Identifier | Stay. The accounts need them |

- Below it: what stays, why, until when, and who said so.
- What is still promised: "After a deletion, the shop knows how many orders there were, and not whose."
- In the design entry: "No other part holds a name, except the copies on the list", "Each copy goes the way that the list says", and "Nobody comes back with a backup".

What to look for in a plan
- A new field, message, log line, export or supplier that carries a detail and isn't on the list.
- A cascading delete into records that have to stay.
- A deletion that names one table and no copies.
- An end date without a job that keeps it, or without a check that the job runs.
- A list of deletions that a restore would wipe out.

Watch for
- An identifier that is neutral until an old export shows it next to a name.
- A rebuild from an older copy. It can bring the person back.
- The project's own papers. A name in a ticket, a decision or a test file is a copy too. Replace it with "[removed]", keep the rest, and add a dated note: what kind of thing went, why, and on whose word. Old versions in the repository still have it. Rewrite those only when the law requires it, and the owner decides that.

Done when
- Every copy has a way to go and a time, and the owner knows which ones are out of reach.
- The design says what stays, why, and who answered the question about the law.
- What stays doesn't lead back to the person, alone or next to something else. Where it does, the design says why it may.

Then open
- `cache/storage/event_sourcing.md` when the detail would stand in events.
- `cache/running/recovery.md` for backups, and for what a restore has to do.
- `cache/promises/suppliers.md` when a supplier gets any of it.
- `cache/language_models/what_it_remembers.md` when an assistant remembers something about people.
- `cache/language_models/answers_from_your_own_documents.md` when a search index holds files about people.
- `cache/risk/outside_rules.md` when a law or a contract is behind it.
- `subjects/data.md` for everything else that a stored fact needs.
