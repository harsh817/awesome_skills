"""Validate a course decomposition plan against an independently recorded inventory."""
import argparse
import json
from pathlib import Path, PurePosixPath
import sys


def read_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def text(row: dict, key: str) -> str:
    value = row.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} requires a nonempty string")
    return value.strip()


def rows(packet: dict, key: str) -> list[dict]:
    value = packet.get(key)
    if not isinstance(value, list) or any(not isinstance(row, dict) for row in value):
        raise ValueError(f"{key} requires an array of objects")
    return value


def unique_strings(values: object, label: str) -> set[str]:
    if not isinstance(values, list) or not values:
        raise ValueError(f"{label} requires a nonempty array")
    seen: set[str] = set()
    for value in values:
        if not isinstance(value, str) or not value.strip() or value != value.strip():
            raise ValueError(f"{label} requires nonempty strings without surrounding spaces")
        if value in seen:
            raise ValueError(f"duplicate {label} entry: {value}")
        seen.add(value)
    return seen


def validate_skills(packet: dict) -> set[str]:
    skills = rows(packet, "skills")
    if not skills or type(packet.get("skill_count")) is not int or packet["skill_count"] != len(skills):
        raise ValueError("skill_count must match a nonempty skills array")
    names = unique_strings([text(row, "name") for row in skills], "skill names")
    deliverables = []
    for skill in skills:
        text(skill, "trigger")
        text(skill, "verification")
        steps = skill.get("procedure")
        if not isinstance(steps, list) or not steps:
            raise ValueError("procedure requires a nonempty array")
        for step in steps:
            text({"step": step}, "step")
        deliverables.append(" ".join(text(skill, "deliverable").casefold().split()))
    unique_strings(deliverables, "deliverables")
    return names


def validate_sequence(packet: dict, names: set[str]) -> None:
    assigned = []
    stage_names = []
    for stage in rows(packet, "stages"):
        stage_names.append(text(stage, "name"))
        members = stage.get("skills")
        unique_strings(members, "stage skills")
        if len(members) > 3:
            raise ValueError("a stage may contain at most 3 skills")
        assigned.extend(members)
    unique_strings(stage_names, "stage names")
    if unique_strings(assigned, "stage assignments") != names:
        raise ValueError("stages must assign each proposed skill exactly once")
    order = {name: i for i, name in enumerate(assigned)}
    pairs = set()
    for edge in rows(packet, "handoffs"):
        source, target = text(edge, "from"), text(edge, "to")
        text(edge, "transfer")
        if source not in order or target not in order or order[source] >= order[target]:
            raise ValueError(f"handoff must point forward between known skills: {source} -> {target}")
        if (source, target) in pairs:
            raise ValueError(f"duplicate handoff: {source} -> {target}")
        pairs.add((source, target))


def validate_coverage(packet: dict, names: set[str], inventory: object) -> None:
    wanted = unique_strings(inventory, "inventory")
    mapped = []
    for row in rows(packet, "resources"):
        resource = text(row, "id")
        mapped.append(resource)
        if text(row, "skill") not in names:
            raise ValueError(f"unknown resource owner: {resource}")
        relative = text(row, "path")
        parts = PurePosixPath(relative).parts
        if (len(parts) < 2 or parts[0] not in {"references", "examples"}
                or ".." in parts or chr(92) in relative or ":" in relative
                or relative.endswith("/")):
            raise ValueError(f"resource destination must be a file under references/ or examples/: {resource}")
    seen = unique_strings(mapped, "mapped resource IDs") if mapped else set()
    if wanted - seen:
        raise ValueError("unmapped resource IDs: " + ", ".join(sorted(wanted - seen)))
    if seen - wanted:
        raise ValueError("unknown resource IDs: " + ", ".join(sorted(seen - wanted)))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--inventory", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        packet = read_json(args.plan)
        inventory = read_json(args.inventory)
        if not isinstance(packet, dict) or type(packet.get("version")) is not int or packet["version"] != 1:
            raise ValueError("expected a version 1 plan object")
        names = validate_skills(packet)
        validate_sequence(packet, names)
        validate_coverage(packet, names, inventory)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"PASS: {len(names)} skill(s), ordered stages and complete inventory mapping")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
