# Data: design version

Purpose
- Decide what the software has to remember, what each thing is, and what must always be true of it, before anybody shapes a table.

Use it when
- The design stores data that is large, long-lived, sensitive or audited, or that several programs use.
- Something has to be deleted one day, by law or because somebody asks.
- Several parts, reports or imports use the same facts, or one word such as "active" already means two things.
- Somebody will ask about the past: what was true then, what the software believed then, who changed it.
- A known change would alter a key, a limit or a meaning, such as a second site.

Don't use it when
- One program owns the data, and the data is small, short-lived, not sensitive and never audited. Then let the tables follow the code, and write down only the keys and the few rules. All of that has to hold. Being small isn't enough when mixing two things up does real harm.
- The change only adds a screen, an index or speed. None of those may change what the data means.

Ask first

| Ask | What the answer decides |
| --- | --- |
| What will people ask this data, and who asks? | What is stored and what is computed. "Who looked at this?" can't be computed later |
| What is still the same thing after it moves, is renamed or changes hands? | What identifies it |
| Can there be none? How would you notice that you don't know? | Whether an empty list may mean "none" |
| What will somebody ask about the past? | Which facts keep history. What wasn't saved is gone |
| Whose local time counts? When the clocks change, does "24 hours before" mean 24 hours, or the same time the day before? | Which moment is meant |
| How long is it kept, and what has to be deleted one day? | What happens to everything that points at it |
| Which broken rule would do real harm? Is it about two rows, a range of time or a count? | Which rules need more than a check on one row |
| Is every combination allowed, or only some? | Whether a fact about three things can be split into pairs. "Ali teaches math" and "Ali teaches ninth grade" don't say that Ali teaches math in ninth grade |
| Who is right when two answers differ? | The authority for each fact. It can be another system |
| Is each line rounded, or only the total? Which way does half a cent go? | Which total is right |

What it costs
- Time from somebody who knows what the facts mean, before the first screen works.
- Upkeep. An old model is worse than none, because people trust it.
- History makes every query and every reference harder. Choose it fact by fact.

How it shapes the parts
- **Each fact has one home. A copy has a source, a refresh and somebody who answers for it, or a reference that keeps it equal.** Other parts hold the identifier.
- One model doesn't mean one database. Each part can own a share. Between two parts a reference is only an identifier, and no foreign key checks it.
- When another system is the authority, store its identifier and leave its data there. Ask what happens to the identifier when they merge two records.
- A copy for reading may be as old as the owner accepts. A decision, such as selling the last seat, checks the home of the fact. A rule about what may be stored comes before a faster read.
- Keep protected details apart from ordinary ones, so that access can be given fact by fact.

Rules
- **Say what one occurrence stands for, in one sentence** (its grain). Is a "delivery" the parcel's whole trip, or one attempt at the door? If each attempt overwrites the last one, the first failure is lost.
- **Store facts, not screens or words.** Something is a thing when you can tell two of them apart and the software needs facts about it on its own. If other facts already give the answer, compute it. Free time in a calendar is what the bookings leave over. Fixed, identical places such as seats are different: store one row for each, because the database can then refuse a second booking.
- **Generated isn't computed.** Lessons made from a weekly schedule are things of their own as soon as something points at one, or one of them changes. The schedule only proposes them. Nothing rebuilds them later.
- **A key comes from a rule that holds at every moment, not from today's data.** Write the rule next to the key. When it holds only in one state, write the state too: "one open request for each customer".
- **A generated number adds an identity. It doesn't replace the natural one.** Keep the natural one unique too, such as teacher and start time.
- **Read each relationship in both directions, with the least and the most** (participation and cardinality). "One to many" is half of it. A reference can't enforce "at least one", so say what does.
- **Give each empty value one documented meaning.** "None", "not known" and "doesn't apply" are three answers. A list that leaves something out says "none" only if its source promises that the list is complete.
- **A value as it was then is a fact of its own, not a copy.** An order keeps the price it was placed at.
- **A period includes its start and excludes its end.** Then two lessons that meet at ten don't overlap.
- **Every rule names what enforces it and what checks it.** Without that, nobody enforces it.
- **Records that must be kept never disappear with the thing they point at.** Refuse that delete, and record the end of the thing as a date. If the thing still has to be deleted one day, ask the owner now which of the two wins.
- **Choose for each fact how much of the past it keeps.** "Last updated" keeps none of it.

