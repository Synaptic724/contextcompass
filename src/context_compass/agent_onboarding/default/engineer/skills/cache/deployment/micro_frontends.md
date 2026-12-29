# Micro-frontends: coding version

Purpose
- Build a front-end part that is released and restored alone, works with older and newer versions around it, and leaves users a way on when it is missing.

Use it when
- The design entry or the design ticket gives a part of the user interface its own release.
- You change a shell, a route rule, a manifest, or the contract between a shell and a part.
- You release, restore or retire a version of such a part.
- Users report an old screen, a loading sign that never ends, or an answer that belongs to an earlier visit.

## Don't use it when

- All parts reach users in one build. Write modules, and load heavy pages on demand. You need no manifest, no loader and no start contract.
- You only want to share a control. Put it in the design system (`cache/screens/how_it_looks.md`).

Two things to leave out, while the rest still counts:

- The loader in the browser, when the part is a whole page at its own address. Pick its version at the proxy, and use plain links.
- A message bus between the parts, when a change of route already reads fresh data. It would only be one more contract to maintain.

## What it looks like in code

Four words come up everywhere:

- The **shell** is the common frame. It owns the routes, the navigation and the session.
- The **core release** holds the shell and everything that was not taken out.
- The **basic page** is a plain form for the same task in the core release. It uses the same operations on the server.
- A **manifest** is a record that maps a route to one exact version, and to the contracts that this version needs.

| | The part is a page of its own | The shell loads the part in the browser |
| --- | --- | --- |
| What picks the version | A route rule at the proxy, the server in front | The manifest |
| Start | A plain link | A call with a contract version, one place to draw in, the allowed navigation and the language |
| After a saved change | A link back to the list, which reads fresh data | One agreed callback without data. The shell opens the list, which reads fresh data |
| End | The user leaves the page | One stop call. The part stops listening, drops late answers and removes its screen |
| Way on | The proxy serves a page from the core release | The shell has its own loading screen, and a link to the basic page |

The part refuses a contract version that it doesn't know, and a second start while it runs. The address names the entry of the task. It carries no unsaved choice and nothing personal.

**Sending a change.** The request carries the record's reference, the revision that the user saw, the new choice, and a request key (an idempotency key). The server checks permission, revision and availability, and saves the change in one transaction. In the same commit it saves the key with the caller, the content and the result. The same key with other content is refused. A refused change leaves the old record as it was. A choice on the screen was free when it was read. Only the save reserves it.

**Late answers.** An answer to an old read must not reach a newer screen. Give each read a ticket, and accept only the newest one:

```python
class DeliveryView:
    shown: str = ""
    newest: object = object()

    def start_read(self) -> object:
        self.newest = object()
        return self.newest

    def finish_read(self, ticket: object, text: str) -> None:
        if ticket is self.newest:
            self.newest, self.shown = object(), text

    def stop(self) -> None:
        self.newest, self.shown = object(), ""
```

A new read, a finished read and a stop each replace the ticket. Sign-out has to stop the part, too. This protects only what is shown. It doesn't call back a change that was already sent.

**Picking a version.** Decide by what a version can do today, and check that before any of its code loads:

```python
from dataclasses import dataclass
from typing import Optional, Sequence


@dataclass(frozen=True)
class Release:
    """One version, with what it needs and what it covers."""

    name: str
    api: int
    covers: frozenset[str]
    start_contract: Optional[int] = None
    approved: bool = True
    ready: bool = True


def pick(
    promised: frozenset[str],
    parts: Sequence[Release],
    basic_page: Release,
    shell_contracts: frozenset[int],
    server_apis: frozenset[int],
) -> Optional[Release]:
    """Return the first release that can do everything the route promises."""
    if not promised:
        return None
    startable = [part for part in parts if part.start_contract in shell_contracts]
    for release in (*startable, basic_page):
        if (
            release.approved
            and release.ready
            and release.api in server_apis
            and promised <= release.covers
        ):
            return release
    return None
```

Offer the new version first, then the approved one before it, then the basic page. If nothing fits, say honestly that the task isn't available, and show how to get help. What a version covers counts as much as its contracts:

```python
home = frozenset({"home delivery"})
today = frozenset({"home delivery", "pickup point"})
old, both = frozenset({1}), frozenset({1, 2})
v2 = Release("2.4", api=1, covers=home, start_contract=1)
v3 = Release("3.0", api=2, covers=today, start_contract=2, ready=False)
old_basic = Release("basic", api=1, covers=home)
new_basic = Release("basic with pickup points", api=2, covers=today)

assert pick(home, [v3, v2], old_basic, old, old) is v2
assert pick(today, [v3, v2], old_basic, both, both) is None
assert pick(today, [v3, v2], new_basic, both, both) is new_basic
```

