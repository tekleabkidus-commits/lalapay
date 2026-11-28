"""Read-only verification of saved review inputs, plus two explicit source copies."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[2]
BASE = ROOT / "implementation-playbook-1.0.0/reference/baseline-2.1.0"
sha = lambda data: hashlib.sha256(data).hexdigest()
errors = []
snapshot = OWN / "source-baseline-001"
manifest = json.loads((snapshot / "MANIFEST.json").read_text(encoding="utf-8"))
for row in manifest["files"]:
    actual = sha((snapshot / row["path"]).read_bytes())
    if actual != row["sha256"]:
        errors.append({"path": row["path"], "issue": "captured hash mismatch"})

expected = {row["path"]: row["sha256"].lower() for row in
            json.loads((BASE / "docs-manifest.json").read_text(encoding="utf-8"))["documents"]}
coverage = json.loads((OWN / "source-coverage/SOURCE-MANIFEST.json").read_text(encoding="utf-8-sig"))
checked_frozen = 0
for row in coverage["sources"]:
    path = Path(row["absolute_path"])
    if path.is_relative_to(BASE):
        digest = sha(path.read_bytes())
        canonical = expected.get(path.relative_to(BASE).as_posix())
        if digest != row["sha256"].lower() or (canonical is not None and digest != canonical):
            errors.append({"path": str(path), "issue": "coverage frozen source mismatch"})
        checked_frozen += canonical is not None

extra_dir = OWN / "source-supplement-001"
extra = []
for relative in ("docs-engineering/frontend/07-PWA-MOBILE-BEHAVIOR.md",
                 "docs-engineering/qa/10-FRONTEND-E2E-TESTS.md"):
    data = (BASE / relative).read_bytes()
    digest = sha(data)
    if digest != expected[relative]:
        errors.append({"path": relative, "issue": "supplement canonical hash mismatch"})
    dest = extra_dir / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.read_bytes() != data:
        raise RuntimeError("Refusing to overwrite changed supplemental checkpoint")
    dest.write_bytes(data)
    extra.append({"path": relative, "sha256": digest, "canonical_match": digest == expected[relative]})
extra_manifest = extra_dir / "MANIFEST.json"
if not extra_manifest.exists():
    extra_manifest.write_text(json.dumps({"id": "S2B-SOURCE-SUPPLEMENT-001", "files": extra}, indent=2) + "\n", encoding="utf-8")

checklist = OWN / "source-coverage/U0.01-SOURCE-COVERAGE-CHECKLIST.md"
checklist_sha = sha(checklist.read_bytes())
if checklist_sha != "695f0e746be0c0964e5a9803d1ca52fc908cd389a77b3628b66b2d196a0bd272":
    errors.append({"path": str(checklist), "issue": "checklist differs from reviewed report"})

result = {"id": "S2B-EVIDENCE-001", "executed_at_utc": datetime.now(timezone.utc).isoformat(),
          "command": "python supervision/reviews/S2B/verify_review_evidence.py",
          "captured_files_verified": len(manifest["files"]),
          "coverage_frozen_files_checked_against_canonical": checked_frozen,
          "supplemental_frozen_files_captured": len(extra), "checklist_sha256": checklist_sha,
          "errors": errors, "result": "PASS_SOURCE_IDENTITIES_ONLY" if not errors else "FAIL",
          "application_tests": "NOT_RUN", "browser_tests": "NOT_RUN", "acceptance": "NOT_GRANTED"}
out = OWN / "EVIDENCE-VERIFICATION-001.json"
if out.exists():
    raise RuntimeError("Use a new record identity to rerun; preserve original result")
out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
raise SystemExit(1 if errors else 0)
