# Micro-frontends: design version

Purpose
- Decide whether the screens of one product need separate releases, and cut them so that each part holds one whole user task and has one lasting owner.

Use it when
- A finished fix to one user task keeps waiting for an unrelated release, even though the pipeline is reliable.
- Two or more lasting teams each answer for a different user task in the same product.
- The owner names micro-frontends, module federation, or screens that are deployed separately.
- The design entry or the design ticket names micro-frontends.
- A system is said to have them, and you have to find out whether that is true.

## Don't use it when

- One small team delivers and restores everything. The same people would run more release machinery and test more combinations, and the same mistakes would still happen.
- The wait has another cause, such as failing tests, slow diagnosis or a slow pipeline. Repair that first, and measure the wait again.
- Ordinary changes touch several tasks, or need state that the tasks share. The split turns one edit into an agreement, a time with two versions, and a migration.
- The aim is a smaller download. Code splitting, which loads a file only when its page is used, does that inside one release.
- The aim is to reuse controls. A shared package or a design system does that.
- The aim is to keep scripts away from each other's data. All scripts in one page share that page, no matter who deployed them.
- The bottleneck is on the server.
- The reason is a second location, or more coding agents. Neither of them is a team that owns a release.

The plain way is one front end, divided into modules, with one release. Test each whole task in real phone browsers. Make the last good release quick to select again. That is enough while one team can deliver and restore the work easily.

## Ask first

Have three things at hand: a description of each user task, a list of recent changes and releases, and who can release what. Check every answer against them.

| Ask | Points to a split | Points to one front end |
| --- | --- | --- |
| When an urgent fix is ready, what does it wait for? | Another team's approval or a shared release window, again and again | Tests or diagnosis. Or it hardly waits, because the pipeline can publish and restore quickly |
| What usually changes together? | Each task changes by itself, with few handoffs | Many changes touch several tasks |
| Who would release, watch and repair each part, even when someone is away? | Different lasting teams, and each can do all of it | The same people for every part |
| What is overloaded? | One task has traffic of its own, or teams can be shown to queue for a release | The server, or something that caching, code splitting or a faster shared release would fix |
| Does privacy or safety demand a separation? | Yes, and the new boundary can enforce it | All parts need the same access rules, or their scripts would still share a page |

Then ask what a full page load between two tasks would cost the users:

- Little: give each task its own route.
- Something important, because they have to go on inside the live page: load the part in the browser.

If the answers point both ways, draw the boundary as a module inside one front end. A few ordinary changes will show whether the cut is right.

If the config locks micro-frontends, know what is fixed and what is free:

- Fixed: one whole task in each part, parts that can be replaced one at a time, contracts that stay compatible, tasks that are checked in the assembled product, and a way on wherever a part can fail.
- Free: routes, server or browser assembly, repositories, frameworks, and the size of the shell.
- A part that can only ship together with its host is not a micro-frontend. Say that it is built separately, and write down how the shared release works.
- If it fits badly, say so once, with the reason from the list above. The owner decides.

## What it costs

Each new boundary needs its own release control, old versions that are kept, health signals, someone who responds, and checks of the assembled product. It needs them even when all parts share one host.

| | One front end with modules | Separately released parts |
| --- | --- | --- |
| Change | One build moves a responsibility together with its callers and tests | A stable task changes by itself. Moving something shared takes an agreement, two versions and a migration |
| Tests | Few combinations | Each part alone, and then contracts, mixed versions, fallbacks and the full journey for every supported combination |
| Speed for users | Code splitting avoids unused files, and shared code loads once | Routes avoid unrelated code. Loading parts in the browser adds waits, repeated code, setup and rendering |
| Growth | More traffic needs caching or capacity. A growing team still shares one release | Teams release side by side. Parts in one page still share the user's device and network |
| Failure | Fewer moving parts. A bad release can hurt several tasks until a fix or a full rollback | A part can fail alone, if the shell and the other routes carry on. A server outage still stops all of them |
| Security and privacy | One place to enforce and test the rules | Every route and every built file needs a review of its own |
| Running it | One release | One release for each part |
| Time | Quick to start | Slow to start, because the agreements come first. It pays back where waiting for a release is shown to cost a lot |

