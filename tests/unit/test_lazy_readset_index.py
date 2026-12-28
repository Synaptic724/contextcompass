"""Lazy readset contracts: every On-demand entry is indexed and never loads eagerly."""

from __future__ import annotations

import pytest

from conftest import NEW_ROLES, PKG_ROOT
from reading_routes import configured_reading_mode, manifest, registry, requirements

pytestmark = pytest.mark.unit

GENERAL = "agent_onboarding/default/general/"
TICKETS = ("local", "github_codex_plugin", "github_issues")
COMMUNICATIONS = ("mailbox", "codex_mcp", "claude_internal_communication")


def lazy_entries():
    """Yield (role, entry, lines) for every On-demand entry in a registered manifest."""
    for role, row in sorted(registry(PKG_ROOT).items()):
        lines = (PKG_ROOT / row["path"]).read_text(encoding="utf-8-sig").splitlines()
        for entry in manifest(PKG_ROOT, row["path"])["entries"]:
            if entry["state"] == "on_demand":
                yield role, entry, lines


def sub_items(lines, entry_line):
    """Indented lines directly under a 1-based entry line, stripped."""
    items = []
    for line in lines[entry_line:]:
        if not line.startswith("  "):
            break
        items.append(line.strip())
    return items


def eager_and_lazy(role, ticket, communication):
    route = requirements(PKG_ROOT, registry(PKG_ROOT), role, ticket, communication, "onboard", [])
    eager = {item["path"] for item in route["required"]}
    lazy = {item["path"] for item in route["optional"] if item["state"] == "on_demand"}
    return eager, lazy


def test_shipped_config_defaults_to_lean_and_full_adds_every_lazy_entry():
    assert configured_reading_mode(PKG_ROOT) == "lean"
    roles = registry(PKG_ROOT)
    lean = requirements(PKG_ROOT, roles, "engineer", "local", "mailbox", "onboard", [])
    full = requirements(PKG_ROOT, roles, "engineer", "local", "mailbox", "onboard", [], reading_mode="full")
    lazy = {item["path"] for item in lean["optional"] if item["state"] == "on_demand"}
    assert lazy and lazy <= {item["path"] for item in full["required"]}
    assert not any(item["state"] == "on_demand" for item in full["optional"])


@pytest.mark.parametrize("ticket", TICKETS)
def test_no_role_requires_a_large_system_document_whole(ticket):
    """Required system reading is the indexes. The large documents behind them are
    reached by slicing through those indexes."""
    whole = {"system_docs/src_architecture.md", "system_docs/src_components.md", "system_docs/src_graph.md"}
    for role in registry(PKG_ROOT):
        eager, _ = eager_and_lazy(role, ticket, "mailbox")
        assert not eager & whole, (role, sorted(eager & whole))


def test_every_lazy_entry_says_what_it_covers_and_what_loads_it():
    found = list(lazy_entries())
    assert found, "no lazy entries found"
    for role, entry, lines in found:
        items = sub_items(lines, entry["line"])
        covers, trigger = (any(item.startswith(f"- {what}:") for item in items) for what in ("Covers", "Trigger"))
        # Every role reads its whole list at each start, so the two long lists keep to the trigger
        # when the name of the file says what it covers. An index of the cache can do without a
        # trigger: it names its skills, and opens when somebody names one of them.
        long_list = role in NEW_ROLES
        assert covers or long_list, (role, entry["path"])
        assert trigger or (long_list and covers and entry["path"].endswith("/INDEX.md")), (role, entry["path"])
        assert (PKG_ROOT / entry["path"]).exists(), (role, entry["path"])


@pytest.mark.parametrize("ticket", TICKETS)
@pytest.mark.parametrize("communication", COMMUNICATIONS)
def test_lazy_paths_never_load_eagerly(ticket, communication):
    for role in registry(PKG_ROOT):
        eager, lazy = eager_and_lazy(role, ticket, communication)
        assert not eager & lazy, (role, sorted(eager & lazy))


def test_general_keeps_the_loop_eager_and_procedures_lazy():
    eager, lazy = eager_and_lazy("general", "local", "mailbox")
    moved = {
        GENERAL + "skills/ticket_closure_attention_sync.md",
        GENERAL + "workflows/start_context_compass_work.md",
        GENERAL + "workflows/turn_in_selected_tickets.md",
        GENERAL + "workflows/cleanup_context_compass.md",
        GENERAL + "workflows/sync_attention_board.md",
        GENERAL + "skills/package_upgrade.md",
        GENERAL + "skills/context_management.md",
        GENERAL + "skills/harness_custom_instructions_setup.md",
        "artifact_board.md",
        "context_management/context_board.md",
    }
    assert moved <= lazy
    assert not moved & eager
    loop = (
        GENERAL + "skills/ticketing.md",
        GENERAL + "skills/workflow.md",
        GENERAL + "skills/ticket_microcycle.md",
        GENERAL + "skills/active_pointerboard.md",
        GENERAL + "skills/active_documentation.md",
        GENERAL + "skills/compaction_requirements.md",
        GENERAL + "skills/harness_custom_instructions.md",
        "attention_board.md",
    )
    for path in loop:
        assert path in eager, path


