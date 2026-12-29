"""Read the existing role dialect for reporting, not for agent authorization."""

from __future__ import annotations

import pathlib
import re
import difflib
import json

from team_setting import TEAM_ROLES, TEAM_STATES, TeamSettingError, kind_from_yaml, team_from_yaml
from ticket_backend import BACKENDS, backend_from_yaml, BackendConfigError


class RouteError(ValueError):
    """A declaration cannot safely establish a reading route."""


GENERAL = "agent_onboarding/default/general/"
ENTRY = (
    "AGENTS.MD", "SKILLS.MD", "config/context_compass_config.yaml",
    GENERAL + "skills/execution_contract.md",
    GENERAL + "skills/work_tracking_backend.md",
    GENERAL + "skills/agent_communication_backend.md",
    GENERAL + "skills/agent_session_state.md",
    GENERAL + "skills/harness_custom_instructions.md",
)
TICKETS = BACKENDS
COMMUNICATIONS = ("mailbox", "custom")
# Chat transports carry messages only; registration and setup state stay on the boards.
CHAT_TRANSPORTS = ("custom",)
# Two layers had a name of their own up to 3.4. A config that still has one goes on working: it counts as
# `custom`, with the page that ships for it.
OLDER_LAYERS = {"claude_internal_communication": "examples/communication/claude_code.md", "codex_mcp": "examples/communication/codex.md"}
EVENTS = ("onboard", "reonboard")
READING_MODES = ("lean", "full")
# Each heading prefix maps to every (dimension, value) pair that must hold.
# `boards` is derived from the ticket backend: only github_issues keeps the
# boards on GitHub; every other backend uses the local board files.
CONDITIONS = {
    "local backend": (("ticket", "local"),),
    "github codex plugin": (("ticket", "github_codex_plugin"),),
    "github issues backend": (("ticket", "github_issues"),),
    "local boards": (("boards", "local"),),
    "mailbox communication": (("communication", "mailbox"), ("boards", "local")),
    "custom communication": (("communication", "custom"),),
    "general training": (("training", "general"),),
    "on-demand skills after the choice": (("training", "chosen"),),
}
# What the team adds has a folder for each role in here, with its list, its skills and its cache.
TEAM_HOME = "team_onboarding/default/software_development/"
TEAM_LIST = "TEAM_SKILLS.MD"
# Where a role has its big pages about one method each.
CACHE = "agent_onboarding/default/{role}/skills/cache/"
# One file for each role, and `general.yaml` for all of them. The first three keys hold names of pages,
# and are chosen with the owner. `reads` is the role's own list. Every other key is for the agents
# alone, so a role can add what it needs. A role reads no more whole pages at its start than this.
ROLE_FILES = "config/roles/"
CHOSEN = ("design", "methodologies", "way_of_working")
FOR_EVERYBODY = "general"
# What the architect has chosen with the owner is for everybody who works on the system.
BUILD_ON_THE_DESIGN = {"engineer", "design_engineer", "project_manager"}
MOST_PAGES = {"project_manager": 3}
OWN_READS_LIMIT = 60_000        # characters, because an agent can count those itself


def boards_for(ticket: str) -> str:
    """Where the boards live for a ticket backend: `github` or `local`."""
    return "github" if ticket == "github_issues" else "local"


def relative_path(root: pathlib.Path, value: str) -> str:
    value = value.replace("\\", "/")
    if (pathlib.PureWindowsPath(value).drive or value.startswith("/")
            or any(char in value for char in "*?[]")):
        raise RouteError(f"Use a literal Context Compass-relative path: {value}")
    target = (root / value).resolve()
    if not target.is_relative_to(root.resolve()):
        raise RouteError(f"Path leaves the selected Context Compass root: {value}")
    return target.relative_to(root.resolve()).as_posix()


def read_text(root: pathlib.Path, path: str) -> str:
    target = root / relative_path(root, path)
    if target.stat().st_size > 2 * 1024 * 1024:
        raise RouteError(f"Routing declaration exceeds the 2 MiB safety limit: {path}")
    return target.read_text(encoding="utf-8-sig")


