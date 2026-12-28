# Release: coding version

Purpose
- Bring a checked version to the people it is for, see that it works there, and know at every step how to get back.

Use it when
- You install or switch on something for real users.
- Somebody asks whether you can still go back.
- An old and a new copy will run side by side, or only some people get it first.
- A rollout went wrong, or nobody can say how it went.

## Don't use it when

- **Something live does harm right now.** `team_onboarding/default/software_development/general/team/incident_loop.md` and `subjects/when_it_breaks.md` come first. "When it fails live" adds only what is special about a release.
- **Nobody depends on it yet.** Install it, and look. But a test place that can write to real people, or move real money, counts as live.
- **The change hasn't landed, or its package isn't checked.** That is `cache/practices/ci_cd.md`.
- **Only for rule 4: the old copy stops before the new one starts.** Then nothing runs twice.
- **Only for automatic release: the result shows up late, the effect can't be taken back, or several parts have to move as one.** Leave that decision with a person.

## What it looks like in code

A package is the built thing that gets installed. Its digest is a fingerprint of its content. A copy is one running installation of it. A switch is a setting that opens the new behavior, such as a feature flag.

**On the release ticket,** an entry says what goes out, and what can still be undone. Example: a shop starts to offer pickup.

> **Goes out:** shop 1.4.2, the package `9f2c...` with the settings `41ab...`. The checks ran on exactly these.
> **People need together:** pickup in the checkout, the pickup time in the message, and the list at the counter.
> **Can be installed alone:** the new field for the pickup time, a day earlier. Version 1.4.1 ignores it.
> **Can be taken back together:** pickup for new orders. The field stays, because the pickup orders that exist need it.
> **Going back to 1.4.1 is safe until:** the first pickup order. Whoever looks at the release checks for it at every step.
> **Goes away with it:** the repaired search, which is in the same package.
> **Nobody has checked:** how long a message the live account accepts.

**On the server,** the switch decides for each new order, and knows exactly what was agreed:

```python
from dataclasses import dataclass
from datetime import datetime
from typing import FrozenSet, Optional


@dataclass(frozen=True)
class Trial:
    """What the owner agreed to: these shops, until this moment."""

    shops: FrozenSet[str]
    ends_at: datetime


def may_offer_pickup(shop: str, now: datetime, trial: Optional[Trial]) -> bool:
    """Decide for one new order. None means that the list can't be read."""
    if trial is None:
        return False
    return shop in trial.shops and now < trial.ends_at
```

**Right before you go back,** a check compares the older version with the data of this moment:

```python
from typing import FrozenSet, Iterable, Set

OLDER_VERSION_KNOWS: FrozenSet[str] = frozenset({"post", "courier"})


def unknown_to_the_older_version(in_use: Iterable[str]) -> Set[str]:
    """Return each way of delivery in the orders that the older version can't handle."""
    return set(in_use) - OLDER_VERSION_KNOWS


assert unknown_to_the_older_version(["post", "courier"]) == set()
assert unknown_to_the_older_version(["post", "pickup"]) == {"pickup"}
```

Ask this for each field that the new version writes, and for the waiting jobs too. An empty answer is good for this moment only.

## Rules

**1. Installed, switched on, used and working are four facts.**
- Why: each of them can be true without the next one.
- Do: list the versions and settings that are really running, in the workers and scheduled jobs too. Then follow a real request to its end: the process that did the last step, and what the recipient got.
- A settings change can start code that was installed weeks ago. Roll it out and watch it as you would a package.
- The release loop says installed, open and proven. Open is switched on. Proven is used and working.
- What breaks: the installer reports success, and an old worker goes on sending the wrong messages.

| Fact | What shows it | What doesn't |
| --- | --- | --- |
| Installed | The version that each running process reports, and the one that answers at the public address | The installer's "succeeded" |
| Switched on | What a running process offers to somebody in the group, and to somebody outside it | The settings screen |
| Used | Records that link each case to the version that handled it | A number of requests |
| Working | Somebody from the group gets the result the usual way, and a second record agrees | A test account on a desktop, when people use phones |

