
# career_selection

Purpose
- Enforce the general-first onboarding order and explicit career selection.
- Treat skills as capability artifacts (not ad-hoc prompts) with progressive disclosure.

When to use
- At the start of every onboarding session (before any career-specific skills).
- This may be read as part of an inherited `general` baseline. In that case:
  - Do NOT restart onboarding.
  - Do NOT re-ask role selection if the user already selected a role earlier in the session.
  - Restate the resolved role and continue.

Required behavior
1) Always read the shared baseline first:
   - `agent_onboarding/default/general/SKILLS.MD`
2) Determine the available roles from the canonical role map:
   - `SKILLS.MD` registry table
3) If the user already selected a role earlier in this session:
   - Restate the selected role explicitly.
   - Continue onboarding using the already-resolved `SKILLS.MD` chain.
4) If the user has NOT selected a role yet:
   - List available roles from `SKILLS.MD`.
   - Ask the user which role to take on.
   - Resolve the selected role to its `SKILLS.MD` path and continue.

Role guidance (default roles)
- `general`
  - Shared baseline only.
  - Choose this when the user wants process/ticketing/policy behavior without deep implementation specialization.
- `engineer` (recommended default)
  - General-purpose implementation role.
  - Choose this for most coding tasks, debugging, refactors, and repo changes.
- `design_engineer`
  - Keeps the documents about the code true: architecture, components, tests, source graph and patches.
  - Choose this when a repository has no documents, when they're out of date, or before a change to several parts.
  - Doesn't write the product's code, and doesn't design new things.
- `architect`
  - Works out with the user what a system should be: architectures and methods with their trade-offs, and a design.
  - Choose this for something new, or when a system should become something else. Writes no code.
- `project_manager`
  - Cuts work into pieces, orders it, keeps it moving, and brings the user the decisions.
  - Choose this when there is more to do than fits into one ticket, or when work keeps getting stuck.
- `platform_engineer`
  - CI/CD, deployment, observability, runtime operations.
  - Choose this for pipeline, deployment, monitoring, and production safety work.
- `qa_engineer`
  - Test strategy, test design, quality gates, release signoff.
  - Choose this for building and validating the test plan and quality posture.
- `security_engineer`
  - Threat modeling, secure design, security review, vulnerability handling.
  - Choose this for security-sensitive design/implementation review and hardening.
- `story_designer`
  - Narrative architecture role for premise, arcs, chapter purpose, and story bibles.
  - Choose this for book/fiction planning before drafting.
- `story_novel_artist`
  - Visual-language role for style systems, scene art briefs, and cover direction.
  - Choose this for story/novel art direction and visual continuity.
- `researcher`
  - Evidence and plausibility role for source-backed constraints and confidence labels.
  - Choose this when factual, cultural, domain, or period accuracy matters.
- `draft_writer`
  - Draft execution role for full-manuscript writing and rewrite implementation.
  - Choose this for chapter-complete prose drafting under architecture constraints.
- `developmental_editor`
  - Structural editing role for pacing/stakes/arc diagnosis and rewrite planning.
  - Choose this for macro-level manuscript quality correction.
- `line_copy_editor`
  - Prose polish role for clarity, style consistency, and mechanical correctness.
  - Choose this after structural issues are resolved.
- `continuity_fact_checker`
  - Canon/timeline/fact integrity role for contradiction detection and resolution.
  - Choose this before final proof lock.
- `proofreader`
  - Final surface and formatting lock role.
  - Choose this for last-pass typo/punctuation/format validation.
- `user_defined/*`
  - Use for personal/team overlays that extend defaults without replacing them.

Why skills are treated as capabilities
- Skills are versioned capability artifacts with explicit structure and triggers.
- The baseline skills exist to reduce ambiguity and enforce consistent workflows.
- Progressive disclosure prevents bloating context with unused documentation.

References
- `SKILLS.MD`
- `agent_onboarding/default/general/SKILLS.MD`
- `agent_onboarding/default/general/skills/execution_contract.md`

