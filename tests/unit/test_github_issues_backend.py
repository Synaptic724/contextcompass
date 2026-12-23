"""Contracts for the github_issues backend: tickets and every board in GitHub Issues.

These check the shipped routing and guidance, not a live GitHub account.
"""

from __future__ import annotations

import re

import pytest

from conftest import PKG_ROOT, TEAM_ONLY_ROLES, is_a_teams
from reading_routes import RouteError, boards_for, configured_backends, registry, requirements
from ticket_backend import BACKENDS, ISSUE_BACKENDS, BackendConfigError, backend_from_yaml
from ticket_design import bundle

pytestmark = pytest.mark.unit

GENERAL = "agent_onboarding/default/general/"
BACKEND_SKILL = GENERAL + "skills/github/issues_backend.md"
SETUP_SKILL = GENERAL + "skills/github/issues_setup.md"
HEADER = "templates/github_issues_header.md"
ATTENTION = "templates/github_issues_attention_board.md"
PLAN = "templates/github_issues_plan_board.md"
MIGRATION = GENERAL + "skills/github/migration.md"
LOCAL_BOARD_READS = {
    "attention_board.md", "mailbox_board.md", "issue_board.md",
    GENERAL + "skills/mailbox_protocol.md",
    GENERAL + "skills/github/codex_plugin.md", GENERAL + "skills/github/workflow.md",
}


def read(path):
    return (PKG_ROOT / path).read_text(encoding="utf-8")


def section(path, heading):
    """One '## ' section of a shipped document, with its line breaks flattened."""
    return " ".join(read(path).split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0].split())


def shipped_text():
    """Every shipped instruction or setting file and its text, without the generated manifest."""
    for path in sorted(PKG_ROOT.rglob("*")):
        rel = path.relative_to(PKG_ROOT).as_posix()
        if path.suffix.lower() in (".md", ".yaml") and rel != "MANIFEST.md":
            yield rel, path.read_text(encoding="utf-8")


def route(role, ticket, communication, event="onboard"):
    result = requirements(PKG_ROOT, registry(PKG_ROOT), role, ticket, communication, event, [])
    eager = {item["path"] for item in result["required"]}
    lazy = {item["path"] for item in result["optional"] if item["state"] == "on_demand"}
    return result["role_chain"], eager, lazy


def test_selector_accepts_github_issues_and_still_refuses_legacy_github():
    assert BACKENDS == ("local", "github_codex_plugin", "github_issues")
    assert ISSUE_BACKENDS == ("github_codex_plugin", "github_issues")
    assert backend_from_yaml("work_tracking:\n  backend: github_issues\n") == "github_issues"
    assert backend_from_yaml("work_tracking:\n  backend: 'github_issues' # boards too\n") == "github_issues"
    with pytest.raises(BackendConfigError, match="legacy github is ambiguous"):
        backend_from_yaml("work_tracking:\n  backend: github\n")
    assert boards_for("github_issues") == "github"
    assert boards_for("local") == boards_for("github_codex_plugin") == "local"


@pytest.mark.parametrize("role", sorted(set(registry(PKG_ROOT)) - TEAM_ONLY_ROLES))
@pytest.mark.parametrize("event", ["onboard", "reonboard"])
def test_github_issues_reads_no_local_board_and_loads_its_baseline(role, event):
    chain, eager, _ = route(role, "github_issues", "mailbox", event)
    assert not eager & LOCAL_BOARD_READS, (role, sorted(eager & LOCAL_BOARD_READS))
    if "general" in chain:
        assert BACKEND_SKILL in eager
        assert GENERAL + "skills/agent_session_state.md" in eager


@pytest.mark.parametrize("ticket", ["local", "github_codex_plugin"])
@pytest.mark.parametrize("communication", ["mailbox", "codex_mcp", "claude_internal_communication"])
def test_local_board_backends_still_read_their_boards(ticket, communication):
    _, eager, _ = route("engineer", ticket, communication)
    assert {"attention_board.md", "mailbox_board.md"} <= eager
    assert BACKEND_SKILL not in eager
    assert (GENERAL + "skills/mailbox_protocol.md" in eager) == (communication == "mailbox")
    assert ("issue_board.md" in eager) == (ticket == "github_codex_plugin")


