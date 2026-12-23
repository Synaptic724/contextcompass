# deployment: what gets released, and what runs it

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `micro_frontends.md` (459 tokens): Micro-frontends: docs version
  - Keep it on record who owns each front-end part, and which version of it users really get.
  - Open it when: The design gives parts of the user interface their own releases; or a release, a rollback or a contract of such a part changes something that the documents say.
- `microservices.md` (536 tokens): Microservices: docs version
  - Record what each service promises, owns and supports, and compare it with what really runs.
  - Open it when: A service gets a new contract, version, event, store, caller or operator; or someone says that a service can ship alone, and nobody has shown it; or a capability moves from one program to another.
- `modular_monolith.md` (509 tokens): Modular monolith: docs version
  - Record who uses whom and who writes what, so that every way around a module shows up.
  - Open it when: A module is added, merged or split, or gets a new public operation, event, job or user; or you compare the code with the module map in the design; or a patch adds a state, or moves a fact to another module.
- `serverless.md` (527 tokens): Serverless: docs version
  - Record the triggers, limits and permissions that are really in force, so that the documents describe the running system and not only its code.
  - Open it when: A part runs on functions, or a trigger, a limit or a permission of one changes; or the code has a handler, and nobody has written down what calls it.
