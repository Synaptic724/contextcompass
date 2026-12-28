# Switching something off: coding version

Purpose
- Take something out so that old cases still get an answer, and show that nothing uses it any more.

Use it when
- Your ticket says that something ends, and nothing takes its place.
- An old version, a switch or a trial has reached the day on which it goes.
- You found code that seems to do nothing, and want to delete it.

## Don't use it when
- A new form takes its place: `subjects/changing_what_exists.md`.
- It does harm now: `team_onboarding/default/software_development/general/team/incident_loop.md`.
- It never started anything for anybody, and nothing leans on it. Then delete it with its tests, in a commit of its own.

## What it looks like in code
Ask two questions, and not one: may something new start, and may something old go on? Look for the old case first, because a repeated request from before the last day isn't new.

```python
import logging
from dataclasses import dataclass, field
from datetime import date

log = logging.getLogger("gift_cards")


class SaleEnded(Exception):
    """Somebody asked for a new card after the last day."""


@dataclass
class GiftCards:
    """Sells nothing new after the last day, and still answers for every card that was sold."""

    last_day: date
    sold: dict[str, int] = field(default_factory=dict)  # request id and its cents

    def sell(self, request_id: str, cents: int, caller: str, today: date) -> int:
        log.info("sell, caller=%s", caller)  # shows who still comes
        if request_id in self.sold:
            return self.sold[request_id]
        if today > self.last_day:
            raise SaleEnded("Gift cards are no longer sold. Yours still works. Questions: ask the shop.")
        self.sold[request_id] = cents
        return cents

    def balance(self, request_id: str, caller: str) -> int:
        """Old cards get an answer on every day, so this never looks at the last one."""
        log.info("balance, caller=%s", caller)
        return self.sold[request_id]
```

Every way in goes through `sell`: the screen, the public call, the import and the job. Hiding the button stops nobody.

## Rules
The architect and the project manager work by the same rules, in the same words.

| Rule | Why | What breaks without it |
| --- | --- | --- |
| 1. **New use stops first. What is open goes on until it's settled.** | Only the old part can say what became of its cases | Somebody shows a card, and the system doesn't know it |
| 2. **An empty list today proves nothing.** Somebody can still come tomorrow with something from before. | A claim can start weeks after the sale | The refund code is gone when the first refund is asked for |
| 3. **It goes only when you can show that nobody uses it.** A date forces the question. Evidence answers it. | Others lean on a table or a job without telling you | The invoices stop the next day |
| 4. **No answer means unknown.** Settle it while the one who knows can still be asked. | Once the account is closed, nobody can ask | Money goes out twice, or never |
| 5. **What can't come back goes last.** First the code and the jobs, then the data, then the accounts and the contracts. | The release before has to run on today's data | There is no way back |
| 6. **Whoever is owed something has one place to ask, until the end.** | An old copy shows only what it was built to show | "Something went wrong", and nobody to call |

## Steps
Plan
1. List who uses it and what leans on it, and how you found each one.
2. List what is open, what is unknown, and what somebody can still come back for. Put the last possible day beside each.

Build
3. First release: refuse new use, go on answering for old cases, and count every call with its caller. When the check from outside does what you now refuse, change it too, or it rings somebody's phone.
4. Stop jobs where they take effect: in the database, and at the call to the outside. A setting that's read at startup doesn't stop a job that is already running.
5. Ask for the result of every unknown case, while the account still works.
6. Second release, once the evidence is there: take out the code, the jobs, the settings, the switch and the alarms. The tables go one release later, and deleting them takes a yes of its own.

Hand over
7. Say what is gone, what is still there (tables, keys, accounts, contracts), and who has each. When the owner has closed an account, try the old key. It has to be refused.

## Tests that prove it
- New use is refused through every way in, with words that say where to ask.
- A request from before the last day, sent again afterward, gets its first result.
- A card from the last day works the day after, and so does everything that can follow from it, such as a refund.
- The rest does its work with the part taken out. Run the whole suite and one night's jobs that way.

For "nobody uses it", collect more than one kind of evidence:

| Evidence | What it misses |
| --- | --- |
| A search through code, settings, templates and scripts | What is loaded by name, other repositories, installed copies |
| The schedule and the queues, read on the live system | A job that has already started |
| The count of calls, by caller | Whoever comes once a year. Say how long you counted |
| New rows in its tables | Whoever only reads |

First make a call yourself, and see it in the count. A count that has never shown anything proves nothing.

## What a break looks like
- Its tables still get new rows. A job or an old copy writes them.
- Calls to the old address go on after the last day.
- The supplier sends another bill.

## When to push back
- Something is owed, and the design has no way to settle it. Bring the list of cases.
- The count shows somebody who isn't in the design. Bring the caller, the last call, and how often.
- Another part leans on it. Bring the test that fails without it.
- The account ends before the last case can come. Bring the two dates.

## Watch for
- "The switch is off, so we're done." The code, the settings and the keys still go out with every release.
- A table that is dropped in the release that stops using it.

## Done when
- Old cases are settled, or somebody has taken them over and said yes.
- All four kinds of evidence show nothing, over the time that the ticket names.
- Whoever has the tables, the keys and the accounts that are left knows it, and has a day for each.

## Then open
- `cache/data/schema_evolution.md` when stored data goes.
- `cache/data/deleting_personal_data.md` when that data is about people.
- `cache/failure/idempotency_keys.md` for requests that come twice.
- `cache/practices/release.md` for the two releases.
