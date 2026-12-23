# Clean architecture: docs version

Purpose
- Describe the rules, the tasks and the translations of a clean design so that the code can be compared with it, and see when the code has left it.

Use it when
- A design entry or a design ticket names clean architecture, and you write the patch, update the context docs or compare the code.

What to write down, and what shows that the code has left it
- For each use case, write down its request, its results with their meaning, the contracts that it calls, and who implements each one.
- For each entry point, write down the route: controller, use case, storage adapter, presenter. Say which parts the startup connects.
- Keep two views: who depends on whom, and who calls whom. Only the first one has to point inward.
- Use sentences that can be checked: "The use case owns the result 'joined'." "No result speaks of web pages or database rows."
- In the docs about the tests, name the check behind each promise: the use case with a stand-in, the real forms, two callers on the real store, each real route.
- Compare along a real route, not along folder names.
- The code has left the design when:
  - a request, a result or an error carries a web status, a page text, a column name or a library type
  - a use case builds an adapter, or calls a contract that the web package defines
  - a controller or a presenter works out a business rule, or a rule exists twice
  - a presenter offers a new request after an unknown outcome
  - a screen, a job or a report goes to the tables directly, and the design doesn't allow it
- A check of the imports misses data in the shape of a row, names that are loaded from a string, the choices of the startup, and a copied rule. Look for these yourself.
- New words for the same result change no contract. "Saved" that became "queued" changes a promise. Report it before you describe it as normal.
- A result that is returned instead of handed to a presenter is no break, when its meaning stays.
