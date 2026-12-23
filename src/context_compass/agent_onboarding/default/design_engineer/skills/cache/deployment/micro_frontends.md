# Micro-frontends: docs version

Purpose
- Keep it on record who owns each front-end part, and which version of it users really get.

Use it when
- The design gives parts of the user interface their own releases.
- A release, a rollback or a contract of such a part changes something that the documents say.

What to write down, and what shows that the code has left it
- **Owner.** Write the whole user task that each part holds, its address, and which person or outside team releases, watches and restores it. The code has left the design when one fix needs two parts, or when nobody can restore a part.
- **Version.** Write where the version is picked (a route rule, a manifest or the host's build), which versions are live, and which one is the way back. Read it there and from what browsers receive. A repository or a package number shows only what was built. If the host has to be rebuilt, write "built separately, released together".
- **Contracts.** Write which versions of the start contract, the server interface and the shared controls each part works with, and which cases it covers. The code has left the design when an old form is gone and an open session or the way back still needs it.
- **State.** Write what the part keeps, what the shell keeps, and what the server owns. The code has left the design when a part imports the insides of another, when a common store holds unsaved input, or when an address or a message carries personal data.
- **Way on.** Write what users see when the part is missing, slow or incompatible, and what serves that page. The code has left the design when the fallback loads together with the part, or doesn't cover today's task.
- **Differences.** Report each one. Either the code is repaired, or the architect changes the design. New words about a fallback don't bring the fallback back.
