# Times and time zones: coding version

Purpose
- Store and compute each time as what it is, so that it's still right after the clocks change, after the rules change, and in another place.

Use it when
- "Since Sunday, everything is an hour off."
- You are about to store a time in the future, such as an appointment, or something that repeats, such as every Monday at nine.
- A birthday or a due date shows the day before.
- You are about to write `utcnow()`, `+ timedelta(hours=24)`, "in one month", or a job for 02:30.
- A government changes its clocks, or two programs show different times for one place.

## Don't use it when
- You only note when something happened. Store `datetime.now(timezone.utc)` as a moment, and you're done.
- It's a wait or a measured length. That's `cache/failure/timeouts.md`.
- It's about how a date looks in a language. That's `cache/screens/several_languages.md`.

## What it looks like in code

**Every time is one of five kinds:**

| Kind | Such as | Store | What goes wrong otherwise |
| --- | --- | --- | --- |
| **A moment** | Paid, sent, expires | UTC: `timestamptz`, or an aware `datetime` | Without a zone, the next reader takes it for their own time |
| **A time on a wall** | 10:00 on 9 March in Vancouver | The local date and time, the name of the zone, and the place. Beside them the moment in UTC, as a copy for sorting and reminders | With UTC alone, it's an hour off after new rules |
| **A day** | Birthday, due date | A date | As a midnight, it's the day before farther west |
| **A length** | 90 minutes, one month | Seconds, or a count with its unit | A month becomes 30 days |
| **A repeat** | Every Monday at nine | First local time, zone, step, last day, exceptions | A list of moments is an hour off after the clocks change |

An alarm "at 8, wherever I am" is a time on a wall that has no zone on purpose. Do that only when the design says so.

**A clock on a wall shows a given time once, twice or never.** This says which, and the design says what follows:

```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

def moments_of(wall: datetime, zone: str) -> list[datetime]:
    """The moments at which a clock in this zone shows this time: none, one or two."""
    if wall.tzinfo is not None:
        raise ValueError("a time on a wall comes without an offset")
    place = ZoneInfo(zone)
    both = {wall.replace(tzinfo=place, fold=fold).astimezone(timezone.utc) for fold in (0, 1)}
    return sorted(m for m in both if m.astimezone(place).replace(tzinfo=None) == wall)

assert moments_of(datetime(2027, 3, 28, 2, 30), "Europe/Berlin") == []
assert len(moments_of(datetime(2027, 10, 31, 2, 30), "Europe/Berlin")) == 2

mondays = [datetime(2027, 3, 22, 9) + timedelta(weeks=n) for n in range(2)]  # the step comes before the zone
assert [moments_of(m, "Europe/Berlin")[0].hour for m in mondays] == [8, 7]  # nine on the wall, both times
```

**A changed date in a series is found by the start that it had at first:**

```python
from datetime import datetime, timedelta
from typing import Optional

def series(first: datetime, weeks: int, changed: dict[datetime, Optional[datetime]]) -> list[datetime]:
    """Times on the wall. None as the new time means: this one is canceled."""
    starts = (first + timedelta(weeks=n) for n in range(weeks))
    return [new for new in (changed.get(start, start) for start in starts) if new is not None]

first, second, tuesday = datetime(2027, 3, 1, 9), datetime(2027, 3, 8, 9), datetime(2027, 3, 9, 9)
assert series(first, 2, {second: tuesday}) == [first, tuesday]
assert series(first, 2, {second: None}) == [first]
```

**A month is counted from the first date, and not from the last result:**

```python
import calendar
from datetime import date

def months_after(first: date, months: int) -> date:
    """The same day some months later, or the last day of a shorter month."""
    year, month = divmod(first.year * 12 + first.month - 1 + months, 12)
    return date(year, month + 1, min(first.day, calendar.monthrange(year, month + 1)[1]))

found = [months_after(date(2027, 1, 31), n).isoformat() for n in (1, 2, 3)]
assert found == ["2027-02-28", "2027-03-31", "2027-04-30"]
```

