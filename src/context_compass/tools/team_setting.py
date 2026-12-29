"""Read the `team.enabled` setting from the config, without a YAML parser."""

import re

TEAM_STATES = ("off", "on")

# These two came with the team. Anybody can take them alone, too. While no team is on, they
# make room for a role of the project's own that has the same name.
TEAM_ROLES = ("agent_onboarding/default/architect/SKILLS.MD",
              "agent_onboarding/default/project_manager/SKILLS.MD")


# The team that counts when `team.enabled` is true and `team.kind` names none.
DEFAULT_KIND = "software_development"


class TeamSettingError(ValueError):
    """The team setting cannot be read without guessing."""


def team_from_yaml(text: str) -> str:
    """Return `on` when a project works as a team of roles, and `off` when it doesn't.

    Only `true` switches the team on. `ask` means that nobody has decided yet, and a
    config without the block predates the setting, so both count as off: an upgrade
    must never put a running project under rules it did not choose. Any other value
    is refused rather than read as one of the three.
    """
    lines = text.lstrip("\ufeff").splitlines()
    start = next((i for i, line in enumerate(lines) if re.match(r"^team:", line)), None)
    if start is None:
        return "off"
    if not re.fullmatch(r"team:\s*(?:#.*)?", lines[start]):
        raise TeamSettingError("team must be a block with an `enabled` line below it")
    end = next((i for i in range(start + 1, len(lines))
                if lines[i].strip() and not lines[i][0].isspace() and not lines[i].startswith("#")), len(lines))
    block = [line for line in lines[start + 1:end] if line.strip() and not line.lstrip().startswith("#")]
    indent = min((len(line) - len(line.lstrip()) for line in block), default=0)
    values = [match[1] for line in block if len(line) - len(line.lstrip()) == indent
              and (match := re.fullmatch(r"\s*enabled:\s*(.*?)\s*", line))]
    if len(values) > 1:
        raise TeamSettingError("team.enabled is set more than once")
    value = re.split(r"(?:^|\s+)#", values[0], maxsplit=1)[0].strip().strip("'\"").lower() if values else "ask"
    if value not in ("true", "false", "ask"):
        raise TeamSettingError(f"team.enabled is {value!r}: set it to true, false or ask")
    return "on" if value == "true" else "off"


def kind_from_yaml(text: str) -> str:
    """Return the name of the team in `team.kind`: a folder in `team_onboarding/user_defined/` or `default/`.

    A config from before 4.0 has no such line, so a missing one means the software team.
    """
    block = re.search(r"(?m)^team:[^\n]*\n((?:[ \t]+[^\n]*\n|[ \t]*(?:#[^\n]*)?\n)*)", text.lstrip("\ufeff").rstrip() + "\n")
    found = re.findall(r"(?m)^\s+kind:[ \t]*([^\n#]*)", block[1]) if block else []
    if len(found) > 1:
        raise TeamSettingError("team.kind is set more than once")
    name = found[0].strip().strip("'\"") if found else ""
    if name and not re.fullmatch(r"[a-z0-9_]+", name):
        raise TeamSettingError(f"team.kind is {name!r}: write the name of a folder in team_onboarding/")
    return name or DEFAULT_KIND
