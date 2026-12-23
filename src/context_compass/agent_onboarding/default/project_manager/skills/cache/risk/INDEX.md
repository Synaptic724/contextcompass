# risk: which claim has to hold, and which doubt has to be settled next

For the project manager. Open one of these, not all of them.

## What it changes for you

- `attribute_driven.md` (198 tokens): Attribute-driven design: planning version
  - Plan from the goals of the design, and know which ones are settled.
  - Open it when: The design was made with attribute-driven design (ADD).
- `constraint_based.md` (178 tokens): Constraint-based design: planning version
  - Order the work so that no piece rests on an open limit or a rule that is only half enforced.
  - Open it when: A design ticket names constraint-based design.
- `formal_specification.md` (203 tokens): Formal specification: planning version
  - Put the check of a critical rule before the code that depends on it.
  - Open it when: A design entry or a ticket names a property to check, a model or a proof.
- `model_driven.md` (201 tokens): Model-driven design: planning version
  - Cut the work by source, so that one change reaches everything that is derived from it.
  - Open it when: A design ticket names model-driven design, or the code has generated files.
- `outside_rules.md` (245 tokens): Rules from outside: planning version
  - Have the text, the person who has to look, and the dates in the plan before anybody promises one.
  - Open it when: A law, a contract or a certifier sets a date, or has to say yes.
- `risk_driven.md` (182 tokens): Risk-driven design: planning version
  - Get the big risks checked before other work depends on them.
  - Open it when: The design names a risk and a check for it, such as a prototype or a calculation.
- `threat_modelling.md` (192 tokens): Threat modeling: planning version
  - Get open questions about security and privacy answered before work depends on them.
  - Open it when: A piece adds a role, an outside service, a channel or a new place for sensitive data.
