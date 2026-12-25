"""A team of roles: what each role reads with a team, and that nothing changes without one."""

import re

import pytest

import reading_routes
from conftest import PKG_ROOT, is_a_teams, write
from reading_routes import RouteError, chain, manifest, registry, requirements
from team_setting import TeamSettingError, team_from_yaml

pytestmark = pytest.mark.unit

DEFAULT = "agent_onboarding/default/"
NEW_ROLES = {"architect", "project_manager"}
TEAM_LISTS = [DEFAULT + name for name in ("architect/SKILLS.MD", "project_manager/SKILLS.MD", "general/TEAM_SKILLS.MD",
                                          "engineer/TEAM_SKILLS.MD", "design_engineer/TEAM_SKILLS.MD")]


def lists(role, team, reading_mode="lean"):
    """The role chain, and the paths a role reads at the start and on demand."""
    got = requirements(PKG_ROOT, registry(PKG_ROOT), role, "github_issues", "claude_internal_communication",
                       "onboard", [], reading_mode=reading_mode, team=team)
    return (got["role_chain"], {e["path"] for e in got["required"]},
            {e["path"] for e in got["optional"] if e["state"] == "on_demand"})


def entries(path, *states):
    """The paths that one list names in sections of these states."""
    wanted = states or ("baseline", "on_demand")
    return {e["path"] for e in manifest(PKG_ROOT, path)["entries"] if e["state"] in wanted}


@pytest.mark.parametrize("text, team", [
    ("team:\n  enabled: true\n", "on"), ("team:\n  enabled: True # yes\n", "on"), ("team:\n  enabled: 'true'\n", "on"),
    ("team:\n  enabled: false\n", "off"), ("team:\n  enabled: ask\n", "off"),
    ("team:\n  required_roles:\n    enabled: true\n", "off"), ("other:\n  enabled: true\n", "off"), ("", "off"),
])
def test_only_a_plain_true_switches_the_team_on(text, team):
    assert team_from_yaml(text) == team


@pytest.mark.parametrize("text", ["team: true\n", "team:\n  enabled: maybe\n", "team:\n  enabled: # not yet\n",
                                  "team:\n  enabled: true\n  enabled: false\n"])
def test_a_team_setting_that_needs_guessing_is_refused(text):
    with pytest.raises(TeamSettingError):
        team_from_yaml(text)


def test_the_shipped_config_asks_and_counts_as_no_team():
    config = (PKG_ROOT / "config/context_compass_config.yaml").read_text(encoding="utf-8")
    assert re.search(r"(?m)^team:\n  enabled: ask$", config)
    assert reading_routes.configured_team(PKG_ROOT) == "off"
    comment = config[:config.index("\nteam:\n")].rsplit("\n\n", 1)[1]
    assert DEFAULT + "general/skills/team/settings.md" in comment, "an upgrade carries only this comment"


@pytest.mark.parametrize("role", sorted(set(registry(PKG_ROOT)) - NEW_ROLES))
def test_without_a_team_no_role_is_sent_to_a_teams_files_or_pays_for_their_lists(role):
    """Every install has those files. And a role reads its whole list at every start, so
    a team's entries in it would cost every project thousands of tokens."""
    order, eager, lazy = lists(role, "off")
    assert not {p for p in eager | lazy if is_a_teams(p)}
    assert not set(order) & NEW_ROLES
    for path in (registry(PKG_ROOT)[name]["path"] for name in order):
        text = (PKG_ROOT / path).read_text(encoding="utf-8")
        assert not re.search(r"skills/(team|cache|subjects|working)/", text), path


@pytest.mark.parametrize("reading_mode", ["lean", "full"])
@pytest.mark.parametrize("role", sorted(set(registry(PKG_ROOT)) - NEW_ROLES))
def test_a_team_only_adds_to_what_a_role_reads(role, reading_mode):
    """A role is what its owner chose for an agent, so a team takes nothing out of it."""
    order, eager, lazy = lists(role, "off", reading_mode)
    in_a_team, eager_too, lazy_too = lists(role, "on", reading_mode)
    assert in_a_team == order
    assert eager <= eager_too and lazy <= lazy_too
    assert (DEFAULT + "general/skills/team/team_rules.md" in eager_too) == ("general" in order)


@pytest.mark.parametrize("role, own", [("engineer", "engineer"), ("synaptic_python_developer", "engineer"),
                                       ("design_engineer", "design_engineer")])
