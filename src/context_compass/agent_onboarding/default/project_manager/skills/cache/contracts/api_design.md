# API design: planning version

Purpose
- Helps you order the work on an API, so that no caller breaks on the way.

Use it when
- A design ticket adds, changes or removes something in an API.

What it changes in cutting, ordering and starting the work
- The contract comes before the code. Errors, paging and safe repeats belong to the first piece, because adding paging later breaks callers.
- Cut a break into four pieces, in this order: add the new form beside the old one, move every caller, watch until nobody uses the old form, and remove it.
- Outside callers move at their own pace. Announce the dates early, and fit them to their releases.