One cost shows up late. When each team picks its own framework, build and deployment, the parts start to look and behave differently, and friction between the teams grows. A common base for design, monitoring and testing limits that.

## How it shapes the parts

A micro-frontend owns one thing that a user can do, and is released on its own inside one product. The separate release is what makes it one.

| Part | Owns | Stays out of |
| --- | --- | --- |
| Feature part | One whole user task: its screens, unsaved input, review, result and error texts | Page-wide styling, permissions, the record itself |
| Shell, the common frame | Routes, common navigation, sign-in and expired sessions, the loading screen, the choice of version, and the way on when a part fails | The steps inside a task |
| Design system | Tokens (named values, such as a focus color or a spacing step) and shared controls with their keyboard behavior | Business rules |
| Server-side owner of the records | Permission checks, the rules, and the outcome of every change | How the screens look |

- The core release holds the shell and everything that was not taken out.
- The basic page is a plain form for the same task in the core release. It uses the same operations on the server.
- The server side can stay one deployable. If one front end needs its own mix of data, a backend for frontend (a server adapter for one front end) can gather it. The rules stay with the owner of the records.

Where the pieces are joined decides what can be released alone:

| Way to assemble | Released alone | Fits when | Price |
| --- | --- | --- | --- |
| Modules in one application | Nothing | One team can publish and restore quickly | A rollback also takes back unrelated improvements |
| Packages that are joined in the host's build | Nothing. A new package reaches users with the host's next build | Parts are built or tested separately, or code is reused | The shared release stays |
| Routes: a proxy (a server in front) sends each address to its own page | A whole page | The first choice for a real split | Repeated page elements, a full page load at each border, and sign-in and focus that have to survive it |
| Fragments that are joined on a server or at the network edge | A fragment | The page has to arrive complete | One slow fragment holds up the page, unless the wait has a limit and there is a fallback |
| A remote (a module from another build) that the shell loads in the browser | The remote | Users have to go on inside the live page | A loader, a contract for starting and stopping, failure handling, and more work for the user's device |
| A frame (iframe) with its own document | The framed document | Layout and variables have to stay apart | History, title, height, focus and sign-in need their own handling. It isolates only as far as its origin and sandbox settings do |

For a whole task, routes are usually simpler than forms that are put together from fragments.

When the shell loads a part in the browser, their contract answers five questions. With routes, a plain link and a page load take care of most of it.

| Question | The shell promises | The part promises |
| --- | --- | --- |
| How does it start? | A contract version, one place to draw in, the allowed navigation, and the language | To refuse a version that it doesn't know, and to read its own data from the server |
| Where is the user? | To own the address and the history | To keep its step and the unsaved choices to itself |
| What happens after a saved change? | To open the list, which reads fresh data | To call back once the server has confirmed, and to pass no data along |
| How does it end? | One stop call | To stop listening, drop late answers and remove its screen. A change that was already sent may still be saved |
| What if it fails? | A loading screen and a way on | To explain refused changes itself, and to signal other failures without personal data |

Decide with the owner what users get in each failure. A reload only starts a fresh view. It takes back nothing that the server has saved.

| Failure | What kind it is | What the design has to offer |
| --- | --- | --- |
| The part is missing, slow or incompatible | Versions that don't fit | The older version if it covers today's task, then the basic page, then help from a person |
| The data on the screen is out of date | Two people at once | Fresh data, and a new decision by the user. Never an automatic second choice |
| The reply to a change is lost | An unknown outcome | A place to see the current state, a check under the original request key, and a person who can settle it |
| The server or the sign-in is down | An outage of everything | An honest message, and another way to reach help |

## Rules

Rules 1 to 13 have the same numbers and the same words in the coding version.

