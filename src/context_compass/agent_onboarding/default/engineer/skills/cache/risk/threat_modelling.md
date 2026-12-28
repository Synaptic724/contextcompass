# Threat modeling: coding version

Purpose
- Build a protection that holds on every route, and show with tests what is allowed, what is refused and what is still open.

Use it when
- The design entry or the ticket names a threat, a trust boundary, a protected action or a field that may not leave
- You add a route to a protected change: a webhook, a link in a message, a job, an import, a staff tool
- You send, store or log personal or sensitive data
- You change an account, a grant, a role or an access record
- You find a route in the code that the design doesn't mention

## Don't use it when
- **Nothing new crosses a boundary:** no new role, field, provider, export or log. The team's usual checks on the server, a review and a permission test are enough.
- **The agreed rule is clear and the code breaks it.** Restore the rule and add a regression test. The design stays as it is.
- **The data is made up and nothing leaves your machine.** Keep the permission checks and leave out the rest. This ends when real data, real people or an outside connection arrive.
- **The danger is an order of events,** such as two requests at once. Then you need a guard at the write, and maybe a model of the orders.

## What it looks like in code
The pieces, whatever the language:
- **A receiver** for each channel. It checks where the message came from, reads out a candidate action, and changes nothing.
- **One deciding part** that owns the protected state. Every channel calls it, and it checks on its own current record.
- **A small grant** for each link or token: one action, one thing, one version, one end.
- **A message type with named fields** for each outside service.
- **An access record** that is stored before protected data goes out.
- **Separate accounts** for code that needs different rights.

The deciding part. A parcel service puts a link in its email that may hold a parcel at the depot:

```python
from dataclasses import dataclass, replace
from datetime import datetime


@dataclass(frozen=True)
class LinkGrant:
    """What one link allows: one action, on one version of one parcel, until it expires."""

    parcel_id: str
    action: str
    address_version: int
    expires_at: datetime


@dataclass(frozen=True)
class Parcel:
    parcel_id: str
    address_version: int
    loaded: bool = False
    held: bool = False


class LinkRefused(Exception):
    """The link doesn't prove enough for this change. The caller offers the sign-in instead."""


def hold_at_depot(parcel: Parcel, grant: LinkGrant, now: datetime) -> Parcel:
    """Call this on Delivery's own current record, in the transaction that saves the result."""
    fits = (
        grant.action == "hold"
        and grant.parcel_id == parcel.parcel_id
        and grant.address_version == parcel.address_version
        and now < grant.expires_at
    )
    if not fits or parcel.loaded:
        raise LinkRefused(parcel.parcel_id)
    return replace(parcel, held=True)
```

- The grant arrives after the receiver has checked its signature. That check is not in here on purpose: it proves the origin, not the permission.
- A second use of the same link returns an equal parcel. The caller saves and announces something only when the result differs.

The message to an outside service is built from named fields, so that a new field on the order can't slip out:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    address: str
    grams: int
    contents: str


def courier_message(order: Order, delivery_ref: str) -> dict[str, str]:
    """Everything the courier gets. A new key here is a design decision."""
    return {"ref": delivery_ref, "address": order.address, "grams": str(order.grams)}
```

The access record comes first. Where the design says "no record, no access", nothing is shown if it can't be stored:

```python
from typing import Callable, Optional


def read_address(parcel_id: str, agent_id: str, open_tickets: set[tuple[str, str]],
                 write_entry: Callable[[str, str, bool], None], addresses: dict[str, str]) -> Optional[str]:
    """Return the address only for the agent's own open ticket, and only after the entry is stored."""
    allowed = (agent_id, parcel_id) in open_tickets
    write_entry(agent_id, parcel_id, allowed)  # when this raises, no address leaves the function
    return addresses[parcel_id] if allowed else None