def test_transport_selection_inside_github_issues():
    _, mailbox, _ = route("engineer", "github_issues", "mailbox")
    _, mcp, _ = route("engineer", "github_issues", "codex_mcp")
    assert GENERAL + "skills/mailbox_protocol.md" not in mailbox | mcp
    assert GENERAL + "skills/codex_mcp.md" in mcp
    assert GENERAL + "skills/codex_mcp.md" not in mailbox
    assert mcp - mailbox == {GENERAL + "skills/codex_mcp.md"}


def test_setup_is_a_lazy_entry_with_its_own_trigger():
    _, eager, lazy = route("general", "github_issues", "mailbox")
    assert SETUP_SKILL in lazy and SETUP_SKILL not in eager
    index = read(GENERAL + "SKILLS.MD")
    entry = index.split(f"- `{SETUP_SKILL}`", 1)[1].split("\n- `", 1)[0]
    assert "Covers:" in entry and "Trigger:" in entry and "cc-header" in entry and "cc-board" in entry


def test_configured_backends_reads_the_new_value(tmp_path):
    (tmp_path / "config").mkdir()
    config = tmp_path / "config/context_compass_config.yaml"
    config.write_text("work_tracking:\n  backend: github_issues\n  github_issues:\n"
                      "    repository: owner/repo\nagent_communication:\n  backend: codex_mcp\n",
                      encoding="utf-8")
    assert configured_backends(tmp_path) == ("github_issues", "codex_mcp")
    config.write_text("work_tracking:\n  backend: github\n", encoding="utf-8")
    with pytest.raises(RouteError):
        configured_backends(tmp_path)


def test_shipped_config_offers_the_mode_but_stays_local():
    config = read("config/context_compass_config.yaml")
    assert "backend: local # local | github_codex_plugin | github_issues" in config
    block = config.split("  github_issues:\n", 1)[1].split("\n\n", 1)[0]
    assert 'repository: ""' in block
    assert backend_from_yaml(config) == "local"


def test_backend_skill_describes_mechanics_not_tools():
    text = read(BACKEND_SKILL)
    flat = " ".join(text.split())
    for phrase in ("raise the gap to your owner", "no write lock", "last-edited time",
                   "edit history", "one at a time", "65,536", "80 a minute",
                   "earliest `primary` claim", "cc-promoted-through", "<!-- cc-card: <AGENT_NAME> -->",
                   "<!-- cc-event: <type> <AGENT_NAME> -->", "Check out", "stale", "`cc-board`",
                   "agent_session_state.md", "github/issues_setup.md"):
        assert phrase in flat, phrase
    assert not re.search(r"\bgh\b|github_update_issue|github_create_issue|curl|GraphQL|REST", text)


@pytest.mark.parametrize("board", ["attention_board.md", "issue_board.md", "mailbox_board.md",
                                   "artifact_board.md", "context_management/context_board.md"])
def test_every_local_board_has_a_github_form(board):
    table = read(BACKEND_SKILL).split("## The boards in this mode", 1)[1].split("\n## ", 1)[0]
    assert f"| `{board}`" in table
    if board == "issue_board.md":
        assert "active only when `work_tracking.backend: github_codex_plugin`" in read(board)
    else:
        assert "Unused in `github_issues` mode" in read(board)


def test_each_agent_keeps_one_comment_on_each_board():
    rules = section(BACKEND_SKILL, "The boards in this mode")
    for phrase in ("labelled `cc-board`", "one comment on each", "edit it in place",
                   "<!-- cc-board: <AGENT_NAME> -->", "- **Attention Board**", "- **Plan Board**",
                   "last ten finished", "Listing a ticket does not claim it", "belong on the ticket"):
        assert phrase in rules, phrase
    assert "- #120 started 2026-01-30 09:10, finished 2026-01-30 16:40" in rules


def test_a_ticket_that_waits_for_the_owner_says_so_on_either_board():
    """The owner sees what needs them, since when and what for, without opening each ticket."""
    mark = "**waiting for the owner** since 2026-01-31 15:10: "
    rules = section(BACKEND_SKILL, "The boards in this mode")
    assert "- #123 started 2026-01-31 14:05, " + mark in rules
    rule = rules.split("- **Waiting for the owner**", 1)[1].split(" - ", 1)[0]
    for phrase in ("you hold or filed", "on either board", "the time it started waiting", "what is needed",
                   "has no line yet, add it", "whose agent has left", "Leave out what the owner has parked",
                   "once it is settled"):
        assert phrase in rule, phrase
    assert mark in read(ATTENTION) and mark in read(PLAN)
    assert "| What waits for the owner |" in read(HEADER)