def test_a_role_gets_the_teams_list_of_the_closest_role_it_is_built_on(role, own):
    """A design engineer is built on `engineer`, and does not read what a developer needs for a team."""
    added = lists(role, "on")[1] - lists(role, "off")[1]
    assert {path for path in added if path.endswith("TEAM_SKILLS.MD")} == \
        {DEFAULT + "general/TEAM_SKILLS.MD", DEFAULT + own + "/TEAM_SKILLS.MD"}
    assert (DEFAULT + "engineer/skills/team_developer.md" in added) == (own == "engineer")


def test_the_architect_keeps_to_the_design_docs_and_a_developer_reads_both():
    """The context docs are for developers. The architect answers from the design, and asks a
    developer about the code, so none of its pages may send it to them."""
    context_doc = re.compile(r"\b(src|tests)_(architecture|components)(_index)?\.md")
    for page in (PKG_ROOT / DEFAULT / "architect").rglob("*"):
        if page.suffix.lower() == ".md":
            assert not context_doc.search(page.read_text(encoding="utf-8")), page.name
    assert all("/design/" in path for path in lists("architect", "on")[1] if path.startswith("system_docs/"))
    assert {"system_docs/src_components_index.md", "system_docs/design/src_components_design_index.md"} <= \
        lists("engineer", "on")[1]


def test_the_architect_may_read_code_unless_the_config_says_no():
    """An upgrade adds no single line to a block that a project has already. So the pages have
    to say what a missing line means, and not only what `true` and `false` do."""
    shipped = (PKG_ROOT / "config/context_compass_config.yaml").read_text(encoding="utf-8")
    assert re.search(r"^design:\n  required_before_code: .*\n  architect_reads_code: true ", shipped, re.M)
    for page in ("architect/AGENTS.MD", "general/skills/team/settings.md"):
        said = " ".join((PKG_ROOT / DEFAULT / page).read_text(encoding="utf-8").split())
        assert "`design.architect_reads_code`" in said, page
        assert re.search(r"architect_reads_code`[^|]{0,400}missing|missing[^|]{0,200}`true`", said), page


def test_the_owners_last_read_of_the_code_is_off_until_they_want_it():
    """The setting only works through the pages that say how a ticket closes, with a team and without one."""
    shipped = (PKG_ROOT / "config/context_compass_config.yaml").read_text(encoding="utf-8")
    assert re.search(r"^owner_sign_off:\n  code_changes: false$", shipped, re.M)
    for page in ("skills/ticketing.md", "skills/workflow.md", "skills/team/build_loop.md", "skills/team/settings.md"):
        assert "`owner_sign_off.code_changes" in (PKG_ROOT / DEFAULT / "general" / page).read_text(encoding="utf-8"), page
    form = (PKG_ROOT / "templates/issues/developer-design-ticket.md").read_text(encoding="utf-8")
    assert "- [ ] The owner has read the code that changed" in form.split("## 8. Confirmed", 1)[1]
    settings = " ".join((PKG_ROOT / DEFAULT / "general/skills/team/settings.md").read_text(encoding="utf-8").split())
    assert "When the line is missing, it counts as `false`" in settings


@pytest.mark.parametrize("role, listed, title, least", [
    ("architect", "architect/SKILLS.MD", "Baseline training on architecture and methods", 20),
    ("synaptic_python_developer", "engineer/TEAM_SKILLS.MD", "Baseline training on patterns and architecture", 14)])
def test_architects_and_developers_know_what_there_is_before_the_first_question(role, listed, title, least):
    """An architect who only opens a method when somebody names it never brings one up."""
    found = manifest(PKG_ROOT, DEFAULT + listed)["entries"]
    training = {e["path"] for e in found if e["section"] == title}
    assert len(training) >= least and training <= lists(role, "on")[1]
    assert not training & {e["path"] for e in found if e["state"] == "on_demand"}, "listed twice"
    about = " ".join(sorted(training))
    assert all(word in about for word in ("vertical_slices", "dependencies_inside", "business_logic", "/objects/", "patterns.md"))
    assert not {p for p in lists("design_engineer", "on")[1] if "/cache/" in p}, "its reading is fine as it is"


def test_the_architect_leads_with_names_and_the_design_and_the_config_keep_them():
    """What an owner has chosen is lost when neither the design nor the config has a place for it."""
    def said(rel):
        return " ".join((PKG_ROOT / rel).read_text(encoding="utf-8").split())
    agents = said(DEFAULT + "architect/AGENTS.MD")
    assert "Lead the owner to an architecture" in agents and "Don't wait until the owner asks" in agents
    assert "trade-offs" in agents and "pick several" in agents and "`prefer`" in agents
    assert "### Architecture and methods" in said("templates/hld_template.md")
    assert "## Architecture and methods" in said("templates/issues/architect-design-session.md")
    settings, config = said(DEFAULT + "general/skills/team/settings.md"), said("config/context_compass_config.yaml")
    for mode in ("open", "prefer", "choose", "locked", "none"):
        assert f"| `{mode}` |" in settings and f"{mode} - " in config, mode


