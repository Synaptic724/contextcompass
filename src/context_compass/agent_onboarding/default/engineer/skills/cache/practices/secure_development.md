# Secure development (SSDF 1.1): coding version

Purpose
- Build protections that hold on every route, start safe, and come with proof about the exact build and settings.

Use it when
- The ticket asks for proof that a protection holds in the exact build that ships, or it names SSDF.
- You add an outside component. For a new version of one that you have, `cache/practices/update_a_library.md` comes first.
- You change a setting, a default or a build instruction.
- You fix a reported weakness.

## Don't use it when

- **The piece has an ordinary access rule, and nobody asks for that proof.** Open `subjects/security.md` instead.
- **The same roles, data paths and settings still govern the change.** Run the existing checks on the new build. Write down why the other results still apply. That's enough.
- **The project already has a component for access or for logging, and it does the job.** Call it. Don't write a second one.
- **A current result already covers this build, these settings and this question.** Don't repeat the check. The exception is an independent check that a rule requires.

## What it looks like in code

The example is a parcel service. Customers open lockers that another company runs. The first sample is the module `lockers`.

**One place decides, against the current state, and logs both outcomes.**

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Protocol


@dataclass(frozen=True)
class Pickup:
    parcel_ref: str
    recipient_id: str
    locker_id: str
    open_until: datetime


class Pickups(Protocol):
    def current(self, parcel_ref: str) -> Optional[Pickup]:
        """Return the live pickup, or None once it is canceled or redirected."""


class AccessLog(Protocol):
    def record(self, actor_id: str, parcel_ref: str, action: str, outcome: str) -> None: ...


class PickupRefused(Exception):
    """The caller has no right to open this locker now."""


class PickupAccess:
    """The only place that decides who may open a locker."""

    def __init__(self, pickups: Pickups, log: AccessLog) -> None:
        self._pickups = pickups
        self._log = log

    def require(self, actor_id: str, parcel_ref: str, now: datetime) -> Pickup:
        pickup = self._pickups.current(parcel_ref)
        if pickup is None or pickup.recipient_id != actor_id or now >= pickup.open_until:
            self._log.record(actor_id, parcel_ref, "open_locker", "refused")
            raise PickupRefused(parcel_ref)
        self._log.record(actor_id, parcel_ref, "open_locker", "allowed")
        return pickup
```

Every route asks `require`: the app, the website, and whatever comes later. The caller passes a reference, not a pickup that it loaded earlier, so an old copy can't let anyone in. The log entry comes before the answer, so nobody gets in without a trace.

**The outside request has its own type.** If you pass the whole pickup, the company also gets each field that someone adds to it later.

```python
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LockerRequest:
    """All that the locker company gets. A new field needs a design change."""

    parcel_ref: str
    locker_id: str
    open_until: datetime
```

**The other system has to confirm.** Withdraw the right on your own side first. Then ask the other system. No answer means "unconfirmed", never "done".

```python
from typing import Callable, Literal


def close_at_locker_company(
    parcel_ref: str, refuse_openings: Callable[[str], bool]
) -> Literal["confirmed", "unconfirmed"]:
    """Say "confirmed" only when the company confirms that it refuses new openings."""
    try:
        confirmed = refuse_openings(parcel_ref)
    except (ConnectionError, TimeoutError):
        confirmed = False
    return "confirmed" if confirmed else "unconfirmed"
```

Save "unconfirmed" where somebody follows it up.

**It's safe without any configuration.**

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class LockerSettings:
    """A new environment starts closed. Somebody has to open it on purpose."""

    enabled: bool = False
    record_video: bool = False
    open_sites: frozenset[str] = frozenset()

    def is_open_at(self, site_id: str) -> bool:
        return self.enabled and site_id in self.open_sites
```

**A result counts for one build with one set of settings.** A digest is a fingerprint of the build's bytes. An exact match is easy to automate, so automate it.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class CheckResult:
    build_digest: str
    settings_id: str
    passed: bool

    def covers(self, build_digest: str, settings_id: str) -> bool:
        same = (self.build_digest, self.settings_id) == (build_digest, settings_id)
        return self.passed and same
