import argparse
import hashlib
import json
from pathlib import Path
import sys
from guard import ROOT, build_packet, coverage, git, integrity, load_registers

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    parser.add_argument("--affected", action="append", default=[])
    parser.add_argument("--source-id", action="append", default=[])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        errors, _ = integrity()
        if errors:
            raise ValueError("integrity check failed; run verify_integrity.py")
        data = load_registers()
        errors, _ = coverage(data)
        if errors:
            raise ValueError("register verification failed; run verify_coverage.py")
        packet = build_packet(data, args.task, args.affected, args.source_id)
        packet["git_head"] = git("rev-parse", "HEAD").decode().strip()
        payload = (json.dumps(packet, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        target = args.output.resolve()
        if target.is_relative_to(ROOT):
            raise ValueError("write packet outside the repository; preserve approved evidence through existing ownership workflow")
        with target.open("xb") as stream:
            stream.write(payload)
        print(json.dumps({"status": "CANDIDATE_PACKET_REVIEW_REQUIRED", "path": str(target), "sha256": hashlib.sha256(payload).hexdigest(),
            "documents": len(packet["source_documents"]), "candidate_units": len(packet["units"]), "acceptance_ids": len(packet["acceptance_scenarios"]),
            "prerequisite_nodes": len(packet["scope"]["prerequisites"]), "reverse_impact_nodes": len(packet["scope"]["reverse_impact_candidates"]),
            "unallocated_unit_ids": len(packet["unallocated_unit_ids"]), "semantic_review": "REQUIRED"}, indent=2))
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        sys.exit(1)
