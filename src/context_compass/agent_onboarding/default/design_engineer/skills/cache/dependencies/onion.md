# Onion architecture: docs version

Purpose
- Describe an onion design so that the code can be compared with it, and see when the code has left it.

Use it when
- A design entry or a design ticket names onion, and you write the patch, update the context docs or compare the code.

What to write down, and what shows that the code has left it
- Say what belongs to the model, the application, the adapters and the startup. For each contract, say who defines it, who implements it, and which answers it gives.
- Say which implementation each process runs with, and name every path that writes these records: screens, jobs, imports, scripts.
- Use sentences that can be checked: "The model names no storage or framework type." "The application defines the store contract, and the storage adapter implements it."
- In the docs about the tests, name the check behind each promise: the model alone, the mapper with raw records, two callers on the real store, each entry point.
- Compare from a real entry point, not from folder names. First check that you put each piece of code with the right part. Then sort the dependencies: expected and there, there but not expected, expected but missing. A dependency that is only allowed may be missing.
- The code has left the design when:
  - a business object inherits from a storage class, or has a field of a library type
  - a contract returns a row, a cursor, or an object that can still load more
  - a shared helper brings such a type into the core
  - a mapper fills in a value for a missing field, and the design doesn't say so
  - two entry points build different stores
  - a job or a script writes to the tables by itself
- A check of the imports misses the last three. Read the mappers and the startup, and search for every write.
- The number of rings, the package names and wiring by hand are free. A change there is no break.
- Report a surprise. Never change the design entry to match it.
