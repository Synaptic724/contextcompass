# domain: which words, rules and responsibilities belong together

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `agent_oriented.md` (855 tokens): Agent-oriented design: docs version
  - Record who may choose, who holds open work and what counts as proof, so that drift from the design shows.
  - Open it when: A design entry or a design ticket names agent-oriented design, an award, the holder of a case, or a protocol between parties.
- `domain_driven.md` (882 tokens): Domain-driven design: docs version
  - Describe the code one context at a time, in the glossary's words, so that a wrong word, a save around the rules or an unknown link stands out.
  - Open it when: The design names contexts (areas where each word has one meaning), aggregates (things that one rule ties together) or a glossary.
- `object_oriented.md` (896 tokens): Object-oriented analysis and design: docs version
  - Write down what each part decides and which step protects each shared limit, so that a second home for a rule shows up at once.
  - Open it when: The design entry says that the part uses object-oriented analysis and design, and you describe it, patch it or compare it with the code.
- `responsibility_driven.md` (964 tokens): Responsibility-driven design: docs version
  - Write down what each part knows, does and decides, and where control sits, so that a rule that was moved or copied shows up at once.
  - Open it when: The design entry says that the part uses responsibility-driven design, and you describe it, patch it or compare it with the code.
