# Copies that meet again: docs version

Purpose
- Keep in view what a device may decide alone, how two changes join, and for how long the server remembers a deletion.

Use it when
- A patch touches an app or a page that saves without a connection, or two databases that copy each other.
- A design entry or a design ticket names a sync service, a CRDT (data that always joins) or a longest time away.

What to write down, and what shows that the code has left it
- **For each kind of record:** what a device decides alone, how two changes join, which fields are compared together, and where a value goes that lost. The code has left it when the times of two devices decide, when a whole record goes out for one changed field, or when a refusal only reaches a log.
- **The longest time away,** and everything that hangs on it: the clean-up of deletions, the old forms that the server still reads, and the lock on the device. The code has left it when one of them is shorter.
- **Every writer on the server,** also imports and admin screens. The code has left it when one of them changes a record, and the devices don't hear of it.
- **What is on the device,** and for whom. The code has left it when a field turns up there that isn't on the list.
- **In a patch:** what becomes of unsent work when the new version gets installed.
- **In "Running It":** how many changes wait, on how many devices, and since when. What to do after a restore, so that every device starts over, and what to do with a copied device.
