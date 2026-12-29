"""A team of roles: what each role reads with a team, and that nothing changes without one."""

import re

import pytest

import reading_routes
from conftest import NEW_ROLES, NEW_ROLES_PATHS, PKG_ROOT, TEAM_HOME, TEAM_PATHS, is_a_teams, write
from reading_routes import RouteError, chain, manifest, registry, requirements
from team_setting import TeamSettingError, team_from_yaml

pytestmark = pytest.mark.unit

DEFAULT = "agent_onboarding/default/"
TEAM_LISTS = [f"{TEAM_HOME}{role}/TEAM_SKILLS.MD" for role in ("general", "engineer", "design_engineer", *sorted(NEW_ROLES))]
LONG_LISTS = [*TEAM_LISTS, *(f"{DEFAULT}{role}/SKILLS.MD" for role in ("engineer", "design_engineer", *sorted(NEW_ROLES)))]


def lists(role, team, reading_mode="lean"):
    """The role chain, and the paths a role reads at the start and on demand."""
    got = requirements(PKG_ROOT, registry(PKG_ROOT), role, "github_issues", "custom",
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
    assert DEFAULT + "general/skills/settings.md" in comment, "an upgrade carries only this comment"


@pytest.mark.parametrize("role", sorted(registry(PKG_ROOT)))
def test_without_a_team_no_role_is_sent_to_a_teams_files_or_pays_for_their_lists(role):
    """Every install has those files. And a role reads its whole list at every start, so
    a team's entries in it would cost every project thousands of tokens."""
    order, eager, lazy = lists(role, "off")
    assert not {p for p in eager | lazy if is_a_teams(p)}
    assert set(order) & NEW_ROLES <= {role}
    if role in NEW_ROLES:
        return      # these pages are its own
    assert not {p for p in eager | lazy if p.startswith(NEW_ROLES_PATHS)}
    for path in (registry(PKG_ROOT)[name]["path"] for name in order):
        text = (PKG_ROOT / path).read_text(encoding="utf-8")
        assert not re.search(r"team_onboarding/", text), path


@pytest.mark.parametrize("reading_mode", ["lean", "full"])
@pytest.mark.parametrize("role", sorted(registry(PKG_ROOT)))
def test_a_team_only_adds_to_what_a_role_reads(role, reading_mode):
    """A role is what its owner chose for an agent, so a team takes nothing out of it."""
    order, eager, lazy = lists(role, "off", reading_mode)
    in_a_team, eager_too, lazy_too = lists(role, "on", reading_mode)
    assert in_a_team == order
    assert eager <= eager_too and lazy <= lazy_too
    assert ("team_onboarding/default/general/TEAM.MD" in eager_too) == ("general" in order)


@pytest.mark.parametrize("role, own", [("engineer", "engineer"), ("synaptic_python_developer", "engineer"),
                                       ("design_engineer", "design_engineer"), ("architect", "architect"),
                                       ("project_manager", "project_manager")])
def test_a_role_gets_the_teams_list_of_the_closest_role_it_is_built_on(role, own):
    """A design engineer is built on `engineer`, and does not read what a developer needs for a team."""
    added = lists(role, "on")[1] - lists(role, "off")[1]
    assert {path for path in added if path.endswith("TEAM_SKILLS.MD")} == \
        {TEAM_HOME + "general/TEAM_SKILLS.MD", TEAM_HOME + own + "/TEAM_SKILLS.MD"}
    assert (TEAM_HOME + "engineer/IN_THE_TEAM.MD" in added) == (own == "engineer")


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
    for page in (DEFAULT + "architect/AGENTS.MD", DEFAULT + "general/skills/settings.md"):
        said = " ".join((PKG_ROOT / page).read_text(encoding="utf-8").split())
        assert "`design.architect_reads_code`" in said, page
        assert re.search(r"architect_reads_code`[^|]{0,400}missing|missing[^|]{0,200}`true`", said), page


def test_the_owners_last_read_of_the_code_is_off_until_they_want_it():
    """The setting only works through the pages that say how a ticket closes, with a team and without one."""
    shipped = (PKG_ROOT / "config/context_compass_config.yaml").read_text(encoding="utf-8")
    assert re.search(r"^owner_sign_off:\n  code_changes: false$", shipped, re.M)
    for page in (DEFAULT + "general/skills/ticketing.md", DEFAULT + "general/skills/workflow.md", DEFAULT + "general/skills/settings.md"):
        assert "`owner_sign_off.code_changes" in (PKG_ROOT / page).read_text(encoding="utf-8"), page
    form = (PKG_ROOT / "templates/issues/developer-design-ticket.md").read_text(encoding="utf-8")
    assert "- [ ] The owner has read the code that changed" in form.split("## 8. Confirmed", 1)[1]
    settings = " ".join((PKG_ROOT / DEFAULT / "general/skills/settings.md").read_text(encoding="utf-8").split())
    assert "When the line is missing, it counts as `false`" in settings


ROLE_FILE = "config/roles/{}.yaml"


@pytest.fixture
def role_files(monkeypatch):
    """Give the shipped package other role files, without writing one."""
    files, real = {}, reading_routes.read_text
    monkeypatch.setattr(reading_routes, "read_text", lambda root, path: files.get(path) or real(root, path))
    return lambda role, text: files.update({ROLE_FILE.format(role): text})


def reads(role):
    """What a role reads at its start. These two go by their own file without a team, too."""
    return lists(role, "off" if role in NEW_ROLES else "on")[1]


def section(role_list, title):
    return {e["path"] for e in manifest(PKG_ROOT, role_list)["entries"] if e["section"].startswith(title)}


@pytest.mark.parametrize("role, listed, key, name", [
    ("architect", DEFAULT + "architect/SKILLS.MD", "design", "deployment/modular_monolith"),
    ("project_manager", DEFAULT + "project_manager/SKILLS.MD", "way_of_working", "agile/kanban")])
def test_a_role_reads_broadly_until_something_is_chosen_and_then_goes_deep(role, listed, key, name, role_files):
    """Somebody who only opens a method when it's named never brings one up. And once the project has
    chosen, reading all the comparisons at every start costs a lot and settles nothing."""
    core, broad = section(listed, "Baseline training"), section(listed, "General training")
    page = f"{DEFAULT}{role}/skills/cache/{name}.md"
    assert len(broad) >= 10 and core and broad | core <= reads(role) and page not in reads(role)
    role_files(role, f"{key}: [{name}] # chosen\nreads: []\n")
    assert core <= reads(role) and page in reads(role) and not broad & reads(role)
    later = section(listed, "On-demand skills after the choice")
    assert later and later <= broad & lists(role, "off")[2], "the interview opens again when a choice stops fitting"
    role_files(role, f"{key}: [plain]\n")
    assert core <= reads(role) and not broad & reads(role), "the plain way is a choice, too"


def test_an_architect_reads_what_has_a_page_for_it_and_no_more_than_seven(role_files):
    names = ["deployment/modular_monolith", "principles/grasp", "concurrency/task_scopes", "code/layered", "extension/microkernel",
             "dependencies/hexagonal", "storage/cqrs"]
    role_files("architect", f"design: [{', '.join(names)}]\nmethodologies:\n  - domain/domain_driven\n  - people/behavior_driven\n")
    pages = {p.split("/cache/", 1)[1][:-3] for p in reads("architect") if "architect/skills/cache/" in p and not p.endswith("INDEX.md")}
    assert pages == set(names) - {"concurrency/task_scopes"} | {"domain/domain_driven"}, "the eighth opens when a part touches it"
    assert not {p for p in reads("synaptic_python_developer") if "architect/skills/cache" in p}
    assert ROLE_FILE.format("design_engineer") not in reads("project_manager"), "beside what is for everybody, a role reads only its own file"


def test_a_project_can_give_a_role_of_its_own_a_file(tmp_path):
    """The names in it mean the pages of the closest role that has them."""
    for rel, text in {"config/roles/our_architect.yaml": "design: [code/layered]\nreads: [code/new, notes.md, code/gone]\n",
                      "config/roles/architect.yaml": "design: [code/layered]\n"}.items():
        write(tmp_path / rel, text)
    for page in (DEFAULT + "architect/skills/cache/code/layered", DEFAULT + "architect/skills/cache/code/new", DEFAULT + "engineer/skills/cache/code/new"):
        write(tmp_path / f"{page}.md", "x" * 40_000)
    write(tmp_path / "notes.md", "x" * 30_000)
    order = ["general", "architect", "our_architect"]
    file = reading_routes.role_file(tmp_path, order)
    pages, unknown = reading_routes.chosen_pages(tmp_path, file)
    assert file["role"] == "our_architect" and unknown == ["code/gone"]
    assert pages == [DEFAULT + "architect/skills/cache/code/layered.md", DEFAULT + "architect/skills/cache/code/new.md", "notes.md"]
    roles = {name: {"name": name, "parent": parent} for name, parent in zip(order, [None, *order])}
    warnings = reading_routes.role_file_warnings(tmp_path, roles)
    assert len(warnings) == 2 and "no page for code/gone" in warnings[0] and "70,000 characters" in warnings[1]


@pytest.mark.parametrize("role", ["architect", "project_manager", "design_engineer"])
def test_a_role_adds_what_it_wants_at_every_start(role, role_files):
    assert ROLE_FILE.format(role) in reads(role) and ROLE_FILE.format(role) not in lists("engineer", "off")[1]
    before = reads(role)
    role_files(role, "reads: [describing/state_machines, system_docs/README.md]\n" if role == "design_engineer" else "reads: [system_docs/README.md]\n")
    assert "system_docs/README.md" in reads(role) and before <= reads(role), "its own list is no choice about the system"


def test_what_is_settled_reaches_everybody_that_it_is_for(role_files):
    """An answer that only one agent has read gets asked again, or gets ignored."""
    everybody, architect = ROLE_FILE.format("general"), ROLE_FILE.format("architect")
    assert all(everybody in lists(role, "off")[1] for role in registry(PKG_ROOT) if role != "new")
    assert ROLE_FILE.format("engineer") in lists("synaptic_python_developer", "off")[1], "the closest role that has one"
    builders = ("engineer", "synaptic_python_developer", "design_engineer", "project_manager")
    assert not any(architect in lists(role, "off")[1] for role in builders), "nothing is chosen yet, so nobody reads it for nothing"
    role_files("architect", "design: [code/layered]\n")
    for role in builders:
        read = lists(role, "off")[1]
        assert architect in read and not {p for p in read if "architect/skills/cache" in p}, "the choice, and not the architect's pages"
    assert architect not in lists("draft_writer", "off")[1]


def test_a_role_can_add_an_entry_that_no_tool_knows():
    text = "talk: short, and disagree with me  # so that I hear it\nour_branches:\n  - one for each ticket\n  - never main\nreads: [system_docs/README.md]\n"
    assert reading_routes.role_lists(text, "x.yaml")["reads"] == ["system_docs/README.md"]
    with pytest.raises(RouteError, match="nearly `methodologies`"):
        reading_routes.role_lists("methodologie: [domain/domain_driven]\n", "x.yaml")


def test_every_role_of_the_software_team_settles_something_and_the_standards_have_a_reader():
    """What stays in the owner's head has to be asked for again by every new agent."""
    for role, entries_in_it in {"general": ("talk", "report"), "engineer": ("run_tests", "changes", "code_standards"), "architect": ("design", "methodologies"),
                                "design_engineer": ("documents", "health_check", "watch_for"), "project_manager": ("way_of_working", "report")}.items():
        shipped = reading_routes.role_lists((PKG_ROOT / ROLE_FILE.format(role)).read_text(encoding="utf-8"), role)
        assert set(entries_in_it) <= set(shipped), role
    assert DEFAULT + "general/skills/settle_it_in_the_config.md" in lists("engineer", "off")[1]
    assert DEFAULT + "design_engineer/skills/working/look_for_drift.md" in lists("design_engineer", "off")[1]
    page = "special_instructions/design_engineer/code_standards.md"      # only the design engineer reads that folder, so the engineer names it
    assert page in (PKG_ROOT / DEFAULT / "engineer/skills/working/agree_on_how_we_code.md").read_text(encoding="utf-8")
    assert page in (PKG_ROOT / ROLE_FILE.format("engineer")).read_text(encoding="utf-8")


def test_every_two_roles_of_the_software_team_have_a_page_about_working_together():
    roles = ["project_manager", "architect", "engineer", "design_engineer"]
    pages = {p.stem for p in (PKG_ROOT / TEAM_HOME / "pairs").glob("*.md")}
    for n, one in enumerate(roles):
        for other in roles[n + 1:]:
            assert {f"{one}_and_{other}", f"{other}_and_{one}"} & pages, (one, other)
    who = (PKG_ROOT / TEAM_HOME / "WHO_IS_WHO.MD").read_text(encoding="utf-8")
    assert all(f"## `{role}`" in who for role in roles)


@pytest.mark.parametrize("text, lists_in_it", [
    ("design: []\nreads: []\n", {"design": [], "reads": []}),
    ("# words\ndesign: [a/b, 'c/d'] # more\n", {"design": ["a/b", "c/d"]}),
    ("design:\n  - a/b # why\n- c/d\n", {"design": ["a/b", "c/d"]}), ("", {})])
def test_a_role_file_can_be_written_in_both_ways(text, lists_in_it):
    assert reading_routes.role_lists(text, "x.yaml") == lists_in_it


@pytest.mark.parametrize("text", ["design: code/layered\n", "desing: []\n", "design: [a\n", "- a/b\n", "design: []\ndesign: []\n"])
def test_a_role_file_that_needs_guessing_is_refused(text):
    with pytest.raises(RouteError, match="x.yaml:"):
        reading_routes.role_lists(text, "x.yaml")


def test_developers_know_the_patterns_and_the_design_engineer_reads_as_before():
    assert {f"{DEFAULT}engineer/skills/subjects/{name}.md" for name in ("patterns", "who_owns_and_cleans_up")} <= \
        lists("synaptic_python_developer", "off")[1], "two pages: the architect carries the broad reading"
    assert not {p for p in reads("synaptic_python_developer") if "/cache/" in p}
    assert DEFAULT + "engineer/skills/cache/INDEX.md" in lists("synaptic_python_developer", "off")[2]
    assert not {p for p in reads("design_engineer") if "/cache/" in p}


@pytest.mark.parametrize("page", ["compaction_requirements.md", "github/issues_backend.md", "context_gold.md"])
def test_a_compaction_only_brings_back_the_ticket_that_goes_on(page):
    """An agent with parked tickets read all of them again, with every comment, before it did anything."""
    said = " ".join((PKG_ROOT / DEFAULT / "general/skills" / page).read_text(encoding="utf-8").split())
    assert "ticket that you go on with" in said and "every ticket you hold" not in said and "all active ticket" not in said


def test_the_map_and_the_ready_sets_only_name_pages_that_exist_and_leave_out_no_method():
    """An architect can't lead anybody to a method that it never sees, and a wrong name leads nowhere."""
    folder = {"architect": PKG_ROOT / DEFAULT / "architect/skills/cache", "engineer": PKG_ROOT / DEFAULT / "engineer/skills/cache"}
    said = (PKG_ROOT / DEFAULT / "architect/skills/subjects/map_of_methods.md").read_text(encoding="utf-8")
    category, named = None, set()
    for line in said.splitlines():
        cells = line.split("|")
        if len(cells) != 5 or "---" in line or "Question" in line:
            continue
        category = (re.findall(r"^ `(\w+)`:", cells[1]) or [category])[0]
        for names, only in re.findall(r"((?:`\w+`(?:, )?)+)(?: \(([AD])\))?", cells[2]):
            for name in re.findall(r"\w+", names):
                there = {role for role, path in folder.items() if (path / category / f"{name}.md").is_file()}
                assert there == {"A": {"architect"}, "D": {"engineer"}}.get(only, set(folder)), (category, name, there)
                named.add(f"{category}/{name}")
    settings = (PKG_ROOT / DEFAULT / "general/skills/settings.md").read_text(encoding="utf-8").split("## The names", 1)[1].split("| `dev_cycle`")[0]
    allowed = {f"{c}/{n}" for c, names in re.findall(r"(?m)^\| `(\w+)` \| (`.*`) \|$", settings) for n in re.findall(r"\w+", names)}
    assert len(allowed) > 30 and allowed <= named, sorted(allowed - named)
    sets = (PKG_ROOT / DEFAULT / "architect/skills/subjects/ready_sets.md").read_text(encoding="utf-8")
    for name in re.findall(r"`([a-z_]+/[a-z_]+)`", sets):
        assert any((path / f"{name}.md").is_file() for path in folder.values()), name


def test_the_architect_leads_with_names_and_the_design_and_its_file_keep_them():
    """What an owner has chosen is lost when neither the design nor the role's file has a place for it."""
    def said(rel):
        return " ".join((PKG_ROOT / rel).read_text(encoding="utf-8").split())
    agents = said(DEFAULT + "architect/AGENTS.MD")
    assert "Lead the owner to an architecture" in agents and "Don't wait until the owner asks" in agents
    assert "trade-offs" in agents and "pick several" in agents and "`config/roles/architect.yaml`" in agents
    assert "### Architecture and methods" in said("templates/hld_template.md")
    assert "## Architecture and methods" in said("templates/issues/architect-design-session.md")
    assert "also what holds for the whole system" in said("templates/design_entry_template.md"), "developers only see the entry"
    for page in (DEFAULT + "architect/skills/working/find_the_path.md", DEFAULT + "project_manager/skills/working/find_the_way_to_work.md",
                 DEFAULT + "general/skills/settle_it_in_the_config.md"):
        assert "I don't know" in said(page), page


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
    rule = (PKG_ROOT / DEFAULT / "architect/skills/subjects/documents.md").read_text(encoding="utf-8")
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


def test_a_finished_patch_is_deleted_once_git_has_it():
    """`patch_framework_gating.md` deletes it, so no page may keep it in a second folder. And only git
    has it afterward, so its last state has to be committed before."""
    kept = re.compile(r"patches/completed|\b(in|to|into) `?completed/")
    pages = [*(PKG_ROOT / "agent_onboarding/default").rglob("*.md"), *(PKG_ROOT / "templates").rglob("*.md"),
             PKG_ROOT / "system_docs/patches/active/README.md"]
    assert not [p.name for p in pages if kept.search(p.read_text(encoding="utf-8"))]
    rule = (PKG_ROOT / DEFAULT / "architect/skills/subjects/documents.md").read_text(encoding="utf-8")
    assert "Commit its last state first" in rule and "When git doesn't have the folder, it stays" in rule


@pytest.mark.parametrize("page", ["skills/context_gold.md", "skills/context_compaction.md",
                                  "skills/compaction_requirements.md", "behavioral_guidelines/onboarding_summary.md"])
def test_only_a_role_that_declares_it_reads_the_architecture_whole(page):
    said = " ".join((PKG_ROOT / DEFAULT / "general" / page).read_text(encoding="utf-8").split())
    assert re.search(r"(when the role|where it) declares one", said), page


RANKS = re.compile(r"this page wins|(its|your role's) rules win|takes? (its|their|the) place|What this page replaces"
                   r"|(doesn't|don't) count (here|in a team)|replaces the rules", re.I)


@pytest.mark.parametrize("page", [
    *TEAM_LISTS, DEFAULT + "general/AGENTS.MD", "team_onboarding/default/general/TEAM.MD", TEAM_HOME + "TEAM.MD",
    TEAM_HOME + "WHO_IS_WHO.MD", TEAM_HOME + "PLAYBOOKS.MD", *(TEAM_HOME + role + "/IN_THE_TEAM.MD" for role in ("engineer", "design_engineer", *sorted(NEW_ROLES)))])
def test_the_teams_rules_and_a_role_stand_side_by_side(page):
    """They say how the team works together. None of them says that it counts more than a role, or less."""
    said = " ".join((PKG_ROOT / page).read_text(encoding="utf-8").split())
    assert not RANKS.search(said), RANKS.search(said)[0]


def test_the_teams_pages_leave_the_craft_to_the_role_and_agents_run_the_tests():
    """A team's page said how to test, next to a role that has rules of its own for it."""
    def said(rel):
        return " ".join((PKG_ROOT / rel).read_text(encoding="utf-8").split())
    every_team = said("team_onboarding/default/general/TEAM.MD")
    assert "Being in a team changes nothing about your role" in every_team and "It never tells you how to do your job" in every_team
    for page in (PKG_ROOT / "team_onboarding").rglob("*"):
        if page.is_file() and page.suffix.lower() == ".md":
            assert not re.search(r"one example is enough|tests few|\d+ (tests|LOC)|coverage of", page.read_text(encoding="utf-8"), re.I), page.name
    for page in (DEFAULT + "engineer/skills/testing_discipline.md",
                 "agent_onboarding/user_defined/synaptic_python_developer/skills/testing/testing_overview.md"):
        assert "Run the tests yourself" in said(page) and "only valid answer" not in said(page), page


@pytest.mark.parametrize("page", ["team_onboarding/default/software_development/TEAM.MD",
                                  "team_onboarding/user_defined/synaptic_software_development/TEAM.MD"])
def test_a_team_defers_to_each_role(page):
    """Project manager and architect judged a plan by a testing page of their own, and few tests got a yes."""
    said = " ".join((PKG_ROOT / page).read_text(encoding="utf-8").split())
    assert "The project manager defers to each role, and scopes its practices in" in said
    assert "whether the plan has what that role asks for, such as the tests" in said
    assert not re.search(r"one example is enough|tests few|a few tests|\d+ tests", said, re.I), "a team sets no number"


@pytest.mark.parametrize("team", ["off", "on"])
def test_every_listed_file_exists_and_a_full_read_opens_only_the_indexes_of_a_cache(team):
    for role in registry(PKG_ROOT):
        _, eager, lazy = lists(role, team)
        missing = {p for p in eager | lazy if not p.startswith("system_docs/") and not (PKG_ROOT / p).exists()}
        assert not missing, (role, sorted(missing))
        _, full, _ = lists(role, team, reading_mode="full")
        assert not {p for p in full - eager if "/cache/" in p and not p.endswith("/INDEX.md")}, role


@pytest.mark.parametrize("path", [p for p in LONG_LISTS if p != DEFAULT + "engineer/SKILLS.MD"])     # that one has notes between its lists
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
                  if p.is_file() and p.relative_to(PKG_ROOT).as_posix().startswith((*TEAM_PATHS, *(f"{DEFAULT}{role}/skills/{part}/" for role in ("engineer", "design_engineer") for part in ("working", "subjects", "cache")), *NEW_ROLES_PATHS))]
    assert len(team_files) > 400
    # A ticket number is private too, except for the one in the examples. Six digits are a color.
    private = re.compile(r"[A-Z]:\\|/home/\w|/Users/\w|https?://|[\w.+-]+@[\w-]+\.\w"
                         r"|\b(?:\d{1,3}\.){3}\d{1,3}\b|(?<![\w&])#(?!214\b|[\da-f]{6}\b)\d{2,}")
    assert not [p.name for p in team_files if private.search(p.read_text(encoding="utf-8"))]