```

`covers` answers one question: is there a passing result for this exact pair? It doesn't say whether it was the right check, or who may release. A result that you carry forward doesn't pass `covers`, and it shouldn't. Record it separately, with its reason.

## Rules

SSDF is NIST's Secure Software Development Framework. The numbers in parentheses are its practices and tasks. Put them on the ticket when the project keeps an SSDF map.

**Access** (PW.1.3, PW.5.1)

1. **Enforce each protection in one place, on the server.** Every route to the data goes through it.
   - Why: a rule with one home can be read, reviewed and tested once. A check in a screen protects only that screen.
   - What breaks: an export or a second screen reaches the same data without the check or the log entry.
2. **Check the right when it's used, against the current state.**
   - Why: a right can end after the button appeared.
   - What breaks: an old link still works after a cancellation.
3. **When a right ends, end it in every system that can let someone in, and have each one confirm.**
   - Why: your own record shows only your own side.
   - What breaks: the app says that the pickup is canceled, and the locker still opens.
4. **Treat what is already open as its own case.** Do what the design says about it, and confirm that it ended. When the design says nothing, ask.
   - Why: ending a right stops new access. It doesn't end what is in progress.
   - What breaks: the ticket says "closed" while a session is still running.
5. **An unknown status stays open. Never write it down as passed.**
   - Why: nobody follows up on something that is marked as passed.
   - What breaks: a timeout turns into "closed".
6. **Log each access to protected data: who, which record, which action, which outcome.** Write it to the protected access log. Leave out the content, and any link that lets someone in.
   - Why: the log has to show who did what without becoming a second copy of the data.
   - What breaks: names or working links end up in ordinary diagnostics.

**Outside services and components** (PW.4, PS.3.2)

7. **Send an outside service only the fields that the design names.**
   - Why: the design settled the least that the service needs. One more field changes that decision.
   - What breaks: someone adds a field to a record, and it leaves the system with the next request.
8. **Keep a new outside service out of the work that has to go on without it.** The design says which work that is.
   - Why: only then can the new part be switched off when something is wrong.
   - What breaks: the supplier has an outage, and ordinary work stops too.
9. **A new outside component needs a reason.** Name the need that nothing in the project meets yet. Reusing well-secured software usually beats writing it again, so the reason is often easy to give. Write a shared component of your own only when no outside one meets the need better. Then record where the component comes from, which versions you accept, where it runs, which settings and fields matter, and how the supplier's notices reach the team.
   - Why: someone has to check it for as long as it's in use, and a new use can need a new check.
   - What breaks: a package that was fine in a demo starts to serve real customers, and nobody looks at it again.
10. **Record what the build contains, not what you asked for.** Include the packages that other packages bring in, and mark each one as in the build, outside it, or unknown. A managed service isn't in the build, so record it and its settings separately.
    - Why: when a supplier reports a weakness, the team has to know where that component ran.
    - What breaks: the answer is "we don't use that", and it came in with something else.

**Settings and build** (PS.1.1, PW.6, PW.9)

11. **Every default is the safe one.** A new feature is off in a new environment. Tell the administrator who may turn it on, how to see the settings in effect, and what happens to existing items when it's off.
    - Why: the protection doesn't depend on someone remembering it.
    - What breaks: a fresh environment is open from its first minute.
12. **Look at the setting in effect, at the place where the product reads it.** A setting that can change without a rebuild is part of the release, so record it next to the build.
    - Why: the package, the service and the deployment can each set another value.
    - What breaks: the file in the repository is right, and the running service does something else.
13. **Review configuration and build instructions like code.** Use the approved build settings. Keep debug options and sample data out of what ships.
    - Why: they change what runs while the code stays the same.
    - What breaks: the reviewed code ships with a switch that nobody reviewed.
14. **Give each account, job and tool only the access that its work needs.** Keep changing, building, publishing and opening apart where the risk asks for it.
    - Why: it keeps out changes that nobody meant or allowed.
    - What breaks: the build job can also open the feature, so a change reaches users without a decision.

**Proof** (PO.4, PO.5.1, PS.2.1, PW.7, PW.8)

15. **A result belongs to the exact build and settings that were checked.**
    - Why: a new component or another setting can change the behavior, and a version label can move to another build.
    - What breaks: the green run was on the build before the last update.
16. **Carry an old result forward only with a written reason why the change can't reach it.** A good reason names the path: "The delivery list reads the local store and never calls the locker component." When you can't trace what the change reaches, check more widely or hold the release.
    - Why: repeating everything uses up the review time. Assuming everything hides the one claim that broke.
    - What breaks: the reused result is about a path that runs through the new component.
17. **Work with made-up data outside production.** Use a separate test account at the outside service.
    - Why: building and testing don't need access to real records.
    - What breaks: a test log becomes a second copy of customer data.

## Steps

### Plan

1. Take each protection from the design. Check that you can say who, which data or action, when the right starts and ends, what gets logged, and what goes outside. Ask the architect about what is missing. Don't fill it in yourself.
2. List every route to that data, and the component that already decides and logs.
3. List what the design assumes about an outside service. Split it into what you can observe yourself, and what only the supplier can show. Each one needs an owner and a check.
4. List the settings that the protection depends on, where each one is read, and which can change without a build.
5. Write the checks and the expected results before the code. Take them from the design.
6. Name the outside components that you add or change, each with its reason.
7. Say which earlier results this change reaches. If the design asks for a review by a qualified person and the ticket names nobody, tell the project manager.

### Build

1. Put the rule in its one place, and move the other routes onto it.
2. Set the safe defaults, and write the note for the administrator.
3. Check the code for the rule. Then run the joined software with made-up data against the test account. The first shows where the rule is. The second shows what happens.
4. Record the build's digest, its components and the settings that you checked. A rebuild with other inputs is a new candidate.
5. Keep failed and open results next to the ones that passed.

### When the candidate changes after a check

1. List what changed: code, an outside component, a build instruction or a setting.
2. Mark each earlier result:
   - **still applies**, with the reason
   - **check again**
   - **open**, while nobody can tell what the change reaches
3. Run the ones marked "check again" on the new build, with the settings that are meant for production.
   - A new version of an outside component: check whether the design still fits it, update the component list, and repeat each joined test that runs through it.
   - A changed setting at the supplier, with the same build: the code review and the component list still count. Repeat the joined tests that depend on the setting.
4. Leave the old results with the old build. Don't rewrite them.

### Hand over

Put on the design ticket:
- the build and the settings that were checked
- each check, with its roles, cases, environment and result
- what is still open, and who can settle it
- the assumptions that you made
- which older results still apply, and why
- new or changed outside components, with their reasons
- every route to the protected data, so that the design engineer can compare it with the design

Put sensitive findings in the protected place. The ticket gets the result and a pointer. When the context docs are updated, confirm that the outside components and the routes are right.

### Fix a reported weakness

1. Find out which builds contain it, and under which settings it matters. Use the component list of each build, not your memory. Mark each build **affected**, **not affected** or **unknown**.
2. The fix is a new build of the supported version, with its own component list and its own results. When the shared line (`main`) has the weakness too, fix it there first, and carry the fix over (`cache/practices/trunk_based.md`).
3. Test the conditions that the report names, including a setting that changes at the supplier. Repeat the checks that depend on the changed part.
4. Look for the same mistake in other places, and fix the ones that apply.
5. Say why the existing checks missed it, and add the one that would have found it. The supplier's fix explains the fault in its component. It doesn't explain the gap in your checks, or show what happened in your system.
6. Don't report it as finished because it's published. Installed, opened again and seen working are separate facts.

## Tests that prove it

Run these at the place that enforces the rule. Pick the ones that the piece touches.

| Case | It passes when |
| --- | --- |
| The allowed person, for each role that needs it | They get in, and the access is logged |
| Each role that shouldn't have it | The server refuses, and the refusal is logged |
| The right ended: canceled, moved or expired | Your side and the outside service both refuse, for the same reference |
| A replacement exists | The new one works, and the old one stays closed |
| Something is in progress when the right ends | New access is closed, and a separate record shows that the open one ended |
| Another route to the same data | It gives the same refusal and the same log entry |
| The new feature is off, or the outside service is down | Ordinary work goes on, with its own access log |
| What leaves the system | The real request or message holds only the fields in the design |
| A new environment without configuration | The feature is off |
| Two parts that ship separately | Each pair of versions that can run together during the change still works, and so does the pair meant for production |

Don't stop at the allowed case. This is the ended right, with the first sample:

```python
from datetime import datetime
from unittest.mock import Mock

