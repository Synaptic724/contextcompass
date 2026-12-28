"""A team's files: part of every install, and only the config switches the team on."""

import pathlib
import subprocess
import sys

import pytest

from conftest import PKG_ROOT, REPO_ROOT, TOOLS, is_a_teams, run_tool, write
from reading_routes import RouteError, chain, configured_team, registry

pytestmark = pytest.mark.integration

MANIFEST, UPDATER = TOOLS / "package_manifest.py", TOOLS / "update_context_compass.py"
CLEANUP, DUMP = TOOLS / "cleanup_context_compass.py", TOOLS / "build_llm_full.py"
CONFIG = "config/context_compass_config.yaml"
ROW = "| `{0}` | `{1}/{0}/SKILLS.MD` | - | {2} | yes | no |\n"
OWN_ROW = ROW.format("Architect", "agent_onboarding/user_defined", "yes")
OPEN, CLOSE = "<!-- BEGIN USER-DEFINED: project_roles -->\n", "<!-- END USER-DEFINED: project_roles -->\n"
ROLES = ("# SKILLS.MD\n\n## Role registry\n\n" + ROW.format("general", "agent_onboarding/default", "no")
         + "{table}\n### Your project's roles\n\n" + OPEN + "{own}" + CLOSE)
LIST = "- `INHERITS_SKILLS_FROM: none`\n"
ARCHITECT = "agent_onboarding/default/architect/SKILLS.MD"
TEAM_FILES = (ARCHITECT, "team_onboarding/default/software_development/engineer/team_developer.md",
              "team_onboarding/default/software_development/general/team/team_rules.md", "templates/issues/developer-design-ticket.md")