```

- A full entry says who, which action, which record, for which task, with what result and when. The sample leaves some of that out. Refused tries get an entry too. It holds none of the protected content, and nothing that somebody could use to act.
- The facts that a decision uses come from your own records. A role, a task or a ticket number that the caller sends along is only a claim.
- Match an outside reply to exactly one open request, by the reference that you gave out. No match and several matches are both unclear, so refuse them. Never take the latest record instead.

## Rules
Rules 1 to 14 have the same words in the architect's version. When you disagree, argue about these.

1. **Say for each crossing what the receiver may rely on, and what it still has to check.**
   Why: the receiver has to know exactly which claims it can rely on. Without it, a later caller takes a claim for a checked fact.
2. **Where a message came from and what it may do are two separate checks.**
   Why: a valid signature proves the provider. It says nothing about who decided, or about this thing right now. Without it, a genuine message about an old order changes the current one.
3. **One part decides each protected change, and every channel goes through it.**
   Why: one place keeps the decision the same for everybody. Without it, the job or the staff tool skips the check that the web page has.
4. **Tie each action to the exact thing, version and person that it was issued for, and check it again at the moment of the change.**
   Why: the thing can change between the proof and the save. Without it, last week's link overwrites yesterday's decision.
5. **Opening a link changes nothing. The change needs a deliberate confirmation.**
   Why: opening something isn't a decision. Show what is about to happen, and change the state only on the confirmation. Without it, somebody who only wanted to look has changed a delivery.
6. **Give access by task and relationship, not by role alone.**
   Why: a valid member of staff can have no reason to see this record. Without it, every account in a role can read everybody's data.
7. **Send, store and log only the fields that the purpose needs.**
   Why: every copy has its own readers and its own end date, and you control neither at a provider. Encrypting the transfer doesn't change what the receiver gets. This covers metadata too: one fixed customer number on every message lets a provider connect them all. Use a reference for one delivery. Without it, the courier learns what is in the parcel, and keeps it.
8. **When the proof is missing, stale or unclear, refuse, and give people another way to finish.**
   Why: a guess acts on the wrong person's thing. A refusal without a way out stops people who are in the right. An unknown role, purpose or status is a refusal too. Without it, an unclear reply changes whichever record comes up first.
9. **A repeated message makes no second change and no second event.**
   Why: deliveries, events and jobs get retried. Save the change and its event in one commit. Without it, one cancellation triggers two follow-ups.
10. **A module boundary is not isolation. Where the design depends on isolation, give the parts separate runtime identities and separate grants.**
    Why: code in one process can reach everything that its account can reach. Without it, a job that only sends mail can rewrite orders, or the access record itself.
11. **Two layers only count as two when they can fail separately.**
    Why: two functions that trust the same unchecked value fail together. A useful second layer has another job, such as a database grant that limits who can write at all. That grant can't tell whether the deciding part was right to allow the change. Without it, one wrong value opens both layers.
12. **A claim about an outside service stays open until there is evidence for it.**
    Why: your stand-in does what you told it to do. Without it, a green build is reported as "the provider deletes the data".
13. **Every refused case has an allowed case next to it.**
    Why: code that refuses everybody passes every refusal test. Without it, the build is green and nobody can work.
14. **Keep what is planned, what is agreed and what was observed apart.**
    Why: a result counts for the revision, the data and the environment that it ran with. It says nothing about the routes that nobody called. Without it, somebody reads a plan as a result.

Two rules for the code alone:
- **Keep links, tokens and message bodies out of logs and error reports.** A reference that opens something is sensitive, even when nobody can read a name in it.
- **A refusal gives no details about the thing it refused.** Check the error text and the logs as well as the response.

## Steps

**Plan**
1. Read the design entry: what is protected, who may do it for which task, what is refused, and which claims are open.
2. Search the code for every route to the protected change or field: web, staff tool, webhook, job, import, script. List them in the plan. Say for each one where it meets the deciding part.
3. Write for each incoming message what it proves, and what you still check.
4. List the exact fields of each outgoing message, log line and error report.
5. Say which account each process runs with, and what that account may do. Call it by its job, such as "the mail job's account". Real account names never go on a ticket.
6. Write the cases for each rule: allowed, refused, stale, unclear, repeated, access record down, outside service down.
7. Take out every sentence that says what a provider does without evidence. Put it under "open", with a name.

**Build**
1. Start with the deciding part and its cases. You can build it with made-up data while the provider's answer is still open. Keep the channel switched off until that answer is there.
2. Make the check and the save one transaction, on the current record.
3. Connect the channels, one by one. A channel that needs an exception to the rule is a question for the architect.
4. Build the outgoing messages from named fields, and watch them with a local stand-in.
5. Keep the outside service out of the main path. Store the work with the change, send it from a separate process with a limited number of tries, and make waiting work visible.
6. Set the grants. Then connect with the job's own account, and try what it must not do.

**Hand over**
- Say which routes were checked, on which revision and with which data.
- Say what is still open, above all about outside services.
- Name every new field, copy, account and log destination, because the documents have to follow.
- If the ticket names ASVS requirements, report each one with its edition, such as `v5.0.0-8.2.2`, and its result. A few passing checks don't reach a level.

## Tests that prove it

The link that fits holds the parcel. The others change nothing. It uses the names from the first sample:

```python
import pytest

NOW = datetime(2030, 1, 1)
PARCEL = Parcel("P-1", address_version=2)
GRANT = LinkGrant("P-1", "hold", address_version=2, expires_at=datetime(2030, 1, 2))
WRONG = [replace(GRANT, parcel_id="P-2"), replace(GRANT, address_version=1), replace(GRANT, expires_at=NOW)]


@pytest.mark.parametrize("wrong", WRONG)
def test_only_the_link_that_fits_holds_the_parcel(wrong: LinkGrant) -> None:
    assert hold_at_depot(PARCEL, GRANT, NOW).held
    with pytest.raises(LinkRefused):
        hold_at_depot(PARCEL, wrong, NOW)
```

A marker in the sensitive field shows a leak that a list of fields would miss:

```python
def test_the_courier_never_learns_the_contents() -> None:
    order = Order(address="1 Test Street", grams=900, contents="MARKER-7F3A")
    sent = courier_message(order, "delivery-1")
    assert set(sent) == {"ref", "address", "grams"}
    assert "MARKER-7F3A" not in repr(sent)