In the second case, version 2.4 still runs, and the server still answers it. It is no longer a way back, because the route now promises pickup points.

**Caching.** Each kind of file needs its own rule:

| What | How to serve it | Why |
| --- | --- | --- |
| The manifest or the route choice, without personal data | `no-cache`: a copy has to be validated before it is used again | The next visit gets the new choice |
| The files of a version | An address with the version in it, cacheable, never overwritten | An open page still loads its later files from there |
| Answers with personal data | `no-store`, and no service worker or browser storage keeps them | The next person at the device can't find them. The header alone doesn't do it |

**Failures.** Keep these cases apart. A reload only starts a fresh view. It never takes back what the server has saved.

| What happened | What users get | What the code does |
| --- | --- | --- |
| The part is missing, too slow or incompatible, and nothing was sent yet | "This page isn't working right now", with a link to the basic page and working help links | Stops at the load limit, and removes the half-started part. Tries the approved version before it, if that one covers today's task and time is left. Then offers the basic page, if that one works and covers the task. Ignores the discarded part if it finishes late |
| An older approved version is still cached, and its contracts and its coverage still fit | The usual task with fresh data | Lets the session finish on it, and records the version. The next visit gets the current one |
| Somebody else changed the record, or the choice is gone | "Your delivery was updated. Check it before you choose again" | Reads again, drops the invalid choice, and lets the user decide. Never picks another one for them |
| The change was sent, and then the screen crashed, was closed or timed out | "We couldn't confirm the change", where to see the current state, and whom to ask if it stays unclear | Looks up the result by the request key. Doesn't send again through the basic page |
| The server or the sign-in is down | An honest message, and another way to reach help | Stops new changes that nobody could check |

If the server promises it, the same screen may send the identical request again under the same key, for as long as the server keeps keys. The current record doesn't settle a lost reply by itself. The first change may still be on its way, or a later one may have replaced it. If the key is gone or the result can't be found, a person has to settle it before the user starts another change.

## Rules

Rules 1 to 13 have the same numbers and the same words in the design version.

1. **One part holds one whole user task, from its entry to its result.** Screens belong together when a change to one depends on the wording, the state or the timing of another. A cut through a task makes two part owners change together for one fix.
   Breaks: a new calendar needs a release of two parts, and each half passes its own tests.
2. **Each part has one lasting owner who can release it, watch it and restore it.** That is a person or an outside team that the owner of the system names. An agent can't be one, because it loses its memory. One developer for each part is not enough, because nobody covers for them. Until there is a lasting owner, the boundary stays a module inside a shared release.
   Breaks: the part is down, and nobody on duty can select the old version.
3. **A part is separate only if it can be released and restored while everything else stays as it is.** Repositories, packages and file names prove nothing. One release and one restore, followed to what browsers receive, prove it.
   Breaks: you publish a new package, and no user's page changes.
4. **The server decides who may see or change a record, and what came of a change.** It checks every request, whichever screen sent it. A hidden button protects nothing.
   Breaks: somebody calls the server directly, and gets what the menu was hiding.
5. **Each piece of state has one home.** Unsaved input lives in the part. Navigation and the session live in the shell. Records live on the server. Two homes drift apart, so a copy needs a rule for when it is read again.
   Breaks: the list still shows the old value after a saved change.
6. **Parts share small, versioned contracts, and never their insides.** A message between two parts says that something changed, and the receiver reads the new state from the server. One store for everyone's state ties all releases together.
   Breaks: you rename a field, and a part that was released last month stops working.
7. **The way on lives outside the part.** When a part is missing, slow or incompatible, users get a working page that doesn't depend on it. A fallback that loads with the part fails with the part.
   Breaks: the error page sits in the file that didn't load, and users see an empty frame.
8. **A contract between separately released parts grows before it shrinks (expand and contract).** The two sides never change at the same moment. Support the old and the new form, move everyone over, and only then remove the old form. Everyone includes open browser tabs and the version that you would roll back to.
   Breaks: an open tab still has the old shell, and can't start the new part. After a rollback, the new shell can't start the old part.
9. **A version may serve a route only if it covers everything that the route promises today.** This holds for the rollback target and for the basic page, too. An old version can run without an error and still show users something wrong.
   Breaks: the old version doesn't know pickup points, and shows such a delivery as a home delivery.
