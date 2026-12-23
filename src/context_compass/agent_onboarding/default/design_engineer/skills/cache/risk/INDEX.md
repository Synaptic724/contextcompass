# risk: which claim has to hold, and which doubt has to be settled next

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `attribute_driven.md` (449 tokens): Attribute-driven design: docs version
  - Keep every mechanism in the docs tied to the goal it serves, and flag the ones that serve none.
  - Open it when: The design ticket or the design entry says attribute-driven design (ADD), or the design names goals with measures and ranks; or a patch adds, moves or removes a mechanism, such as a cache, a queue, a retry, a standby or an access check.
- `constraint_based.md` (493 tokens): Constraint-based design: docs version
  - Record which conditions have to hold together, where the code keeps them and what they rest on, so that a broken one shows.
  - Open it when: A design entry or a design ticket names constraint-based design, or lists hard constraints; or a change touches a limit, a key, a way to write, or a fact that the design took as given.
- `formal_specification.md` (482 tokens): Formal specification: docs version
  - Keep a checked rule, its premises and the code that carries it in line, and notice when the code does something that was never checked.
  - Open it when: A design entry names a property that was checked or proved; or a change touches a step, a lock, a transaction, a retry or a writer that such a property depends on.
- `model_driven.md` (534 tokens): Model-driven design: docs version
  - Keep it clear what is modeled, what is derived and what is written by hand, so that nobody edits the wrong file and a lost rule shows.
  - Open it when: A design entry or a design ticket names model-driven design; or the code has generated files, a generator in the build, or a small language of its own.
- `outside_rules.md` (412 tokens): Rules from outside: docs version
  - Keep the trail from each outside rule to its proof, so that a stranger can follow it without asking.
  - Open it when: The HLD or a design entry names a law, a contract or a standard; or an auditor or a customer wants to see where a rule is met; or a release touches a part that keeps such a rule, or the rule changes.
- `risk_driven.md` (491 tokens): Risk-driven design: docs version
  - Write down what each judgment about a risk depends on, and flag the change that breaks it.
  - Open it when: A part has a "holds while" in its design (what a judgment about a risk depends on), and a change is about to touch that part; or one part has a deep design, its neighbor has one sentence, and you wonder what is missing; or the design calls a risk "reduced" or "accepted".
- `threat_modelling.md` (538 tokens): Threat modeling: docs version
  - Keep the record true of what is protected, who decides and what leaves the system, and notice when the code goes around it.
  - Open it when: A change adds or moves a role, an outside service, an account, a message, a log, an export or a copy; or you compare a part with protected data or protected actions with its design entry.