def registry(root: pathlib.Path) -> dict:
    text = read_text(root, "SKILLS.MD")
    section = re.search(r"(?ms)^## Role registry\s*\n(.*?)(?=^## |\Z)", text)
    if not section:
        raise RouteError("SKILLS.MD has no Role registry section")
    result, paths = {}, set()
    first_line = text[:section.start(1)].count("\n") + 1
    for number, line in enumerate(section[1].splitlines(), first_line):
        if not re.match(r"^\|\s*`[^`]+`\s*\|", line):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if len(cells) != 6:
            raise RouteError("Expected the six-column role registry contract")
        name, path, parent, user_defined, selectable, readme = cells
        path = relative_path(root, path)
        twin = next((other for other in result if other.casefold() == name.casefold()), None)
        # A project may have a role of its own under the name of one that came with the team.
        # The project's own counts, and `chain` refuses it once a team is on.
        in_place_of = None
        if twin and path in TEAM_ROLES:
            result[twin]["in_place_of"] = path
            continue
        if twin and result[twin]["path"] in TEAM_ROLES:
            in_place_of = result.pop(twin)["path"]
            twin = None
        if twin or not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise RouteError(f"Invalid or duplicate registered role: {name}")
        if path.casefold() in paths:
            raise RouteError(f"Roles share an ambiguous skills entrypoint: {path}")
        if any(value not in ("yes", "no") for value in (user_defined, selectable, readme)):
            raise RouteError(f"Invalid registry flags for {name}")
        paths.add(path.casefold())
        result[name] = {"path": path, "parent": None if parent == "-" else parent,
                        "reads_readme": readme == "yes", "user_defined": user_defined == "yes",
                        "selectable_after_onboarding": selectable == "yes", "line": number,
                        "in_place_of": in_place_of}
    if not result:
        raise RouteError("The role registry is empty")
    return result


def heading(line: str):
    if not line or line.startswith(("-", " ", "|", "```")) or "`" in line:
        return None
    label = re.sub(r"^[# ]+", "", line).strip().strip("*").rstrip(":")
    explicit = line.startswith("#") or line.startswith("**") and line.endswith("**")
    if not explicit and any(mark in label for mark in ".,;"):
        return None
    lower = label.lower()
    state = None
    if lower.startswith("on-demand"):
        state = "on_demand"
    elif lower.startswith("self-directed"):
        state = "self_directed"
    elif len(label) < 120 and ("baseline" in lower or lower == "active skills"):
        state = "baseline"
    if state is None:
        return None
    condition = next((value for prefix, value in CONDITIONS.items() if lower.startswith(prefix)), None)
    if_exists = state == "baseline" and bool(re.search(
        r"\b(?:that exists|if present|when present|if available|when available)\b", lower))
    if state == "baseline" and condition is None and re.search(r"\b(backend|communication)\b", lower):
        raise RouteError(f"Unsupported conditional baseline: {label}")
    if state == "baseline" and condition is None and not if_exists and re.search(r"\b(if|when|unless)\b", lower):
        raise RouteError(f"Unsupported conditional baseline: {label}")
    return {"label": label, "state": state, "condition": condition,
            "if_exists": if_exists}


def manifest(root: pathlib.Path, path: str) -> dict:
    text = read_text(root, path)
    parents = re.findall(r"(?m)^- `INHERITS_SKILLS_FROM: ([^`]+)`\s*$", text)
    adds = path.endswith("/" + TEAM_LIST)      # read after a role's own list, so it has no parent
    if len(parents) != (0 if adds else 1):
        raise RouteError(f"Expected {'no' if adds else 'one'} inheritance header in {path}")
    entries, sections, current = [], [], None
    lines, fenced = text.splitlines(), False
    for number, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        boundary = (number == 1 or not lines[number - 2].strip() or line.startswith("#")
                    or line.startswith("**") and line.endswith("**")
                    or number < len(lines) and lines[number].startswith("- `"))
        new = heading(line) if boundary else None
        if new:
            current = dict(new, line=number, paths=[])
            sections.append(current)
            continue
        if current and current["state"] == "self_directed" and line.startswith("Every system document"):
            entries.append({"path": "system_docs/", "recursive": True, "source": path,
                            "line": number, "state": "self_directed", "section": current["label"],
                            "condition": None, "if_exists": True})
        if line.startswith("## "):
            current = None
        match = re.match(r"^- `([^`]+)`(?:\s.*)?$", line)
        if not match or match[1].startswith("INHERITS_SKILLS_FROM:"):
            continue
        value = match[1]
        if "/" not in value and "." not in value:
            continue
        if current is None:
            raise RouteError(f"Unclassified skill entry at {path}:{number}: {value}")
        entry = {"path": relative_path(root, value), "source": path, "line": number,
                 "state": current["state"], "section": current["label"],
                 "condition": current["condition"], "if_exists": current["if_exists"]}
        entries.append(entry)
        current["paths"].append(entry["path"])
    return {"path": path, "parent": None if adds or parents[0] == "none" else relative_path(root, parents[0]),
            "entries": entries, "sections": sections}


