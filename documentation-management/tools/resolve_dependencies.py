import argparse
import json
import sys
from guard import coverage, dependency_scope, integrity, load_registers

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    parser.add_argument("--affected", action="append", default=[])
    args = parser.parse_args()
    try:
        errors, _ = integrity()
        if not errors:
            data = load_registers()
            errors, _ = coverage(data)
        if errors:
            raise ValueError("; ".join(errors))
        print(json.dumps(dependency_scope(data, args.task, args.affected), indent=2))
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        sys.exit(1)
