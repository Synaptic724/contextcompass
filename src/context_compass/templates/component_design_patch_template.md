<!-- What will be true about one part, before it's built. The architect writes it, one file for each part:
system_docs/patches/active/<id>/component_design_patch_<part>.md
The id is the number of the ticket that you write it on, and a few words, such as 200_refunds. The part has the name that it has in the context docs.
Once it's signed off and built, the architect works it into src_components_design.md and tests_components_design.md. The folder is deleted once nothing in it waits.
The design engineer's file about the same part has nearly the same name: component_patch_<part>.md. That one says what the context docs will say.
Say what must stay true. Leave out files, classes and lines. Keep it to a page. Structure only: no hostnames, passwords or other private details. Delete what doesn't apply. -->

# Design patch: <part>

- **Signed off:** <not yet, this is a draft. Or the day, and the ticket with the owner's yes. Or: not needed, because it only changes how a promise is kept, with your name and the day. Name each line that came later and is still a draft>
- **Worked in:** <nothing yet. Or the day and the commit of the code. When several pieces build it, which lines each time. Or: dropped, with the day and the reason>
- **Comes from:** <the HLD and its version, the SDD, or the ticket with the owner's answer>
- **Builds on:** <another open patch that changes the same part, by its folder. Or nothing>

## The entry, for a part that has none

<The lines of design_entry_template.md, from "Job" on, as they will be>

## What changes, for a part that has an entry

<One statement in each row, such as one promise. Never the whole line "Promises", because another patch can change the promise next to yours.>

| Line | It says today | It will say |
| --- | --- | --- |
| <such as "Promises"> | <the one statement, word for word, or nothing> | <the one statement, word for word, or gone> |

**Stays:** <what a reader could expect to change, and doesn't. What this table doesn't name stays too>

## Its checks

| Promise | The check that fails when it's broken, with the expected results | New, changed or gone |
| --- | --- | --- |
| | | |

## From which day it counts

<What happens to the records that are there, and to work that is under way>

## Why

<The reason, who decided, and what else was considered, in a line each>

<!-- What nobody has decided yet doesn't stand here. It stands at the end of src_architecture_design.md, under "Open questions", with the name of this part. -->