def chain(root: pathlib.Path, roles: dict, name: str, team: str = "off") -> tuple[list[str], dict]:
    """The roles to read, parent first, and what each one declares.

    It is the same with a team and without one. `team_lists` has what is read after it.
    """
    order, manifests, visiting = [], {}, set()

    def visit(role):
        if role not in roles:
            raise RouteError(f"Unregistered parent role: {role}")
        if role in visiting:
            raise RouteError(f"Role inheritance cycle at {role}")
        visiting.add(role)
        row = roles[role]
        if team == "on" and row["in_place_of"]:
            raise RouteError(f"A team needs its own {role} role, and the project has one of its own under that "
                             "name: rename the project's, or set team.enabled to false")
        value = manifest(root, row["path"])
        parent = row["parent"]
        expected = roles[parent]["path"] if parent in roles else None
        if parent and parent not in roles or value["parent"] != expected:
            raise RouteError(f"Registry and inheritance header disagree for {role}")
        if parent:
            visit(parent)
        visiting.remove(role)
        manifests[role] = value
        order.append(role)

    visit(name)
    return order, manifests


def team_lists(root: pathlib.Path, roles: dict, order: list[str]) -> list[tuple[str, dict]]:
    """What a role reads for a team, after its own lists: the one that everybody shares, and the
    one for the role, or for the closest role it is built on."""
    found = []
    for role in order:
        path = f"{TEAM_HOME}{role}/{TEAM_LIST}"
        if (root / path).is_file():
            found.append((role, manifest(root, path)))
    return [each for each in found if each[0] == order[0]] + [each for each in found[-1:] if each[0] != order[0]]


def special_instructions_for(paths: list[str], roles: dict, name: str) -> list[str]:
    """The project's own rules that this role reads: the ones for everybody, and then its own.

    A folder with the name of another role is left out. `general` is for everybody, because every
    role is built on it, and so is a folder that no role is named after.
    """
    names = {role.casefold() for role in roles} - {"general"}

    def folder(path):
        parts = path.split("/")
        return parts[1].casefold() if len(parts) > 2 and parts[1].casefold() in names else None

    return [p for p in paths if folder(p) is None] + [p for p in paths if folder(p) == name.casefold()]


def role_file(root: pathlib.Path, order: list[str]) -> dict | None:
    """What the closest role in the chain has chosen: its file in `config/roles/`, with the lists in it."""
    for role in reversed(order):
        path = f"{ROLE_FILES}{role}.yaml"
        if role != FOR_EVERYBODY and (root / path).is_file():
            return {"role": role, "path": path, "lists": role_lists(read_text(root, path), path), "chain": order}
    return None


def shared_role_files(root: pathlib.Path, order: list[str]) -> list[tuple[str, str]]:
    """The files beside its own that a role reads: the one for everybody, and what the architect has settled."""
    everybody, architect = (f"{ROLE_FILES}{role}.yaml" for role in (FOR_EVERYBODY, "architect"))
    found = [(everybody, "Settled for every role")] if FOR_EVERYBODY in order and (root / everybody).is_file() else []
    if BUILD_ON_THE_DESIGN & set(order) and (root / architect).is_file():
        lists = role_lists(read_text(root, architect), architect)
        if any(lists.get(key) for key in CHOSEN):
            found.append((architect, "The architecture and the methods that everybody goes by"))
    return found


