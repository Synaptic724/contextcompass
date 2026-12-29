# Security: coding version

Purpose
- Build every permission and protection where nobody can go around it, and prove it with tests.

Use it when
- You build something that checks who may do what, or you add a package, a service or a message from outside.
- Your change adds a route, a field, a log or a setting that touches private data or money.

Don't use it when
- Your change adds none of those. Call the check that's already there, and test your route.
- It's a local trial with made-up data, no live accounts and no outside service. Your usual tests are enough until real people or real data arrive.

What it looks like in code

```python
from typing import NamedTuple

class NotAllowedError(Exception):
    """This person may not do this to this parcel now."""

class Parcel(NamedTuple):
    recipient_id: str
    dispatcher_id: str
    address: str
    version: int

def may_redirect(parcel: Parcel, actor_id: str, seen_version: int) -> bool:
    related = actor_id in (parcel.recipient_id, parcel.dispatcher_id)
    return related and seen_version == parcel.version
```

```python
from dataclasses import dataclass
from typing import Dict

@dataclass
class Dispatch:
    """The one place that changes an address. Screens, links and jobs call it."""
    parcels: Dict[str, Parcel]

    def redirect(self, actor_id: str, parcel_id: str, seen_version: int, address: str) -> None:
        parcel = self.parcels.get(parcel_id)
        if parcel is None or not may_redirect(parcel, actor_id, seen_version):
            raise NotAllowedError(parcel_id)
        self.parcels[parcel_id] = parcel._replace(address=address, version=parcel.version + 1)
```

- The check sits where the address is saved, so a call that skips the screen still meets it.
- The tie to this parcel decides. "Is a dispatcher" isn't enough. For reading private data, check the reason for looking too.
- `actor_id` comes from the verified sign-in. A name that the caller sends is only a claim.
- A stranger, an unknown parcel and an old link all end in a refusal. A second click carries the old version, so it changes nothing.
- With a real database, save the change, its log entry and its event together or not at all.

Rules

| Rule | Why | Without it |
| --- | --- | --- |
| **One place enforces each rule, and every route goes through it.** | A caller can skip a screen. One home is also easier to review. | An export or a job shows what the screen hides. |
| **Check the action, the record and the reason, not only the role.** | A role says who somebody is, not what they may do to this record now. | Every dispatcher can open every address. |
| **Proof of who sent it isn't proof of who decided.** | A verified message proves only its sender. The person, the record and the current state need their own checks. | A real message changes the wrong parcel. |
| **Refuse when the proof is missing, old or unclear, and give the person another way to finish.** | A guess changes somebody's data. Only the protected action stops, not the rest. | An unknown role or a failed lookup ends in "yes". |
| **When every access has to be recorded, no record means no access.** | The promise is that every access can be explained later. | Data is shown, and no trace is left. |
| **A repeat changes nothing the second time.** | Clicks, messages and retries arrive twice. | Two refunds, or two messages about one change. |
| **Everything new starts with the least: no rights, no private fields, switched off.** | Nobody has to remember to turn the protection on. | A feature runs before anybody checked its settings. |
| **Send and log only what the purpose needs.** | Each message, log and error text is one more copy, with its own readers and lifetime. | A private note sits in the provider's archive. |
| **Give each running part only the rights that it needs.** | The code says what a job should do. Its rights say what it can do. | A message job can change every parcel. |
| **Everything that's added from outside has a reason and a version.** | Fit depends on the use. Warnings are about certain versions. | Nobody can say whether a warning matters to you. |
| **Put nothing secret in the code or the logs.** | A link that still works is a secret too, even when it shows no name. Keys: `cache/access/keys_and_secrets.md`. | Whoever reads the log can use it. |

Steps

**Plan**

1. List the promises that your change touches. For each, name the place that enforces it and the test that proves it.
2. List every route to that data or action: screens, staff tools, links, exports and jobs.
3. List every new field that's sent, logged, exported or shown in an error. Also list what each job's account may do, and which jobs share one. The account's real name stays off the ticket.
4. Use the login, the check and the access log that are there already. To build a login: `cache/access/logins_and_sessions.md`.
5. For each thing from outside, write down why you need it, where it comes from, its version, where it runs, which settings and fields matter, and how news about it reaches the team.