def test_every_cache_skill_is_reached_through_an_index_a_role_lists():
    """No list names the big skills, so an index nobody lists would hide them."""
    listed = {path for name in LONG_LISTS for path in entries(name)}
    for index in (p for home in (TEAM_HOME + "*", DEFAULT + "*/skills") for p in PKG_ROOT.glob(f"{home}/cache/*/INDEX.md")):
        rel = index.relative_to(PKG_ROOT).as_posix()
        text = index.read_text(encoding="utf-8")
        library = index.parent.parent / "INDEX.md"      # one page that leads to all of a role's indexes
        led_to = library.is_file() and library.relative_to(PKG_ROOT).as_posix() in listed and f"`{index.parent.name}`" in library.read_text(encoding="utf-8")
        assert rel in listed or led_to or "/general/" in rel, f"no role lists {rel}"
        unnamed = [p.name for p in index.parent.glob("*.md") if p.name != "INDEX.md" and p.name not in text]
        assert not unnamed, (rel, unnamed)


def test_the_config_says_which_team_it_is_and_the_projects_own_comes_first(tmp_path):
    from team_setting import kind_from_yaml
    assert kind_from_yaml("team:\n  enabled: true\n") == "software_development", "a config from before has no such line"
    assert kind_from_yaml("team:\n  enabled: true\n  kind: our_shop # ours\n") == "our_shop" and kind_from_yaml("other:\n  kind: x\n") == "software_development"
    for text in ("team:\n  kind: a\n  kind: b\n", "team:\n  kind: ../x\n"):
        with pytest.raises(TeamSettingError):
            kind_from_yaml(text)
    config = tmp_path / "config/context_compass_config.yaml"
    write(config, "team:\n  enabled: true\n  kind: our_shop\n")
    with pytest.raises(RouteError, match="no such team"):
        reading_routes.team_page(tmp_path)
    write(tmp_path / "team_onboarding/user_defined/our_shop/TEAM.MD", "# Ours\n")
    assert reading_routes.team_page(tmp_path) == "team_onboarding/user_defined/our_shop/TEAM.MD"
    assert reading_routes.team_page(PKG_ROOT) == TEAM_HOME + "TEAM.MD"