```

Search for the same marker in what the stand-in received, with its metadata, and in the log output.

No entry, no address. The agent in this test is allowed to read, so only the missing entry can stop the address. With an agent who isn't allowed, the result would say nothing about the entry:

```python
def test_without_an_entry_no_address_goes_out() -> None:
    def full_log(agent_id: str, parcel_id: str, allowed: bool) -> None:
        raise OSError("the log is full")

    tickets, addresses = {("agent-1", "P-1")}, {"P-1": "1 Test Street"}
    with pytest.raises(OSError):
        read_address("P-1", "agent-1", tickets, full_log, addresses)
```

| What you claim | How to test it | What it leaves open |
| --- | --- | --- |
| Nobody reaches somebody else's record | Two made-up people, each with a record. Each one gets their own. The other's is refused, without details | The other routes. Repeat it for the staff tool, the job and the import |
| A role sees only what its task needs | One record, two roles. Compare the whole response, the logs and the error output | Fields that are added later. Keep it as a regression test |
| Stale or unclear proof changes nothing | Current, expired, older version, wrong thing, no match. The first one changes the thing once. The others leave it alone, with all follow-up work | What the provider can really prove |
| A provider gets only the allowed fields | A marker in each sensitive field, and a local stand-in that keeps what arrives | What the provider keeps, and who reads it there |
| No record, no access | Let the write of the record fail. The read has to fail too | Whether anybody watches the records |
| The main work survives an outage | Let the stand-in fail. The main work finishes, the waiting work is visible, and a retry makes no second change | Real load |
| A job can't change what isn't its own | Use the job's account on an isolated test database, and try the forbidden write. Then do the allowed write with the right account | The grants in the live system, until somebody looks at them there |

Don't use real people's data, live credentials or live diagnostic data in any of these.

## What a break looks like
- A webhook handler checks a signature, and then changes the state itself.
- Two modules, or a module and a script, write the same protected state.
- `if user.is_staff` stands alone in front of personal data.
- The role or the task comes from the request, and nobody compares it with a stored fact.
- A reply is matched by phone number, or goes to the latest record.
- The check is in the browser, or in one of several handlers.
- The whole record goes into a template, a queue message or a log line.
- A link changes something when it is opened.
- The proof is checked early, and the change is saved later without another look.
- The web application and all the jobs use one database account.
- The access record is written after the data went out, or its error is caught and ignored.
- An unknown role or status falls through to "allowed".
- An outside event sets a final state: "the courier says delivered" closes a claim.

## When to push back
Bring the proof to the architect, not only the doubt.

| What you found | What to bring |
| --- | --- |
| A provider can't prove what the design relies on | The passage in its documentation or contract, or a run against its test environment |
| A route that the design doesn't mention | The place in the code, and what it can change |
| The design depends on isolation that isn't there | What the running account can really do |
| A promise that nobody can check, such as "staff only" | Two readings of it, and one case where they differ |
| A refusal stops people who are in the right | That allowed case, and what they can do instead today |
| The control slows down the main path | A measurement under the expected load |
| A full threat model for a familiar change | The usual checks that already cover it |

Don't soften the rule in the code while you wait. Changing a rule, its scope or who may act is a decision for the design. Restoring an agreed rule isn't.

## Watch for
- **Tests that only call the web page.** The same action through the job or the staff tool is a different route.
- **A permission function that passes its tests.** It shows nothing about the routes that never call it.
- **An old test after the rule has changed.** It can fail for a good reason. Look up which rule it was written for before you repair the code or the test.
- **A structural check that is reported as a grant.** A rule about imports shows that the code doesn't call something. It can't show what the account could do.
- **A debugging copy.** A full message that is kept for diagnosis outlives its reason, and has readers that nobody chose.
- **"Encrypted" as an answer.** Ask who gets the content, and what they do with it.
- **A surprise that you fix quietly.** If a test shows that an assumption of the design was never true, the design has to know.

## Done when
- Every route to the protected change goes through the deciding part, and the list of routes comes from a search of the code.
- Each rule has an allowed, a refused, a stale and a repeated case.
- Outgoing messages, logs and errors were checked for what they contain, not only for what was meant.
- The accounts were tried, not assumed.
- Open claims about outside services are written down as open.

## Then open
- `subjects/security.md`: for everyday protection that needs no model
- `cache/failure/idempotency_keys.md`: when a message can arrive twice
- `cache/failure/transactional_outbox.md`: when a change and its event have to be saved together
- `subjects/rules_that_must_never_break.md`: when the danger is two requests at once or a late reply
- `cache/risk/formal_specification.md`: when there are more orders of events than a guard and tests can settle
- `cache/judging/conformance.md`: to check automatically who may call or write what
- `cache/practices/secure_development.md`: for security work around the whole build
- `cache/risk/files_from_strangers.md`: when people can send files
- `cache/language_models/text_from_outside.md`: when a language model reads what strangers write
