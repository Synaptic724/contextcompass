# Micro-frontends: planning version

Purpose
- Plan the release and the rollback of each front-end part on its own.

Use it when
- The design gives parts of the user interface their own releases.

What it changes in cutting, ordering and starting the work
- Cut by whole user task, never by widget or layer.
- Cut a contract change into three pieces: support old and new, move everyone over, remove the old. Start the last one only when no open session and no rollback needs the old form.
- A new promise starts with the basic page that users fall back to.
- A piece is ready when it names the person or outside team that releases the part, the version to go back to, and how the whole task gets checked.
- When most pieces need two parts at once, tell the architect. The split may no longer pay.
