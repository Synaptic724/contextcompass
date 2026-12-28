# Connect to another system: coding version

Purpose
- Find out how another company's system really behaves before your code rests on it, and notice when that changes.

Use it when
- "Here's their documentation, a PDF from 2019. What's `status: 7`?"
- "They gave us a key. Do I just try it?"
- "They have no interface. We download their page every morning."
- "It's only there from Monday to Friday, eight to six."
- "They switch off the old interface on March 1. Here's the new documentation."
- A piece will call a system that nobody here has called yet

## Don't use it when
- You know how it answers, refuses and stays silent. Go on with `subjects/what_happens_when_it_fails.md`.
- They send a file, or you send one (`cache/data/files_in_and_out.md`).
- They call you. That's in `cache/failure/endpoints.md`, under "A call from an outside service".
- It belongs to your own team, and changes together with your code (`subjects/contracts_between_parts.md`).

## What it looks like in code
**First, a list on the design ticket.** It holds only what your piece rests on, and says how you know it: seen, written or assumed.

| What the code rests on | How we know it |
| --- | --- |
| `status: 4` means "delivered" | Seen on 3 March, in the test account |
| An unknown order number gets a 404 | Written, page 12 |
| `status: 7` | Nobody knows. Asked them on 3 March |
| The list holds all open orders | Assumed |

**Opening hours.** The job asks `next_call` first. Outside the hours, the work stays due until then, and the alarm counts from then:

```python
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from typing import FrozenSet
from zoneinfo import ZoneInfo


@dataclass(frozen=True)
class OpeningHours:
    """When the other system answers, on its own clock."""

    zone: ZoneInfo
    opens: time
    closes: time
    holidays: FrozenSet[date] = frozenset()

    def __post_init__(self) -> None:
        if self.opens >= self.closes:  # otherwise they'd never be open
            raise ValueError("closes has to be later on the same day. For midnight, take time.max")

    def next_call(self, now: datetime) -> datetime:
        """Right now while they're open, and otherwise the moment at which they open again."""
        there = now.astimezone(self.zone)
        if self._works_on(there.date()) and self.opens <= there.time() < self.closes:
            return now
        day = there.date() if there.time() < self.opens else there.date() + timedelta(days=1)
        while not self._works_on(day):
            day += timedelta(days=1)
        return datetime.combine(day, self.opens, tzinfo=self.zone)

    def _works_on(self, day: date) -> bool:
        return day.weekday() < 5 and day not in self.holidays
```

**A page that a program reads.** "Nothing there" has to stand on the page:

```python
import re
from typing import List


class NotThePage(Exception):
    """This isn't the page that we know, so it says nothing about orders."""


def open_orders(page: str) -> List[str]:
    found = re.findall(r'data-order="([^"]*)"', page)  # whatever stands there, also "A-17"
    if not found and "No open orders" not in page:
        raise NotThePage("no order, and no word that there are none")
    return found
```

