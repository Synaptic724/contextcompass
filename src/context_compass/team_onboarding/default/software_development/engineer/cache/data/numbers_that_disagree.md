# Numbers that disagree: coding version

Purpose
- Find out why two places show different numbers, and repair what is wrong without bending what is right.

Use it when
- "The dashboard says 214 orders, and the list says 209."
- A report, an export or a supplier's statement doesn't match the screen.
- You are about to write a query for a number that already stands somewhere else.

Don't use it when
- Wrong data is being written right now, or people can't do what they were promised. Stop that first, with `team_onboarding/default/software_development/general/team/incident_loop.md`.
- There is only one number, and it looks wrong. That's `subjects/find_the_cause.md`.
- Both stand on one screen, and a reload makes them agree. Then one display wasn't drawn again: `subjects/structure_a_screen.md`.

What it looks like in code

Compare the cases, not the totals. Here both places count four orders, and still one is doubled and one is missing:

```python
from collections import Counter
from collections.abc import Iterable

def only_in_one(left: Iterable[str], right: Iterable[str]) -> tuple[Counter[str], Counter[str]]:
    """The cases that only the left place counts, and those that only the right place counts."""
    a, b = Counter(left), Counter(right)
    return a - b, b - a

dashboard, packing_list = ["o-1", "o-2", "o-3", "o-3"], ["o-1", "o-2", "o-3", "o-4"]
assert only_in_one(dashboard, packing_list) == (Counter({"o-3": 1}), Counter({"o-4": 1}))
```

A rate shows what the records allow, and it adds up before it divides:

```python
def late_percent(due: int, late: int, unknown: int) -> tuple[float, float]:
    """The lowest and the highest rate that the records allow."""
    if due == 0:
        raise ValueError("nothing was due, so there is no rate")
    return 100 * late / due, 100 * (late + unknown) / due

towns = {"North": (40, 8, 0), "South": (960, 24, 8)}  # due, late, unknown
totals = [sum(column) for column in zip(*towns.values())]
assert late_percent(*totals) == (3.2, 4.0)  # the average of both towns would say 11.25
```

Rules
- **Five decisions stand behind every number: who is counted, what counts as done, which clock, which source, and what happens to the unknown ones.** Two right queries differ as soon as one of the five does. Bend one until it matches, and the real difference stays and comes back.
- **Two meanings get two names.** The owner picks the words, and the architect asks. Without that, the next reader reports the same "bug" again.
- **Nobody changes the source to make a copy look right.** The copy is built from the source, so the wrong value would become the truth. Don't fix the rows of the copy by hand either. The next rebuild undoes it, and the fix can be wrong.
- **Every number shows the moment that it covers.** Without it, nobody can tell "old" from "wrong". Read the data and its moment in one transaction that shows both the same state. The time when the report was ready is later, and claims changes that aren't in it.
- **A read that failed is never zero.** "No orders" is an answer, and people act on it. Raise the error, or keep the last number with its old moment.
- **Unknown is never counted as good, and never left out.** Otherwise the number gets better when less is recorded.
- **Filter first, then count, then cut into pages.** Otherwise the total includes rows that this person may not see, or only one page.
- **Add up first, then divide.** An average of percentages gives 10 parcels the same weight as 1,000.
- **Group by the clock that the design names.** When it happened and when it was entered are two facts. The wrong one moves a Monday delivery to Tuesday. A time that was saved without its offset can't be put on a day at all.
- **A number that was sent doesn't change silently.** People acted on it. Keep what was sent, and give a correction its date.

Steps: find out why

Go in this order. Each step can end the search.

1. **The same question?** Read the five decisions out of both queries. The labels on the screen don't tell you.
2. **The same moment?** Read both again as of one moment. For a copy, compare how far it has got with the newest change in its source. An open page or a cache can be older still.
3. **The same cases?** Compare the identifiers, as above. Take one case from each side, and follow it.
4. **The source.** Look that case up in the home of the fact. When it's missing or wrong there, no rebuild helps.
5. **The copy.** What does the code that fills it do with this case? Did it stop at a missing change, count a repeat, meet a form that it doesn't know, or take a failed read for an empty one?

Steps: repair

| What you found | What to do |
| --- | --- |
| Two questions | Change no query. Take both definitions, and the cases in between, to the architect |
| Two moments | Show the moment beside each number. When the copy is further behind than was promised, that's a defect |
| The copy is wrong | Fix the code that fills it, and build it again. On the live system, that takes the owner's yes, or a line in `live_system.md` that covers it |
| The source is wrong | Make a list of the cases, and change nothing yet: `cache/incidents/repair_wrong_data.md` |
| Cases without a result | Show them as a number of their own |
| A rest that you can't explain | Say so, and list the cases. Don't round it away |

Steps: hand over
- On the ticket: the five decisions of both numbers, the cases that only one had, the reason, and what you changed. Identifiers are enough. Names stay off it.

Tests that prove it
- One set of rows with every awkward case: canceled, still open, no result, entered after midnight, received twice, a test order. Each place shows the number that the design gives it.
- The source can't be read. The screen shows an error, or the last number with its moment, and never 0.
- Somebody who may see only some orders gets a total of exactly those.
- Last month's report, built again, shows the same number, or the correction with its date.
- A regular check compares the copy with its source by identifier, and tells somebody. In a stream of work, received equals finished plus waiting plus in progress.

What a break looks like

| What you see | What is wrong |
| --- | --- |
| A condition in one query that nobody can explain | Somebody bent it until two numbers matched |
| A number that fell to zero overnight, and no error | A failed read was taken for an empty one |
| A total that grows with each new version of a report | The reader adds up reports that replace each other |
| A percentage without the number of cases | Nobody can see what was left out |

When to push back
- "Make them the same", and they answer two questions. Bring both definitions and the cases in between.
- The design wants one number from parts that share no moment. Bring how far each one reaches.
- The design counts a case as done, and nothing records that. Bring how many there are, and the range.

Watch for
- A copy that agrees with its source. That shows that the two agree, not that everything was recorded.

Done when
- You can name every case that only one of the two had, and say why.
- No query was bent, and no row was changed by hand.
- Both places show the moment that they cover.

Then open
- `cache/storage/cqrs.md` when the wrong one is a model for reading.
- `cache/data/which_one_fits_one_report_from_several_systems.md` when the wrong one is a copy that several systems feed.
- `cache/storage/event_sourcing.md` when the source is a history of events.
- `cache/incidents/repair_wrong_data.md` when the source is wrong.
- `cache/running/monitoring.md` to turn that regular check into an alarm.
- `subjects/data.md` when a copy has no source, refresh or owner.
- `cache/data/times_and_time_zones.md` when one of the two counts days by another clock.
- `cache/data/money_and_currencies.md` when they are a few cents apart.