@pytest.mark.parametrize("role", ["project_manager", "architect", "engineer", "design_engineer"])
def test_everybody_in_a_team_knows_the_others_and_watches_for_drift(role):
    added = lists(role, "on")[1] - lists(role, "off")[1]
    assert {TEAM_HOME + page for page in ("WHO_IS_WHO.MD", "PLAYBOOKS.MD", "playbooks/watching_for_drift.md", f"{role}/IN_THE_TEAM.MD")} <= added
    pairs = {p.rsplit("/", 1)[1] for p in added if "/pairs/" in p}
    assert pairs == {p.name for p in (PKG_ROOT / TEAM_HOME / "pairs").glob("*.md") if re.search(rf"(^|_and_){role}(_and_|\.md)", p.name)} and len(pairs) == 3
    assert (TEAM_HOME + "playbooks/running_the_team.md" in added) == (role == "project_manager")


def test_a_playbook_is_reached_and_a_ticket_form_has_what_general_asks_for():
    shown = (PKG_ROOT / TEAM_HOME / "PLAYBOOKS.MD").read_text(encoding="utf-8")
    listed = entries(TEAM_HOME + "general/TEAM_SKILLS.MD") | entries(TEAM_HOME + "project_manager/TEAM_SKILLS.MD")
    for page in (PKG_ROOT / TEAM_HOME / "playbooks").glob("*.md"):
        assert f"`{page.name}`" in shown and f"{TEAM_HOME}playbooks/{page.name}" in listed, page.name
    for form in (PKG_ROOT / "templates/issues").glob("*.md"):
        said = form.read_text(encoding="utf-8")
        assert "**Status:**" in said and "\n## Notes\n" in said and "\n## Summary\n" in said, form.name


def test_the_setup_guide_names_the_label_of_every_ticket_form():
    """GitHub leaves out a label that nobody has created, and says nothing."""
    forms = list((PKG_ROOT / "templates/issues").glob("*.md"))
    texts = [p.read_text(encoding="utf-8") for p in forms]
    used = {label for text in texts for label in re.findall(r"(?m)^labels: .*?(cc-[a-z-]+)", text)}
    guide = (PKG_ROOT / TEAM_HOME / "SET_UP_GITHUB.MD").read_text(encoding="utf-8")
    named = set(re.findall(r"`(cc-[a-z-]+)`", guide))
    assert len(used) == len(forms) and used == named