def snapshot(root: pathlib.Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


@pytest.fixture
def pair(manifested, tmp_path):
    """An install from before the team existed, and a new version that ships one."""
    new = tmp_path / "new"
    for rel, data in snapshot(manifested).items():
        write(new / rel, data.decode("utf-8"))
    write(new / "SKILLS.MD", ROLES.format(table=ROW.format("architect", "agent_onboarding/default", "no"), own=""))
    for rel in TEAM_FILES:
        write(new / rel, f"# {rel}\n{LIST}")
    write(new / CONFIG, (new / CONFIG).read_text(encoding="utf-8") + "\n# what a team is\nteam:\n  enabled: ask\n")
    assert run_tool(MANIFEST, "--root", new, "--version", "2.0.0").returncode == 0
    return manifested, new


def upgrade(install, new, mode="--apply"):
    return run_tool(UPDATER, "--install", install, "--new", new, mode)


def add_own_role(install, where="own"):
    """The project's own role, named like one of a team's but for the case of a letter."""
    write(install / "SKILLS.MD", ROLES.format(**{"table": "", "own": "", where: OWN_ROW}))
    write(install / "agent_onboarding/user_defined/Architect/SKILLS.MD", LIST)


def set_team(install, value):
    path = install / CONFIG
    text = path.read_text(encoding="utf-8")
    write(path, text.replace("  enabled: ask", f"  enabled: {value}").replace("  enabled: true", f"  enabled: {value}"))


def test_an_upgrade_brings_them_and_leaves_the_team_off(pair):
    install, new = pair
    done = upgrade(install, new)
    assert done.returncode == 0, done.stdout
    assert all((install / rel).read_bytes().replace(b"\r\n", b"\n") == (new / rel).read_bytes() for rel in TEAM_FILES)
    assert "  enabled: ask" in (install / CONFIG).read_text(encoding="utf-8") and configured_team(install) == "off"
    assert run_tool(MANIFEST, "--root", install, "--check").returncode == 0
    assert chain(install, registry(install), "architect")[0] == ["architect"], "it works alone, too"


def test_the_config_alone_switches_the_team_on(pair):
    install, new = pair
    upgrade(install, new)
    set_team(install, "true")
    assert configured_team(install) == "on"
    assert chain(install, registry(install), "architect", team="on")[0] == ["architect"]
    assert "replaced 0, added 0" in upgrade(install, new).stdout, "nothing more has to arrive"


def test_an_upgrade_brings_a_role_file_once_and_never_changes_it(pair):
    """What a role specializes in is chosen in the project. Losing it would send the role back to the start."""
    install, new = pair
    ours, theirs = "config/roles/architect.yaml", "config/roles/project_manager.yaml"
    for rel in (ours, theirs):
        write(new / rel, "design: []\n")
    assert run_tool(MANIFEST, "--root", new, "--version", "2.0.0").returncode == 0
    upgrade(install, new)
    assert (install / ours).read_text(encoding="utf-8") == "design: []\n"
    write(install / ours, "design: [code/layered]\n")
    write(install / "config/roles/our_own_role.yaml", "reads: []\n")
    (install / theirs).unlink()
    write(new / ours, "design: []\nreads: []\n")
    assert run_tool(MANIFEST, "--root", new, "--version", "2.1.0").returncode == 0
    assert upgrade(install, new).returncode == 0
    assert (install / ours).read_text(encoding="utf-8") == "design: [code/layered]\n"
    assert (install / "config/roles/our_own_role.yaml").is_file() and not (install / theirs).exists()


def test_a_missing_one_is_damage_that_a_repair_fixes(pair):
    install, new = pair
    upgrade(install, new)
    (install / TEAM_FILES[1]).unlink()
    assert run_tool(MANIFEST, "--root", install, "--check").returncode == 1
    assert run_tool(CLEANUP, "--target", install, "--reference", new, "--mode", "repair", "--apply").returncode == 0
    assert (install / TEAM_FILES[1]).is_file()


@pytest.mark.parametrize("where", ["table", "own"])
def test_without_a_team_a_project_keeps_its_own_role_of_that_name(pair, where):
    """Nobody should have to rename a role for a team they do not want. Before there
    was a table for a project's roles, people added the row to the package's."""
    install, new = pair
    add_own_role(install, where)
    for _ in range(2):
        assert upgrade(install, new).returncode == 0
        roles = registry(install)
        assert roles["Architect"]["path"].startswith("agent_onboarding/user_defined/") and "architect" not in roles
    write(install / "AGENTS.MD", "# damaged\n")
    assert run_tool(CLEANUP, "--target", install, "--reference", new, "--mode", "repair", "--apply").returncode == 0
    assert "Architect" in registry(install)
    assert (install / ARCHITECT).is_file(), "the package's own is there, and makes room"
    assert chain(install, registry(install), "Architect")[0] == ["Architect"]


@pytest.mark.parametrize("mode", ["--check", "--apply"])
def test_a_team_that_would_take_the_name_is_refused_before_anything_is_written(pair, mode):
    """With both roles there, the registry resolves neither, and no agent could onboard."""
    install, new = pair
    add_own_role(install)
    upgrade(install, new)
    set_team(install, "true")
    before = snapshot(install)
    refused = upgrade(install, new, mode)
    assert refused.returncode == 2 and "`Architect`" in refused.stdout and "Rename" in refused.stdout
    assert "team.enabled: false" in refused.stdout
    assert snapshot(install) == before
    with pytest.raises(RouteError, match="rename the project's"):
        chain(install, registry(install), "Architect", team="on")


def test_a_row_whose_role_is_gone_takes_the_name_until_it_is_removed(pair):
    """An upgrade carries the project's own table across as it is, with that row in it."""
    install, new = pair
    add_own_role(install)
    upgrade(install, new)
    (install / "agent_onboarding/user_defined/Architect/SKILLS.MD").unlink()
    set_team(install, "true")
    assert "take the row out" in upgrade(install, new).stdout
    text = (install / "SKILLS.MD").read_text(encoding="utf-8")
    write(install / "SKILLS.MD", text.replace(OWN_ROW, ""))
    assert upgrade(install, new).returncode == 0
    assert registry(install)["architect"]["path"] == ARCHITECT


def test_any_other_name_that_is_there_twice_is_still_refused(pair):
    install, new = pair
    upgrade(install, new)
    text = (install / "SKILLS.MD").read_text(encoding="utf-8")
    write(install / "SKILLS.MD", text.replace(OPEN, OPEN + ROW.format("General", "agent_onboarding/user_defined", "yes")))
    with pytest.raises(RouteError, match="duplicate"):
        registry(install)


@pytest.mark.parametrize("tool", ["upgrade", "repair"])
def test_a_team_setting_that_makes_no_sense_stops_it(pair, tool):
    install, new = pair
    upgrade(install, new)
    set_team(install, "perhaps")
    write(install / "AGENTS.MD", "# damaged\n")
    before = snapshot(install)
    refused = (upgrade(install, new) if tool == "upgrade" else
               run_tool(CLEANUP, "--target", install, "--reference", new, "--mode", "repair", "--apply"))
    assert refused.returncode == 2 and "perhaps" in refused.stdout
    assert snapshot(install) == before


def test_init_brings_all_of_them_and_says_that_the_team_is_off(tmp_path):
    made = subprocess.run([sys.executable, "-m", "contextcompass_cli", "init", "--into", str(tmp_path)],
                          cwd=REPO_ROOT / "src", capture_output=True, text=True, stdin=subprocess.DEVNULL)
    assert made.returncode == 0, made.stderr
    install = tmp_path / "context_compass"
    there = {rel for rel in snapshot(install) if is_a_teams(rel)}
    assert len(there) > 300 and there == {rel for rel in snapshot(PKG_ROOT) if is_a_teams(rel)}
    assert "`team.enabled`" in made.stdout and configured_team(install) == "off"
    assert run_tool(install / "tools/package_manifest.py", "--root", install, "--check").returncode == 0


def test_the_review_copy_holds_the_index_of_a_cache_and_not_its_skills(manifested, tmp_path):
    cache = manifested / "team_onboarding/default/software_development/engineer/cache/data"
    write(cache / "INDEX.md", "# which skill\n")
    write(cache / "big.md", "# a big skill\n")
    out = tmp_path / "llm_full.md"
    assert run_tool(DUMP, "--root", manifested, "--out", out).returncode == 0
    text = out.read_text(encoding="utf-8")
    assert "# which skill" in text and "# a big skill" not in text
    assert run_tool(DUMP, "--root", manifested, "--out", out, "--check").returncode == 0
