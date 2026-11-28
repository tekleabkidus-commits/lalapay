"""Capture only explicit U0 review inputs; never traverse application trees."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent / "source-baseline-001"
PLAY = Path("implementation-playbook-1.0.0")
KIT = Path("claude-codex-stage-kit-1.0.0")
BASE = PLAY / "reference/baseline-2.1.0"

paths = [Path("supervision") / name for name in (
    "REVIEWER-INSTRUCTIONS.md", "PARALLEL-WORKSTREAMS.md", "DOCUMENTATION-POLICY.md",
    "SUPERVISOR-RUNBOOK.md", "CHECKPOINT-TEMPLATE.md", "CONTROL.json", "STAGE-PLAN.json")]
paths += [PLAY / "governance" / name for name in (
    "SCOPE-AND-AUTHORITY.md", "UI-CONTRACT.md", "SOURCE-GAPS-AND-DECISIONS.md",
    "DEPENDENCIES-AND-SCHEDULING.md", "EVIDENCE-AND-TESTING.md")]
paths += [PLAY / "ui/U00/README.md", PLAY / "ui/U00/SOURCE-READING-LIST.md",
          KIT / "ui/U00/SESSION-HANDOFF.md", BASE / "docs-manifest.json"]
for sub in ("U0.01", "U0.02", "U0.03", "U0.04"):
    paths += [PLAY / "ui/U00" / sub / "README.md", KIT / "ui/U00" / sub / "SESSION-HANDOFF.md"]
paths += [BASE / "docs-engineering" / name for name in (
    "00-README-DOCUMENTATION-INDEX.md",
    "frontend/01-FRONTEND-ARCHITECTURE.md",
    "frontend/08-FRONTEND-STATE-MANAGEMENT.md",
    "frontend/09-FRONTEND-SECURITY.md",
    "frontend/10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md",
    "api/08-IDEMPOTENCY-STANDARD.md", "api/09-ERROR-CATALOG.md",
    "spec/ERRATA-V4.4.md", "spec/agent_payment_platform_authoritative_v4_4_Final.md")]

manifest = json.loads((ROOT / BASE / "docs-manifest.json").read_text(encoding="utf-8-sig"))
expected = {row["path"]: row["sha256"] for row in manifest["documents"]}
rows = []
for relative in paths:
    data = (ROOT / relative).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    frozen_key = relative.relative_to(BASE).as_posix() if relative.is_relative_to(BASE) else None
    canonical = expected.get(frozen_key)
    if canonical and canonical.lower() != digest:
        raise RuntimeError(f"Frozen source hash mismatch: {relative}")
    dest = OUT / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.read_bytes() != data:
        raise RuntimeError(f"Refusing to overwrite changed checkpoint: {dest}")
    dest.write_bytes(data)
    rows.append({"path": relative.as_posix(), "sha256": digest, "bytes": len(data),
                 "canonical_manifest_match": True if canonical else None})

result = {"snapshot_id": "S2B-SOURCE-001", "captured_at_utc": datetime.now(timezone.utc).isoformat(),
          "source_release": "2.1.0", "planning_baseline": "1.0.0",
          "scope_note": "Explicit review input snapshot; copied bytes are not a claim of complete semantic review.",
          "files": rows}
manifest_path = OUT / "MANIFEST.json"
if manifest_path.exists():
    raise RuntimeError("Snapshot already exists; create a new identity for another capture")
manifest_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
summary = {"snapshot_id": result["snapshot_id"], "file_count": len(rows),
           "frozen_matches": sum(row["canonical_manifest_match"] is True for row in rows),
           "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
           "captured_at_utc": result["captured_at_utc"]}
(OUT / "CAPTURE-RESULT.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
