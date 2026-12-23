# Waterfall: docs version

Purpose
- Keep requirement, part and check linked, so that everyone sees what a change touches.

Use it when
- The work runs in phases against approved versions.
- The config or the ticket names waterfall.

What to write down, and what shows that the code has left it
- The numbered requirements stand in sections 1 and 2 of the HLD. In `tests_architecture.md`, keep one table that links each requirement to its part and its check. Keep each result there, with the version that it ran on. A link alone doesn't say that the test ran, or that it checks the right thing.
- Every patch names the version that it follows. A patch for version 1 can be wrong under version 2.
- When the requirements or the design get a new version, change the links with them. Keep the old ones, because work was done under them.
- When someone asks for a change, list the parts and checks that the links lead to.
- After go-live, name what is live: the versions of the code, the requirements and the design.
- The code has left it when:
  - code or a test leads to no requirement. Something was added, or a requirement is missing
  - a requirement has no check, or a result names no version
  - the design is older than several releases that changed behavior
