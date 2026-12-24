<!-- How the four design docs are laid out. They sit in system_docs/design/, each with its own _index.md.
The headings match the context docs, so the same index tool works for both. The architect writes them from the HLD and the SDDs.
In a new design, the two about the whole system come first.
Those two say at their top whether the owner has signed them off. In src_components_design.md, each entry says it for itself, and its checks in tests_components_design.md go with it. -->

# src_architecture_design.md: the whole system

**Signed off:** <the day, and the ticket with the owner's yes. Or: not yet, this is a draft>

## Main parts
<each part, what it owns and which data that is, and what it leaves to another. All parts stand here, also the ones that have no entry yet, with "not built yet" where that's true>

## Who may use what
<which part may use which, and through what>

## What holds everywhere
<the goals and rules that cover the whole system or belong to no single part, each with how we'll know, and "not built yet" where that's true>

## Methods and structure
<what the owner chose for the whole system, and the exceptions, with where the reason is written. Also what it's built with and where it runs, or the section of the HLD that says so>

# src_components_design.md: one entry for each part

## C3 Components Catalog

### Component: <name>
<the lines of design_entry_template.md>

# tests_architecture_design.md: how the promises get proven

**Signed off:** <as above>

## Kinds of checks
<which kind of promise is proven how, and where that check runs>

## What a green run proves, and what it doesn't
<the promises that no test covers yet, and what stands in for one>

# tests_components_design.md: the checks for each part

## C3 Components Catalog

### Component: <name>
<each promise of this part, with the check that fails when it's broken, the examples with their expected results, and the numbers of a goal>
