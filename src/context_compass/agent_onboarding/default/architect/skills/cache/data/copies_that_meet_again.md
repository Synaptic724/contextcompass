# Copies that meet again: design version

Purpose
- Settle what people may do without a connection, and what counts when two copies have changed apart.

Use it when
- "The driver has no signal. What do they see, and what may they do?"
- "The line was down, and the shop and the warehouse both changed the same product. Which one counts?"
- The owner wants it to work offline, or a branch has to go on while it's cut off.
- Two places each have a database of their own, and both accept changes.
- Somebody proposes a sync service, "the last one wins", or data types that always join (CRDTs).

## Don't use it when
- People only read without a connection. That's a stored copy with its age on it, and far cheaper (`cache/storage/stored_answers.md`). Offer it first.
- Everybody is connected and writes to one database: `cache/storage/two_changes_at_once.md`.
- The connection drops for seconds. Keep what was typed, and send it again with the same key (`subjects/what_happens_when_it_fails.md`).

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| "What do people have to do out there, one action at a time?" | Most of it may be reading. What can wait for a connection stays out |
| "What's the longest time that a device may be away?" | Three things at once: how long a deletion is remembered, how long an old version of the app is accepted, and when a device has to load everything again. Ready-made systems assume 2 to 14 days, and a summer vacation is longer |
| "How much work may be lost with a phone?" | Unsent work exists only there |
| "Who settles it when two people changed the same thing, and how soon?" | Without a name, "a person decides" isn't a way |
| "Somebody loses their access while they're away. What becomes of the work they did before that?" | Take it, refuse it, or let a person look. A phone can't prove when it was done, because its clock can be set |
| "What may a stranger read who finds the phone?" | Which records go on it at all, and after how many days without a connection it locks itself |
| "What goes out when a change arrives three days late?" | A text about last Tuesday's delivery helps nobody |

**What may be decided alone?** The test: two places each do something that is allowed there. Can the two together break the rule?

| The rule | Without a connection |
| --- | --- |
| One record is right by itself, such as a required field | Decide |
| It points at something that exists | Add: decide. Delete what others point at: wait for the connection |
| It's unique, and the software makes it up, such as an identifier | Decide, when no two devices can make the same one |
| It's unique, and a person picked it: a name, table 5 at eight | Only propose |
| Numbers without a gap, such as invoices | The server gives them. Until then, show that the number is still to come |
| Never below zero, never more than 20 | Moving away from the limit: decide. Moving toward it: propose, or use up a share |
| A total or a list | Work it out again after joining |

**A share** is a part of what's left, handed out before the connection is gone: five of the 20 seats, the numbers 2001 to 2100, or an amount that the owner is ready to lose. Whoever has some left can say yes alone. The price: one place says no while another one still has three, and the share on a lost phone is stuck.

## The ways to join

| Way | Fits when | Wrong, although nothing fails |
| --- | --- | --- |
| **Avoid the clash** (the plain way): one person for each record, or a new record for each change | A stop has one driver. Stock is kept as movements, and not as one number | Somebody steps in for a day, and nobody gave them the record |
| **Compare with what the person saw.** The server refuses when that has changed since | Business data with a server | The second one hears of it days later, when somebody reads the refusals |
| **The last one wins** | The old value is worthless once there's a new one: a position, one person's setting | The other change is gone without a word. "Last" is whoever found a connection last, or has the fastest clock |
| **Field by field** | The fields have nothing to do with each other | One changes the street, another one the town. Both are kept, and nobody ever typed that address |
| **A rule for each kind of data:** add up, keep all, take the highest | Movements, and lists that only grow | "Keep all" brings back what somebody took out. "Add up" goes below zero |
| **A person decides** | It's rare, and both versions matter | 400 of them on a Monday, and somebody presses "keep mine" for all |
| **CRDTs** | Texts and drawings that several people work on, also without a server | All copies agree, and the result can still be nonsense or break a rule. Some keep the whole history in the document, also what was deleted. Some allow no rights for a part of it |

Take one way for each kind of record, and not one for the whole system.

## What it costs
- Each action gets more ends: waiting, refused, changed by somebody else. Each one needs words, a place on the screen and a test.
- Somebody works through the refusals, for as long as the software runs.
- Old versions of the app stay in use, and the server has to understand them.
- A sync service copies and joins. It doesn't know your rules. Ask what it does by itself when two changes clash, because many stores let one of them win and tell nobody. Ask how you get out, too: Atlas Device Sync has ended, and Azure SQL Data Sync ends in September 2027 (as of December 2026).