def role_lists(text: str, path: str) -> dict[str, list[str]]:
    """The lists in a role file, written as `key: [a, b]` or with one `- a` for each line.

    A key that isn't known here belongs to the project. It may hold any text, and nothing is done with it.
    A key that is nearly a known one is refused, because its names would be lost without a word.
    """
    lists, key = {}, None
    known = (*CHOSEN, "reads")
    for number, line in enumerate(text.lstrip("\ufeff").splitlines(), 1):
        line = re.sub(r"(^|\s)#.*$", "", line).rstrip()
        item = re.fullmatch(r"\s*- (\S+)", line)
        start = re.fullmatch(r"([a-z_]+):\s*(\[[^\[\]]*\])?", line)
        own = re.fullmatch(r"([a-z][a-z0-9_]*):(?:\s.*)?", line)
        if own and own[1] not in known:
            meant = difflib.get_close_matches(own[1], known, 1, 0.8)
            if meant or own[1] in lists:
                raise RouteError(f"{path}:{number}: {own[1]} " + (f"is nearly `{meant[0]}`: write that, or choose another name" if meant else "is there twice"))
            key, lists[own[1]] = own[1], []
        elif key and key not in known and re.fullmatch(r"\s*- \S.*|\s+\S.*", line):
            continue
        elif item and key:
            lists[key].append(item[1].strip("'\""))
        elif start and start[1] in known and start[1] not in lists:
            key = None if start[2] else start[1]
            lists[start[1]] = [x.strip().strip("'\"") for x in (start[2] or "[]")[1:-1].split(",") if x.strip()]
        elif line:
            raise RouteError(f"{path}:{number}: expected a list on one line, such as `design: [code/layered]`, or one `- name` on each line")
    return lists


def chosen_pages(root: pathlib.Path, file: dict) -> tuple[list[str], list[str]]:
    """The pages that a role file asks for, and the names in it that no role has a page for.

    A name that only another role has a page for is left out: the architect writes down names for the developers, too.
    """
    homes = list(root.glob(CACHE.format(role="*")))

    def page(name):
        """The page in the folder of the closest role that has one."""
        paths = [f"{CACHE.format(role=role)}{name}.md" for role in reversed(file["chain"])]
        return next((p for p in paths if (root / p).is_file()), None)

    names = [n for key in CHOSEN for n in file["lists"].get(key, []) if n != "plain"]
    wanted = file["lists"].get("reads", [])
    reads = [relative_path(root, n) if "." in n.rsplit("/", 1)[-1] else page(n) for n in wanted]
    unknown = [n for n in names if not any((home / f"{n}.md").is_file() for home in homes)]
    unknown += [n for n, path in zip(wanted, reads) if path is None]
    most = next((MOST_PAGES[role] for role in file["chain"] if role in MOST_PAGES), 7)
    return [p for p in map(page, names) if p][:most] + [p for p in reads if p], unknown


def role_file_warnings(root: pathlib.Path, roles: dict) -> list[str]:
    """What a role file asks for that nobody can read, or that is more than its own list may hold."""
    found = []
    for role in roles:
        order, parent = [], role
        while parent in roles and parent not in order:
            order.insert(0, parent)
            parent = roles[parent]["parent"]
        file = role_file(root, order)
        if not file or file["role"] != role:
            continue
        found += [f"{file['path']}: no page for {name}" for name in chosen_pages(root, file)[1]]
        own = [root / p for p in chosen_pages(root, dict(file, lists={"reads": file["lists"].get("reads", [])}))[0]]
        found += [f"{file['path']}: reads names a file that isn't there: {p.relative_to(root).as_posix()}" for p in own if not p.is_file()]
        size = sum(len(p.read_text(encoding="utf-8", errors="replace")) for p in own if p.is_file())
        if size > OWN_READS_LIMIT:
            found.append(f"{file['path']}: reads holds {size:,} characters, and {OWN_READS_LIMIT:,} are meant")
    return found


