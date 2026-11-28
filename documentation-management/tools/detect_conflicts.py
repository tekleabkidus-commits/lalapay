"""Report machine-detectable conflicts; never infer semantic agreement."""
import json
import sys
from guard import coverage, load_registers

if __name__ == "__main__":
    try:
        data = load_registers()
        errors, stats = coverage(data)
        print(json.dumps({"status": "STRUCTURAL_CONFLICTS_FOUND" if errors else "NO_STRUCTURAL_CONFLICTS_FOUND",
            "structural_conflicts": errors, "unclassified_units": stats["unclassified_units"],
            "source_review_required": stats["source_review_required"],
            "semantic_conflict_review": "REQUIRED; this tool does not establish semantic consistency"}, indent=2))
        sys.exit(bool(errors))
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        sys.exit(1)