DESIGN_PATCHES = {"architecture_design_patch_template.md": {"src_architecture_design.md"},
                  "component_design_patch_template.md": {"src_components_design.md", "tests_components_design.md"}}


def test_every_design_that_needs_a_yes_has_a_place_for_it():
    for form in ("hld_template.md", "sdd_template.md", *DESIGN_PATCHES):
        said = (PKG_ROOT / "templates" / form).read_text(encoding="utf-8").lower()
        assert "signed off" in said and "draft" in said, form


def test_a_design_that_is_not_built_is_a_patch_and_no_mark_in_the_design_docs():
    """The four design docs say what is signed off and built. Each patch says where it goes."""
    for form, targets in DESIGN_PATCHES.items():
        said = (PKG_ROOT / "templates" / form).read_text(encoding="utf-8")
        assert not {t for t in targets if t not in said}, form
    for form in ("design_docs_template.md", "design_entry_template.md"):
        assert "not built yet" not in (PKG_ROOT / "templates" / form).read_text(encoding="utf-8"), form
    rule = (PKG_ROOT / DEFAULT / "general/skills/team/documents.md").read_text(encoding="utf-8")
    assert "`architecture_design_patch.md`" in rule and "`component_design_patch_<part>.md`" in rule
    assert "patches/active/" in rule


def test_every_way_back_in_names_the_teams_lists():
    """After a compaction, an agent goes by the recovery steps alone. Without the team's lists there,
    it comes back in the middle of a ticket and doesn't know how the team works."""
    entry = (PKG_ROOT / "AGENTS.MD").read_text(encoding="utf-8")
    recovery = entry.split("## Highest Priority Adherence", 1)[1].split("\n## ", 1)[0]
    onboarding = entry.split("## Onboarding Gate", 1)[1].split("\n## ", 1)[0]
    steps = (PKG_ROOT / DEFAULT / "general/skills/compaction_requirements.md").read_text(encoding="utf-8")
    assert all("TEAM_SKILLS.MD" in text for text in (recovery, onboarding, steps))


def test_a_developer_leaves_the_folder_of_a_patch_where_it_is():
    """`patch_framework_gating.md` takes it out of `active/` when a piece closes. In a team, the design
    in the same folder may not be built yet, and deleting the folder would take that along."""
    said = (PKG_ROOT / DEFAULT / "engineer/skills/team_developer.md").read_text(encoding="utf-8")
    patches = next(line for line in said.splitlines() if line.startswith("- **Patches:**"))
    assert "folder stays" in patches and "Whoever is last deletes it" in patches


def test_a_finished_patch_is_deleted_once_git_has_it():
    """`patch_framework_gating.md` deletes it, so no page may keep it in a second folder. And only git
    has it afterward, so its last state has to be committed before."""
    kept = re.compile(r"patches/completed|\b(in|to|into) `?completed/")
    pages = [*(PKG_ROOT / "agent_onboarding/default").rglob("*.md"), *(PKG_ROOT / "templates").rglob("*.md"),
             PKG_ROOT / "system_docs/patches/active/README.md"]
    assert not [p.name for p in pages if kept.search(p.read_text(encoding="utf-8"))]
    rule = (PKG_ROOT / DEFAULT / "general/skills/team/documents.md").read_text(encoding="utf-8")
    assert "Commit its last state first" in rule and "When git doesn't have the folder, it stays" in rule


@pytest.mark.parametrize("page", ["skills/context_gold.md", "skills/context_compaction.md",
                                  "skills/compaction_requirements.md", "behavioral_guidelines/onboarding_summary.md"])
def test_only_a_role_that_declares_it_reads_the_architecture_whole(page):
    said = " ".join((PKG_ROOT / DEFAULT / "general" / page).read_text(encoding="utf-8").split())
    assert re.search(r"(when the role|where it) declares one", said), page


RANKS = re.compile(r"this page wins|(its|your role's) rules win|takes? (its|their|the) place|What this page replaces"
                   r"|(doesn't|don't) count (here|in a team)|replaces the rules", re.I)


@pytest.mark.parametrize("page", [
    "general/TEAM_SKILLS.MD", "engineer/TEAM_SKILLS.MD", "design_engineer/TEAM_SKILLS.MD", "general/AGENTS.MD",
    "general/skills/team/team_rules.md", "engineer/skills/team_developer.md",
    "design_engineer/skills/team_design_engineer.md"])