10. **A lost reply means an unknown outcome.** The change may be saved already. Ask the server what came of the first request before anything is sent again. If the server promises to recognize the request key, the same screen may send the identical request again. No other screen sends it again by itself.
    Breaks: the first request was only slow, and now there are two changes.
11. **Every script on a page can do what the page can do.** Load only approved versions from places that you manage. Never take an address or a version from user input.
    Breaks: the error report of one part sends out what another part shows.
12. **Shared controls carry no business rules.** A date field can be shared. Which dates are offered belongs to the task and to the server.
    Breaks: a new rule needs a release of every part that uses the control.
13. **A rollback changes screens, never records.** What was saved with the new version stays saved.
    Breaks: users hear that their change was undone, and it wasn't.

These are about the building itself:

14. **Publish every file of a version before anyone gets it. An address with a version in it always serves the same bytes.** An open page loads its later files from the old address.
    Breaks: the first visitors get an entry file whose other files are missing, and pages that were open fail at their next step.
15. **Keep the files of a version as long as a browser may still run it, or you may go back to it.** A page loads some of its files only when they are needed.
    Breaks: the rollback selects a version whose files are gone.
16. **A new choice of version reaches the next visit, never the code that already runs.** Nobody can take a script out of an open page. So the server keeps answering the old version, or refuses it in a way that the old version can show. The user is told to reload at a safe point, after any change that was sent is settled.
    Breaks: an old tab sends a request that the server misreads.
17. **One time limit covers all tries to load a part.** The older version gets only the time that is left, because users feel the whole wait.
    Breaks: users wait through two slow loads before they see the way on.
18. **Show "saved" only when the server has said so.** Until then, the change can still be refused or get lost.
    Breaks: users rely on a change that doesn't exist.
19. **Keep styles inside the part's own root.** A style without a scope reaches the whole page. The shell sets the baseline of the page and the tokens, once.
    Breaks: a small layout change in one part moves the buttons of another.
20. **Shell and part agree on who speaks.** For a screen reader, they are one page. On entry, the shell sets the page title and hands the focus to the part's heading. Every loading, saving or error message is announced by one of them.
    Breaks: a screen reader says everything twice, or the focus is lost when the route changes.
21. **Nothing personal leaves the part, except to the server.** Every other place has readers of its own. It stays out of addresses, messages between parts, error reports, analytics and browser storage. Metrics carry the route, the version, the kind of outcome and the time, and no more.
    Breaks: another script, or another person at the same device, can read it.

## Steps

Plan:

1. Read the design entry. Write down the whole task, who releases the part, and what users get when it fails.
2. List what is around the part: the supported shells, the server interface, the shared controls, and the version before yours. Write down which combinations have to work.
3. For a change of a contract, plan three pieces: grow, move, shrink. Say what ends each piece.
4. Name the version to go back to, and check that it covers today's task.

Build:

5. Make sure that the basic page covers a new promise before the part does.
6. Build start, stop, the ticket for reads, and the load limit. Then build the task.
7. Test the part alone. Then test it in the assembled product, with the versions from step 2.

Release:

8. Publish all files. Check the new version and the one before it against the supported shells and the server as it is now, with made-up data.
9. Give the new version a small share of new visits (a canary). One version handles a visit from start to finish. Compare the finished tasks with the old version, on the same devices and in the same time window.
10. Move the rest when the task and the basic page work and the limits hold. Stop at an access error, a lost confirmation, or repeated trouble between versions.

Restore:

11. Select the last good version first, and take the broken one off the approved fallbacks. Look at which version arrives in browsers. Walk through the task on the kind of device that failed. Build the fix after that.

Hand over:

12. Tell the design engineer where the version is picked, which versions are live, which contracts and cases each one covers, how long the old one stays, and what serves the way on.
13. Say which combinations you checked in the assembled product, and which you didn't.

## Tests that prove it

| Promise | Check |
| --- | --- |
| The part starts and stops cleanly | Unknown contract version, second start, stop during a read, stop and start again, a newer search, a double answer, sign-out. No late answer changes the screen |
| The right version is picked | The new version, the one before it, the basic page, and none. Vary the contracts and what the route promises |
| Old and new work together | New part in the old shell, old part in the new shell, and both with the server as it is now |
| A missing part leaves a way on | Remove a file, delay a load past the limit, and make the start fail. The way on appears in time, and the other routes still work |
| Open tabs survive a release | Open the page, switch the version, then go to a step that loads another file |
| A lost reply doesn't send twice | Drop the answer after the server has saved. The record changed once, and the user sees an honest message |
| Two people can't take the same thing | Send both changes at the same time to the real server, with made-up records. One wins. The other sees why, and the old record is unchanged |
| The assembled task works for everybody | Deep link, sign-in on the way, reload, Back and Forward. Keyboard only, a screen reader, a narrow phone, zoom. The basic page as well |
| The part is really separate | Release it and restore it while everything else stays. Look at the version that browsers receive |

