import argparse
import json
import sys
from guard import dependency_scope, load_registers

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    parser.add_argument("--affected", action="append", default=[])
    args = parser.parse_args()
    try:
        print(json.dumps(dependency_scope(load_registers(), args.task, args.affected), indent=2))
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        sys.exit(1)
