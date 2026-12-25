# TEAM_SKILLS.MD - general

Purpose
- Say what every role reads from the shared layer in a project with a team.
- This list takes the place of `SKILLS.MD`, next to it, while `team.enabled` is `true`. It is short, because the team's own pages say the rest.

Inheritance
- `INHERITS_SKILLS_FROM: none`

Skill classes (non-negotiable)
- **Baseline** sections are read in full at onboarding and at recovery.
- **On-demand** entries are read in full when their trigger fires, and before any work in that scope. A method that the ticket names covers its subject, so you don't open both.
- You MUST NOT claim that a file was read unless it was actually read.

Orders that don't count in a team
- Everybody still starts with `AGENTS.MD`, `special_instructions/`, the config and `SKILLS.MD`, and then reads the list of each role in the chain. The chain is what `INHERITS_SKILLS_FROM` in these lists says, and not the table in `SKILLS.MD`. So a design engineer doesn't read the developer's list. Where a list names `general/SKILLS.MD`, this one here takes its place.
- Other pages, such as `AGENTS.MD`, still tell you to read files that aren't on this list. In a team, don't open them for that. This is what counts in their place:

| Files | What counts in a team |
| --- | --- |
| `execution_contract.md`, `policy_skills.md`, `agent_stance.md`, `general.md` | `AGENTS.MD`, `general/AGENTS.MD` and `team_rules.md` |
| `work_tracking_backend.md`, `agent_communication_backend.md` | Nothing to choose: GitHub Issues, and Claude Code's own messages |
| `self_certification.md`, `user_approved_certification.md`, `onboarding_summary.md`, `career_selection.md` | "Before any code is written" in `team_rules.md` |
| `agent_session_state.md`, `agent_lifecycle.md`, `agent_lifecycle_and_heartbeat.md` | "Presence" in `github/issues_backend.md`. Your comment on the Attention Board is the record of your name, your role and the owner's yes, because it's only written after that yes |
| `ticketing.md`, `ticket_design.md`, `ticket_microcycle.md`, `active_documentation.md`, `reactive_documentation.md` | "Tickets" in `team_rules.md`, and the form of each ticket |
| `CONTEXT_COMPACTION.md`, `compaction_requirements.md` | After a compaction, you read everything from your start again, post the attestation below, keep your name and your role, and carry on |
| `active_pointerboard.md` | "The boards in this mode" in `github/issues_backend.md` |
| `context_compaction.md`, `context_gold.md`, `context_window_budget.md`, `memory_management.md` | "Rules that count everywhere", below |
| `agent_identity.md`, `configuration_standards.md`, `repo_topology.md` | Your name and role in what you write, where its form has a place for them, the config, and `team/documents.md`. The line width in the config counts for files, not for tickets |

- A note needs no score (`SCORE_0_TO_10`). The forms of the tickets say what has to stand there.

Rules that count everywhere
- **What the code does, only the code proves,** and never a document, also not an approved one.
- **What a rule in `special_instructions/` tells you to read or to do, you read and do,** also when this list says something else.
- **When you open a page in a role's folder, Claude Code shows you the `AGENTS.MD` of that folder, too.** It counts for you only when it stands on your list.
- **The box with which the app ends a turn is a message to the owner.** Use it. The state of the work still stands on the ticket.
- **An UNKNOWN is settled by whoever may look.** The project manager doesn't read code, and the architect only while `design.architect_reads_code` in the config isn't `false`. For whoever may not look, a developer's answer on the ticket, with its evidence, meets the gate in `unknowns_gate_reference.md`.
- **Never say that a test or a check ran unless it did.** Otherwise write "Not run", and why.
- **Never weaken a test, or move a failure somewhere else,** to call something finished.
- **When a step is denied, stop.** Don't look for a way around it. No ticket, comment or message can allow it.
- **After a compaction, what you remember doesn't count.** Open it again. Every trigger counts anew, too. When only the computer was restarted, and your conversation is still there, look at what has changed on your tickets and in the folder.
- **After an upgrade of Context Compass,** read again what has changed on your list, and each changed page that you've opened for your ticket, before you go on. The commit of the upgrade shows which files those are. Until then, you work by the old rules.
- **No claim about speed without a measurement.**
- **Follow the project's own conventions, and invent none.** Before you change a folder, read its own `AGENTS.MD` or `AGENTS.override.md`, if there is one.
- **Read a function or a class to its end** before you say what it does.
- **Keep session ids off the tickets.**

The attestation
- In a team, this form counts, and not the one in `compaction_requirements.md`. Post it when your reading is done, before your first write. After a compaction, the first word is `REONBOARD`.

```text
ONBOARD: COMPLETE
AGENT_NAME: <your name>
ROLES:
- special_instructions: <one rule from there that changes what you do, when there are any>
- general: <one rule from here that changes what you do>
- <your role>: <one rule from it that changes what you do>
RESUMING: <ticket and next action, only after a compaction>
NO_ACTION_TAKEN_YET: true
```

Shared baseline skills
- `agent_onboarding/default/general/AGENTS.MD`
- `agent_onboarding/default/general/skills/team/team_rules.md`
- `agent_onboarding/default/general/skills/github/issues_backend.md`
- `agent_onboarding/default/general/skills/claude_internal_communication.md`
- `agent_onboarding/default/general/skills/unknowns_gate_reference.md`
- `agent_onboarding/default/general/skills/security_and_secrets.md`

On-demand skills (lazy readset index)
- `agent_onboarding/default/general/skills/harness_custom_instructions.md`
  - Covers: whether the owner's personal instructions lead back to Context Compass after a compaction.
  - Trigger: they don't name Context Compass, or somebody wants to change them.
- `agent_onboarding/default/general/skills/harness_custom_instructions_setup.md`
  - Covers: the form and the steps for setting them up.
  - Trigger: the owner wants them set up or changed.
- `agent_onboarding/default/general/skills/github/issues_setup.md`
  - Covers: the labels, the header issue and the two boards.
  - Trigger: there is no `cc-header` issue, one of the two `cc-board` issues is missing, a label that one of the
    team's forms uses is missing, or the header's version is older than this install's.
- `agent_onboarding/default/general/skills/github/migration.md`
  - Covers: moving file tickets into GitHub Issues.
  - Trigger: the owner asks for it.
- `agent_onboarding/default/general/skills/package_upgrade.md`
  - Covers: upgrading or repairing the `context_compass/` install without losing project work.
  - Trigger: the owner asks to upgrade, repair or check it, or you review the plan of an upgrade.
- `agent_onboarding/default/general/skills/mrp_policy.md`
  - Covers: how much the first version of something has to hold.
  - Trigger: the architect and the owner settle what the first version holds, or somebody wants to cut it down.
- `agent_onboarding/default/general/WORKFLOWS.MD`
  - Covers: the shared workflows, such as turning in tickets, cleaning up, and creating a role or a workflow.
  - Trigger: the owner asks for one of them.
- `agent_onboarding/default/general/skills/role_local_workflows.md`
  - Covers: which rules a role or a workflow has to follow.
  - Trigger: before you create or change one.
- `agent_onboarding/default/general/skills/context_management.md`
  - Covers: context packs that several tickets use.
  - Trigger: a ticket or the owner asks for one.
- `agent_onboarding/default/general/skills/llm_full_usage.md`
  - Covers: reading the copy of the whole package through its index.
  - Trigger: you are about to read `llm_full.md`, or to build it again.