Each check answers one question, so don't use one for another:

- A contract check shows that two versions understand each other. It doesn't show which version users get.
- A browser test shows the versions and the cases that it drove, and no others.
- A health check of the shell or of a file doesn't show that anyone finished the task.
- A green run on your machine shows nothing about the assembled release, or about permissions on the server.

## What a break looks like

| What you see | Likely cause | First repair |
| --- | --- | --- |
| A new version is out, and users still get the old one | It is a package in the host's build, or nobody changed the version choice | Follow the request from the browser to the place that picks the version |
| Errors about missing files, only in tabs that were open before the release | The old files were deleted or overwritten | Put them back, and keep them as long as such tabs are supported |
| An old result on a new screen | A late answer was accepted | One ticket for each read, and a new one at stop |
| A loading sign that never ends | There is no load limit, or the fallback sits inside the part | Give the limit and the way on to the shell |
| Errors right after a rollback | The old version needs an interface, a file or a case that is gone | Pick a version that covers today's task, or the basic page |
| A small change in one part breaks another part | Styles without a scope, or one shared framework without a fixed version | Scope the styles, and fix the version |
| One change was made twice after a crash | A screen sent it again without asking | Look up the first request by its key |

## When to push back

| The design says | You found | Your proof |
| --- | --- | --- |
| This is one part | One fix needs two parts | The recent changes that touched both |
| It is released alone | The host has to be rebuilt | One release drill, with its log |
| Go back to the old version | It doesn't cover today's task, or its files or its interface are gone | The task with the new version switched off |
| The part keeps its data to itself | Its scripts share a page with others | A script in one part that reads what another part shows |
| The shell loads it in the browser | A full page load costs users little | The load times of both ways, on a typical phone and network |
| The old version stays supported | It would show or save something wrong with the new data | One request from the old version, and what comes of it |
| These are separate releases | Most releases need both parts | The count over the last releases |

If the last row is true, say it plainly: one build with modules would do the same with less.

## Watch for

- **A shared framework in the browser.** Module Federation can allow only one version of a shared module (`singleton`). Then all parts have to run with that version, and an upgrade needs everybody again.
- **Copies or sharing.** A part that brings its own copy of the shared controls costs download. One live copy costs independence. Measure on a typical phone and network before you decide.
- **Removing an old control or contract too early.** Look for versions that are kept for a rollback, not only for the current ones. Before you remove the old form, rehearse a failure with only the new form switched on. The basic page has to work then, too.
- **Fragments and frames.** A fragment that a server joins in needs a limit on the wait and a fallback, or it holds up the whole page. A frame needs its own handling of history, title, height, focus and sign-in.
- **Scripts where they aren't needed.** Load a part only on its own route, most of all when another page shows sensitive data.
- **Counting starts too late.** Count a visit when the user enters the route, before the part loads. Otherwise a version that never loads looks perfect.
- **Two versions in one visit.** Record the version that was picked first, and also the version or the basic page that saved the visit. Otherwise the broken one gets the credit.
- **A deep link after sign-in.** Bring back only an allowed address, never whatever was in the request.

## Done when

- The part was released and restored once while everything else stayed as it was, and you saw the version in the browser.
- It works with every shell and server version on the list, and so does the version that you would go back to.
- With the part removed, users still get a working way on, in time.
- Late answers, lost replies and two people at once have a test in the assembled product.
- The task works with a keyboard, a screen reader and a narrow phone, across the border between shell and part.
- The design engineer knows the live versions, their contracts, and where the version is picked.

## Then open

- `subjects/structure_a_screen.md` for the inside of the part
- `cache/failure/idempotency_keys.md` for the request key and lost replies
- `cache/failure/timeouts.md` for the load limit
- `cache/data/schema_evolution.md` when a contract has to grow and shrink
- `cache/contracts/api_design.md` when you change the server interface
- `cache/practices/release.md` for the release of one part, and the way back
- `subjects/security.md` when the page handles sensitive data
- `agent_onboarding/default/engineer/skills/testing_discipline.md` when you decide what to test at which level
