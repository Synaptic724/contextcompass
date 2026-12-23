# Hexagonal architecture (ports and adapters): planning version

Purpose
- Cut and order the work on a part that reaches the outside only through ports (interfaces that it owns).

Use it when
- A design entry or a design ticket names hexagonal architecture.

What it changes in cutting, ordering and starting the work
- A new adapter (the code behind a port) disturbs nobody while the port stays the same. Make it its own ticket. For storage or a provider, it's done when it passes the port's contract tests, plus a race test for each promise about simultaneous requests.
- A new, changed or removed port is a design change. Send it to the architect first. Then count every adapter of that port as part of the work.
- Start with one thin path, from the real entry point to the real storage.
- In old code, fix what can hurt someone now first. Then stop new breaks.