## Rules
- **A moment that has passed is stored in UTC. A future time that people agreed on is stored the way they said it: local time and the name of the zone.** The rules change. In 2026, British Columbia, Alberta, Manitoba and Morocco stopped changing their clocks, and the new rules for Cuba came out five days before the date. Whoever booked 10:00 still comes at 10:00.
- **A zone is a name such as `America/Vancouver`, and never an offset or an abbreviation.** An offset holds for one moment only, and CST is used in China and in America. `timestamptz` doesn't keep the zone, so it needs a column of its own. Keep the place too, because a region can leave its zone. A browser gives you the name with `Intl.DateTimeFormat().resolvedOptions().timeZone`. Let people correct it.
- **Days and months are added on the wall, and hours in UTC.** In Python, adding to a value with a zone always moves the time on the wall: noon plus 24 hours is noon, also on a day with 23 hours. Subtracting two values with the same zone makes the same mistake. Turn both into UTC first.
- **Compare and sort moments, and never their text.** Text sorts right only when all values have the same zone, the same ending (`Z` or `+00:00`) and the same number of digits. In the hour that comes twice, Python calls two moments with the same zone equal.
- **A day is never converted.** It has no time and no zone.
- **A day ends where the next one starts.** Never add 24 hours, because a day can have 23, 23.5 or 25. A start is `datetime.combine(day, time(), ZoneInfo(zone)).astimezone(timezone.utc)`, in the zone that the design names. It also copes with a day that has no midnight. "Until 31 March" ends with the start of 1 April.
- **Only one side turns a wall time into a moment: the program or the database.** When 02:30 comes twice, Python, JavaScript and calendar files take the first one, and PostgreSQL takes the second. When it doesn't exist, all of them move it to 03:30 and say nothing. So check it while the person is still there, and let them choose. When nobody is there, take what calendar files take, and say so on the ticket.
- **An exception belongs to the start that the occurrence had at first,** also after it was moved. Otherwise the next computation brings the old one back. For "this one and all after it", end the old series, and start a new one. A date that something points at, such as an order, gets a row of its own, and nothing computes it again.
- **A daily job stays out of the hours from eleven at night to four, or runs in UTC.** In the night of the change, some schedulers skip it, and others run it late. In Cairo, Beirut and Santiago, it's the hour before midnight that comes twice. Set the zone in the scheduler's own field. Without it, you get UTC or the zone of its machine.
- **A time is not a version number.** `Date` in JavaScript drops the microseconds, so `WHERE updated_at = ...` finds nothing. MySQL keeps whole seconds unless told otherwise, and rounds, so a time can lie in the future. Count versions instead.

What each one makes of a time without a zone:

| Where | It means |
| --- | --- |
| Python | The computer's own time, in `astimezone()` and `timestamp()`. `==` with an aware value is just false |
| PostgreSQL | The zone of the session, for `timestamptz`. A `timestamp` column drops an offset without a word |
| A browser | `"2027-03-01"` is midnight UTC, so New York shows 28 February. `"2027-03-01T00:00"` is local time |

## Steps: store a time
1. Look in the design entry for the kind of each time that your piece touches. When it isn't there, ask the architect. Whether an appointment follows the wall or the moment isn't yours to guess.
2. Name the column after its kind, such as `starts_at_local`, `starts_at_utc` or `due_on`.
3. When you hand over, tell the design engineer which programs have rules of their own, and the check in step 3 below. It belongs in "Running It".

## Steps: when a government changes its clocks
1. **Bring the new rules into every copy.** Each program has its own, and two on one machine can disagree:

