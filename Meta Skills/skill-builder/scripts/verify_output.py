"""Check the required top-level fields of a JSON handoff."""
import argparse
import json
from pathlib import Path
import sys

TYPES = {
    "array": (list,),
    "boolean": (bool,),
    "integer": (int,),
    "null": (type(None),),
    "number": (int, float),
    "object": (dict,),
    "string": (str,),
}


def parse_rule(rule: str) -> tuple[str, str]:
    field, _, kind = rule.partition("=")
    if not field or kind not in TYPES:
        raise argparse.ArgumentTypeError(
            "expected FIELD=TYPE, where TYPE is " + ", ".join(TYPES)
        )
    return field, kind


def reject_constant(value: str) -> None:
    raise ValueError(f"{value} is not a JSON constant")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--require", action="append", required=True, type=parse_rule)
    args = parser.parse_args(argv)

    try:
        payload = json.loads(
            args.artifact.read_text(encoding="utf-8-sig"),
            parse_constant=reject_constant,
        )
    except OSError as exc:
        print(f"FAIL: cannot read artifact: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"FAIL: invalid JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(payload, dict):
        print("FAIL: expected a top-level object", file=sys.stderr)
        return 1

    errors = []
    for field, kind in args.require:
        if field not in payload:
            errors.append(f"missing required field {field!r}")
        elif type(payload[field]) not in TYPES[kind]:
            errors.append(f"field {field!r} expected {kind}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"PASS: {len(args.require)} field check(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
