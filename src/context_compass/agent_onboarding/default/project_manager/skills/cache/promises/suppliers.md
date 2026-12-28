# Suppliers: planning version

Purpose
- Get what another company owes, notice when it fails your customers, and leave it without losing anybody's open case.

Use it when
- A company is late, doesn't answer, or sends something other than what was agreed.
- "Their status page says that all is well, and our customers get nothing."
- News arrives: a higher price, new terms, or an interface that gets switched off.
- A contract is about to renew, or the owner asks whether to leave.
- The quarterly look at the suppliers is due.

The part "How to run it" is there four times: they have to deliver something, we depend on them every day, they fail tonight, we leave. Open the one that you need.

## Don't use it when

- Somebody new has to be chosen. `cache/managing/project_management.md` covers buying, and the architect reads the terms with their own version of this skill.
- It's another team of the same owner. Open `cache/teams/cross_team_coordination.md`.
- No promise rests on them, and another one is easy to get. Then a line with their name and their support address is enough.

## Ask first

- "Who may sign, and who may write to them in your name?" Until that is settled, you draft, and the owner sends.
- "What happens to your customers when this company stops for a day?" The answer shows which few need a record, a way around and a regular look.
- "Could we be with somebody else within a month, and what would that cost?"
- "Whom do we call when their support doesn't answer?"

## The rules that make it what it is

The architect works by rules 1 to 3 in the same words.

1. **A supplier can keep every promise and still fail you.** A complaint doesn't help then. Better terms or a second way do.
2. **Accepting standard terms is a contract too.** Nobody negotiated it, and it still settles what they owe you.
3. **Plan the leaving when you sign,** and not when you're angry.
4. **We answer for the result, whoever failed.** They can repair their system. Only we can say whether our customers have their service back.
5. **Our incident and their case are two things.** Theirs can close correctly while our customers still wait.
6. **Their status page is no proof.** Our own check, close to the customer, is.
7. **A receipt isn't a yes.** An automatic answer shows that a message arrived. A yes names the work, who does it, and by when. A refusal can come quickly too, and then nobody has the work.
8. **Keep three dates apart:** theirs by contract, theirs today, and ours. Never write one over another. The first one is the owner's claim.
9. **Only the owner signs, accepts terms, pays, or gives up a claim.** A new date in our plan doesn't change what they owe.

## How to run it: they have to deliver something

1. **Write a page for each company before the plan counts on it.** It says what exactly they owe, and what will show that it's there. It names who there can really do it, and a way to reach them that somebody has tried. Then come the three dates, what goes on without them, until when, and what comes then.

   > **Payment company.** Owes a test account in which a refund shows up. By contract: March 3. Said on March 4: March 10. We need it: March 20. Their integration desk can do it, and answered us on February 24. Until March 14 we build against a stand-in. Then the owner chooses: open without refunds in the shop, or open later.

2. **Look before their date, and not on it.** Ask what is there already. "They confirmed it" isn't "we have it". In the plan, their piece stays "conditional" until it has arrived.
3. **Go on with a stand-in where you can.** A pass against it says nothing about the real thing, so that test stays open.
4. **Work out the last useful day.** Take the day on which you need the result, and subtract the time that your way around takes. After that day, the way around comes too late as well.
5. **When a date passes,** ask once, in writing: What is missing? Who does it? When does it come? When nobody answers, or the next date passes too, go up. First to somebody there who knows more, then to somebody there who may decide. The second call is the owner's. You prepare it: what was agreed, what came, what the delay costs, and what to ask for. Do it before the last useful day.
6. **When it arrives, check it twice.** Once against the agreement: that decides whether they're done, and whether the owner pays. Once in your own system, together with everything else: that decides whether you can go on. The first can pass while the second fails, because your own side handles it wrong. Then the repair is yours.
7. **When it isn't what was agreed,** lay the agreement beside the result, and name each difference. Refuse that part, and take the rest if it's of use alone. What the agreement doesn't mention is a new wish, and can cost money. When the agreement is vague, only the owner can settle with them what it meant.

## How to run it: we depend on them every day

**Each one that matters has a record on the service ticket.** Names, phone numbers and accounts go in the private folder.

| Field | What it says |
| --- | --- |
| What they do | And which of our promises rest on it |
| Terms | What they promise, when their support is there, what a miss earns, and until when it has to be claimed |
| Dates | When the contract renews, and the last day for giving notice |
| People | Who may sign, who talks to them, and who does it when that one is away |
| Way in | How to report something urgent, and with which priority. When somebody last tried it, and how long the answer took |
| News | Where their notices arrive. More than one person reads it |
| Our check | What we compare, how often, and which person it calls |
| Our way around | What it is, who starts it, and how long that takes |
| Data | What they hold about our customers |
| Leaving | The four answers from the last part |

