# Which one fits: How does one report get its numbers from several systems?

Purpose
- Choose how numbers from separate systems get onto one page, so that they're new enough, nothing is missing, and somebody looks after it.

Use it when
- "The boss wants one page with orders, stock and hours. They're in three systems."
- Every Monday, somebody puts the same numbers together by hand.
- Somebody proposes a data warehouse, a reporting tool, or "just connect it to all three".
- A copy for reports is there, and orders that were deleted long ago are still in it.

**You don't need it** when one of the systems can show the page itself, or when it's one question, asked once. Then an export is enough. When all the numbers are in one database, open `cache/storage/which_one_fits_separate_reads_and_writes.md`.

## The options
1. **Ask each one live** (the plain way). The page asks every system when somebody opens it, and shows each number with its moment.
2. **A spreadsheet that somebody fills in.** A person looks the numbers up, and types them.
3. **A copy each night.** A job puts what the report needs into one database, and takes all of it every time. An ordinary database will do, or a single file with SQLite or DuckDB.
4. **A copy that follows every change.** It reads each system's own log of changes, all day long (change data capture).
5. **One place for all reports** (a data warehouse). It's fed by 3 or 4. On top of that it keeps the past, one list of customers and products for all systems, and one definition for each number.

## Ask first

| Ask | The answer | It points to |
| --- | --- | --- |
| 1. "What will you decide with it, and how old may it be?" | Whole days, until yesterday | 3 |
| | Somebody acts on it within minutes | 1, or 4 when the systems are too slow for it. What they do then still checks the system that holds the fact |
| | A few numbers for a meeting, once a month | 2 can do |
| 2. "Do the numbers stand side by side, or does one line need two systems?" | Side by side | 1 |
| | One line, such as each customer's orders beside the hours for them | 3, 4 or 5. First somebody has to say who is who: see below |
| 3. How does each system give its data out? | Only as a file, or by looking at the screen | 3 with the file, or 2 |
| | It doesn't say what was deleted | 3, with everything each time |
| 4. How long does a copy of everything take? Measure it | It fits into the night | 3. Go on copying everything |
| | It doesn't | Only what changed, and everything once a week. Or 4 |
| 5. "Will somebody ask in May what we said in March?" | Yes | A copy that keeps each night, or 5. The systems only know today |
| 6. "Who may see it?" | Each person only their own rows, and the source has to decide that | 1 |
| | Nobody needs the names | Any copy, without the names |
| 7. "Who notices that it has stopped, and repairs it?" | Nobody | 1. Not 4 or 5 |
| 8. How many reports are there, and who builds them? | Many, and each one calculates the same number again | 5 |

## Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| 1. Live | There are a few numbers, side by side, from systems that answer fast | The page is slow, or slows the others down. One line needs two systems. Somebody wants the past |
| 2. Spreadsheet | It's rare, small, and one person knows where each number comes from | Somebody decides something important by it, or it comes every week. Nobody can check later what was typed |
| 3. Each night | "Until yesterday" is enough, and everything fits into the night | People act on it during the day |
| 4. Every change | Minutes count, or everything is too much for one night, and somebody looks after it | Nobody looks at the page before the next morning |
| 5. One place | Several reports share numbers, and the past counts | It's for one report. Start with 3, and let it grow |

## What each one costs

| | 1. Live | 2. Spreadsheet | 3. Each night | 4. Every change | 5. One place |
| --- | --- | --- | --- | --- | --- |
| The first version | One connection for each system | An hour | One job, one database, one check | A reader for each system, after a first copy of everything | 3 or 4, and the lists, the definitions and the past |
| How new | Now | The day it was typed | Last night | Seconds to minutes | As 3 or 4 |
| Do the numbers fit together? | Each has its own moment | Only if somebody takes care | Each system was read at its own time. Show it | Each system is at another point | As 3 or 4 |
| Load on the systems | With every look | None | Once, at a quiet time | Little, but see below for a reader that has stopped | As 3 or 4 |
| One system is down | A hole on the page. Show it, and never a zero | Nobody notices | Yesterday's copy, with its age | It falls behind, and catches up | As 3 or 4 |
| Data about people | Stays where it is. But a question to one system can carry values from another into its logs | In a file that gets passed on | A second place, with rights of its own, and one more to delete from | The same | The same, and the past still holds what was deleted |
| What the bill hangs on | Calls | Somebody's hours, every time | One job, and storage | Running all day, or the rows that change | What each question reads, or the time that it runs, and somebody's hours every week |

