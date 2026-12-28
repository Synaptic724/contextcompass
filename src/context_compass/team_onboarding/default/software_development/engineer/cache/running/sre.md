# Site reliability engineering (SRE): coding version

Purpose
- Build a count that can decide between new features and repairs, keep a bad release small, and take away the work that comes back every week.

Use it when
- The design ticket says "SRE", "SLO" or "error budget".
- You build or change the count behind a target.
- The project manager asks how much of the budget is used.
- A new version goes to a few people first, and somebody has to know when to stop.
- You do the same step by hand again.

## Don't use it when

- There is no target, or nobody would hold a release because of it. Then the count decides nothing. The check from outside and the alarms are enough (`cache/running/monitoring.md`).
- There are only a few cases a week. Then one failure uses up everything. Look at each case.
- It must never happen, such as charging twice. That has no budget, and each case is an incident (`subjects/rules_that_must_never_break.md`).
- It's broken right now. `team_onboarding/default/software_development/general/team/incident_loop.md` comes first.

`cache/running/monitoring.md` has the alarms, and `subjects/goals_that_can_be_checked.md` has the count itself. This page has what SRE puts on top of them.

## What it looks like in code

**A count is written down before it's built.** Two people who count the same month have to get the same number:

| Line | Example: the confirmations of a shop |
| --- | --- |
| Name, version, first day | Confirmations, version 2, since May 3 |
| What people should get | A confirmation soon after they order |
| One case | One order. A second try, or a text message after a mail, is the same case |
| Where the cases come from | The table of orders, and not the list of sent mails. The test customer is left out |
| Good | One of the channels delivered it within 30 minutes |
| Too early | Not delivered, and under 30 minutes old. It's left out for now, and the report says how many there are |
| Bad | Delivered later, or a complete list shows that it never was |
| Unknown | Older, not delivered, and the provider's list has a gap |
| What it can't see | Whether it went into the spam folder |

**The error budget is what the target allows to fail.** With 8,000 orders in 28 days and a target of 99.5%, that's 40:

```python
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction


class Verdict(Enum):
    KEPT = "kept"
    MISSED = "missed"
    UNCLEAR = "can't tell yet"
    EMPTY = "nothing was due"  # and not 100%


@dataclass(frozen=True)
class Budget:
    allowed: int  # whole cases
    used_at_least: int
    used_at_most: int
    verdict: Verdict

    @property
    def used_up(self) -> bool:
        """Read the upper end, because an unknown case may have failed."""
        return self.used_at_most >= max(self.allowed, 1)


def budget(good: int, bad: int, unknown: int, target: str) -> Budget:
    """Judge one window. Leave out the cases for which it's too early."""
    due = good + bad + unknown
    allowed = int((1 - Fraction(target)) * due)  # cuts off, and never rounds up
    if due == 0:
        verdict = Verdict.EMPTY
    elif bad + unknown <= allowed:
        verdict = Verdict.KEPT
    elif bad > allowed:
        verdict = Verdict.MISSED
    else:
        verdict = Verdict.UNCLEAR
    return Budget(allowed, bad, bad + unknown, verdict)
```

- `budget(7_957, 34, 9, "0.995")` says that 40 may fail, and that between 34 and 43 have. Add what would settle it: when 3 of the 9 turn out good, the target is kept.
- At 40 of 40, the target is still kept, and the budget is used up. The rule that holds new features goes by the budget.
- The target is text. A target of 99.95% allows 4 failures in 8,000 orders, and with ordinary floating-point numbers it comes out as 3.

**How fast it goes** (burn rate). Divide the failed share of a window by the share that the target allows. At 1, the budget lasts exactly for the 28 days. What an hour has cost is simpler: 6 failed orders out of 40 are 15%, whatever the clock says. The known formula, burn rate times hours divided by the hours of the whole window, only works when orders come evenly through day and night.

**A few people first** (canary). About 290 orders come in on a day, and a tenth of them is 29. If all of those failed before somebody looked, they'd take 29 of the 40. So a small number stops it, and the owner agrees to it together with the release:

