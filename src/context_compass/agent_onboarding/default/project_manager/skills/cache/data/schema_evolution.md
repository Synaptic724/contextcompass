# Schema evolution: planning version

Purpose
- Order data changes so that every step is safe and the last one isn't forgotten.

Use it when
- A piece renames, splits, requires or removes stored data, or changes a file that another system reads.

What it changes in cutting, ordering and starting the work
- One breaking change is several pieces, a release apart: add the new form, fill and check old rows, move the readers, remove the old form.
- Start a piece when the one before it runs everywhere. A removal waits one release more.
- Give the removal a ticket and a date on day one. The change closes with it.
- Reports, imports and other companies move before the old form stops being written. Ask for their dates first.
- An odd old value can stop the filling. Ask the architect early to get the owner's answer.
- With an agreed outage, fewer pieces are enough. The removal still comes last.
