# Security incident: coding version

Purpose
- Close the way in, keep what shows what happened, and open again only when the right people get in and the wrong ones don't.

Use it when
- Somebody has seen, changed or taken something that they shouldn't have, or somebody says so.
- An account is in use that should be closed, such as the one of somebody who has left.
- A protection was off for a while, and nobody knows who came through.
- A supplier reports a weakness in something that is live, and somebody may have used it.

Don't use it when
- Somebody can't get in any more because their right has ended. Then the rule works.
- The right people can't get in, and nobody has seen anything of somebody else's. That's an ordinary incident (`subjects/when_it_breaks.md`). Don't open the page to everybody to get it working again.
- Nobody could have used the weakness on the live system. Open `cache/practices/secure_development.md`, "Fix a reported weakness".

Rules
- **Take it as real until the records show otherwise.** Why: the first report can be a mistake, or the only sign that you ever get. Breaks: somebody explains it away, and the way in stays open.
- **Keep what somebody saw apart from what is suspected.** Why: the owner decides on it whom to tell. Breaks: a guess reaches customers as a fact.
- **Don't ask anybody to show it again.** Why: it would happen a second time. Take the time, the page, what they saw, and a number that leads to the case.
- **Close the way that was used, and leave open what you have checked.** Closing is a change to the live system. It needs a line in `special_instructions/live_system.md`, or the owner's yes. Why: people still need the rest. Breaks: the page is closed, and the app shows the same data.
- **Close it with a step that wipes nothing.** Switch it off, block the account, or take the right away. Don't delete, reinstall or put a backup back. When there is no such step, save first what it would wipe out. Why: what the account did has to stay readable.
- **Look whether it's really closed, also for those who are already inside.** Why: a changed setting stops new visits. An open session or a running job goes on. Breaks: the ticket says "closed at 14:05", and somebody reads on until three.
- **Nobody cleans up before the traces are saved.** Why: the step that cleans also wipes out what shows the way in. Breaks: the server is clean, and nobody will ever know what was taken.
- **Leave the originals alone, and work on a copy.** Write down for each one what it is, which hours it covers, who saved it, when, from where, and what is missing. Why: somebody has to be able to rely on it later.
- **A missing log is a gap, and not a "no".** Why: it says nothing about what happened. Breaks: "nothing was taken" goes out, and nobody knows that.
- **Names, screenshots, passwords, session codes and links that let somebody in stay out of tickets, chats and commits.** In a public repository, so does how it worked. Why: every copy is a second leak.
- **Check with test accounts and made-up data.** Why: a look at a real customer's record is one more look that nobody allowed.
- **Working again and knowing what was taken are two answers. They close separately.** Why: a repaired page doesn't take back what somebody has seen.

Steps: close it
1. Tell the owner and the project manager at once, and nobody else. What the law asks for after a leak isn't covered here. The owner has to find out, because there can be deadlines.
2. Close the way in, and look whether it's closed. Nothing below comes before this, except saving what the closing itself would wipe out.
3. Write the report down in the private folder: when it was seen, when it was reported, which page or account, what the person could see or do, and when it was closed.

Steps: keep the traces
4. Save these for the whole time that the way was open, and not only from the report on. Put them where only the people who need them can read them. When nobody has said where that is, ask the owner.

| Save | It answers |
| --- | --- |
| The access log, with the refusals | Who got in, who tried, and which records they reached |
| The changes to data, rights and settings | What was altered, and who could do what at that time |
| The versions and settings in effect, also the supplier's | Since when the way was open |
| Who was inside when you closed it | Whether somebody stayed in |

Steps: find out how far it went
5. Say from when to when it was open. Write down when something happened, and separately when somebody noted it. A check at half past nine says nothing about nine o'clock.
6. Go from the account to every record that it reached, and from each record that it could reach to everybody who read or changed it.
7. Compare what could be changed with an independent record. When something is wrong, open `cache/incidents/repair_wrong_data.md`.
8. Mark each version that ran, and each saved one that you could go back to: affected, not affected or unknown. Go back only to one that isn't affected.

Steps: open it again
9. Repair it the way `cache/practices/secure_development.md` says, and look for the same mistake in other places.
10. Run the checks below on the version and the settings that will be live.
11. Ask the owner for the yes. It names the way that opens, and the place. Then the checks run once more on the live system. Another agent can do that. It needs the test accounts and the right answers, and not the story.

Tests that prove it

| Who tries | It passes when |
| --- | --- |
| The right person, in each role that needs it | They get in, see the right record, and the log shows it |
| Somebody who never had the right | They are refused, and the log shows it |
| The account, session or link that was used | It's refused on every way to the data |
| Somebody who has left or has changed jobs | They are refused, also after a backup was put back. A backup brings old rights back |
| Somebody who works in another part | Their work goes on |

```python
from itertools import product
from typing import Callable, Mapping


def wrong_answers(ways: Mapping[str, Callable[[str], bool]], may: Mapping[str, bool]) -> list[tuple[str, str]]:
    """Try every test account on every way to the data. Return each pair that got the wrong answer."""
    return [
        (way, account)
        for (way, gets_in), (account, allowed) in product(ways.items(), may.items())
        if gets_in(account) is not allowed
    ]
```

An empty result covers only the ways on your list: the page, the app, the export, the report, the interface for others. It isn't the owner's yes.

What a break looks like

| You see | What it means |
| --- | --- |
| "Nothing was taken", and the log begins with the report | A gap was read as a "no" |
| The account is deleted or the server is new, and nothing was saved | Somebody cleaned up first. What is gone stays unknown, and the record has to say so |
| "Closed", with the settings page as proof | It was asked for. Nobody has looked whether it's in effect |
| "It works again", checked by somebody who may get in | Only one side was checked |
| The export still shows what the page refuses | One screen was repaired, and not the rule |

When to push back
- **Somebody wants to open it now.** Show which line of the checks is missing. Then the owner decides.
- **There is only one switch for everything.** Show the architect what stops with it. Ask for a way to close this part alone.
- **Nobody can say who read what.** Show the way in that leaves no entry. The next time would end with the same gap.
- **The design says when a right starts, and not when it ends.** Show the account that was still open.

Watch for
- **A fact that comes in later,** such as another version that had it too, or an earlier time. Go back to the decision that it changes.
- **The supplier's repair.** It explains the fault in their part. It doesn't show who was in your system.
- **Two agents that read the same incomplete log.** They are one witness.

Done when
- The way in is repaired or stays closed, and both sides were checked on the live version with its settings.
- The originals are saved, with the hours that they cover and what is missing.
- The private record says what is known, what isn't, and who has taken each open question.
- Nothing on the ticket or in a commit helps somebody to get in.

Then open
- `subjects/security.md`: to build the protection that was missing
- `cache/access/roles_and_rights.md`: a role, a list or an export showed too much
- `cache/access/many_customers_in_one_system.md`: one customer has seen another's data
- `cache/risk/threat_modelling.md`: nobody has looked at the other ways into this part
- `cache/storage/audit_log.md`: the log that should have shown it doesn't exist
- `cache/running/recovery.md`: a backup has to be put back
- `cache/running/requests.md`: nobody closes the accounts of people who leave
- `cache/access/keys_and_secrets.md`: a key or a password has leaked
- `cache/access/logins_and_sessions.md`: the way in was the login, a reset or a stolen session
