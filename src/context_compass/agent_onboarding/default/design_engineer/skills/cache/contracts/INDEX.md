# contracts: what the other side may count on

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `api_design.md` (352 tokens): API design: docs version
  - Helps you describe what an API really does, and notice when the code and the contract have come apart.
  - Open it when: A design entry says that the part uses API design, and you write a patch or compare that part with the code.
- `aspect_oriented.md` (464 tokens): Aspect-oriented design: docs version
  - Make visible what runs around a part, because the code of that part doesn't show it.
  - Open it when: A design entry names a policy that runs around several parts, such as timing, logging or a check; or a change touches a wrapper, the order of middleware, a selection rule, or the signature or registration of a covered function.
- `component_based.md` (503 tokens): Component-based design: docs version
  - Keep needs, promises and bindings in writing, so that anybody can judge a replacement without reading code.
  - Open it when: A design entry says what a part provides and requires, or names a cardinality such as `1..1` or `0..n`; or a change touches an interface, a gateway to an outside service, startup code or what `stop()` has finished.
- `contract_first.md` (373 tokens): Contract-first design: docs version
  - Helps you keep the list of who really relies on each interface, and notice when the code has left the agreed contract.
  - Open it when: A design entry says that the part uses contract-first design, and you write a patch or compare that part with the code.
- `event_driven.md` (449 tokens): Event-driven design: docs version
  - Keep the list of events true, because nothing else shows what sets off what.
  - Open it when: A part publishes events or reacts to them; or a change adds, changes or removes an event, a field or a consumer (a part that reacts).
- `service_oriented.md` (441 tokens): Service-oriented design: docs version
  - Keep the list of services, owners and consumers true, so that anyone can see whom a change will hit.
  - Open it when: A design entry says that a part offers a service to others, or uses one; or a change to such a part adds or changes an operation, an outcome, an event or a consumer.
