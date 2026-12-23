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

## 1. What we want

<The result, and the lines of the design entries that it changes, with links>

- **Plan:** <link>
- **Needed by:** <the day and why, or nothing>
- **Cycle:** <its name, or the plain list>
- **The part uses:** <from its design entry: each method and structure with its category, such as `data/schema_evolution`, and any fixed pattern. Or the plain way>
- **Agreed cases:** <where they are, or none>
- **A second developer reads it:** <who, or nobody>
- **Built against:** <the versions of the design and the contracts, when it matters which ones>

## 2. The plan

- **Started:** <the day a developer took it>
- **What will change, and in which files:**
- **What must stay true:**
- **What it uses from other parts:** <each part, and what the plan relies on there. Or nothing>
- **What the context docs will have to say differently:** <which statements, what is new, or nothing>
- **How we'll know it works:**
- **What the design doesn't say:** <and what waits for the answer>
- **Left out on purpose:** <and what would change that>
- **Open tickets with the same files:** <links, or none>

## 3. The architect's answer

<For each part of the plan: it fits · it doesn't · the design doesn't say · there is no design, and none is needed. With the reason>

## 4. The patch

<Its id, or "none needed": the context docs stay as they are>

## 5. Built

- **The test that failed first:** <when the project is test-driven>
- **Tests run on the commit by itself, and the result:**
- **What else was in the shared folder at the time:**

## 6. Hand-over

- **What changed, and the commit:**
- **What moved:**
- **What came out differently from the plan or the patch:**
- **Anything surprising:**
- **Still open, or not shown by any test:**
- **What the second developer found:** <only when somebody was named>

## 7. Docs updated

<Sections changed. Any difference from the design, with its pushback ticket>

## 8. Confirmed

- [ ] The developer has read the updated sections, and they are true
- [ ] The architect has taken "not built yet", or the known difference, off the design entry, if it was there
