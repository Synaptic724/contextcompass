# contracts: what the other side may count on

For the project manager. Open one of these, not all of them.

## What it changes for you

- `api_design.md` (162 tokens): API design: planning version
  - Helps you order the work on an API, so that no caller breaks on the way.
  - Open it when: A design ticket adds, changes or removes something in an API.
- `aspect_oriented.md` (181 tokens): Aspect-oriented design: planning version
  - Plan a policy that touches many parts as one piece of work, with proof on every route.
  - Open it when: A piece adds or changes timing, logging, tracing or a check that several parts share.
- `component_based.md` (202 tokens): Component-based design: planning version
  - Order the work so that promises settle before the parts that rely on them.
  - Open it when: A piece adds, changes or replaces a component or an interface.
- `contract_first.md` (167 tokens): Contract-first design: planning version
  - Helps you start both sides of an interface at the right moment.
  - Open it when: A design ticket says that the part uses contract-first design.
- `event_driven.md` (194 tokens): Event-driven design: planning version
  - Cut event work into pieces that don't wait for each other.
  - Open it when: Several parts react to one event; or a piece adds or changes an event that other parts read.
- `service_oriented.md` (185 tokens): Service-oriented design: planning version
  - Plan work on a shared contract so that a change never surprises a consumer.
  - Open it when: Several parts call the same service, and its contract is new or changes.
