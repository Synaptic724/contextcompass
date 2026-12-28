# Monitoring: coding version

Purpose
- Build checks and alarms that tell a person about a failure before customers do, and that stay quiet the rest of the time

Use it when
- You add a nightly job, an outside service or a new path for users, and nothing would tell anybody that it has stopped
- "Everything was green the whole time", and nothing had arrived since yesterday
- People wait for what your piece does. Its check goes out together with it
- An alarm goes off every night, and people click it away
- The alarms are due for their look, once a quarter

## Don't use it when
- It's broken right now, and people are hit. Open `team_onboarding/default/software_development/general/team/incident_loop.md`.
- You need to know where one message is, in work that crosses several channels. Open `cache/failure/watching_and_changing.md`.
- Nobody depends on it yet, and it can't reach real people or real money.

A small service needs only the first two rows and the last row of the next table, and a person whose phone rings.

## What it looks like in code
Every reading is blind to something. That's why one kind isn't enough:

| Reading | What it shows | What it can't see |
| --- | --- | --- |
| **The check from outside** (a probe, black-box). A test customer does the whole task every few minutes, on a phone and on a computer | Whether it works at all, also while nobody uses it | What hits only real accounts, and a short failure between two runs |
| **The result.** What was due, next to what arrived | Whether people get what they were promised | What the provider doesn't report |
| **What people do next,** such as picking up the parcel | Whether it really arrived, whatever your log says | Why they stay away |
| **The inside** (white-box), with the four golden signals | Why it's broken | What you didn't think of |
| **The age of each reading** | Whether anybody can still see anything | The service itself |

The four golden signals look different for a job. They help to find out why, and hardly any of them should ring:

| Signal | For a request | For a job, or a line of messages |
| --- | --- | --- |
| Latency | The time to answer | The age of the oldest one that is due and not done |
| Traffic | Requests a minute | How many are due in an hour |
| Errors | Errors, and answers with the wrong content | Refused, or not arrived |
| Saturation | The scarcest resource, next to its limit | Sent, next to the provider's limit |

A check of the result starts from what was due. It can tell "nothing was due" from "nobody could look". Here, people were promised a pickup code within an hour, so it rings while there's still time to help:

```python
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum


class State(Enum):
    QUIET = "quiet"
    RING = "ring"
    UNKNOWN = "unknown"  # nobody can see anything, so this has an alarm of its own


@dataclass(frozen=True)
class Check:
    state: State
    missing: list[str]  # parcel numbers only, and no names


def check_codes(
    shelf: dict[str, datetime],  # when each parcel came. The shelf, and not the sender's list
    delivered: set[str],  # from the provider's delivery reports
    reports_read_at: datetime,
    now: datetime,
) -> Check:
    """Find the parcels without a code, while 20 of the 60 minutes are left."""
    if now - reports_read_at > timedelta(minutes=15):
        return Check(State.UNKNOWN, [])
    late = [number for number, came in shelf.items() if now - came >= timedelta(minutes=40)]
    missing = sorted(set(late) - delivered)
    return Check(State.RING if missing else State.QUIET, missing)
```

When a single case may fail, such as a wrong phone number, ring from the number that the design names. Put the rest on a ticket.

**An alarm on a goal,** such as 99.9% in 30 days, needs many cases. The goal allows some failures, and it rings when they get used up too fast. The burn rate says how fast: at 1, they last exactly for the 30 days. Two windows have to agree: the long one shows that it matters, and the short one that it's still going on. Starting points for 99.9% in 30 days:

| Used up | Long window | Short window | Burn rate | What happens |
| --- | --- | --- | --- | --- |
| 2% | 1 hour | 5 minutes | 14.4 | Rings |
| 5% | 6 hours | 30 minutes | 6 | Rings |
| 10% | 3 days | 6 hours | 1 | Opens a ticket |

With few cases, these numbers don't work. At 10 orders in five minutes and a goal of 99%, a single failure is a burn rate of 10. Count failures instead, and ask for a least number of cases. The numbers here are only examples:

```python
def rings(failed_in_hour: int, failed_lately: int, all_lately: int) -> bool:
    """Enough failures to matter, and still going on. "Lately" is the last 15 minutes."""
    if all_lately < 20:
        return False  # too few to judge, so the check from outside covers these hours
    return failed_in_hour >= 10 and failed_lately / all_lately >= 0.05
```

**Every alarm that can ring has a record:**

