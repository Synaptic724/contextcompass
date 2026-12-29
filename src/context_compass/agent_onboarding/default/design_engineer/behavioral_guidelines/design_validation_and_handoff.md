
# design_validation_and_handoff

Purpose
- Define what "validated design" means and how to hand off to implementation.

Validation checklist
- Interfaces are explicit (API/schema/event contracts).
- Failure modes are identified with mitigations.
- Test strategy is explicit and covers core invariants.
- Rollout strategy is explicit and includes backout.
- Observability hooks are defined for the new behavior.
- Tickets are broken down into actionable units with dependencies.

Handoff rules
- When it's going to be built:
  - identify the minimal set of files/modules to change,
  - hand it over to whoever builds it, by the guidelines of their own role,
  - ensure each ticket has acceptance criteria and validation steps.

References
- `agent_onboarding/default/general/skills/ticketing.md`


