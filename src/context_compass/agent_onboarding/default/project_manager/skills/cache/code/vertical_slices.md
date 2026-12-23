# Vertical slices: planning version

Purpose
- Run work on different slices side by side, without two changes meeting in a shared rule.

Use it when
- The design entries name vertical slices

What it changes in cutting, ordering and starting the work
- One ticket holds one slice, from its entry point to its query, with its tests, or several when the owner wants bigger pieces.
- Build the most important slice first, together with its shared rule. A rule that isn't there yet gets copied.
- Start tickets on different slices side by side, as long as none of them changes something shared.
- Change shared rules, events and tables one at a time. The ticket names every slice that uses them, so that those get tested again.
- A slice that is new, split, merged or retired needs the design changed first.