**2. Cut it three ways: what people need together, what can be installed alone, and what can be taken back together.**
- Why: the three are seldom the same. Too much in one release hides a bad change behind the good result of another. Too little gives people half a service, such as a pickup order that never reaches the counter.
- Do: write all three on the ticket. Count what isn't code too: a message text, a help page, the instructions for staff (`cache/screens/a_manual_that_gets_used.md`).
- A change that nobody agreed to stays out, even when it is finished and tested. If it is in the package, it stays switched off.
- What breaks: you go back because of one bad change, and a good one that people already use goes away with it.

**3. Going back is safe until an event. Name the event, and who watches for it.**
- Why: the older version has to handle what is there at that moment. The first record in the new form usually ends it. An older version can start without an error, and still misread that one record.
- Do: write "We can go back until ..." on the ticket, and look for the event at every step. From then on, the way back is a repair forward.
- An older version that already reads the new form keeps the way open for longer. See rule 6 in `cache/practices/ci_cd.md`.
- You only look while your session is open. So run the check again right before you go back, whatever the ticket says.
- What breaks: "we can always go back" was true on Tuesday, and false after Wednesday's first order.

**4. Only one copy does the work that starts by itself.**
- Why: switching the traffic moves the requests. It doesn't move scheduled jobs, queue workers and senders. Two copies on the same data both pick up the same job.
- Do: list everything that starts without a request. Give each one a switch of its own, and write down which copy has it. A new copy starts with all of them off, and takes them over together with the traffic. Let requests that are under way finish on the old copy.
- As a second protection, give each message a key: the order, the kind of message, and the time that it names. The sender keeps the keys where both copies see them, and refuses one that has gone out. That doesn't replace the first protection.
- What breaks: the nightly sender runs in both copies, and everybody gets two messages.

**5. The switch holds exactly what was agreed.**
- Why: the yes was for certain people or cases. "These eight orders" isn't "5%". A share takes whoever comes.
- Do: check a list on the server. When nobody can list the cases beforehand, agree on a number or an end, and let the switch itself keep to it. A limit that only holds while somebody watches is a hope.
- When the switch can't read its list, its counter or the clock, it keeps what was allowed before. A switch that turns something off to protect people may need the opposite. Ask which behavior has been agreed to.
- Give the same person the same answer each time. Otherwise the choice is gone when they load the page again.
- What breaks: the settings store is down for a minute, and the code falls back to everybody.

**6. Stopping, going back and putting things right are three jobs.**
- Why: closing the new path doesn't stop the work that it has already accepted. Going back doesn't recall a message, and doesn't undo a change that someone else relied on.
- Do: check each of the three by itself. See "When it fails live" below. The usual names are containment, rollback and reconciliation.
- Don't repeat a request whose result is unknown. Look for its effect first, under its original ID. While it stays unknown, a repeat is safe only when the receiver recognizes the same request, remembers it long enough, and covers everything that follows from it. That is idempotency.
- A provider's "not delivered" can be wrong. When it contradicts what the recipient has, hold the job and record both.
- What breaks: the retry gets a new ID, and the customer gets two messages.

**7. One agent acts on the live system at a time.**
- Why: two repairs at once undo each other, and can bring the fault back.
- Do: the ticket names who acts. The other one looks, says what they see, and changes nothing.
- When you take over, first read what the live system shows. Then write on the ticket that you have it. The yes doesn't come with it, so ask the owner again.
- What breaks: you go back, somebody else installs a repair, and nobody can say what is running.

**8. Automatic release is for a named class, under a written rule.**
- Why: a rule that can't see the harm goes on spreading it. It keeps advancing a bad change for as long as nobody has used the new path.
- Do: write down which changes are in the class, which checks must have passed on this package, the hours, what blocks it, what stops it, who can respond, and who gets the exceptions. The owner agrees to the rule before the first change goes out by it. The rule goes ahead only when nothing is frozen, every running version is known and fits, and the service was healthy before. When one of these is unknown, the change waits.
- Keep a change out of the class when its result shows up late, its effect can't be taken back, or several parts have to move as one.
- What breaks: silence gets read as health.

## Steps

`team_onboarding/default/software_development/general/team/release_loop.md` says whose turn it is. This is how to do yours well.