## Rules
1. **Their document is a claim, and their system's answer is the proof.** Nothing goes live on a line that says "assumed". Why: documents get old, and nobody tests them. Breaks: the PDF says euros, and the answer has cents.
2. **What you've only seen can change without a word.** Ask them to confirm in writing what money or a promise rests on. New fields, new values, the order of fields, the length of a number and the wording of an error can change unannounced, also at careful providers. Why: they keep what they've promised, and not what you've noticed. Breaks: your code looks for "not found" in a text, and they write it better.
3. **Know whose account the key opens before the first call. The first calls only read.** A call that costs money, reaches a person or changes something there takes the owner's yes. The key itself goes into the store, and you never see it (`cache/access/keys_and_secrets.md`). Some services say in each answer whether it's live. Why: nobody can call back an order. Breaks: the first try sends out a truck.
4. **Keep one real answer of each kind:** it worked, refused, not found, too many, broken. They're what the stand-in says in the tests. Take out keys, cookies and people's data first, also from compressed answers. Never provoke "too many" or "broken" on their live system. Take those from the document, and mark them "written". Why: a stand-in made from the document only proves that you've read it. Breaks: every test is green, and the first real order fails.
5. **A value that nobody has explained is "unknown", and a question to them.** It's never the nearest known one, and never "failed". The case stays open where a person sees it, and the owner passes the question on. Why: a guess looks like a fact from then on. Breaks: `status: 7` counts as paid, and the goods leave.
6. **Ask of every list: is that all of it?** Go on until there's no token for the next page, and don't stop at a short page. Then compare how many came with how many they say there are. Why: a key with too few rights also gets a shorter list, or "not found", and no error. Breaks: 300 customers who weren't on the list get closed.
7. **The test account is another system.** What you've seen there is seen there, and nowhere else. Before the first real case, read something from the live one. Then follow that case by hand. The live one often needs an approval, and the project manager knows how long that takes. Why: limits, rights and data differ (`cache/practices/a_place_to_try_it.md`). Breaks: the first real order fails, and nobody is looking.
8. **Closed on purpose isn't an outage.** No alarm, and no try used up. Their clock counts, and their holidays. When they open again, what has piled up goes out at the pace that they allow. Why: "not now" says nothing about the question. A tax number isn't wrong because the register is closed. Breaks: every Sunday night the tries run out, and somebody's phone rings.
9. **When they have no interface, ask for an export first, or for a file by mail.** A program that reads their page comes last, and only after the owner has asked them whether it may. `robots.txt` gives no permission, and what a law says isn't covered here. A page that looks different is a failed read, and never an empty list. Why: the page is made for people, and changes whenever they like. Breaks: their new design counts as "no orders today".
10. **Name their version in every call, when they have versions.** Without it you get a default, and at some services the default moves. Log it when an answer carries the header `Deprecation` or `Sunset`. But not everybody announces a change. So **ask one question every day whose answer you know,** such as an order from last year. Breaks: you hear of the change from a customer.
11. **Check what they send like input from a stranger:** its form, its size and the time it takes. Don't follow a redirect to another address with your data in it. Why: somebody can have typed it into their system, or broken into it. Breaks: a company name from there runs as a query here.

## Steps
Plan
1. Write down what you need from them, and the owner asks: the documentation, a test account, the hours, the limits, how they announce changes, and somebody who answers. Names go into the private folder. The announcements go to a mailbox that more than one person reads.
2. Write the list. Give the trying out a time limit and a fallback ("Build: a prototype" in `cache/risk/risk_driven.md`).

Build

3. Call it, reading only. Save the answers, and correct the list.
4. Keep their words in one place (`cache/objects/adapter.md`). Save the number that they give each call, because their support finds it by that.
5. Build the daily question, with an alarm.

Hand over

6. The design engineer gets the list with what is still only written, the hours, the version and its last day.
7. The project manager gets the place where they announce changes, for the service ticket.

## Tests that prove it
```python
from datetime import timezone


def test_friday_evening_waits_for_monday() -> None:
    berlin = OpeningHours(ZoneInfo("Europe/Berlin"), time(8), time(18))
    friday = datetime(2027, 3, 5, 17, 0, tzinfo=timezone.utc)  # 18:00 in Berlin
    assert berlin.next_call(friday) == datetime(2027, 3, 8, 7, 0, tzinfo=timezone.utc)
```

- Each saved answer goes through your code, and gives the outcome that the list names.
- `status: 99` leaves the case open, and it shows up on somebody's list.
- A list that is one short ends in an error, and nobody gets closed.
- Their page with another heading is a failed read.
- Change the known answer, and the alarm of the daily question rings.

## What a break looks like
- Nobody can say when a stand-in's answer was last seen for real.
- An empty result is followed by code that ends or deletes something.
- The alarm rings every Friday at 18:01.
- A saved answer in the repository holds a key or a customer's name.

## When to push back
- **The design rests on a line that is only assumed.** Bring the line, and the day on which you asked.
- **They don't answer, or won't confirm it.** The owner decides whether to go on, and who calls them.
- **The promise doesn't fit their hours or their pace.** Show both. What people see on a Saturday is a question to the architect.

## Watch for
- A call that sounds like reading and changes something. "Fetch new orders" can hand each order out only once. Ask them.
- A success with a notice about maintenance in it. It's a failed read too.

## Done when
- Each line on the list is seen, written, or handled as unknown. None that goes live is assumed.
- The saved answers run as tests, without a key or a person in them.
- The daily question runs, and its alarm has rung once.
- When they close at night, one night has passed without an alarm and without a lost try.

## Then open
- `subjects/what_happens_when_it_fails.md`: next, for silence, repeats and time limits
- `cache/contracts/contract_first.md`, "A new provider": when their new version takes the place of the old one
- `cache/objects/adapter.md`: to keep their codes out of the rest
- `cache/failure/rate_limiting.md`: when they limit your pace
- `cache/running/monitoring.md`: for the alarm of the daily question
