<!-- What will be true about the whole system, before it's built. The architect writes it, once for each patch, and only when something about the whole is new or changes:
system_docs/patches/active/<id>/architecture_design_patch.md
Once it's signed off and built, the architect works it into src_architecture_design.md and tests_architecture_design.md. The folder is deleted once nothing in it waits.
The design engineer's file has nearly the same name: architecture_patch.md. That one says what the context docs will say.
For a new system, fill in every section. Later, only name what changes: what it says today, and what it will say, word for word.
Leave out files, classes and lines. Structure only: no hostnames, passwords or other private details. Delete what doesn't apply. -->

# Design patch: the whole

- **Signed off:** <not yet, this is a draft. Or the day, and the ticket with the owner's yes. Or: not needed, because it only changes how a promise is kept, with your name and the day. Name each line that came later and is still a draft>
- **Worked in:** <nothing yet. Or the day and the commit of the code. When several pieces build it, which lines each time. Or: dropped, with the day and the reason>
- **Comes from:** <the HLD and its version, or the ticket with the owner's answer>
- **Builds on:** <another open patch that changes the whole, by its folder. Or nothing>

## Main parts

<each part, what it owns and which data that is, and what it leaves to another>

## Who may use what

<which part may use which, and through what>

## What holds everywhere

<the goals and rules that cover the whole system or belong to no single part, each with how we'll know>

## Methods and structure

<the architecture and the methods that the owner chose for the whole system, each by its name and category, and the exceptions, with where the reason is written. Also what it's built with and where it runs, or the section of the HLD that says so>

## Kinds of checks

<which kind of promise is proven how, and where that check runs. It goes into tests_architecture_design.md>

## Why

<The reason, who decided, and what else was considered, in a line each. Or the section of the HLD that says so>
