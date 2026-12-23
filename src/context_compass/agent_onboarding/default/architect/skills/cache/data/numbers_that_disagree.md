# Numbers that disagree: design version

Purpose
- Say what a number means, so that two people who ask the same question get the same answer.

Use it when
- Two places show different numbers under one name, and each is right in its own way.
- A report over several parts is agreed, and somebody has to say what each number in it counts.
- Somebody will decide something by a number: a bonus, a target, whether a change helped.

Don't use it when
- Nobody knows yet why the two differ. The developer finds that out first. It's yours when they mean different things.
- It's a plain count of one thing, read in one place. Then its name and the moment that it covers are enough.

Ask first
- "What will you decide with this number?" The answer shows which cases belong in it.
- Then ask about each decision behind it, with a real case:

| Decision | Ask | Why two numbers differ |
| --- | --- | --- |
| Who is counted (the population) | Does a canceled order count? A test order? | One counts what was ordered, the other what has to be packed |
| What counts as done (the outcome) | Is a parcel delivered when a neighbor took it? | Each query has its own answer |
| Which clock | The day it happened, or the day somebody entered it? When is a case settled? | A delivery on Monday night is entered on Tuesday |
| Which source | Which record proves it? | "Sent" is counted as "arrived" |
| The unknown ones | What do we do with a case that has no result? | One leaves it out, the other takes it for fine |

- "How old may it be when you read it?" That decides whether a copy will do.
- "When something is corrected later, may last month's number change?" That decides whether you keep what was sent.

What it costs
- A talk with the owner about each number, before the first report.
- More, when a number changes its meaning later. Then count the same weeks both ways, and say so in the report.

How it shapes the parts
- One place computes a number, and every screen and report asks that place. Two queries for one number drift apart.
- A report over several parts reads all of them as of one moment. When they share none, it says for each part how far it reaches.
- A report may read a copy that has a source, a refresh and somebody who answers for it. A decision, such as selling the last seat, checks the home of the fact.
- "Whole days, until yesterday" is a choice of which days count. It isn't a delay.

Rules
- **Five decisions stand behind every number: who is counted, what counts as done, which clock, which source, and what happens to the unknown ones.** Make them before anybody sees a result. Afterward, every bad case looks like an exception.
- **Two meanings get two names.** The owner picks the words.
- **Every number shows the moment that it covers.** That is when the source was read, not when the report was ready.
- **Unknown is never counted as good, and never left out.** Show how many there are. A rate becomes a range, from "all of them were fine" to "none of them was". While one case is unknown, nobody can say "never".
- **Add up first, then divide.** An average of percentages gives 10 parcels the same weight as 1,000.
- **A number that was sent doesn't change silently.** What you said then and what you know now can differ, and both are right. A correction carries its date.
- **Nobody changes the source to make a copy look right.** A wrong copy is built again from the source.

Steps
1. Ask what the number is for.
2. Make the five decisions with the owner. Try them on real cases: one canceled, one without a result, one around midnight.
3. When the owner needs both meanings, let them name both.
4. Name the one place that computes it, and how old it may be.
5. Read the owner the sentence: "Late parcels were due on that day and came after the promised hour. The ones that nobody scanned stand beside them."

What to write in the design
- In the HLD, or in the SDD of the part that computes it, one row for each number:

| Number | Counted | Done | Clock | Source | Unknown | Covers |
| --- | --- | --- | --- | --- | --- | --- |
| Late parcels | Due that day, no test parcels | Handed over after the promised hour | The day it was due, settled at 22:00 | The driver's scan | No scan, shown beside it | Whole days, until yesterday |

- Beside it: who reads it, what they decide with it, and which change would give it another meaning.
- In the design entry of that part: what the number counts, and how old it may be.

What to look for in a plan
- A second query for a number that exists.
- A total that is counted before the filter, so it includes what this person may not see. Or one that counts a single page.
- A rate that leaves out the cases without a result.
- A report that doesn't show the moment it covers, or adds up parts from different moments.

Watch for
- A number that becomes a target. People move it in ways that help nobody. Beside it, watch what it could push aside.
- An average as a promise to people. It hides the few who waited longest.
- A rate that got better because less was recorded.

Example
- A shop's dashboard shows 214 orders, and the packing list shows 209. Both queries are right: five orders were canceled before anybody packed them.
- Nobody changes a query. The owner needs both numbers, and calls them "orders placed" and "orders to pack".

Done when
- Two people who count the same records by the sentence get the same number.
- Every number has its row and one place that computes it, and shows the moment it covers.
- The owner has agreed with the words.

Then open
- `subjects/business_rules_and_words.md` when the word means two things in other places too.
- `cache/storage/which_one_fits_separate_reads_and_writes.md` when reports slow the work down.
- `cache/data/which_one_fits_one_report_from_several_systems.md` when the numbers come from several systems.
- `cache/storage/which_one_fits_history_or_current_state.md` when people keep asking what was known at a past date.
- `subjects/goals_that_can_be_checked.md` when the number is a goal.
- `cache/promises/service_levels.md` when it's promised to somebody.
- `cache/data/money_and_currencies.md` when it adds up amounts, above all in several currencies.