| Field | Example |
| --- | --- |
| Name | Pickup codes don't arrive |
| Why it exists | Codes were missing for five hours, and a customer told us |
| Condition | No delivery report for 30 minutes, while at least 10 codes were due. Looked at every 5 minutes |
| Hours | From 7 to 20. At night it opens a ticket, and rings at 7 if it's still true |
| Who gets it | The person who answers for the software. After 10 minutes without an answer, the second one. Names and numbers stand in the private folder |
| First steps | 1. Look at the provider's console. 2. See whether codes still arrive by e-mail. 3. Tell the counter. 4. Start the project manager |
| Goes together with | The alarm about fewer pickups, and the provider's notices |
| Stops when | Reports have come in again for 15 minutes. Customers without a code are still owed one |
| Looked at again | Once a quarter |

The message itself says what people can't do, since when, where to look, and why it can't wait. A first step that changes the live system needs the owner's yes, or a line in `special_instructions/live_system.md`.

## Rules
The architect works by the same rules in the same words.

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **Watch the end of what a person wants, and not the last step that you own.** | "Sent" and "accepted" are your side of it. What counts happens at the provider and at the customer | The log says "all sent" on a day on which nothing arrived |
| 2. **Start from what was due, and not from what was tried.** | A case that the sender never got leaves no trace at the sender | A check that compares the sender's list with its results stays quiet about it |
| 3. **No reading means unknown, and never fine.** It has an alarm of its own. | "No errors" can mean no errors, no traffic, or a feed that has stopped. A reading that is too old counts as none | The chart keeps its last value, and looks calm |
| 4. **Alert on the symptom that users feel, not only on the health of each component.** | You only watch the causes that you thought of | Every part is green, and nobody can order. Or one failure rings ten times, once for each cause |
| 5. **Ring only when a person can do something, it has to be now, and no script could do it.** Everything else is a ticket or a line in the log. | A person can react with real urgency only a few times a day | The real one gets clicked away with the rest |
| 6. **Every alarm has one person, and a second one after them.** | "The team will see it" means that nobody does. An agent looks only while its session is open, and taking an alarm takes the right to act | It waits in a mailbox that everybody shares |
| 7. **An alarm never travels through what it watches.** | It fails together with that part | The mail server is down, and the alarm about it is a mail |
| 8. **Look at a rare or costly result case by case.** A rate needs enough cases. | One failed order in a quiet hour is 100%. One code that was given out twice is lost in a thousand good ones | It rings for nothing at night, and stays quiet about the bad one |
| 9. **What people noticed first, the alarms missed.** | The alarms can't show you what they didn't see | You only count false alarms, and switch off the ones that would have helped |

## Steps
Plan
1. Write down the person's path, step by step, until they have what they came for. Put the promise above it.
2. Ask at each step: "If this went wrong, how would we know before a customer tells us?" Write down for each check where the reading comes from, how old it may be, and what it can't see.
3. Choose the weakest form that works. A line in the log tells nobody. A ticket waits until somebody starts a session. Only a **page** rings somebody's phone at once.
4. Take "too late" and the hours from the design. If they're missing, ask the architect. Then count back: when the code has to be there by 10:00, and switching to e-mail takes 20 minutes, an alarm at 9:45 is too late.
5. Write down what the alarm needs to get through. None of it may belong to what it watches.

Build

6. Keep each provider's answer, with the number that joins it to the order.
7. Save the time at which each reading was taken, and show its age next to it.
8. Set up a test customer for the watching alone. It takes no real stock, sends nothing to real people, and stays out of every report. Let it take the risky step, and check the content too, such as the date in the confirmation. It rings after three failures in a row, and not after one.
9. Let a script take a first step that is always the same, such as running an import once more. It rings when that didn't help. When the step changes the live system, a line in `live_system.md` has to allow it. When the alarm should start an agent as well, open `cache/running/agents_outside_a_session.md`.
10. Log each release with its time, next to the readings. It helps whoever has to find out why.

Hand over

11. Give the design engineer the record of each alarm, for "Running It" in `src_architecture.md`. Give the project manager the date of the next look. Say what nobody can see.

Every quarter

12. List each time that it rang, and each incident, also those that people reported first.
13. Work out both numbers. **Precision** is the share of rings that led to something: 4 of 10 is 40%. **Recall** is the share of incidents that an alarm found first: 3 of 4 is 75%. Look at how long it took to ring, and how long it went on after the end (detection time and reset time).
14. Remove noise where it starts, such as a test password that ran out, before you loosen a limit. Give each miss a check. Fewer alarms are no gain when more gets missed.

