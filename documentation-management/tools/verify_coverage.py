import json
import sys
from guard import coverage, load_registers

if __name__ == "__main__":
    try:
        errors, stats = coverage(load_registers())
        print(json.dumps({"status": "FAIL" if errors else "PASS_STRUCTURAL", **stats, "errors": errors}, indent=2))
        sys.exit(bool(errors))
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        sys.exit(1)
