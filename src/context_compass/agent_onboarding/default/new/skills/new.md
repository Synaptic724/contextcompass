
# new skill - New Profile Onboarding Contract

## PRIME DIRECTIVE - COMPACTION / POLICY RETENTION (NON-NEGOTIABLE)

- Baseline certification is denied unless every path in every section the resolved
  `SKILLS.MD` chain marks as **baseline** is read (parent-first). Roles name those
  sections differently - **Active skills**, **Required baseline skills**,
  **Baseline system orientation** - and a role may add another. Match on the
  baseline label, not on a fixed list of headings.
- On-demand skills are NOT part of baseline certification. They become mandatory ONLY when triggered by the active task.
- Self-directed skills are NOT part of baseline certification either, and they have
  no trigger. Read them at your own initiative when the work needs them.
- After any compaction/handoff, assume chat memory is unreliable:
  - You MUST re-onboard per `agent_onboarding/default/general/skills/compaction_requirements.md` before any action.
  - You MUST NOT claim you "retained" this document; re-open it instead.

## 1) Purpose

- This profile is for first-time user onboarding only.
- It is user-facing orientation, not steady-state execution.

## 2) Role Map Summary

The authoritative role list is the registry table in `context_compass/SKILLS.MD`.
Read it rather than relying on the summary below, which is illustrative only and
does not include user-defined roles.

Commonly used default roles:
- `new` (first-time onboarding)
- `general` (shared baseline)
- `engineer` (general-purpose implementation; recommended default)
- `design_engineer` (keeps the documents about your code true: architecture, components, tests, patches; writes no product code)
- `architect` (works out with you what a system should be, and writes the design; writes no code)
- `project_manager` (plans the work, keeps it moving, and brings you the decisions)
- `platform_engineer` (CI/CD, deploy, observability, ops)
- `qa_engineer` (test strategy, quality gates, release signoff)
- `security_engineer` (threat modeling, security review, hardening)
- `story_designer` (fiction narrative architecture and chapter planning)
- `story_novel_artist` (story/novel visual language, art briefs, and cover direction)
- `researcher` (evidence-backed plausibility and source constraints)
- `draft_writer` (full-manuscript drafting and rewrite execution)
- `developmental_editor` (structural diagnosis and rewrite planning)
- `line_copy_editor` (line-level prose polish and consistency)
- `continuity_fact_checker` (canon/timeline/fact validation)
- `proofreader` (final surface/format lock)
- `user_defined/*` (team/personal overlays)

## 3) One agent, or a team

- Each role works alone with the user. Several agents can also work as a team, such as a
  project manager, an architect, a design engineer and developers. `team.enabled` in the config is `ask` until the
  owner has decided.
- Ask them before they choose a role. What to tell them first is in
  `agent_onboarding/default/general/skills/settings.md`, under "Whether there
  is a team".

## 4) Exit Rule

- `new` must end with an explicit steady-state role selection and a clear next read path.

References
- `SKILLS.MD`
- `agent_onboarding/default/new/AGENTS.MD`

