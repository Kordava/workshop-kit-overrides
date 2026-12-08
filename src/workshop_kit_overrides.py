"""Workshop Kit Overrides."""
import argparse
import json
import sys
from pathlib import Path



def run(data):
    """Resolve a workshop order against its template slots."""
    template = data["template"]
    slots = template["slots"]
    if slots.keys() != {"tool", "holder", "consumables"}:
        raise ValueError("template must define tool, holder, and consumables")
    overrides = data.get("overrides", {})
    unknown = overrides.keys() - slots.keys()
    if unknown:
        raise ValueError(f"unknown slot: {sorted(unknown)[0]}")
    items = slots | overrides
    if not items["tool"] or not items["consumables"]:
        raise ValueError("tool and consumables are required")
    if items == slots:
        return {"template": template["id"]}
    return {"items": items}


def main():
    """Read one JSON scenario and print its result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