import pytest
from lockers import AccessLog, PickupAccess, PickupRefused, Pickups


def test_an_ended_right_is_refused_and_logged() -> None:
    pickups, log = Mock(spec=Pickups), Mock(spec=AccessLog)
    pickups.current.return_value = None
    with pytest.raises(PickupRefused):
        PickupAccess(pickups, log).require("customer-1", "P-7", datetime(2026, 5, 4))
    log.record.assert_called_once_with("customer-1", "P-7", "open_locker", "refused")
```

A tool can guard the one place, for example by failing the build when other code reads the data directly. Write down which rule it checks and what it covers.

What each kind of proof can't show:
- **Reading the code** shows that the rule is in the right place in that revision. It doesn't show what the outside service does.
- **A passing test** covers that build, those settings and those cases. It doesn't cover the settings in production.
- **A valid signature** shows which file it is and who signed it. Verify it with an established tool. The project still decides which signers it trusts. The signature says nothing about behavior.
- **One side's record** doesn't prove a rule that spans two systems. Collect both records, with the same reference and the order of events.

## What a break looks like

| You see | It usually means | Look at |
| --- | --- | --- |
| A rule in a screen, and several routes to the same data | Nothing on the server enforces it | The shared check on the server, and a test for each route |
| An action that leaves no entry in the access log | A route goes around the shared component | Everything that reads the data without calling it |
| A green run and a signed release with the same version label | The result can belong to another build | The digest in each record, and the version and settings on the target |
| A dependency report with direct packages only | The list is incomplete | The built package, the indirect packages and the outside services |
| The test passed, and production behaves differently | Another setting is in effect there | The place where the product reads the setting |
| A check that is always skipped, or met with last week's result | Nobody checks that protection anymore | Which protection it covers, and why the process misses it |
| "Shipped to all targets" | Published was taken for installed | The installation record of each target |

## When to push back

Bring the proof, and name the rule that the design breaks or misses:
- **The rule can't live in one place.** Show the second route that the design didn't count on.
- **The design relies on something that the outside service doesn't do, or can't show.** Show the result from the test account, or the supplier's answer. The architect can change the design, narrow the use, or hold it.
- **The design says when a right starts, but not when it ends, or what happens to something already open.** Show one concrete case.
- **Ordinary work would depend on the new service.** Show the test with the service down.
- **The design sends a field that the service doesn't need.** Show the request that works without it.
- **The protection rests on a setting that can change without anyone noticing.** Show where it changes. Ask for a check and an owner.
- **The process is heavier than the question.** Show the current result for the same build, settings and scope. This doesn't work against an independent review that a rule requires.

When the code has only drifted from an agreed rule, fix the code. When the rule itself should change, say what changes, why, what it touches, who decides and what would prove it. The design changes first, and the code follows.

## Watch for

- **Tests that repeat your own mistake.** When you write the code and the tests, they share your assumption. Take the expected result from the design, not from the code.
- **A true report of the wrong run.** A test can pass with the wrong settings. Check which settings it used.
- **Agents that agree.** Another agent's reading can find a gap. It never replaces a required independent person. Agents that read the same incomplete supplier record all miss the same thing.
- **Two pieces that change the same rule.** Each can look right alone, and they can clash together. Tell the project manager, and check the combined result.
- **A severity score.** It helps with the priority. It doesn't show whether your build is affected.
- **A saved build as the way back.** When nobody knows what it contains, don't go back to it.
- **A step that asks for production, publishing or real records.** That access is given out separately. Stop and ask.

## Done when

- Every route to the protected data goes through the one check, and a test shows it for each route.
- An ended right is refused by every system that can let someone in. Where that isn't confirmed, it's on the ticket as open, with a name.
- The allowed, the refused and the ended cases ran on this build with these settings, and each left its log entry.
- A new environment starts safe, and the note for the administrator is written.
- The build's components are listed with their origin. Each new one has its reason.
- The ticket has the build, the settings, the results, the open points and the reasons for older results.
- A review that a person has to do is done, or the feature is still off.

## Then open

- `subjects/security.md` - for the protections themselves, on any piece
- `cache/risk/threat_modelling.md` - when the design entry names it, to see which threat each check answers
- `cache/contracts/which_one_fits_cross_cutting_concerns.md` - when many parts need the same access check or log entry, and it isn't clear where it belongs
- `subjects/what_happens_when_it_fails.md` - when the outside service can be slow or down
- `agent_onboarding/default/engineer/skills/testing_discipline.md` - to build the cases above into the tests
- `cache/practices/ci_cd.md` - to run the checks on each build and move the same build forward
- `cache/risk/licenses_of_free_code.md` - when the question about a component is its license
- `cache/practices/which_one_fits_secure_development_effort.md` - when the amount of process doesn't fit the risk
