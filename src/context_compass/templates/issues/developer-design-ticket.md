---
name: "Developer · Design ticket"
about: "One piece of work, from the plan to finished docs."
title: "Build: "
labels: ["cc-design-ticket"]
---

<!-- Structure only: no hostnames, passwords or other private details. Use the name of a private detail, never its value. Delete what doesn't apply. -->

**Whose turn:** Project manager, <agent>
**Next:** <one action>
**On hold:** nothing, or <what waits, and the ticket it waits for>
**Status:** open

## 1. What we want

<The result, and the lines of the design entries that it changes, or that a repair has to keep, with links>

- **Plan:** <link>
- **The design patch:** <its folder in `system_docs/patches/active/`, and which of its files and lines this piece builds. Or none: a repair, or no design is asked for>
- **Needed by:** <the day and why, or nothing>
- **Without a plan ticket:** <who puts it live, and when. When it's meant to make something better: the number today, and who looks on which day whether it changed>
- **Cycle:** <its name, or the plain list>
- **The part uses:** <from its design entry: each method and structure with its category, such as `data/schema_evolution`, and any fixed pattern. Or the plain way>
- **Agreed cases:** <where they are, or none>
- **Who reads the change:** <another developer, or the architect when there is only one. Or nobody>
- **What another team or company has to deliver:** <what, by when, and the common try-out of both parts. Or nothing>
- **Built against:** <the versions of the design and the contracts, when it matters which ones>

## 2. The plan

- **Started:** <the day the developer claimed it>
- **For a repair, the cause, and what shows it:**
- **What will change, and in which files:**
- **What must stay true:**
- **What it uses from other parts:** <each part, and what the plan relies on there. Or nothing>
- **Who relies on what changes:** <each place, and whether it changes along. Or nobody>
- **What the context docs will have to say differently:** <which statements, what is new, or nothing>
- **How we'll know it works:**
- **What the design doesn't say:** <and what waits for the answer>
- **Left out on purpose:** <and what would change that>
- **Open tickets with the same files:** <links, or none>

## 3. The architect's answer

<For each part of the plan: it fits · it doesn't · the design doesn't say · there is no design, and none is needed. With the reason>

## 4. The docs patch

<Its folder, or "none needed": the context docs stay as they are>

## 5. Built

- **The test that failed first:** <when the project is test-driven>
- **Tests run on the commit by itself, and the result:**
- **What else was in the shared folder at the time:**

## 6. Hand-over

- **What changed, and the commit:**
- **What moved:**
- **What came out differently from the plan or the two patches:**
- **Anything surprising:**
- **Still open, or not shown by any test:**
- **What the reader found:** <only when somebody was named>

## 7. Docs updated

<Sections changed. Any difference from the design, with the ticket that it has now>

## 8. Confirmed

- **A loose word for the next docs patch:** <the section, the word and the better one. Or nothing>
- **What it used:** <for the first three pieces of a plan: how full the window was after the start and after each step, and what was used in all. In the desktop app, an agent can look itself. In a terminal, the owner types `/context` and `/usage`. Otherwise nothing>

- [ ] The developer has read the updated sections, and they are true
- [ ] The architect has worked the design patch in, as far as this piece has built it, or has taken a repaired difference off the entry: <which lines, and what still waits. Or nothing to do>
- [ ] The owner has read the code that changed: <the link to the commit, and the day of their yes. Only with `owner_sign_off.code_changes: true`, and when the piece changes code that the project ships. Otherwise take this line out>

## Notes

<What you find while you work, each with its evidence, your name and the day. A comment does it, too>

**Docs to update:** <each line in the documents that isn't true any more, or none>
**Drift, or not by our standards:** <what somebody has noticed, with the place. Or nothing>

## Summary

<When it closes: what came of it, on which commit, and what is left over>