def test_agents_find_their_comments_by_marker_not_as_the_last_one():
    """Agents share an account, so "my last comment" can be another agent's."""
    rules = section(BACKEND_SKILL, "Writing without collisions")
    card = rules.split("**Your card and board comments**", 1)[1].split(" - **", 1)[0]
    assert "by their marker" in card and 'never as "my last comment"' in card


def test_an_unfinished_line_is_the_active_row_that_allows_work():
    rules = section(BACKEND_SKILL, "The boards in this mode")
    assert "| `attention_board.md` active row | a line with no finish time" in rules
    whole = " ".join(read(BACKEND_SKILL).split())  # the section holds a "## Route" example
    gate = whole.split('"an active attention row routing to the ticket" is ', 1)[1]
    assert gate.startswith("a line for it with no finish time in your Attention Board comment")
    assert "finish time" in section(BACKEND_SKILL, "Tickets")
    assert "both boards" in section(BACKEND_SKILL, "Recovery")


def test_presence_is_on_the_attention_board_and_an_agent_issue_is_only_an_inbox():
    presence = section(BACKEND_SKILL, "Presence")
    assert "the name line of your Attention Board comment" in presence
    assert "**Messages** (`mailbox` transport only)" in presence and "need no agent issue" in presence
    stale = presence.split("**Stale agents.**", 1)[1]
    assert "`break` its claims" in stale and "Leave its comments alone" in stale
    inbox = section(SETUP_SKILL, "Agent issue")
    assert inbox.startswith("Only with the `mailbox` transport")
    assert not re.search(r"session_key|checked_in_at|last_checked|presence:", inbox)
    assert "`cc-agent` when messages use the `mailbox` transport" in section(SETUP_SKILL, "Labels")
    state = " ".join(read(GENERAL + "skills/agent_session_state.md").split())
    assert "In `github_issues` mode the store is your comment on the Attention Board" in state


@pytest.mark.parametrize("path, purpose", [(ATTENTION, "What each agent is working on"),
                                           (PLAN, "What each agent does next, in order")])
def test_board_templates_are_short_and_show_the_comment(path, purpose):
    text = read(path)
    flat = " ".join(text.split())
    assert flat.startswith(purpose) and "this text stays as it is" in flat
    assert "<!-- cc-board: AGENT_NAME -->\n**AGENT_NAME**" in text
    assert BACKEND_SKILL in text and len(text) < 900
    if path == ATTENTION:
        example = text.split("```text\n", 1)[1].split("```", 1)[0].replace("AGENT_NAME", "<AGENT_NAME>")
        assert example in read(BACKEND_SKILL), "the board and the rules show different comments"


def test_setup_creates_both_boards_but_asks_before_adding_a_second_one():
    boards = section(SETUP_SKILL, "Boards")
    for phrase in (f"`{ATTENTION}`", f"`{PLAN}`", "`cc-board`", "Pin", "ask your owner which one to use",
                   "`duplicate`", "Leave the comments alone"):
        assert phrase in boards, phrase
    header = " ".join(read(HEADER).split())
    assert "the Attention Board" in header and "the Plan Board" in header
    moving = section(SETUP_SKILL, "Moving from local boards")
    assert "both boards" in moving and "`ready`" in moving


def test_the_old_active_label_is_only_named_where_a_project_drops_it():
    assert [rel for rel, text in shipped_text() if "cc-active" in text] == [SETUP_SKILL]
    dropping = section(SETUP_SKILL, "Projects set up before 2.24.1")
    assert dropping.count("cc-active") == read(SETUP_SKILL).count("cc-active")
    assert "On the owner's word" in dropping


def test_the_comment_boards_exist_only_in_github_issues_mode():
    """Local boards and the plugin mode keep working as before.

    A team works only with GitHub Issues, so its files need not repeat the condition.
    """
    own = {BACKEND_SKILL, SETUP_SKILL, HEADER, ATTENTION, PLAN}
    named = []
    for rel, text in shipped_text():
        exempt = rel in own or is_a_teams(rel)
        for passage in re.split(r"\n\s*\n|\n(?=[-*] |\d+[.)] |\|)", text) if not exempt else ():
            if re.search(r"cc-board|Plan Board|Attention Board (?:comment|issue)|on the Attention Board", passage):
                assert "github_issues" in passage, (rel, passage)
                named.append(rel)
    assert named, "no shared document points at the boards, so this checked nothing"
    for role in sorted(set(registry(PKG_ROOT)) - TEAM_ONLY_ROLES):     # a team always uses github_issues
        for ticket in ("local", "github_codex_plugin"):
            _, eager, _ = route(role, ticket, "claude_internal_communication")
            assert not eager & own, (role, ticket)