| What the first group shows | What happens |
| --- | --- |
| 3 failed orders. Or the check from outside fails on the new version. Or a fault comes twice that the others don't have. Or one case of what must never happen | Stop |
| None of these, and fewer than 30 orders so far | Wait. Leave the group as it is for longer, or let the test customer order there more often |
| None of these, and enough orders | The owner decides about the others |

Changing an address on a phone may be 5% of what people do. With a tenth of them on the new version, a button that always fails is 0.5% of everything, and that looks like an ordinary day. Among the phones on the new version, it's 100%.

## Rules

The project manager works by rules 1, 4, 7 and 8 in the same words, and the architect by rule 1.

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **Count what people get, and write down what the count can't see.** | You can't always see the end of the way, and a gap that isn't written down gets forgotten | "Accepted by the mail company" stays at 100% on a day on which nothing arrives |
| 2. **Start from what was due, and not from what was tried.** | A case that got lost early is in no later list | The number looks best on the worst day |
| 3. **A missing record is unknown, not good.** It stays in the count. | What loses the records can make the orders fail too | In an outage, the number of cases falls and the share goes up |
| 4. **The error budget is what the target allows to fail, in whole cases.** Never round it up. | 350 orders at 99.5% allow 1.75 failures. One fits, and two don't | Two failures get rounded into "kept" |
| 5. **Keep every snapshot.** New evidence makes a second one for the same window, with its day and its source. | Friday's decision was made with Friday's number | Nobody can tell any more why a release was held |
| 6. **A new way of counting gets a new version, and both run side by side for 28 days.** Until then, the version that can see the failure decides. | Two numbers that were counted differently can't be compared | The curve jumps, and everybody believes that it got better |
| 7. **A new version reaches a few people first when a mistake would hurt.** Compare them with the others at the same time, split by version, device and action. | Changes are where the budget goes. Yesterday was another kind of day, and a total hides a fault in one corner | "The error rate hasn't moved", and no phone can change an address |
| 8. **Count the chores, and remove the ones that grow.** A chore that an agent does is still a chore. | They grow with the orders until no time is left to make anything better. On a morning without a session, nobody does them | The second shop opens, and the work doubles on that day |
| 9. **Give a script the steps, and leave the judgment to a person.** | A script repeats a wrong decision faster than any person could | One wrong list goes out to every customer |

## Steps

Plan

1. Take the target, the count and what it can't see from the design entry. When one of them is missing, ask the architect.
2. Follow one case from the order to the end. Where could it get lost before your list begins?
3. Take a bad day that people remember, and count its failed cases by hand. That's your first test.

Build

4. Keep the raw records for longer than one window, so that a new version of the count can go over them again: when each case was due, each answer with its time, and each gap in a list from outside. Order numbers are enough. Leave out the names.
5. Save each snapshot with its time, its window, the version of the count, and the four numbers: good, bad, unknown, too early.
6. Make the count easy to split by device, channel, shop and version. The verdict is for the whole. The split shows who is hit.
7. Where a step has a real effect that nothing can hold back, such as a payment, let the test customer stop before it, or use the provider's test mode. For the rest of the way, compare the provider's own list with yours. The test customer never counts in the budget.

Take a chore away

8. It's a chore when it's done by hand, comes back, could be done by a machine, and leaves the service as it was. Starting a script by hand counts too. An hour beside the packers isn't one, because it changes what you build. What needs thought once, and then the same moves every time, is a chore from the second time on.
9. Write it down right after you did it, on the list that the project manager has named: what, how long, and what it grows with. The next conversation won't remember it.
10. Look for what is behind it. "Did my order go through?", forty times a month, is a defect of the page. Quicker answers don't repair it.
11. Otherwise, let a script do the steps. It checks the result that people will use, tries once more, and rings when that didn't help. On the live system, it does only what `special_instructions/live_system.md` allows.

Hand over

12. Give the project manager the budget as a range, how old the data is, which cases would settle it, and the split. Give the design engineer the lines of the count.

