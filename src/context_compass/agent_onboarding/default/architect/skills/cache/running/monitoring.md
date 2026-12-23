# Monitoring: design version

Purpose
- Decide what gets watched, who hears about it and how soon, so that the team knows about a failure before people have to report it

Use it when
- People are going to use the software, and nobody has said how a failure would be noticed
- "Everything was green the whole time, and a customer told us"
- A result depends on a supplier, and nobody can look inside
- Something runs while nobody watches, such as a nightly job
- "There's an alarm for everything, and nobody reads them any more"

## Don't use it when
- Nobody depends on the software yet, and it can't reach real people or real money.
- It's broken right now. Open `team/incident_loop.md`.

A small service needs only the plain way: one check from outside that does what a user does, one check that the result arrived, an alarm when either of them stops, and a person whose phone rings. Alarms on a service level need many cases.

## Ask first
| Ask | What the answer decides |
| --- | --- |
| "What does the person have in the end, and how would they notice that it didn't come?" | The end of the path. That is what gets watched |
| "How late is too late?" | When the alarm has to come. Count back from there, because noticing, deciding and switching to another way all take time |
| "Which failure is so bad that one case is too many?" | It's looked for case by case, and never as a rate |
| "How many cases are there on a quiet day?" | With few, a rate says nothing. A test customer has to go through every few minutes |
| "Whose phone rings, who is next, and what can they do alone?" | Whether it may ring at all. Starting the team counts as something that they can do |
| "What should happen when it fails at night?" | See "What it costs" |
| "What does the supplier report to us, and how fast? Does it keep our work or drop it while it's down?" | What nobody on our side can see. The contract and the supplier's notices close that gap, and no chart does |

## What it costs
- **Every alarm uses up attention.** A person can react with real urgency only a few times a day.
- **The test customer needs care.** When its password runs out, the phone rings for nothing.
- **A failure at night costs something either way.** "Nobody gets a call" is a choice too, and whoever uses the software at that hour pays for it.

These ways can be combined:

| At night | What it gives | What it costs |
| --- | --- | --- |
| Somebody is on call | A person acts within minutes | Pay or time off, broken sleep, and enough people to take turns. It's worth it only when the harm is serious, and that person can fix something |
| A script takes the first step, such as running the job again | Nobody gets up for what a second try repairs | It must do no harm when it runs twice, and a line in `special_instructions/live_system.md` has to allow it |
| A notice to users goes up by itself, and a phone rings first thing in the morning | People know at once, and know what to do instead | They wait for hours. The notice has to come from a place that doesn't fail with the rest, and needs its own test |
| The deadline moves, or another way still works | The failure does less harm | Work on the product beforehand, and somebody who looks after the rule |
| A volunteer gets a message | Sometimes it's fixed the same evening | No promise. The phone still has to ring in the morning |

## How it shapes the parts
- **What is due can be listed without asking the part that does the work.** A sender that never got an order doesn't know that it's missing.
- **Each supplier's answer is kept, with the number that joins it to the order.** Otherwise nobody can say which ones arrived.
- **Each reading carries the time at which it was taken.**
- **The alarm and the notice to users have a way of their own.** They have to work when the rest is down.
- **One test customer belongs to the watching alone.** It takes no real stock, sends nothing to real people, and stays out of every report.
- **Names and contact details stay out of alarms and dashboards.** A count and an order number are enough.

## Rules
The developer works by the same rules in the same words.

1. **Watch the end of what a person wants, and not the last step that you own.** "The provider accepted it" isn't "the customer has it".
2. **Start from what was due, and not from what was tried.** The list comes from the orders, and not from the sender.
3. **No reading means unknown, and never fine.** It has an alarm of its own. A reading that is older than it may be counts as none.
4. **Alert on the symptom that users feel, not only on the health of each component.** Causes tell you why. They belong on a ticket or a dashboard.
5. **Ring only when a person can do something, it has to be now, and no script could do it.** Everything else is a ticket or a line in the log. A ticket waits until somebody starts a session.
6. **Every alarm has one person, and a second one after them.** It can't be an agent. An agent looks only while its session is open, and taking an alarm takes the right to act. When there is no second person, the design says so. That's the main risk of a small service.
7. **An alarm never travels through what it watches.** An alarm about the mail server can't be a mail.
8. **Look at a rare or costly result case by case.** A rate needs enough cases.
9. **What people noticed first, the alarms missed.** Each of these gets an answer, once a quarter.

## What to write in the design
- For each result that people were promised: when it's too late, and one line as in the example below.
- What rings at night, what waits until the morning, and what users see until then.
- Which gaps the owner has accepted, such as "we can't see whether the provider lost a message".
- Which suppliers send us notices. They go to a person's phone, and not to a shared mailbox.

The exact condition and the first steps of each alarm stand in "Running It", which the design engineer keeps. Names and phone numbers stand in the private folder.

## What to look for in a plan
- The check reads the sender's own list. Then it can't see what never got there.
- The check from outside only opens the start page, and leaves out the risky step, such as paying on a phone.
- Nothing happens when the readings stop.
- A rate has no least number of cases.
- An alarm has no first steps, or steps that the person who gets it can't do.
- A script changes the live system, and no line in `live_system.md` allows it.
- Nobody plans to make the real phone ring once.

## Watch for
- A supplier's status page as the only source. What the supplier doesn't notice, nobody sees.
- Two charts that read the same feed. They share its blind spot. Choose readings that can disagree.
- An alarm for every guessed cause. One failure then rings ten times.
- An alarm that has stopped. The signal is back, and the people who got nothing are still owed something.
- Readings that show what single people do. What the law says about them isn't covered here. Ask the owner.

## Example
A parcel shop promises: "You have the pickup code an hour after your parcel arrives." It's open from 7 to 20, and what goes wrong at night rings at 7.

| What is watched | Where the reading comes from | How old it may be | What it can't see | When it's bad |
| --- | --- | --- | --- | --- |
| Sending a parcel | A test customer does it every five minutes, on a phone and on a computer | 15 minutes | What hits only real accounts | Rings after three failures in a row. At night, a notice goes up |
| The code | Parcels on the shelf for 40 minutes, without a delivery report. That leaves 20 minutes to help | 15 minutes | Whether the customer reads it | Rings |
| The result | Pickups in this hour, next to the same weekday | An hour | Why people stay away | Rings together with the line above |
| Two parcels with one code | A search through all open codes | 15 minutes | Nothing, as long as the search is right | Rings. One case is enough |
| The watching itself | The age of each reading | 5 minutes | The service | Rings as "unknown" |

## Done when
- For each promise, you can say how the team would know before a customer tells it.
- Each line says what it can't see, and the owner knows the gaps.
- The owner has decided about the night, and has named who gets the call and who is next.

## Then open
- `subjects/running_it.md`: for where it runs, and what that costs.
- `subjects/what_happens_when_it_fails.md`: for what the software does before a person comes.
- `subjects/goals_that_can_be_checked.md`: when nobody has said how late is too late.
- `cache/promises/service_levels.md`: when people are promised a number.
- `cache/promises/suppliers.md`: for what a supplier has to report.
- `cache/running/recovery.md`: for how it comes back when the data is gone.