def test_header_template_keeps_managed_rules_and_owner_notes_apart():
    text = read(HEADER)
    assert text.startswith("<!-- cc-header-version: <VERSION> -->\n")
    assert "<REPOSITORY>" in text
    managed = text.split("<!-- BEGIN MANAGED: header -->", 1)[1].split("<!-- END MANAGED: header -->", 1)[0]
    assert "earliest `primary` claim" in " ".join(managed.split())
    notes = text.split("<!-- BEGIN USER-DEFINED: notes -->", 1)[1].split("<!-- END USER-DEFINED: notes -->", 1)[0]
    assert notes == "\n"
    assert text.index("<!-- END MANAGED: header -->") < text.index("<!-- BEGIN USER-DEFINED: notes -->")


def test_root_policy_routes_github_issues_through_the_backend_skill():
    policy = " ".join(read("AGENTS.MD").split())
    assert "In `github_issues` mode, tickets and every board live in GitHub Issues" in policy
    assert BACKEND_SKILL in policy
    assert "resolve `local`, `github_codex_plugin` or `github_issues` before reading ticket state" in policy


def test_backend_skill_states_body_and_comment_size_limits():
    """Creating an issue over 65,536 characters fails while an edit reaches 262,144."""
    flat = " ".join(read(BACKEND_SKILL).split())
    rule = flat.split("**Size.**", 1)[1].split("## Claims", 1)[0]
    for phrase in ("comment holds up to 65,536", "refuses to create an issue", "262,144",
                   "short body that carries its ID", "first edit", "promotes any pending comments",
                   "verbatim and in order", "moves the promotion stamp past those comments"):
        assert phrase in rule, phrase


def test_moving_boards_labels_ticket_issues_and_marks_retired_boards():
    flat = " ".join(read(SETUP_SKILL).split())
    section = flat.split("## Moving from local boards", 1)[1]
    for phrase in ("Every ticket Issue carries `cc-epic`", "skip empty regions and bare headings",
                   "lists Issue URLs, not file paths", "unless the section already lists it",
                   "own setup notes", "moved to GitHub Issues", "header issue's link"):
        assert phrase in section, phrase
    assert section.index("Show the owner the result") < section.index("Leave the local board files in place")


def test_migration_moves_local_and_plugin_tickets_into_github_issues():
    text = read(MIGRATION)
    local = " ".join(text.split("## Moving local tickets into github_issues", 1)[1].split("\n## ", 1)[0].split())
    for phrase in ("owner requests the move", "changes last", "outside `completed/` and `archive/`",
                   "parents before children", "Search for each ID first", "65,536",
                   "(`issues_backend.md`, Size)", "ID-to-URL", "(#12)", "`path:12-34` unchanged",
                   "every line present in order", "`issues_setup.md`", "first line linking its Issue"):
        assert phrase in local, phrase
    assert local.index("set the backend") < local.index("first line linking its Issue")
    plugin = " ".join(text.split("## Moving from github_codex_plugin to github_issues", 1)[1]
                      .split("\n## ", 1)[0].split())
    for phrase in ("`issues_repository`", "`cc-task`", "Ticket bodies stay as they are"):
        assert phrase in plugin, phrase
    entry = read(GENERAL + "SKILLS.MD").split(f"- `{MIGRATION}`", 1)[1].split("\n- `", 1)[0]
    assert "`github_issues`" in entry and "Covers:" in entry and "Trigger:" in entry


def test_ticket_design_bundle_uses_the_issues_backend_guidance():
    text = bundle(PKG_ROOT, "task", "github_issues")
    sources = set(re.findall(r"<!-- SOURCE: ([^;]+);", text))
    assert BACKEND_SKILL in sources
    assert GENERAL + "skills/github/codex_plugin.md" not in sources
    assert GENERAL + "skills/ticketing_skill_contract.md" not in sources
    assert '"backend": "github_issues"' in text