**When news arrives,** such as a new price or an interface that ends (when it's a language model that ends, `cache/language_models/change_the_model.md` comes on top):
1. Read what changes, from which day, and for which version. The dangerous kind keeps its name and changes its meaning, such as an answer that used to mean "paid" and now means "received".
2. Ask the architect which promise it touches, and what has to be built.
3. Count back from their day: the release, the test with old and new answers, the build, the design. Put the day on which you have to start on the calendar, and not only theirs.
4. With a new price or new terms, work out a year at your own numbers. Ask what they count as one use, such as refunds, repeats and failed tries. The owner chooses: stay, ask for better terms, or leave.

**Every quarter,** for each one that matters:
- Did they keep what they promised? That's their figure.
- Did we get what we need? That's our figure. Put the two side by side, because both can be true.
- How did they help when something was wrong?
- What have they announced?
- Does the owner still accept each gap that was accepted once?

**Before a contract renews,** look while there is still time to give notice. Take the reasons for which this one was chosen, and see whether they still hold. Add what you have learned since, such as "tells us when messages don't arrive".

## How to run it: they fail tonight

`team_onboarding/default/software_development/general/team/incident_loop.md` says whose turn it is. This is what's different when the fault is theirs.

1. **Test it yourself.** Send one case of your own through, to your own phone or account. Where that would move real money, use their test mode, or stop at the last safe step. A green page there doesn't mean that the fault is here.
2. **Open a case with them.** Say since when, how many, and one example with the number that *they* know it by. With only our number, they can turn it away.
3. **Ask what decides your next step:** "Will what you have already accepted still go out, or never?" Ask also whether it's everybody or only us, and when you hear more. Until they answer, every accepted case is unknown, and nobody sends it again.
4. **Write down who accepted what, and until when,** on the incident ticket. An agent without your memory has to be able to go on from it.

   > **7:20 pm** Their case is open, as "service down", with their number for one lost payment. Asked: will the 14 payments since 7:05 still be booked, or never? **7:50** Their night desk accepts the search for the 14. Answer by 8:30. **8:40** No answer. The owner calls their account manager. **Ours:** since 7:45, customers pay on delivery. 14 people don't know whether they have paid.

5. **Go up when the answer doesn't come in time.** First to somebody there who knows more, then to somebody who may decide. The second call is the owner's.
6. **Start the way around while it still helps.** Count back from the moment when customers need it. On the live system, it takes the owner's yes, or a line in `live_system.md` that covers it.
7. **Expect three recoveries:** they say that it's fixed, your own test gets through, and the customers who were caught in between are settled. Write down the time of each. Close on the last one.
8. **Before anybody sends something again,** look at each case. Could the first one still arrive? Is it still wanted? Would it still be in time?
9. **Write two lines at the end.** Against their promise: what they kept, what they owe, and until when it has to be claimed. Against ours: what our customers missed. When the first line is clean and the second isn't, rule 1 applies, and the owner decides about the terms or a second way.
10. **Ask why in two halves.** Theirs is their own repair: note what they announced, and look again when they say it's done. Ours is what would have told us sooner, or kept it from our customers.

## How to run it: we leave

The plan is on the record since the day on which the owner signed. If it's missing, write it before anybody gives notice. It answers four questions. How long does the old one go on after notice? How do our data come back, or get deleted? How do we try the new one before customers depend on it? Who tells people when something changes for them?

1. **Try the new one with the hard cases:** one that it refuses, the same one twice, a late answer to an old case, and a call for help while their usual contact is away. A quiet demonstration with fresh cases shows none of that.
2. **Draw a line in time.** A case belongs to the company that accepted it first, with all its repeats and late answers, even when they come after the line.
3. **Only one company may act on a case.** To compare the two, let the second one only read. Two real senders reach the customer twice, or charge them twice.
4. **Move a small share first,** compare what arrived, and then move the rest. It's a release, with the owner's yes (`team_onboarding/default/software_development/general/team/release_loop.md`).
5. **Going back moves only new cases.** What went out stays out, and somebody still has to account for it. It also needs a contract that still runs.
6. **A case that fits neither side waits.** Nobody repeats it until you know what became of it.
7. **Before the old access ends,** list what is still open there: refunds, disputes, late answers, claims. Compare the totals with theirs. Each open case needs somebody who can still see its records, and who has said yes to it.
8. **Then close both doors,** theirs to us and ours to them. Keep the record until the data are deleted as agreed, and the last claim is settled.

## When several companies have to work together

One person who answers for the result, and a tried contact at each company, are enough when each supplier serves its own path. The number of contracts says little. A standing coordinator (service integration and management, SIAM) pays when the same handover between companies gets stuck again and again, although contacts, deputies and the right to decide are in place, and when settling it has become a full-time job. Try the small repair first: one common number for each case, an agreed way to accept or refuse it, and a time limit. A coordinator can't replace a duty that a contract lacks. One who can only pass messages on adds another wait.

## What changes for the other roles

| Role | What changes |
| --- | --- |
| **Owner** | Signs, pays, accepts a gap, calls the one who may decide, and chooses to stay or leave |
| **Architect** | Reads the terms, and says which promise rests on whom and what an announcement touches |
| **Developer** | Builds our own check and the way around. Keeps the old way until its open cases are settled |
| **Design engineer** | Keeps the way in, the first steps and the way around in "Running It" |

## Watch for

- A notice in one person's mail. Nobody sees it until the interface is gone.
- "They answer within 15 minutes." An answer isn't a repair.
- A contract from before your software existed. Its list of urgent cases doesn't have yours.
- The chat, the alarm or the login that you need tonight, and that rests on the same company.
- A report with their figure alone hides the outage. One with ours alone accuses them of breaking a promise that they never made.
- Data about people. What the law asks for isn't covered here, so the owner has to find out before signing.

## Done when

- You can say for each company what it owes, by when, who there can do it, and what you do without it.
- Somebody has tried the way in and the way around.
- No incident was closed because they closed their case.
- After a switch, every old case has somebody who can still settle it.

## Then open

- `subjects/when_it_breaks.md` and `subjects/tell_people.md` on the night itself.
- `cache/incidents/repair_wrong_data.md` when cases went out twice, or not at all.
- `cache/incidents/problem_management.md` when the same company fails again.
- `cache/promises/service_levels.md` when a promise of ours rests on them.
- `subjects/what_it_costs.md` for a new price.
- `cache/running/a_bill_that_grows.md` when their bill is higher, and their price is the same.
- `subjects/forecasts_and_promises.md` when their date threatens ours.
- `cache/teams/which_one_fits_coordinating_teams.md` before anybody appoints a coordinator.
