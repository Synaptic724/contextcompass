<!-- How the four design docs are laid out. They sit in system_docs/design/, each with its own _index.md.
The headings match the context docs, so the same index tool works for both. They say what is signed off and built, and nothing else. What isn't built yet stands in a design patch (architecture_design_patch_template.md and component_design_patch_template.md), and the architect works it in from there.
In a new project they're empty at first, except for "Open questions", and grow with each finished piece. -->

# src_architecture_design.md: the whole system

**Signed off:** <the day, and the ticket with the owner's last yes to it>

## Main parts
<each part that is there, what it owns and which data that is, and what it leaves to another. Also the parts that have no entry yet, and it says so>

## Who may use what
<which part may use which, and through what>

## What holds everywhere
<the goals and rules that cover the whole system or belong to no single part, each with how we'll know>

## Methods and structure
<the architecture and the methods that the owner chose for the whole system, each by its name and category, and the exceptions, with where the reason is written. Also what it's built with and where it runs, or the section of the HLD that says so>

## Open questions
<All questions about the design that nobody has answered yet, sorted by part, also for parts that are still a patch. A question is no design, so it needs no sign-off, and it can stand here before anything is built. It goes when it's answered, and the answer goes into a patch.>

| Part | The question | Who can answer it | Which piece or day needs the answer | What holds until then |
| --- | --- | --- | --- | --- |
| <the whole, or a part's name> | | | | |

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
