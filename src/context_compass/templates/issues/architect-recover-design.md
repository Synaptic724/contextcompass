---
name: "Architect · Recover a design"
about: "Work out the design of a part that was built without one."
title: "Recover design: "
labels: ["cc-recover-design"]
---

<!-- Structure only: no hostnames, passwords or other private details. Use the name of a private detail, never its value. Delete what doesn't apply. -->

**Whose turn:** Architect, <agent>
**Next:** <one action>
**On hold:** nothing

## Part

<Which part, and which ticket waits for it>

## Is there a design already?

<Where you looked: closed tickets, finished patches, old documents. What you found>

## What changes its data

<Everything, outside the repository too: jobs on a server, imports, somebody by hand>

## What the part does today

<From the code and the tests: what it does, what its callers count on, and what happens when something fails. Who has read it, on which commit, and what they couldn't see>

## What it seems to promise

| Promise | Proof in the code or tests | Today's records that break it | The owner says: meant, accident or unknown | What it's for. For an accident: fix it, or leave it |
| --- | --- | --- | --- | --- |
| | | | | |

## What couldn't be confirmed

| Unknown | Where to look | Who looked, and what they saw |
| --- | --- | --- |
| | | |

## Done when

- [ ] The design engineer has checked that the context docs for this part are true
- [ ] The owner has answered every row, or doesn't know
- [ ] The design entry is written: the accidents as known differences, what nobody knows as still open, and what the waiting ticket wants as "not built yet"
- [ ] The owner has heard "Promises", "What people see" and "Always holds", and has signed the entry off, with `src_architecture_design.md` when it's new. Their tops say so: <date>
- [ ] The design engineer has compared the two
- [ ] The accidents to fix have tickets, and the entry names them
- [ ] The waiting work can go on