1. **One part holds one whole user task, from its entry to its result.** Screens belong together when a change to one depends on the wording, the state or the timing of another. A cut through a task makes two part owners change together for one fix.
2. **Each part has one lasting owner who can release it, watch it and restore it.** That is a person or an outside team that the owner of the system names. An agent can't be one, because it loses its memory. One developer for each part is not enough, because nobody covers for them. Until there is a lasting owner, the boundary stays a module inside a shared release.
3. **A part is separate only if it can be released and restored while everything else stays as it is.** Repositories, packages and file names prove nothing. One release and one restore, followed to what browsers receive, prove it.
4. **The server decides who may see or change a record, and what came of a change.** It checks every request, whichever screen sent it. A hidden button protects nothing.
5. **Each piece of state has one home.** Unsaved input lives in the part. Navigation and the session live in the shell. Records live on the server. Two homes drift apart, so a copy needs a rule for when it is read again.
6. **Parts share small, versioned contracts, and never their insides.** A message between two parts says that something changed, and the receiver reads the new state from the server. One store for everyone's state ties all releases together.
7. **The way on lives outside the part.** When a part is missing, slow or incompatible, users get a working page that doesn't depend on it. A fallback that loads with the part fails with the part.
8. **A contract between separately released parts grows before it shrinks (expand and contract).** The two sides never change at the same moment. Support the old and the new form, move everyone over, and only then remove the old form. Everyone includes open browser tabs and the version that you would roll back to.
9. **A version may serve a route only if it covers everything that the route promises today.** This holds for the rollback target and for the basic page, too. An old version can run without an error and still show users something wrong.
10. **A lost reply means an unknown outcome.** The change may be saved already. Ask the server what came of the first request before anything is sent again. If the server promises to recognize the request key, the same screen may send the identical request again. No other screen sends it again by itself.
11. **Every script on a page can do what the page can do.** Load only approved versions from places that you manage. Never take an address or a version from user input.
12. **Shared controls carry no business rules.** A date field can be shared. Which dates are offered belongs to the task and to the server.
13. **A rollback changes screens, never records.** What was saved with the new version stays saved.

Two more belong only to the design:

- **Pick the plainest way to assemble that gives the release you need.** Try routes before you load parts in the browser.
- **Keep the shell as small as the work that it owns.** If every change to a part needs a new shell, the parts still have one shared release.

## Steps

To design a split:

1. Put the delivery problem in numbers: the time from a finished fix until users have it, the time to restore a checked task, and how often an unrelated release was the reason.
2. Trace one real change from the entry of the task to its result. Mark what belongs to the task, and what several tasks share.
3. Hold the cut against recent changes. Move the border until most of them stay inside one part.
4. Name who owns each interface, and who owns each whole task. Ask who can release a fix, who answers an alert, and who decides what users see when something behind the part fails.
5. Work out the plain way for the same task, and put it beside the split.
6. If the border is new, have it built as a module first. Compare several ordinary changes and one restore. Take a part out only when it has a lasting owner and the wait was measured.
7. Choose the way to assemble, and write the contracts.
8. Decide with the owner what users get in each of the four failures above.
9. Plan the way in. Take out one whole task. Keep its address and the server interface unchanged. Give the new version a small share of new visits (a canary), and let one version handle a visit from start to finish. Name what stops the rollout, such as an access error, a lost confirmation, or repeated trouble between versions.
10. Plan the way back, for one version and for the whole split.

To check a system that is said to have one:

1. Name the parts that users would recognize.
2. Find out who can release each one, and who has the rights to do it.
3. Follow one release and one rollback to the browser. The layout of the code shows structure. Only the drill and the versions in the browser show independence.

To join parts again, when most changes need a joint release or when running the parts costs more than the waiting did:

1. Keep the address and the server interface as they are.
2. Bring the part and its basic page into one build, and check the whole task there.
3. Move new visits over in steps. Keep the old version for open sessions and for a rollback.
4. Switch off its route, its alerts and its pipeline when no traffic depends on them anymore.

## What to write in the design

In the HLD:

- What was chosen, the plain way beside it, and the reasons, with the wait that was measured.
- A map with one row for each part: the user task, what it owns, what it uses through a public interface, and who releases and restores it.
- How the parts are assembled, and where the version that users get is picked.
- What users see in each kind of failure, and how long they wait for a part before they get the way on.
- What would bring the parts back into one release.

In each design entry, only what must stay true. For a page where customers of a parcel service change a delivery:

- A customer can change a delivery on a phone, from the link to a confirmed result.
- Only the Delivery service decides whether a slot is free, and who may change a delivery.
- The page can be released and restored while the depot screens stay as they are.
- When the page can't load, customers still reach the basic page, or a person who can help.