## Tests that prove it

```python
def test_the_border_does_not_depend_on_rounding() -> None:
    assert budget(7_996, 4, 0, "0.9995").verdict is Verdict.KEPT
    assert budget(7_995, 5, 0, "0.9995").verdict is Verdict.MISSED


def test_unknown_cases_hold_new_features() -> None:
    now = budget(7_957, 34, 9, "0.995")
    assert (now.allowed, now.used_at_least, now.used_at_most) == (40, 34, 43)
    assert now.verdict is Verdict.UNCLEAR and now.used_up


def test_nothing_due_is_no_success() -> None:
    assert budget(0, 0, 0, "0.995").verdict is Verdict.EMPTY
```

- Run the bad day through the count. It finds the same failed cases that you counted by hand. An old version that shows this day clean is the reason for the new one.
- Stop the provider's list for an hour. The number of cases stays the same, and the unknown ones go up.
- Let an order fail by mail twice, and arrive by text message in time. That's one good case.
- Order as the test customer. No number in the budget moves.
- Break one button in the new version, for phones only, in the test place. The first group stops.
- Give the script that took over a chore a wrong list. It tries once more, and rings.

## What a break looks like

| What you find | What is wrong |
| --- | --- |
| "Good" names an inner step, such as "worker finished", and no gap is written down | It counts the job, and not what people got |
| The number of cases falls on the day of an outage | Unknown cases are dropped, or the list begins too late |
| The last hour always looks perfect, or always terrible | Cases get judged too early |
| More good cases on a day with many second tries | It counts tries, and not orders |
| The list of what is left out grows after each incident | It leaves out what is hard to count |
| The curve jumps, and no release or failure is near | The way of counting has changed without a version |
| A burn rate of 14.4 over five minutes, with 20 orders in them | The limit comes from a huge service. Here, one or two failures ring |
| The stop for the first group reads the total | A fault in the new version disappears in it |
| Somebody starts the same script every morning | A chore, also when an agent starts it |

## When to push back

- **"Good" is an inner step.** Show a day on which every case was good, and nothing arrived.
- **The target is 100%, or simply today's figure.** Each step closer to 100% costs more, and slows every change. Show how often the last three months would have held new features. Today's figure is fine as a start, when a day for the next look stands beside it.
- **Only a handful may fail.** Show how many cases there are, and what one bad hour would use. Offer to check each case.
- **There's a share for what must never happen.** 99.9% "charged only once" allows 8 double charges in 8,000 orders.
- **Somebody wants to leave out the cases without a record.** Show that the number would then get better during an outage.
- **The hold stops your repair.** Repairs, and fixes for harm or security, never wait. Show which failed cases it ends.
- **A script is meant to decide something that takes judgment.** Offer one that collects the facts for a person.

## Watch for

- Two views that live on the same feed go blind together. Let the second one take another path.
- Overlapping windows. The failures of the last 15 minutes are already in those of the last hour, so don't add them.
- The first group and the others share a database. A bad version can pull both down, and then the comparison looks fine. Look at the total too.
- The budget gets better when a bad day drops out of the window. That proves no repair. Compare similar weeks, before and after.
- A step that is done hasn't proved itself yet. Write down what will show it, such as an alarm that finds the next real failure within minutes.
- An alarm belongs to a person, also when you do all the work on it. You collect the readings, compare the new version with the old one, and draft the record.

## Done when

- Two people get the same number from the lines of the count.
- The bad day that people remember shows up in it.
- The budget is a range in whole cases, with its time and the version of the count.
- What stops a release was settled before it began.
- A person hears it when a script that took over a chore fails.

## Then open

- `cache/running/monitoring.md` for the alarms, the test customer, and limits for few cases.
- `subjects/goals_that_can_be_checked.md` for the count itself.
- `cache/practices/release.md` for a release in steps.
- `cache/failure/load_shedding.md` when more comes in than the service can do, and `cache/failure/retries.md` when second tries make it worse.
- `subjects/when_it_breaks.md` when an alarm turns out to be real.
