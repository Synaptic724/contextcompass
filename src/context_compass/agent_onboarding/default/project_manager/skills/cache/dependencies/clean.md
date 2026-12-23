# Clean architecture: planning version

Purpose
- Cut and order the work on a part that keeps its rules, its tasks and its technology apart.

Use it when
- A design entry or a design ticket names clean architecture.

What it changes in cutting, ordering and starting the work
- Cut by use case. Take one route from the screen to the storage first, then add the others.
- Start when the design names the request, every result and what the save guarantees.
- New words for a screen are a small piece. A result that means something else goes back to the architect and the owner first.
- Put repairs in this order: a path that can break a promise, then the direction of the dependencies.
- For a piece that changes what gets saved, done includes two callers at once on the real store, and a run through every entry point.