| Who | Where the rules are | New ones come with |
| --- | --- | --- |
| Linux, and Python on it | The system's package `tzdata` | A system update. An image keeps the rules from the day it was built |
| Python on Windows | The package `tzdata` from PyPI. Without it, `ZoneInfo` raises an error | A new version of it |
| PostgreSQL | Its own copy, or the system's | A minor release, or a system update |
| MySQL | Tables that somebody has filled | Filling them again |
| Node.js, most browsers | Inside the program. Safari takes the system's | A new version. For Safari, an update of the system |

2. Restart. A running process keeps the old rules.
3. Ask each program for a date after the change. As of December 2026, 12:00 UTC on 1 December 2026 is 08:00 in `America/Havana`. With old rules, it says 07:00.
4. Compute the UTC copies again, and list the ones that change. The database doesn't do it for you, not even for a stored generated column. On the live system, that list needs the owner's yes. Think of reminders and calendar files that have gone out already.
5. When the region got a new zone name, change it for the people who live there, and keep the exceptions of each series. Windows made three new names in 2026.

## Tests that prove it
- The hour that doesn't exist and the one that comes twice, as above. Send the second one through the program and through the database. Both give the same moment.
- 30 April 2027 in Cairo, which starts at 01:00.
- A birthday, saved in Tokyo and read in New York.
- 31 January plus one, two and three months. 29 February plus a year.
- 1 January 2027, which is in week 53 of 2026 by ISO weeks.
- "Every Monday at nine", for a year. Then one is moved, and the series is computed again.
- All of it on a computer in UTC, and on one in another zone. `cache/practices/update_a_library.md` shows how.

These dates follow the rules as of December 2026. When such a test fails after an update, look at the rules first.

## What a break looks like

| What you see | What is wrong |
| --- | --- |
| Exactly one hour off, since the night of the change | A fixed offset, or only UTC for a time on a wall |
| Off by four or five hours in New York | A value without a zone, read in two ways |
| The day before, and only in America | A day that was stored as midnight UTC |
| "2027-W53" on New Year's Day | `%V` with `%Y`. The year of the week is `%G` |
| `ZoneInfoNotFoundError` on one machine | No rules there, or an old name such as `US/Eastern`, which Debian 13 has moved to `tzdata-legacy` |

## When to push back
- The design says "in UTC" for an appointment. Show it: 10:00 in Vancouver in December, booked by the old rules, is 18:00 UTC. By the new ones, that's 11:00.
- "Monthly from the 31st" doesn't say what happens in February. Calendar rules leave the month out. PostgreSQL and Stripe take its last day.

## Watch for
- Old calls. `utcnow()` and `utcfromtimestamp()` give values without a zone. From Python 3.15 on, `strptime` refuses a day without a year. Before 3.11, `fromisoformat` can't read `Z`. A linter finds most of it, such as the `DTZ` rules in Ruff.
- `Temporal` in JavaScript has a type for each kind. As of December 2026, every large browser has it, but Safari only since that month. Older ones need a polyfill.
- `now()` in PostgreSQL is the start of the transaction. Whoever asks for "everything since 10:00" misses a row from a slow transaction, which shows up later with an earlier time.
- `AT TIME ZONE` in PostgreSQL goes both ways. It gives a zone to a value without one, and takes it from a value that has one. On the wrong type, it moves the time in the wrong direction.
- Calendar files: `UNTIL` includes its date, and stands in UTC when the start has a zone. `DTEND` isn't included, so a whole day on 8 July ends on 9 July.
- A screen that shows a time and not whose it is. Write "10:00 in Vancouver" when the reader can be somewhere else.

## Done when
- The name of each column says which kind it is.
- No call uses the computer's own zone.
- Every program that converts times has the same rules, and somebody brings the next ones.

## Then open
- `cache/incidents/repair_wrong_data.md` when wrong times are already stored.
- `cache/data/schema_evolution.md` to turn a stored moment into a time on a wall.
- `subjects/work_in_the_background.md` for the job itself.
- `cache/data/copies_that_meet_again.md` when clocks of several devices should say who was first.