| Somebody will ask | Keep |
| --- | --- |
| Only what is true now | The current value |
| What was true then: a price, a membership | From when until when it was true (valid time) |
| Why the software did that | From when until when the software held it (transaction time). A correction closes the old row and adds a new one |
| Both, because the source can be wrong and people act on it | Both times (bitemporal) |

Steps
1. Collect the questions, and the forms, lists and files that people use today.
2. List the things. List the words you turned down too, each with its reason.
3. Relate them. Test each limit with one case it must allow and one it must refuse: "Can a class ever have two teachers?" One real case proves a rule wrong. No number of cases proves it right.
4. Write down the rules that no drawing shows: two that overlap, one that lies inside another, three facts that must agree, at most N.
5. Choose the past for each fact, and how long each thing is kept.
6. Read every line to the owner as a plain sentence. It's agreed when they agree with each one, not when it looks complete.

What to write in the design
- In the HLD, or in the SDD of the part that owns the data, one row for each thing:

| Thing | One of them is | Identified by | Who is right | Past | Kept | Protected |
| --- | --- | --- | --- | --- | --- | --- |
| Absence | One student missing from one lesson | Student and lesson | The teacher | Every correction | Two years | Yes |

- Beside it: the relationships as sentences, the rules with what enforces and checks each one, what each empty value means, and every copy.
- In the HLD: which part is the home of which facts, and what stays in another system.
- In the design entry: what identifies the part's things, what always holds, which facts keep their past, and where the rows above are. No tables, no columns.
- Leave table layout, column types, indexes and names to the developer.

What to look for in a plan
- A new fact, or a changed key, limit, meaning or history. The design changes first.
- A column that doesn't fit. Every column says something about its row's key, the whole key and nothing but the key.
- A reference that isn't declared, or doesn't say what a delete does.
- A rule left to "the code", with nothing about two writers at the same moment.
- A rename, a drop or a newly required value in the same release as the code for it. **Remove nothing while any running program still uses it.** Reports, imports and the release you would go back to count too.
- Old rows that don't fit. The plan fills in only what was already true, and brings you the rest.
- A step that doesn't say which programs run during it, or what the way back is. No date for removing the old form.
- Protected details next to ordinary ones, or read with no record of who looked.

Watch for
- Things named after pages, and one fact that is edited on several screens.
- A limit whose only source is "all of them have one today".
- The newest row taken for the one in force. A correction can arrive after a later fact.
- "Consistent" taken for "true". A reference proves that a message belongs to a real order, not that it arrived.

Example
- A school wants to record attendance. The first sketch copies the attendance page: student, class, teacher, room, present.
- People will ask: who missed a lesson last week? Was attendance taken at all? Which class was Sam in last March?
- So a **lesson** is a thing. It comes from the weekly schedule, and then it can move to another room. A **roll call** says who took it and when, so "nobody was absent" and "nobody looked" are different. An **absence** is one student missing from one lesson. **Membership** of a class has a start and an end. The attendance rate is computed.
- No drawing shows that a teacher never has two lessons that overlap. It goes in the list of rules.

Done when
- Each thing has its sentence, an identity with a rule behind it, an authority, a choice about the past, and how long it's kept.
- Nobody can take "not known" for "none".
- Each rule has something that enforces it and something that checks it.
- The owner has agreed with every sentence.

Then open
- `cache/data/data_modeling.md` when many kinds of facts are related, or the rules span several rows.
- `cache/data/which_one_fits_designing_around_data.md` when the hard part is a slow read or an awkward file.
- `cache/storage/which_one_fits_history_or_current_state.md` when most facts need their past.
- `cache/data/deleting_personal_data.md` when a person has to go from every copy.
- `cache/data/numbers_that_disagree.md` when a number has two meanings.
- `subjects/business_rules_and_words.md` when one word means two things.
- `subjects/rules_that_must_never_break.md` when two writers can break a rule together.
- `subjects/changing_what_exists.md` when the data already exists.