**Work the sum out first.** Prices change, so look at the maker's page for the unit: data read, minutes running, or rows changed in a month. Then multiply it by your own numbers. A store that is paid by the minute never sleeps when something refreshes it every minute. When changed rows are what's paid for, a job that touches every row each night makes all of them count.

## What goes wrong, and nothing reports it
- **"Changed since last time" loses changes.** It misses what was deleted, what somebody changed without touching the date, and what was still being saved when the job asked. A copy of everything has none of these holes. Some tools that keep the past ignore deletions unless you tell them not to.
- **A system tells about deletions only for a time:** Salesforce for 15 days at most, Stripe's events for 30, Microsoft's list of users for 7 (as of December 2026). When the job was down for longer, load everything again.
- **A reader that has stopped can stop the live system.** PostgreSQL keeps its log until every reader has taken it, by default without a limit, and the disk fills. With a limit, the copy has to start again. Set the limit and an alarm before the first day. A reader like this has to be set up on the live system, so it takes the owner's yes, or a line in `live_system.md` that covers it.
- **A load that takes only part of it.** A health agency once left 15,841 cases out of its daily figures, over eight days, because some files were too large for the step that loaded them. So compare the count and the sum with the source after each run, and show the age of the newest row.
- **A new column doesn't travel along.** Add it to the copy first, or the copying stops.
- **A source that went back to a backup.** The copy still has rows that no longer exist. Load everything again.
- **The rights stay behind.** Rules on rows, columns and hidden values have to be set up again on the copy, and tested there. Keep a private column out at the source. Leaving it out of what gets copied isn't always a protection.
- **Two systems, one number, two customers.** 1041 can be somebody else in each of them. Keep a list that says which number is whom. Without a shared number, a program can only say how likely it is. Let a person settle the doubtful ones, and show how many there are.

## What combines, and what clashes
- **Live for the one number that has to be new, and a nightly copy for the rest.** Show both moments.
- **Live, with a read replica of a busy system.** Then the page doesn't slow the work down. The replica lags a little, and PostgreSQL's stops a long question after 30 seconds by default when it's in the way of new changes. Give the page a login that can only read.
- **A spreadsheet that reads from the copy.** People may calculate in it, and nobody types numbers.
- **3 grows into 5,** one report at a time. A definition moves to the copy when the second report needs it, and no report calculates it for itself any more.
- **"Always up to date" clashes with "all numbers fit together".** Systems share no moment. For numbers that have to fit, take whole days that are over.
- **A spreadsheet clashes with identifiers.** Excel drops zeros at the front, cuts long numbers to 15 digits, and turns some codes into dates, unless somebody has switched that off. A sheet ends at 1,048,576 rows.
- **A copy that people edit** is no copy any more. Changes belong in the system that holds the fact.

## What would change the answer

| You have | What would change it | Then |
| --- | --- | --- |
| 1. Live | It gets slow, or somebody asks for March | 3 |
| 2. Spreadsheet | It comes every week, or a wrong number was acted on | 1 or 3 |
| 3. Each night | Everything no longer fits into the night | Only what changed, and everything once a week |
| 3. Each night | Somebody acts on one number during the day | 1 for that number |
| 4. Every change | Nobody looks before the next morning | Back to 3. There's less to look after |
| 3 or 4 | The third report calculates the same number again | 5 |

## Then open
- `cache/data/numbers_that_disagree.md`: what each number means, and why two of them differ.
- `subjects/work_in_the_background.md` (architect, developer): for the job that copies.
- `cache/failure/transformation.md` (developer): to bring several forms into one.
- `cache/storage/which_one_fits_choosing_a_database.md`: for where the copy lives.
- `cache/access/roles_and_rights.md`: for who sees which rows of the copy.
- `cache/data/deleting_personal_data.md`: when a person has to go from the copy and its past. What a law asks for isn't covered here. Ask the owner.
- `cache/promises/suppliers.md` (project manager, architect): when a service does the copying.
- `cache/data/copies_that_meet_again.md`: when both sides change the data.
