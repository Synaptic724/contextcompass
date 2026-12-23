# Microkernel: docs version

Purpose
- Keep the record of extension points, contract versions and plug-ins true, and notice when the code leaves the design.

Use it when
- The part has an extension point (a named place where the core accepts plug-ins), or a registry (the core's record of what it admitted and refused).
- A patch touches a plug-in contract, a manifest, or the configuration that lists the plug-ins.

What to write down, and what shows that the code has left it
- **Each extension point:** its purpose in one sentence, the contract version, the data that plug-ins get, the outcomes, how many plug-ins there can be, who chooses, and who owns the contract.
- **Each plug-in:** its name, its own version, the contract versions that it implements, what it provides, where it runs, and its state, such as active, retiring or refused.
- **The design entry** says only what must stay true, such as "the core does its main job with no plug-ins". The architect writes it. **In the context docs,** write what really loads.
- **In a patch,** write the contract version before and after, every plug-in that has to move, and what the registry will refuse.
- **A design decision comes before the patch** when a contract, an extension point, the place where plug-ins run, their access or the version policy changes, or when a duty moves between the core and a plug-in. A plug-in that keeps its contract needs none.
- **Compare your list with the registry's report** of a running system: what it admitted, and what it refused. A folder or a manifest shows only what is claimed.
- **The code has left the design when:**
  - a core file names a plug-in or what it provides
  - a plug-in imports anything from the core but the plug-in API, or uses another plug-in
  - a plug-in loads that isn't on your list, or one that should be active is refused
  - a field has a new meaning under the same contract version
  - a plug-in decides one of the core's rules
  - a trial is over, and its plug-in is still in the release
  - the purpose no longer fits in one sentence
- **A clean import check proves imports only.** It misses code that is loaded by name, database access and network calls. Read the registry's configuration too.