def test_the_design_engineer_reads_what_it_needs_to_keep_the_documents_true():
    """Lazy, the guides were often never opened. The rest says what makes it open, and that it has to be read."""
    design = "agent_onboarding/default/design_engineer/"
    eager, lazy = eager_and_lazy("design_engineer", "local", "mailbox")
    daily = {design + "skills/" + name for name in (
        "src_architecture_instructions.md", "src_components_instructions.md", "system_document_build.md",
        "context_protocol.md", "documentation_standards.md", "patch_framework_design.md",
        "architecture_patch_contracts.md", "component_patch_contracts.md", "code_description_patch_contracts.md",
        "working/update_after_a_change.md", "working/write_the_first_docs.md")}
    daily.add(design + "policies/system_document_quality_rubric.md")
    assert daily <= eager and not daily & lazy
    later = {design + "skills/" + name for name in (
        "tests_architecture_instructions.md", "tests_components_instructions.md", "src_graph_generation.md",
        "working/revive_old_documents.md", "system_design_method.md", "architecture_tradeoffs.md")}
    assert later <= lazy and not later & eager
    assert not {p for p in eager if p.startswith("agent_onboarding/default/engineer/")}, "it writes no product code"
    skills, agents = ((PKG_ROOT / design / name).read_text(encoding="utf-8") for name in ("SKILLS.MD", "AGENTS.MD"))
    assert "A trigger is an order, and not an offer." in skills and "Read for this:" in skills and "Read for this:" in agents


def test_engineer_loads_system_doc_guides_and_procedures_lazily():
    engineer = "agent_onboarding/default/engineer/"
    eager, lazy = eager_and_lazy("engineer", "local", "mailbox")
    moved = {
        engineer + "skills/context_protocol.md",
        engineer + "skills/src_graph_usage.md",
        engineer + "skills/subjects/find_the_cause.md",
        engineer + "skills/subjects/changing_what_exists.md",
        engineer + "skills/cache/INDEX.md",
        engineer + "skills/patch_framework_gating.md",
        engineer + "skills/patch_artifact_consumption.md",
        engineer + "skills/system_orientation.md",
        engineer + "examples/artifact_workflow.md",
        engineer + "skills/package_maintenance.md",
    }
    assert moved <= lazy
    assert not moved & eager
    core = (
        engineer + "AGENTS.MD",
        engineer + "skills/engineer_execution.md",
        engineer + "skills/technical_expertise.md",
        engineer + "skills/subjects/patterns.md",
        engineer + "skills/subjects/who_owns_and_cleans_up.md",
        engineer + "skills/staleness_protocol.md",
        engineer + "behavioral_guidelines/task_execution_and_validation.md",
        "system_docs/system_docs_read_first.md",
    )
    for path in core:
        assert path in eager, path
    assert GENERAL + "skills/ticketing.md" in eager


def test_an_engineer_reads_the_documents_and_the_design_engineer_keeps_them():
    """Two roles that both edit them overwrite each other, and an engineer pays for guides that it doesn't need."""
    engineer, design = (PKG_ROOT / "agent_onboarding/default" / role for role in ("engineer", "design_engineer"))
    for name in ("system_document_build.md", "src_graph_generation.md", "documentation_standards.md"):
        assert (design / "skills" / name).is_file() and not (engineer / "skills" / name).exists(), name
    assert (engineer / "skills/context_protocol.md").is_file() and (engineer / "skills/src_graph_usage.md").is_file()
    report = (engineer / "skills/staleness_protocol.md").read_text(encoding="utf-8")
    assert "Don't edit the document" in report and "`Docs to update`" in report
    assert "tell the\n   user" in report, "without a design engineer, the user has to hear it"
    assert "`Docs to update`" in (PKG_ROOT / GENERAL / "skills/workflow.md").read_text(encoding="utf-8")


def test_a_python_developer_reads_its_whole_role_at_the_start_and_testing_above_all():
    """On demand, the testing pages were often never opened, and there were far too few tests."""
    python = "agent_onboarding/user_defined/synaptic_python_developer/"
    eager, lazy = eager_and_lazy("synaptic_python_developer", "local", "mailbox")
    core = {python + path for path in (
        "workflows/synaptic_python_developer_onboarding.md", "skills/testing/testing_overview.md",
        "skills/testing/pytest_unit.md", "skills/testing/mocking.md",
        "skills/python/hot_path_attribute_aliasing.md")}
    core |= {f"{python}skills/testing/{name}.md" for name in ("pytest_integration", "regression_tests", "evidence_reporting")}
    assert core <= eager and not core & lazy
    assert python + "skills/python/banned_patterns.md" in eager
    agents = (PKG_ROOT / (python + "AGENTS.MD")).read_text(encoding="utf-8")
    assert "### 5.12) Method Size Discipline" in agents and "### 5.3) Rich Docstrings Required" in agents
    assert 'report exactly `"Not run."`' in agents
    finishing = "agent_onboarding/user_defined/synaptic_finishing_developer/"
    eager, lazy = eager_and_lazy("synaptic_finishing_developer", "local", "mailbox")
    example = finishing + "examples/python/docstring_finishing_examples.py"
    assert example in lazy and example not in eager
    assert finishing + "skills/documentation/docstring_craft.md" in eager


def test_an_engineer_reads_its_testing_discipline_at_the_start():
    engineer = "agent_onboarding/default/engineer/"
    eager, lazy = eager_and_lazy("engineer", "local", "mailbox")
    assert engineer + "skills/testing_discipline.md" in eager
    assert engineer + "skills/testing_discipline.md" not in lazy
    agents = (PKG_ROOT / (engineer + "AGENTS.MD")).read_text(encoding="utf-8")
    assert "accompanied by tests unless explicitly exempted" in agents
    assert '"Not run."' in agents
    assert "Rank S" not in agents
    skill = (PKG_ROOT / (engineer + "skills/testing_discipline.md")).read_text(encoding="utf-8")
    assert "Rank S" in skill and "95%" in skill.replace("95 percent", "95%")
    assert ">= 10 tests per 100 LOC" in skill and ">= 20 tests per 100 LOC" in skill
    assert "See each new test fail first" in skill and "never from the code" in skill