def configured_backends(root: pathlib.Path) -> tuple[str, str]:
    text = read_text(root, "config/context_compass_config.yaml")
    try:
        ticket = backend_from_yaml(text)
    except BackendConfigError as exc:
        raise RouteError(f"Cannot resolve configured backends: {exc}") from exc
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if re.match(
        r"^(?:agent_communication|'agent_communication'|\"agent_communication\"):", line)), None)
    if start is None:
        return ticket, "mailbox"
    if not re.fullmatch(r"(?:agent_communication|'agent_communication'|\"agent_communication\"):\s*(?:#.*)?", lines[start]):
        raise RouteError("agent_communication must use a literal block mapping")
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].strip() and not lines[i][0].isspace() and not lines[i].startswith("#")), len(lines))
    block = [line for line in lines[start + 1:end] if line.strip() and not line.lstrip().startswith("#")]
    if any("\t" in line[:len(line) - len(line.lstrip())] or line.lstrip().startswith("<<:") for line in block):
        raise RouteError("Unsupported communication mapping indentation or YAML merge")
    indent = min((len(line) - len(line.lstrip()) for line in block), default=0)
    selectors = []
    for line in block:
        if len(line) - len(line.lstrip()) == indent:
            match = re.fullmatch(r"\s*(?:backend|'backend'|\"backend\"):\s*(.*?)\s*", line)
            if match:
                selectors.append(re.split(r"\s+#", match[1], maxsplit=1)[0].strip())
    if len(selectors) > 1:
        raise RouteError("Duplicate agent_communication.backend selector")
    value = selectors[0] if selectors else "mailbox"
    if value.startswith('"'):
        try:
            value = json.loads(value)
        except ValueError as exc:
            raise RouteError("Communication backend must be a literal string") from exc
    elif value.startswith("'") and value.endswith("'"):
        value = value[1:-1].replace("''", "'")
    if value in OLDER_LAYERS:
        return ticket, "custom"
    if value not in COMMUNICATIONS:
        raise RouteError("Select mailbox or custom explicitly")
    return ticket, value


def older_layer(root: pathlib.Path) -> str | None:
    """The page for a layer that the config still calls by the name it had up to 3.4."""
    text = read_text(root, "config/context_compass_config.yaml")
    found = re.search(rf"(?m)^\s+['\"]?backend['\"]?:\s*['\"]?({'|'.join(OLDER_LAYERS)})\b", text)
    return OLDER_LAYERS[found[1]] if found else None


def configured_reading_mode(root: pathlib.Path) -> str:
    """Return `reading.mode` from config: `lean` (also when absent) or `full`."""
    lines = read_text(root, "config/context_compass_config.yaml").splitlines()
    start = next((i for i, line in enumerate(lines)
                  if re.match(r"^(?:reading|'reading'|\"reading\"):", line)), None)
    if start is None:
        return "lean"
    if not re.fullmatch(r"(?:reading|'reading'|\"reading\"):\s*(?:#.*)?", lines[start]):
        raise RouteError("reading must use a literal block mapping")
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].strip() and not lines[i][0].isspace() and not lines[i].startswith("#")), len(lines))
    block = [line for line in lines[start + 1:end] if line.strip() and not line.lstrip().startswith("#")]
    indent = min((len(line) - len(line.lstrip()) for line in block), default=0)
    values = []
    for line in block:
        match = re.fullmatch(r"\s*(?:mode|'mode'|\"mode\"):\s*(.*?)\s*", line)
        if match and len(line) - len(line.lstrip()) == indent:
            values.append(re.split(r"\s+#", match[1], maxsplit=1)[0].strip().strip("'\""))
    if len(values) > 1:
        raise RouteError("Duplicate reading.mode selector")
    value = values[0] if values else "lean"
    if value not in READING_MODES:
        raise RouteError("Select reading.mode lean or full explicitly")
    return value


def configured_team(root: pathlib.Path) -> str:
    """Return `on` or `off` for `team.enabled`; `ask` and a missing block count as `off`."""
    try:
        return team_from_yaml(read_text(root, "config/context_compass_config.yaml"))
    except TeamSettingError as exc:
        raise RouteError(f"Cannot resolve the team setting: {exc}") from exc


def team_page(root: pathlib.Path) -> str:
    """The page of the team that `team.kind` names. One of the project's own comes before a shipped one."""
    try:
        kind = kind_from_yaml(read_text(root, "config/context_compass_config.yaml"))
    except TeamSettingError as exc:
        raise RouteError(f"Cannot resolve the team setting: {exc}") from exc
    for where in ("user_defined", "default"):
        path = f"team_onboarding/{where}/{kind}/TEAM.MD"
        if (root / path).is_file():
            return path
    raise RouteError(f"team.kind is {kind}, and team_onboarding/ has no such team")


