# A place to try it: coding version

Purpose
- Build a second place that behaves like the live one, and can't reach a customer, real money or a real record.

Use it when
- "The test shop has just written to 300 real customers"
- Somebody wants to try something, and the live system is the only place for it
- You're about to copy the live data, "just to test with"
- "Wait, is this the live one or the test one?"
- Two agents test at the same time, and each one finds the other's rows

## Don't use it when
- It only calculates, and nothing leaves the program. A test on your own computer is enough (`subjects/testing.md`).
- The place is there, and the question is who gets the new version, and when (`cache/practices/release.md`).

## What it looks like in code

| Place | Good for | What it can't show |
| --- | --- | --- |
| **Your own computer,** with the real kind of database, started for the run and thrown away after it (Testcontainers and Docker Compose do that) | Building, and nearly every test | What suppliers do, load, other people |
| **One for each change,** made by the checks, and gone with the change | Several changes at once, and a look at one of them | What happens to data that is there already. It starts empty |
| **One that stays,** built like the live one | Installing, taking it back, suppliers, somebody's try | Real customers, and what only the live accounts do |

Start with the first. Add the one that stays before the first customers come. Add one for each change when changes get in each other's way.

This check runs before anything else starts, and the jobs run it too:

```python
import sqlite3
from typing import Dict, FrozenSet


class WrongPlace(Exception):
    """A part of this installation belongs to another place."""


def place_of_database(db: sqlite3.Connection) -> str:
    """Ask the database, not the settings. A copy of the live one says "live" until it has been cleaned."""
    return str(db.execute("SELECT name FROM place").fetchone()[0])


def place_of_key(key: str) -> str:
    """Some suppliers write it into the key. A key that you don't know counts as live."""
    return "test" if key.startswith("sk_test_") else "live"


def check_place(name: str, parts: Dict[str, str]) -> None:
    """Either every part is live, or none is."""
    strangers = sorted(part for part, place in parts.items() if (place == "live") != (name == "live"))
    if strangers:
        raise WrongPlace(f"this is {name}, and these belong elsewhere: {', '.join(strangers)}")


def may_write_to(person: str, agreed: FrozenSet[str] = frozenset()) -> bool:
    """Only the live settings say "everybody". Without a setting, nobody gets anything."""
    return "everybody" in agreed or person in agreed
```

## Rules

| Rule | Reason | What breaks without it |
| --- | --- | --- |
| 1. **Nothing in the place could reach a customer, even if the code tried.** In this order: it has no live key, its network has no way out except to the suppliers' test addresses, a catcher keeps every mail and shows it, and a list says who may get one. Until that holds, the place counts as live, and everything in it takes the owner's yes. | A switch in the code holds until somebody adds a new way to send. The first two hold even then. Where a supplier has one address for both, such as Stripe, only the key does | A new job brings a mail client of its own |
| 2. **What is missing stops it.** No setting falls back to a live value. | Some frameworks send real mail unless you say otherwise | One forgotten line, and the trial is real |
| 3. **The same: the package, the kind and version of each store, the jobs, the clock. Different: data, keys, accounts, addresses.** | A small difference shows up only on the live system | SQLite takes it, and PostgreSQL refuses it |
| 4. **The code asks for a setting, and not for the name of the place.** Only the check at the start and the label may ask. | A line behind "if live" runs for the first time with a customer | It was right everywhere, except where it counts |
| 5. **Everybody sees where they are:** name and version on each page, in the tab, in the subject of each mail, in the terminal and in the log. Without a name, it says "unknown place". | A page without a mark looks like the live one | Somebody empties the wrong database |
| 6. **Made-up data. Live records only with the owner's yes,** and then the place is protected like the live one. | Whoever gets into the place gets the records too | A test log holds customers' addresses |
| 7. **Throw it away, and make it again from the files.** The one that stays gets rebuilt on a fixed day. | What somebody changed by hand is written down nowhere | The test place has a column that the live one lacks |
| 8. **Each run has a store of its own,** also when several agents share a computer: its own name, and a port that the system picks. | Two runs in one database see each other's rows | A test fails only while somebody else is testing |
| 9. **Each place has an end.** Its data, its keys and its address go with it. | Nobody repairs a forgotten place. A stranger can take over an address that points to nothing | "Who is using test-3?" |

**A supplier's test account is another system,** and not a small live one. As of December 2026:

