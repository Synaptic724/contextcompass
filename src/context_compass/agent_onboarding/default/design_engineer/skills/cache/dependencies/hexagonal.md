# Hexagonal architecture (ports and adapters): docs version

Purpose
- Keep the list of ports and adapters true, and find code that has left the boundary.

Use it when
- A design entry or a design ticket says that the part uses hexagonal architecture.
- A patch touches a port (an interface that the application defines), an adapter (the code behind it), the wiring or an import rule.

What to write down, and what shows that the code has left it
- **Each port:** its side, purpose, operations, outcomes, promise, real adapters and stand-ins. Driving means that the outside starts the conversation. Driven means that the application does.
- **Each promise:** where it's kept, and by what. Name every rule that sits in two places on purpose, such as in the code and in a database constraint.
- **The edges:** where everything gets connected, which parts aren't hexagonal, and each exception with its owner and review date.
- **Check the imports first.** The code has left the design when rules or use cases import a framework, a driver, a client library, an adapter or the settings. The same goes for a driving adapter that imports a driven one.
- **Then look for rules in adapters.** No import check sees them. Look for a condition about policy in a handler or a query, one rule done differently in two channels, and service methods that only forward.
- **Then read the ports.** Rows, generic dictionaries, `Any` and a technology's words don't belong there.
- **Then look for drift:** an outcome that one channel doesn't handle, a stand-in that doesn't know a new status, a new exception in the import check, another program that writes to the same tables.
- **Before you report a break,** make sure that you matched the module to the right part.
- **A break has two ways out:** fix the code, or ask the architect for a design change. Never edit the design to fit the code.
- **Is the design touched?** Another adapter behind the same contract changes only the context docs. A changed contract, a port more or less, a rule that crosses the boundary or a new exception is a design change.