def requirements(root, roles, name, ticket, communication, event, special_paths, resolved=None,
                 reading_mode="lean", team="off"):
    if reading_mode not in READING_MODES:
        raise RouteError(f"Unsupported reading mode: {reading_mode}")
    if team not in TEAM_STATES:
        raise RouteError(f"Unsupported team selection: {team}")
    order, manifests = resolved or chain(root, roles, name, team)
    entry_text = read_text(root, "AGENTS.MD")
    def locate(label):
        return next((i for i, line in enumerate(entry_text.splitlines(), 1) if line.startswith(label)), None)
    required = [{"path": path, "reason": "Runtime entrypoint", "source": "AGENTS.MD",
                 "line": locate("## Onboarding Gate"), "state": "baseline", "if_exists": False}
                for path in ENTRY]
    if event == "reonboard":
        required.append({"path": GENERAL + "skills/compaction_requirements.md",
                         "reason": "Recovery entrypoint", "source": "AGENTS.MD", "line": locate("## Compaction Directive"),
                         "state": "baseline", "if_exists": False})
    required += [{"path": path, "reason": "Project special instructions", "source": "AGENTS.MD",
                  "line": locate("## Project Instructions Bootstrap"), "state": "baseline", "if_exists": False}
                 for path in special_instructions_for(special_paths, roles, name)]
    boards = boards_for(ticket)
    if boards == "local":
        required.append({"path": "mailbox_board.md", "reason": "Shared session state; relevant Notes/messages remain session-specific",
                         "source": GENERAL + "skills/agent_session_state.md", "line": 9,
                         "state": "baseline", "if_exists": False})
    if communication == "custom" and GENERAL + "SKILLS.MD" in {row["path"] for name, row in roles.items() if name in order} and (page := older_layer(root)):
        required.append({"path": page, "reason": "The communication layer that the config names", "source": GENERAL + "skills/agent_communication_backend.md",
                         "line": 1, "state": "baseline", "if_exists": False})
    file = role_file(root, order)
    chosen = file and any(file["lists"].get(key) for key in CHOSEN)
    selected = {"ticket": ticket, "communication": communication, "boards": boards,
                "training": "chosen" if chosen else "general"}
    optional, sections = [], []
    lists = [(role, manifests[role], "Role manifest") for role in order]
    if team == "on":
        lists += [(role, value, "Team list") for role, value in team_lists(root, roles, order)]
    for role, value, kind in lists:
        row = roles[role]
        required.append({"path": value["path"], "reason": f"{kind}: {role}",
                         "source": "SKILLS.MD", "line": row["line"], "state": "baseline", "if_exists": False})
        if row["reads_readme"] and kind == "Role manifest":
            required.append({"path": str(pathlib.PurePosixPath(row["path"]).parent / "README.md"),
                             "reason": f"Registry README policy: {role}", "source": "SKILLS.MD",
                             "line": row["line"], "state": "baseline", "if_exists": False})
        sections += [dict(section, source=value["path"]) for section in value["sections"]
                     if section["state"] != "baseline"]
        for entry in value["entries"]:
            condition = entry.get("condition")
            if condition and any(selected[dimension] != wanted for dimension, wanted in condition):
                continue
            entry = dict(entry, reason=f"{role}: {entry['section']}")
            if entry["path"] == TEAM_HOME + "TEAM.MD":
                entry["path"] = team_page(root)
            eager = entry["state"] == "baseline" or (reading_mode == "full" and entry["state"] == "on_demand")
            if eager and entry["state"] == "on_demand":
                entry["reason"] += " (reading.mode full)"
            (required if eager else optional).append(entry)
    required += [{"path": path, "reason": reason, "source": "AGENTS.MD", "line": locate("## Onboarding Gate"), "state": "baseline", "if_exists": False}
                 for path, reason in shared_role_files(root, order) if not file or path != file["path"]]
    if file:
        required += [{"path": path, "reason": reason, "source": file["path"], "line": 1, "state": "baseline", "if_exists": False}
                     for path, reason in [(file["path"], f"Role file: {file['role']}"),
                                          *((p, f"Chosen for {file['role']}") for p in chosen_pages(root, file)[0])]]
    return {"role_chain": order, "required": required, "optional": optional,
            "optional_sections": sections}
