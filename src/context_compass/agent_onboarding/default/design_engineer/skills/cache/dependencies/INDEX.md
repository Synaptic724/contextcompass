# dependencies: what the business rules may depend on

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `clean.md` (495 tokens): Clean architecture: docs version
  - Describe the rules, the tasks and the translations of a clean design so that the code can be compared with it, and see when the code has left it.
  - Open it when: A design entry or a design ticket names clean architecture, and you write the patch, update the context docs or compare the code.
- `hexagonal.md` (522 tokens): Hexagonal architecture (ports and adapters): docs version
  - Keep the list of ports and adapters true, and find code that has left the boundary.
  - Open it when: A design entry or a design ticket says that the part uses hexagonal architecture; or a patch touches a port (an interface that the application defines), an adapter (the code behind it), the wiring or an import rule.
- `onion.md` (485 tokens): Onion architecture: docs version
  - Describe an onion design so that the code can be compared with it, and see when the code has left it.
  - Open it when: A design entry or a design ticket names onion, and you write the patch, update the context docs or compare the code.