| It differs in | Example | So |
| --- | --- | --- |
| How much it takes | Stripe: 25 requests a second, and 100 live | Don't measure load there |
| What it reports | Stripe repeats a lost report for a few hours, and for up to three days live. Twilio's test credentials get no reports at all | Send yourself a late, a doubled and a missing one |
| Whom it reaches | Amazon SES: only addresses that you've confirmed, and 200 mails a day | A refused address isn't a fault |
| What it shares with the live one | Stripe's older test mode shares settings. GOV.UK Notify sends the reports for test and live keys to one address | A click or a report from a trial lands on the live system. Use separate accounts where there are any |

Look at the supplier's own page on testing before you rely on it.

## Steps
Plan
1. List everything that can leave: mail, text messages, payments, orders, files for partners, calls to customers' systems, and each job that runs by the clock. Each one gets a test account, a stand-in, or a closed door.
2. Write down each difference from the live system that will stay.

Build
3. One command makes the place from a clean commit: package, stores, made-up data and name. Another one removes it.
4. Close its network first, and then open single addresses. In Docker Compose, `internal: true` closes it, except toward the computer that it runs on. Single addresses then need a proxy that stands in both networks. A second network on the program itself opens everything. In Kubernetes it's a policy that allows no outgoing traffic. It needs a network plugin that enforces policies. Without one, it has no effect.
5. Lock the door with a sign-in or your own network. Give it a domain of its own, because cookies for a whole domain go to every address below it.
6. Made-up people get addresses at `example.com`, and US numbers from 555-0100 to 555-0199. A generator can invent an address that belongs to somebody. Make some people awkward: an apostrophe in the name, an order from last year.

Copy live records into it, after the owner's yes
1. Keep it closed: nobody signs in, and no job runs.
2. Put last night's backup in. That tries the backup too.
3. Take out what leads to a person, other people's keys, the addresses of customers' systems, and every message that waits to be sent.
4. Then change its name from "live", and open it.

What the law asks for isn't covered here. Ask the owner.

Hand over, for "Running It" (`src_architecture.md`)
- The two commands, the address, the differences that stay, and the day on which it goes. Who may get in stands in the private folder.

## Tests that prove it
```python
import pytest


def test_the_test_shop_refuses_a_live_key() -> None:
    with pytest.raises(WrongPlace, match="payment key"):
        check_place("test", {"database": "test", "payment key": place_of_key("sk_live_1")})
    assert not may_write_to("Kim")  # the setting is missing, so nobody gets mail
```

- From inside the place, try to connect to the live database, and to a mail server outside. Both are refused.
- Order something as a customer. The catcher has the mail, and the supplier's live account shows nothing new.
- Remove the place, and make it again. It has no old rows, and nobody did anything by hand.

## What a break looks like
- A customer answers a mail from the test shop. That's an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`).
- `if place == "test"` stands next to a calculation.
- The tests are green, and the place sends for real. The test runner had caught the mail, and the place runs the ordinary server.
- A "fresh" place has last week's orders. `docker compose down` keeps named volumes, unless you add `--volumes`.

## When to push back
- **A supplier has no test account, or one that can't show what the design promises.** Say what stays open, and how somebody follows the first real case.
- **"Take the live data, that's faster."** Show which columns lead to a person. The owner decides.
- **Everybody shares one place.** Show the run that failed because of another one.

## Watch for
- A mail catcher that can pass mail on. Leave that off.
- Checks that call a supplier on every change. They fail when the supplier is down. Use a stand-in there, and the test account before a release.
- A failed run whose place is gone already. Save its logs and its data first.
- A clean-up that has failed without a word. Now and then, compare what is running with the changes that are open.

## Done when
- One command makes the place, and one removes it.
- Everything that can leave was tried, and stayed inside.
- Each difference that stays is written down.

## Then open
- `cache/practices/release.md`: to compare the place with the live one, right before a version goes out.
- `working/let_somebody_try_it.md`: when somebody else tries it there.
- `cache/practices/the_same_everywhere.md`: to get the same versions in each place, and for what a container loses.
- `cache/running/recovery.md`: to rehearse the worst day in it.
- `cache/running/open_for_the_first_time.md`: when old records get moved there as a rehearsal.
- `cache/access/keys_and_secrets.md`: for where the keys of each place are kept.
- `cache/construction/tests_that_make_up_cases.md`: when a program should send thousands of requests there.