**Build**

6. Put the check where the data is saved or handed out.
7. Build messages and log entries from named fields, never from the whole record. A log entry says who did what to which record, with the result and the time. Log refusals too.
8. Ship a new feature switched off. Write down who may turn it on, how to see the setting that's in effect, and what happens to open work when it goes off again.
9. Keep debug options and sample data out of the build.

**Hand over**

10. Write on the ticket which version and settings you tested, which cases ran, what's still open, and who decides next.
11. When the design asks for a person's review, keep the feature off until it's done.

Tests that prove it

| To prove | Try | You should see |
| --- | --- | --- |
| Only the right person | Your own record, then somebody else's | The second is refused, and nothing from the record comes back |
| Only the right fields | The same record in two roles | One role gets the private field. The other finds it in no answer, error or log |
| The check sits with the save | Call the code behind the screen with a current, an old and an unclear request. Send the current one twice | One change and one event in total |
| Every route | The same cases through the staff tool, the link and the job | The same results |
| What goes out | A striking made-up word in the private field, and a stand-in that catches the message | The word is nowhere, not even in the metadata |
| An outage | Switch the stand-in off | The main work goes on, and the waiting work is visible |
| A job's rights | The job's own account tries a change that it may not make. Then the right account tries it | The database refuses the first and accepts the second |
| The access log | An allowed action, a refused one, and one while the log can't be written | Two entries, without private fields or working links. The third action is refused, if the design says so |

- Use made-up data, never a live system.
- Always test an allowed case too, or code that refuses everything passes.
- A stand-in shows what you send. It never shows what the real provider does or keeps, so the plan says who finds that out.

What a break looks like
- The button is hidden, and the request behind it still works.
- `if user.is_staff:` with nothing about the record.
- An `else`, a default or a caught error that ends in "allowed".
- A job, an export or an admin tool that goes straight to the table.
- A whole record handed to a logger, an error or a message.
- Several running parts that share one database account with all rights.
- A new package with no version limit, and no reason on the ticket.

When to push back
- The provider can't prove what the design relies on. Bring its contract or your test result.
- Two promises clash, such as "no record means no access" and "the depot keeps working when the log is down". Bring the case where both apply.
- The design relies on keeping two parts apart, and both run with the same account. Bring its real rights.
- A promise can't be checked, such as "staff only". Ask who, for which record, why, and what happens otherwise.
- A test shows that an assumption in the design was never true.
- Don't push back when the rule is clear and the code left it. Repair the code and add a test.

Watch for
- A package, a service and a deployment can each set their own value. Check the one that's in effect, where the program reads it. A setting that can change without a new build gets its own check before release.
- After the code, a package or a setting changes, old results describe the old version. Rerun the checks that depend on it. After an interruption, compare your recorded results with what's there now.
- When two systems have to agree, get proof from both. Yours can say "canceled" while the provider still lets people in. "Unknown" stays open.
- A package from a demo needs a new look.
- Another agent's review doesn't replace the person that a rule asks for.
- Two agents who change one permission rule at the same time. Each change looks right, and together they clash.
- When the design names ASVS, write the edition with the number, such as v5.0.0-8.2.2. Claim a level only when everything that applies at that level and below has passed.

Done when
- Each promise has one place that enforces it, and a test that fails when the check is taken out.
- Every route is tested with allowed, refused, old and repeated requests.
- You read the answers, errors, logs and outgoing messages, and nothing private slipped in.
- The ticket says what was tested and what's still open.

Then open
- `cache/access/roles_and_rights.md` for roles and lists
- `subjects/rules_that_must_never_break.md` when several people can act at once
- `cache/failure/idempotency_keys.md` when a request can arrive twice
- `subjects/what_happens_when_it_fails.md` when an outside service can be down or late
- `cache/practices/secure_development.md` for proof about the exact build that ships
- `cache/risk/files_from_strangers.md` for files that people send
- `cache/promises/a_customers_security_questions.md` when a customer asks what is protected
- `cache/risk/threat_modelling.md` when you find a threat that the design doesn't have
- `cache/language_models/text_from_outside.md` when a language model reads what strangers write, or its answer goes into a page or a query
