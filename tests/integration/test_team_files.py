"""A team's files: shipped in every package, installed only in a project that has a team."""

import pathlib
import subprocess
import sys

import pytest

from conftest import PKG_ROOT, REPO_ROOT, TOOLS, run_tool, write
from package_manifest import classify
from reading_routes import RouteError, registry

pytestmark = pytest.mark.integration

MANIFEST, UPDATER = TOOLS / "package_manifest.py", TOOLS / "update_context_compass.py"
CLEANUP, DUMP = TOOLS / "cleanup_context_compass.py", TOOLS / "build_llm_full.py"
CONFIG = "config/context_compass_config.yaml"
ROW = "| `{0}` | `{1}/{0}/SKILLS.MD` | - | {2} | yes | no |\n"
OWN_ROW = ROW.format("Architect", "agent_onboarding/user_defined", "yes")
OPEN, CLOSE = "<!-- BEGIN USER-DEFINED: project_roles -->\n", "<!-- END USER-DEFINED: project_roles -->\n"
ROLES = ("# SKILLS.MD\n\n## Role registry\n\n" + ROW.format("general", "agent_onboarding/default", "no")
         + "{table}\n### Your project's roles\n\n" + OPEN + "{own}" + CLOSE)
TEAM_FILES = ("agent_onboarding/default/architect/SKILLS.MD",
              "agent_onboarding/default/engineer/skills/team_developer.md",
              "agent_onboarding/default/general/skills/team/team_rules.md",
              "templates/issues/developer-design-ticket.md")
SETTINGS = "agent_onboarding/default/general/skills/team/settings.md"


def set_team_after_upgrade(install, new):
    """A project whose owner said yes: the upgrade has run twice, and the files are there."""
    upgrade(install, new)
    set_team(install, "true")
    assert upgrade(install, new).returncode == 0