## Tests that prove it
```python
def test_a_parcel_that_the_sender_never_saw_rings() -> None:
    now = datetime(2027, 3, 1, 15, 0)
    earlier = now - timedelta(minutes=45)
    shelf = {"P-1": earlier, "P-2": earlier, "P-3": now}
    assert check_codes(shelf, {"P-1"}, now, now) == Check(State.RING, ["P-2"])


def test_nothing_due_is_quiet_and_a_stopped_feed_is_not() -> None:
    now = datetime(2027, 3, 1, 15, 0)
    assert check_codes({}, set(), now, now).state is State.QUIET
    assert check_codes({}, set(), now - timedelta(hours=1), now).state is State.UNKNOWN
```

In the test place:
- Stop the provider's reports. It rings within the time that the record allows.
- Let the provider refuse or time out, while the job itself reports "done". It rings.
- Repair it, and break it again. It rings again.
- Switch off the part that it watches. The alarm still gets through.
- Stop the check itself. "Unknown" rings.
- Let nobody answer. The second person gets it.

Then send one test alarm the real way, to the real phone, at a time that this person has agreed to. The test place can't show this, because its alarms go somewhere else.

## What a break looks like
| What you find | What is wrong |
| --- | --- |
| A query that starts from the provider's answers | It can't see what was never sent |
| A heartbeat that says "the job ran" | It ran, and nothing arrived |
| A chart with a last value and no time | It looks calm after the feed has stopped |
| `failed / total > 0.05`, without a least number of cases | One failed order at night is 100% |
| Only the supplier's status page is watched | What the supplier doesn't notice, nobody sees |
| Alarms that go to a mailing list | Nobody has them, and they turn into noise |
| A limit that nobody can explain | It has no record, so nobody knows what to do when it rings |

## When to push back
- **The design doesn't say what the person has in the end, or how late is too late.** Show an outage in which every check stays green.
- **The design doesn't say who gets the alarm, or who is next.** Ask what happens when nobody answers. The owner decides that.
- **The design wants a phone to ring at night, and nobody could do anything before the morning.** Say what that person would do. Offer a notice to users, and a page in the morning.
- **The design promises something that only the supplier can see.** Show which report is missing. The architect asks for it in the contract, or changes the promise.
- **The design asks for a rate, and there are 20 cases a day.** One failure is 5%. Offer a test customer, and a look at each failed case.

## Watch for
- Several alarms for one failure. Put them together, so that it rings once. The group is only a guess, so split it when two causes show up.
- An alarm that rings isn't an incident yet. Whoever gets it looks whether people are hit.
- An alarm that stops isn't a repair. Whoever got nothing is still owed something.
- Two charts that read the same feed. They share its blind spot. Compare readings that can disagree.
- A day with nothing due. It can be an import that has failed. Check that list against something outside it.
- People who were turned away at the door. A count of accepted orders doesn't hold them.
- A planned restart. Silence the check for that time, and for no longer.
- The first report. It shows that it was broken by then, and not since when.
- A ticket that an alarm opens in a public repository. Everybody can read it. It holds no customer, and nothing that somebody could use against the service.

## Done when
- Each promise has a check from outside and a check of the result.
- You've seen each alarm ring, stop and ring again, and the real phone has rung once.
- An old reading counts as unknown, and that rings too.
- Each alarm has a record, with first steps that the person who gets it can do.
- No name and no contact detail stands in an alarm or on a dashboard.

## Then open
- `team_onboarding/default/software_development/general/team/incident_loop.md`: when an alarm turns out to be real.
- `subjects/goals_that_can_be_checked.md`: for the number behind an alarm.
- `cache/running/sre.md`: when the ticket names SRE, an SLO or an error budget.
- `cache/failure/watching_and_changing.md`: for work that crosses several channels.
- `cache/failure/mail_that_arrives.md`: when what should arrive is a mail.
- `subjects/errors_and_logs.md`: for what belongs in the log.
- `cache/slow_or_stuck/memory_that_grows.md`: when a program keeps getting killed or restarted.
- `cache/running/open_for_the_first_time.md`: before the first go-live.
- `cache/running/recovery.md`: for the backup, which also has to be tried before somebody needs it.
- `cache/running/what_runs_out.md`: for a check on everything that has a last day, such as a certificate.