Its line "Details" says where the contracts are, because the developer builds from them.

On the design ticket:

- The contract versions that have to work together, and when an old one may go.
- What each version covers: routes, places, and kinds of users.
- The version to go back to.

Say how a version is judged, so that nobody argues about it during a rollout:

- Divide the visits that ended with a confirmed change by the visits that could have.
- Count the start when a user who may do the task enters the route, before the part loads. Otherwise a version that never loads looks perfect.
- Count these separately: refused by a rule on the server, unknown outcome, and no result seen. A refusal by the server means that the screen worked.
- Compare the same route, devices, network conditions and time window.

## What to look for in a plan

- The task stays whole. The plan doesn't take out a widget or a technical layer.
- It names the place where the version is picked, and what changes there.
- It lists the versions around the part that have to keep working: the shell, the server interface, the shared controls, and the version before this one.
- A contract change has three stages, and the plan says what ends each of them.
- The basic page and the rollback target cover the whole task as it is promised today. The basic page learns a new promise before the part does.
- The way on is served by something that doesn't load with the part.
- It says what happens after a lost reply, and nothing can make a change twice.
- Nothing personal goes into addresses, messages between parts, logs or browser storage.
- The checks drive the assembled task, with an open old tab, a missing part and a restore. Tests of the part alone are not enough.
- Keyboard, focus and announcements are checked across the border between shell and part.

## Watch for

- **Names that prove nothing.** Separate repositories, packages or files get counted as separate releases, while users still get one application. A route rule proves nothing either, if changing it means publishing the whole site.
- **A cut by widget or by layer.** One owner has the calendar, another has the form, and every redesign needs both.
- **Things that quietly end the independence.** A framework version that all parts have to upgrade together, one store with everybody's state, or a second writer of the same record.
- **A version that can be selected but no longer works.** Its interface, its files or its coverage is gone. Only a restore drill shows it.
- **An endless loading sign, or an error for the whole page.** The failure of one part has become the failure of the product.
- **A model boundary that is taken for a release boundary.** Domain-driven design helps to find where words and rules agree. It doesn't say how many front-end releases you need.
- **Fast agents as the reason.** Faster drafts don't justify a split. The checks of contracts and of the assembled product can become the larger share of the work.

## Example

A parcel service has one website. Customers change a delivery on their phones. Depot staff do the same for callers. One Delivery service on the server owns the slots.

1. **The first wish was to release the calendar alone**, because a new calendar had broken on small phones. The architect said no. One owner would have had the calendar, and another the code that knows which slot was chosen. Every redesign would have needed both.
2. **With one team of four, the plain way was enough.** The page stayed a module. The team tested the whole task on phones, and made the last release quick to select again.
3. **A year later there were two lasting teams.** In six of ten releases, a finished customer fix had waited for the depot's tests. Now the whole task "change my delivery" became a page of its own, at its old address. The proxy picks its version. The depot screens and the basic page stayed in the core release. The Delivery service and the design system stayed shared.
4. **Then pickup points came.** Version 3 of the page knew them, and version 2 did not. From the day that the page promised pickup points, version 2 was no longer a rollback target, although it still ran. The basic page had to know pickup points before that day.

## Done when

- The owner has chosen, with the plain way beside the split, for the same task, or the config locked the choice.
- Each part holds one whole task, and its lasting owner has agreed to release, watch and restore it.
- The design says where the version is picked. One release and one restore of a part need no other change.
- Every failure has a way on that doesn't depend on the part.
- Every contract names the versions that it supports, and when an old one may go.
- What would reverse the decision is written down.

## Then open

- `cache/deployment/modular_monolith.md` when one release is enough, or for the server side behind the parts
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when the server side may need separate releases, too
- `subjects/parts_and_boundaries.md` when the cut itself is unclear
- `cache/contracts/api_design.md` for the server interface that several versions use at the same time
- `cache/data/schema_evolution.md` when a contract has to grow and shrink
- `cache/screens/screen_patterns.md` for the inside of one part
- `cache/screens/built_from_components.md` for where the pages of one part are put together
- `cache/failure/resilience.md` for limits on waiting, and for fallbacks
- `subjects/security.md` when a part handles sensitive data
- `subjects/record_a_decision.md` when the choice is made