def snapshot(root: pathlib.Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


@pytest.fixture
def pair(manifested, tmp_path):
    """An install from before the team existed, and a new version that ships one."""
    new = tmp_path / "new"
    for rel, data in snapshot(manifested).items():
        write(new / rel, data.decode("utf-8"))
    write(new / "SKILLS.MD", ROLES.format(table=ROW.format("architect", "agent_onboarding/default", "no"), own=""))
    for rel in (*TEAM_FILES, SETTINGS):
        write(new / rel, f"# {rel}\n")
    write(new / CONFIG, (new / CONFIG).read_text(encoding="utf-8") + "\n# what a team is\nteam:\n  enabled: ask\n")
    assert run_tool(MANIFEST, "--root", new, "--version", "2.0.0").returncode == 0
    return manifested, new


def upgrade(install, new, mode="--apply"):
    return run_tool(UPDATER, "--install", install, "--new", new, mode)


def add_own_role(install, where="own"):
    """The project's own role, named like one of a team's but for the case of a letter."""
    write(install / "SKILLS.MD", ROLES.format(**{"table": "", "own": "", where: OWN_ROW}))
    write(install / "agent_onboarding/user_defined/Architect/SKILLS.MD", "# ours\n")


def set_team(install, value):
    path = install / CONFIG
    text = path.read_text(encoding="utf-8")
    write(path, text.replace("  enabled: ask", f"  enabled: {value}").replace("  enabled: true", f"  enabled: {value}"))


def test_an_upgrade_leaves_them_out_and_says_how_to_get_them(pair):
    install, new = pair
    plan, done = upgrade(install, new, "--check"), upgrade(install, new)
    assert done.returncode == 0, done.stdout
    assert f"team         {len(TEAM_FILES)}" in plan.stdout and SETTINGS in done.stdout
    assert not [rel for rel in TEAM_FILES if (install / rel).exists()]
    assert not (install / "agent_onboarding/default/architect").exists()
    assert (install / SETTINGS).is_file(), "a project has to be able to read what the switch does"
    assert "  enabled: ask" in (install / CONFIG).read_text(encoding="utf-8")
    check = run_tool(MANIFEST, "--root", install, "--check")
    assert check.returncode == 0 and "not installed" in check.stdout, check.stdout


def test_switching_the_team_on_and_upgrading_again_brings_them(pair):
    install, new = pair
    upgrade(install, new)
    set_team(install, "true")
    done = upgrade(install, new)
    assert done.returncode == 0 and f"added {len(TEAM_FILES)}" in done.stdout, done.stdout
    assert all((install / rel).read_bytes().replace(b"\r\n", b"\n") == (new / rel).read_bytes() for rel in TEAM_FILES)
    check = run_tool(MANIFEST, "--root", install, "--check").stdout
    assert "+0 -0 ~1" in check and f"changed  {CONFIG}" in check, "only the owner's own setting may differ"


def test_a_team_that_is_switched_off_again_keeps_getting_updates(pair):
    install, new = pair
    upgrade(install, new)
    set_team(install, "true")
    upgrade(install, new)
    set_team(install, "false")
    write(new / TEAM_FILES[0], "# a later version\n")
    run_tool(MANIFEST, "--root", new, "--version", "2.1.0")
    assert upgrade(install, new).returncode == 0
    assert (install / TEAM_FILES[0]).read_text(encoding="utf-8") == "# a later version\n"


def test_some_of_them_missing_is_damage_that_a_repair_fixes(pair):
    install, new = pair
    upgrade(install, new)
    repair = ("--target", install, "--reference", new, "--mode", "repair")
    assert "restored 0" in run_tool(CLEANUP, *repair, "--apply").stdout
    assert not (install / TEAM_FILES[0]).exists(), "a repair must not bring a team that nobody asked for"
    set_team(install, "true")
    upgrade(install, new)
    (install / TEAM_FILES[1]).unlink()
    assert run_tool(MANIFEST, "--root", install, "--check").returncode == 1
    assert run_tool(CLEANUP, *repair, "--apply").returncode == 0
    assert (install / TEAM_FILES[1]).is_file()


def test_a_form_of_the_projects_own_neither_brings_a_team_nor_is_touched(pair):
    install, new = pair
    write(new / "templates/hld_template.md", "# the team's form\n")
    assert run_tool(MANIFEST, "--root", new, "--version", "2.0.0").returncode == 0
    write(install / "templates/hld_template.md", "# ours\n")
    assert upgrade(install, new).returncode == 0
    assert not [rel for rel in TEAM_FILES if (install / rel).exists()]
    assert (install / "templates/hld_template.md").read_text(encoding="utf-8") == "# ours\n"
    check = run_tool(MANIFEST, "--root", install, "--check").stdout
    assert "+0 -0 ~1" in check and "changed  templates/hld_template.md" in check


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
    assert registry(install)["architect"]["path"] == TEAM_FILES[0]


def test_two_roles_of_one_name_are_still_refused_when_both_are_there(pair):
    install, new = pair
    set_team_after_upgrade(install, new)
    text = (install / "SKILLS.MD").read_text(encoding="utf-8")
    write(install / "SKILLS.MD", text.replace(OPEN, OPEN + OWN_ROW))
    with pytest.raises(RouteError, match="duplicate"):
        registry(install)


def test_a_team_setting_that_makes_no_sense_stops_the_upgrade(pair):
    install, new = pair
    upgrade(install, new)
    set_team(install, "perhaps")
    before = snapshot(install)
    refused = upgrade(install, new)
    assert refused.returncode == 2 and "perhaps" in refused.stdout
    assert snapshot(install) == before


def test_init_leaves_them_out_without_leaving_empty_folders(tmp_path):
    made = subprocess.run([sys.executable, "-m", "contextcompass_cli", "init", "--into", str(tmp_path)],
                          cwd=REPO_ROOT / "src", capture_output=True, text=True, stdin=subprocess.DEVNULL)
    assert made.returncode == 0, made.stderr
    install = tmp_path / "context_compass"
    files = snapshot(install)
    assert not [rel for rel in files if classify(rel) == "TEAM"] and SETTINGS in files
    empty = {p.relative_to(install).as_posix() for p in install.rglob("*") if p.is_dir() and not any(p.iterdir())}
    assert not {rel for rel in empty if any((PKG_ROOT / rel).iterdir())}
    assert "whether you want one" in made.stdout
    assert run_tool(install / "tools/package_manifest.py", "--root", install, "--check").returncode == 0


def test_the_review_copy_holds_the_index_of_a_cache_and_not_its_skills(manifested, tmp_path):
    cache = manifested / "agent_onboarding/default/engineer/skills/cache/data"
    write(cache / "INDEX.md", "# which skill\n")
    write(cache / "big.md", "# a big skill\n")
    out = tmp_path / "llm_full.md"
    assert run_tool(DUMP, "--root", manifested, "--out", out).returncode == 0
    text = out.read_text(encoding="utf-8")
    assert "# which skill" in text and "# a big skill" not in text
    assert run_tool(DUMP, "--root", manifested, "--out", out, "--check").returncode == 0