def test_the_teams_rules_and_a_role_stand_side_by_side(page):
    """They say how the team works together. None of them says that it counts more than a role, or less."""
    said = " ".join((PKG_ROOT / DEFAULT / page).read_text(encoding="utf-8").split())
    assert not RANKS.search(said), RANKS.search(said)[0]


@pytest.mark.parametrize("team", ["off", "on"])
def test_every_listed_file_exists_and_a_full_read_opens_only_the_indexes_of_a_cache(team):
    for role in set(registry(PKG_ROOT)) - (NEW_ROLES if team == "off" else set()):
        _, eager, lazy = lists(role, team)
        missing = {p for p in eager | lazy if not p.startswith("system_docs/") and not (PKG_ROOT / p).exists()}
        assert not missing, (role, sorted(missing))
        _, full, _ = lists(role, team, reading_mode="full")
        assert not {p for p in full - eager if "/cache/" in p and not p.endswith("/INDEX.md")}, role


@pytest.mark.parametrize("path", TEAM_LISTS)
def test_every_entry_of_a_teams_list_belongs_to_the_title_above_it(path):
    """A title the parser does not know, such as one with a comma, sends its entries
    into the section before it without a word."""
    lines = (PKG_ROOT / path).read_text(encoding="utf-8").splitlines()
    titles = [n for n, line in enumerate(lines) if re.match(r"[A-Z]", line) and not lines[n - 1]]
    for entry in manifest(PKG_ROOT, path)["entries"]:
        above = lines[max(n for n in titles if n < entry["line"])]
        assert above == entry["section"], (entry["path"], above)


def test_a_list_for_a_team_has_no_parent_of_its_own(tmp_path):
    """With one, it would look like a second role list, and the two could name different parents."""
    write(tmp_path / "roles/one/TEAM_SKILLS.MD", "Team baseline\n- `policy.md`\n")
    assert [e["path"] for e in manifest(tmp_path, "roles/one/TEAM_SKILLS.MD")["entries"]] == ["policy.md"]
    write(tmp_path / "roles/one/TEAM_SKILLS.MD", "- `INHERITS_SKILLS_FROM: none`\n\nTeam baseline\n- `policy.md`\n")
    with pytest.raises(RouteError, match="no inheritance header"):
        manifest(tmp_path, "roles/one/TEAM_SKILLS.MD")


def test_the_new_roles_are_built_on_general_and_name_nothing_private():
    """These pages were written elsewhere, so nothing from there may come along."""
    roles = registry(PKG_ROOT)
    assert {roles[name]["parent"] for name in NEW_ROLES} == {"general"}
    team_files = [p for p in PKG_ROOT.rglob("*")
                  if p.is_file() and is_a_teams(p.relative_to(PKG_ROOT).as_posix())]
    assert len(team_files) > 400
    # A ticket number is private too, except for the one in the examples. Six digits are a color.
    private = re.compile(r"[A-Z]:\\|/home/\w|/Users/\w|https?://|[\w.+-]+@[\w-]+\.\w"
                         r"|\b(?:\d{1,3}\.){3}\d{1,3}\b|(?<![\w&])#(?!214\b|[\da-f]{6}\b)\d{2,}")
    assert not [p.name for p in team_files if private.search(p.read_text(encoding="utf-8"))]


def test_every_cache_skill_is_reached_through_an_index_a_role_lists():
    """No list names the big skills, so an index nobody lists would hide them."""
    listed = {path for name in TEAM_LISTS for path in entries(name)}
    for index in PKG_ROOT.glob("agent_onboarding/default/*/skills/cache/*/INDEX.md"):
        rel = index.relative_to(PKG_ROOT).as_posix()
        text = index.read_text(encoding="utf-8")
        assert rel in listed or "/general/" in rel, f"no role lists {rel}"
        unnamed = [p.name for p in index.parent.glob("*.md") if p.name != "INDEX.md" and p.name not in text]
        assert not unnamed, (rel, unnamed)


def test_the_setup_guide_names_the_label_of_every_ticket_form():
    """GitHub leaves out a label that nobody has created, and says nothing."""
    forms = list((PKG_ROOT / "templates/issues").glob("*.md"))
    texts = [p.read_text(encoding="utf-8") for p in forms]
    used = {label for text in texts for label in re.findall(r"(?m)^labels: .*?(cc-[a-z-]+)", text)}
    guide = (PKG_ROOT / DEFAULT / "general/skills/github/issues_setup.md").read_text(encoding="utf-8")
    named = set(re.findall(r"`(cc-[a-z-]+)`", guide.split("## With a team", 1)[1].split("\n## ", 1)[0]))
    assert len(used) == len(forms) and used == named
