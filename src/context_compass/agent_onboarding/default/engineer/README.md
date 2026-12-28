

# Engineer Career

Purpose
- Engineer-specific onboarding deltas on top of the shared general baseline.

Scope rule
- Keep only engineer-specific policy/behavior here.
- Shared rules remain in `agent_onboarding/default/general/` and are indexed in
  `agent_onboarding/default/general/SKILLS.MD`.
- Engineer extends `general` and must remain a delta layer:
  no path overlap with `agent_onboarding/default/general/SKILLS.MD`.

Engineer inventory
- `agent_onboarding/default/engineer/SKILLS.MD`: engineer-specific read sequence.
- `skills/engineer_execution.md`: execution discipline for engineering work.
- `skills/technical_expertise.md`: root-cause-first debugging discipline.
- `skills/system_orientation.md`: system explanation flow for engineers.
- `skills/context_protocol.md`: code-work discovery order and docs-first boundary rules.
- `skills/staleness_protocol.md`: how to report a document that is wrong, old or missing.
- `skills/subjects/`: one page for each kind of work, such as finding a cause or changing code in use.
- `skills/cache/`: a library with a page for each method, pattern and awkward job. `INDEX.md` leads there.
- `policies/engineer_quality_policy.md`: quality and evidence bar.
- `behavioral_guidelines/engineer_workflow.md`: engineer execution flow.
- `behavioral_guidelines/task_execution_and_validation.md`: implementation and validation flow for engineering tasks.
- `examples/eng_task_flow.md`: concise engineer task flow.
- `examples/artifact_workflow.md`: scratch-to-ticket artifact promotion pattern.

Architecture docs ownership
- The `design_engineer` role keeps the architecture, component and test documents, the source graph
  and the patches. The engineer reads them, and reports what is wrong (`skills/staleness_protocol.md`).
- Engineer reads the architecture index and the component index at onboarding
  (baseline). The rest of `system_docs/*` is Self-directed:
  sliced on the engineer's own initiative whenever the work needs it, with no trigger
  to wait for and no permission to request.

User-defined overlay boundary
- Preference-heavy Python/testing/library-style rules are routed through:
  `agent_onboarding/user_defined/synaptic_python_developer/SKILLS.MD`.
- Default engineer keeps generalized, reusable engineering guidance only.

Unknowns Gate
- Apply the canonical policy in
  `agent_onboarding/default/general/skills/unknowns_gate_reference.md`.
- Engineer onboarding claims about code behavior, contracts, and validation
  status must remain UNKNOWN until direct source evidence is attached.
- During execution handoffs, promote to FACT only with reproducible evidence
  pointers that another engineer can verify quickly.