**Get ready**
1. Write the entry above. List everything that is in the package, also what nobody has mentioned.
2. Compare the test place with the live one: the limits of each account at a supplier, the clock and its time zone, the settings, the load. A test account can accept what the live one refuses. Write down each difference that stays.
3. Let the new version write something in the test place before you take it back there. Then use the older version on those records.
4. Do the risky task on the device and by the path that people use. It can work on a desktop and fail on every phone. For a web page, do it once more in a page that was open before the new version came. It still runs the old files, asks for others that may be gone, and talks to the new server.
5. Ask for the yes to go back together with the yes to install. Each one names its own action. Otherwise you ask for it while people wait.

**Go live** (only with the owner's yes for this action, or a line in `special_instructions/live_system.md` that covers it)
1. Fetch the checked package by its digest. Fetch the one that you would go back to as well.
2. Compare the live settings, the form of the stored data and the waiting jobs with what was checked. Settle each difference first.
3. Write down which requests count, how many you need, how soon each must be right, what stops the rollout at once, and until when you watch. Pick the requests by facts that are known when they come in, not by how they end.
4. Install with the new behavior off. List what is really running, and try the ordinary path.
5. Switching on is a decision of its own. Check again that nothing blocks it, and that someone can still respond.
6. Follow real requests to their end. Count each request once, however often it is retried, and keep the late and the unknown ones on the list.
7. Widen only when the result is complete and meets what you wrote down in step 3. Hold when something is missing. Stop at once when harm is confirmed, however small the sample is. Each widening takes a yes of its own.
- If a tool goes silent halfway, don't start it again. Find the operation by its ID, and look at what is running. If it was refused before it did anything, you may start it again while the approval lasts. If it did a part, first sort the targets into done, not done and unknown.

Decide how to count the results before you look at them:

| What you see | How it counts |
| --- | --- |
| The right result in time | Good |
| The right result, too late | A miss. Note the time |
| A correct refusal | Good. It leaves success untested |
| A retry that works in time | Good, and still one request. Look for doubled effects |
| An error on the screen, and the change was made anyway | A failure. The user has the wrong picture |
| A right answer from the wrong version or route | Good for the user, and a failure of the rollout |
| No result, and the record has gaps | Unknown. Hold, and look for the missing part |
| No result, and the record is complete | A failure |

**When it fails live** (whoever watches may stop it. Going back takes the yes that names it, or a line in `special_instructions/live_system.md`)
1. Close the new path, and hold the queued work that came from it. Confirm both in the running system.
2. Choose a version that can read what is there now, the waiting jobs too. If there is none, keep the path closed and repair forward. If the release was meant to fix a fault, going back brings that fault back.
3. Go back, and list what is really running. A tool can report "complete" while the last worker still runs the failed version.
4. Confirm the recovery with new real requests. Decide which ones count before you look at them.
5. Go through every request that the failed version touched. Mark it right, wrong, missing, doubled or unknown. Give each open one an owner, and keep its original ID.
6. Write a test that shows the failure, with the lost reply or the false status that led to it. Then fix the cause.
7. Trying again takes a new checked package, a new decision and a new watch.
- Note four times: when the harm stopped, when the old version was serving, when users could work again, and when the last effect was settled.

For step 2, go by what is true right now, and not by the plan. Take the first row that fits. A repair comes after the two others, because it is new code in a hurry:

| Right now | Do | Keep in mind |
| --- | --- | --- |
| The bad part has a switch | Switch it off, then repair it | Only new cases stop. What was written stays, and cases that have begun still need the new code |
| No switch, and the older version handles everything that is there | Go back, then repair | Everything else in the package goes away too. Say so when you ask for the yes |
| The older version would misread a record, send something again or bring an old fault back. The repair is small and can be tested | Repair forward, and give people another way until then | It is a new version, with checks and a yes of its own. Start from a clean copy of the commit that is live, not from the shared folder |
| None of these | Keep the path closed, hold the work, and tell the owner | A quick repair that nobody has checked isn't a way out |

**When a wrong message is out,** no way back recalls it:
1. Pause the sender. What falls due meanwhile is held, not dropped.
2. List who got it, order by order, from the log of what was sent. A total doesn't say who. The ticket gets the order numbers, not the names.
3. The correction says what was wrong, and what is right. It goes out when the owner has agreed to it. It has a key of its own, so that it goes out once.
4. Start the sender again when the repair is live, and one message has arrived right, by the way that a customer gets it.

## Tests that prove it

The tests for landing are in `cache/practices/ci_cd.md`. A release adds these:

| Case | What has to hold | What it catches |
| --- | --- | --- |
| The older version, on records and jobs that the new one wrote | It shows, changes and sends the right thing for each | A way back that only starts |
| The switch can't read its list | Everybody keeps what was allowed before | A new feature that opens for everybody when a store is down |
| Somebody outside the group, by every way in | The old behavior | A group that leaks |
| Both copies run on the same data | Each job runs once, and each message goes out once | Work without a switch of its own |
| A page that was open before the release goes on | Its files are still there under their old address. The server answers it, or refuses in words that the page can show | "It's broken until I press Ctrl+F5" |
| The longest message and the largest order, against the limits of the live account | Accepted in full | A test account that is kinder than the live one |
| The same checks with the clock and the time zone of the live system | The same times | Messages that are an hour off |

## What a break looks like

| You see | Look at | Do first |
| --- | --- | --- |
| The release looks perfect, and nobody used the new path | The flag, the route, and the real attempts | Try it with controlled input. Don't widen it yet |
| The new group and the old group are equally bad | What they share: a queue, a database, a provider | Go by the absolute limit. Hold until you know the cause |
| "Rollback complete", and odd results go on | The version and settings of each worker, and the jobs that were waiting | Move the last process over. Then go through the effects |
| The totals are right, and single customers complain | Each case by its number, through every step | Find the one that was lost and the one that was doubled |
| It works for you, and people keep calling | The device and the path that they use | Do their task on that device, at the public address. When you don't have one: `cache/screens/in_somebodys_browser.md` |

## When to push back

- **The way back doesn't work.** Show the failed run of the older version on data that the new one wrote.
- **A ticket asks for automatic release, and the result shows up too late.** Say when it becomes visible, and what can't be taken back by then.
- **The switch can't hold what was agreed.** Show who else it would reach. Ask for a group that it can hold.
- **The first group won't meet the risk.** Show how many risky cases it gets in a day. Ask for the people who use that part.

## Watch for

- Six correct refusals. They show that refusing works, and leave success untested.
- Two groups added together. One failure in 20 beside none in 20 is 5% against 0%. Added up it reads 2.5%, and the gap is gone.
- A watch that is shorter than the slowest job.
- Two groups that share one queue. A job from one group can end up with a worker of the other.
- A record that only says when you learned something. Note when it happened as well.
- A check that acts for the customer. Opening the link in their message can confirm their order. Look up where it leads instead.
- Messages that were written before you moved the switch. They still go out in the old form, or in the new one after you have closed it.

## Done when

- Every running process reports the agreed version, and each job that starts by itself runs in one copy.
- After going live, a real request was followed to its end, or the ticket says that this is still open.
- The ticket says whether going back is still safe, by the data of today.
- Every case that a failed version touched is settled, or somebody has it.
- Each switch, old version and spare copy has the condition on which it goes.

## Then open

- `cache/practices/which_one_fits_rolling_out_a_new_version.md`: when it's open who gets it first.
- `cache/practices/which_one_fits_approving_changes.md`: when nobody has settled who may say yes.
- `cache/practices/ci_cd.md`: for the package, its checks, and old and new versions that share data.
- `cache/practices/a_place_to_try_it.md`: when there is no test place, or it could reach a customer.
- `cache/practices/trunk_based.md`: when you build, test or remove a feature flag.
- `cache/data/schema_evolution.md`: when stored data changes its form.
- `cache/storage/stored_answers.md`: for what a browser keeps, and for how long.
- `cache/failure/idempotency_keys.md`: for the keys of messages and requests.
- `subjects/when_it_breaks.md`: when it has become an incident.
- `cache/incidents/repair_wrong_data.md`: when records have to be put right.
- `cache/incidents/security_incident.md`: when the fault could let somebody in. Nothing about it goes on a public ticket.
- `cache/contracts/a_package_for_others.md`: when people install it themselves.