## How it shapes the parts
- **Two places with a database each:** give each kind of record one home, such as prices in the shop and stock in the warehouse. The other place proposes. Copying two databases both ways doesn't know your rules: one change goes over the other one, or the copying stops.
- **What the server last said and what is still unsent stay apart on the device.** The screen shows one laid over the other. A refusal then needs no undo.
- **People see the state of their work,** in words and not only in a color: "Saved on this phone. It goes out when there's a connection", "Done", "Not possible, because ...", "Kim changed it on Monday. You had typed ...". Many don't know what "offline" means. Show when the data was last fetched.
- **Nothing rests on sending in the background.** The phone decides when a closed app may work, and an unused one can wait a day. Promise only this: it goes out while the app is open and there's a connection.
- **A web page can lose what it stored.** The browser may clear it when space gets short. Safari does so after seven days without use, unless the page is on the home screen. For days without a connection, take an app that people install.

## Rules
The developer has them in the same words.

1. **One place has the last word. A device decides alone only what can't break a rule, or what it has a share of.**
2. **A change says what somebody did, and what they saw when they did it. It never sends the whole record.** "Take three out", and not "there are seven left".
3. **No device's clock decides which change counts.** The order is the one in which the server takes them. Show the device's time to people, and use it for nothing else.
4. **Fields that belong together are compared together.**
5. **A value that loses is kept, and whoever typed it hears of it.**
6. **A deletion is remembered for as long as a device may be away.** Otherwise the device that missed it brings the record back.
7. **Whoever was away for longer hands in the unsent work first, and then loads everything again.**
8. **A no is an answer, and the next change goes on.**
9. **A change is judged by the facts and the rights of the moment in which it arrives.**
10. **Unsent work exists only once. Nothing deletes it: no update, no sign-out, no fresh start.**

## Steps
1. List what people do out there. Strike out what can wait.
2. Find each action in the table of rules, and settle who decides it.
3. Choose for each kind of record how two changes join. Say what that way loses, and read the sentence to the owner.
4. Settle the longest time away.
5. Tell the owner six stories, and write down each end: both changed it. One deleted it, and the other changed it: often the deletion counts, and the other person hears of it. Both sold the last one. Somebody is back after three months with the old app. Somebody lost their access meanwhile. The phone fell into the water with a day's work on it.

## What to write in the design
In the SDD of the part that has the last word, or in the HLD, one row for each kind of record. For elevator technicians, who work in shafts without a signal:

| Record | Without a connection | Two changes join by | What the technician hears |
| --- | --- | --- | --- |
| Report on a repair | Decides. Each one is new | Nothing to join | "Saved on this phone", then "Done" |
| Contact at the building | Proposes | Name and phone together, compared with what was seen | "The office changed it on Monday. You had typed ..." |
| Spare part | Decides, from the five in the van | Adding up | "None left in your van" |
| Invoice | Waits | - | "It gets its number at the office" |

- Below it: the longest time away, what is on the device and when it locks itself, and who reads the refusals.
- In the design entry: "A report is never lost without a word", "No part is used twice", "A deleted building stays deleted".

## What to look for in a plan
- Two times that are compared, or a field such as `updated_at` that decides.
- The whole record goes out, although one field has changed.
- A clean-up that forgets deletions sooner than the longest time away.
- An action that works without a connection, and isn't in your table.
- An update, a sign-out or a fresh start, and no word on unsent work.
- "It syncs in the background" as a promise.

## Watch for
- "All copies are the same" taken for "all copies are right".
- A refusal that only a log has seen.
- Folders or groups that people move. Two moves at once can put each inside the other, so the server has to refuse one of them.
- Deleting a person. It has to reach every device, also the ones that are away.

## Done when
- Every action has its row: decides, uses a share, proposes or waits.
- The owner has heard what each way of joining loses, and agreed to the longest time away.
- Each of the six stories has an end that the owner accepts.
- Somebody by name reads the refusals.

## Then open
- `subjects/rules_that_must_never_break.md`: for the guard at the place that has the last word.
- `cache/data/schema_evolution.md`: when old versions of the app meet a new form of the data.
- `cache/access/logins_and_sessions.md`: when somebody's access ends.
- `cache/data/deleting_personal_data.md`: when the devices hold something about people. What a law asks for when one gets lost isn't covered here. Ask the owner.
- `cache/running/recovery.md`: because a backup takes the server back, and not the devices.
- `cache/promises/suppliers.md`: when a service does the copying.
