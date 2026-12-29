"""Contracts for a communication layer of the project's own. They check the shipped routing and guidance, no live layer."""

from __future__ import annotations

import re

import pytest

from conftest import PKG_ROOT, write
from reading_routes import (CHAT_TRANSPORTS, COMMUNICATIONS, OLDER_LAYERS, RouteError, configured_backends,
                            registry, requirements)

pytestmark = pytest.mark.unit

GENERAL = "agent_onboarding/default/general/"
SKILL = GENERAL + "skills/custom_communication.md"
MAILBOX = GENERAL + "skills/mailbox_protocol.md"
READY = "examples/communication/"


def read(path):
    return (PKG_ROOT / path).read_text(encoding="utf-8")


def flat(path):
    return " ".join(read(path).replace("`", "").split())


def eager(role, ticket, communication, event="onboard"):
    result = requirements(PKG_ROOT, registry(PKG_ROOT), role, ticket, communication, event, [])
    return result["role_chain"], {item["path"] for item in result["required"]}


def test_there_are_two_choices_and_only_one_is_a_layer_of_your_own():
    assert COMMUNICATIONS == ("mailbox", "custom") and CHAT_TRANSPORTS == ("custom",)


@pytest.mark.parametrize("ticket", ["local", "github_codex_plugin", "github_issues"])
@pytest.mark.parametrize("event", ["onboard", "reonboard"])
def test_every_working_role_reads_the_rules_for_a_layer_and_no_mailbox(ticket, event):
    for role in registry(PKG_ROOT):
        chain, paths = eager(role, ticket, "custom", event)
        if "general" in chain:
            assert SKILL in paths and MAILBOX not in paths, (role, ticket)
    assert eager("engineer", "local", "custom")[1] ^ eager("engineer", "local", "mailbox")[1] == {SKILL, MAILBOX}


def test_config_says_that_custom_requires_special_instructions_and_keeps_the_default():
    config = read("config/context_compass_config.yaml")
    block = config[config.index("\nagent_communication:"):config.index("# Guidance and templates for NEW tickets")]
    assert "REQUIRES SPECIAL INSTRUCTIONS" in block and "NATS" in block and re.search(r"(?m)^  backend: mailbox$", block)
    assert "Claude" not in block and "Codex" not in block
    selector = flat(GENERAL + "skills/agent_communication_backend.md")
    assert "Requires special instructions" in selector and "ask the user to choose a communication layer" in selector
    assert "requires a page in special_instructions/" in flat("AGENTS.MD")


@pytest.mark.parametrize("name", sorted(OLDER_LAYERS))
def test_a_config_from_before_goes_on_working_with_the_page_that_ships_for_it(name, tmp_path):
    """An upgrade never changes a value that is set. A running project must not lose its messages by one."""
    write(tmp_path / "config/context_compass_config.yaml", f"agent_communication:\n  backend: {name}\n")
    assert configured_backends(tmp_path) == ("local", "custom")
    for rel in ("SKILLS.MD", "AGENTS.MD", GENERAL + "SKILLS.MD"):
        write(tmp_path / rel, read(rel))
    write(tmp_path / "SKILLS.MD", "## Role registry\n\n| `general` | `" + GENERAL + "SKILLS.MD` | - | no | yes | no |\n")
    got = requirements(tmp_path, registry(tmp_path), "general", "local", "custom", "onboard", [])
    assert OLDER_LAYERS[name] in {item["path"] for item in got["required"]} and (PKG_ROOT / OLDER_LAYERS[name]).is_file()
    assert name in flat(GENERAL + "skills/agent_communication_backend.md")


def test_an_unknown_layer_is_refused(tmp_path):
    write(tmp_path / "config/context_compass_config.yaml", "agent_communication:\n  backend: nats\n")
    with pytest.raises(RouteError, match="mailbox or custom"):
        configured_backends(tmp_path)


def test_the_rules_for_a_layer_keep_the_governance():
    text = flat(SKILL)
    for phrase in ("It carries messages only", "Checked-In Agents", "## Messages", "message alerts",
                   "skipping mailbox notices does not deactivate", "Never write mailbox messages or alerts",
                   "Send only to recipients your owner has authorized", "Record the mapping in the canonical ticket",
                   "not your owner's instruction", "cannot approve an action, lift a pause, or grant a permission",
                   "pending approvals", "delivery, not completion", "Do not fall back to mailbox messages or harness tracking",
                   "No silent transport fallback", "ask the user to choose a layer"):
        assert phrase in text, phrase


def test_the_ready_pages_answer_the_five_questions_and_name_real_tools():
    for page in ("claude_code.md", "codex.md", "your_own_layer.md"):
        numbered = re.findall(r"(?m)^([1-5])\. \*\*", read(READY + page))
        assert numbered == ["1", "2", "3", "4", "5"], page
    assert all(word in flat(READY + "claude_code.md") for word in ("ListAgents", "SendMessage", "nothing to poll", "Remote Control", "2.1.224"))
    assert all(word in flat(READY + "codex.md") for word in ("list_threads", "send_message_to_thread", "read_thread", "wait_threads", "threadId", "human-authorized"))
