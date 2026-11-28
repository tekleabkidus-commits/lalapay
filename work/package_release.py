from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import shutil
import zipfile

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "documentation"
OUT = BASE / "outputs"
OLD = Path("C:/Users/Kidus/Documents/Codex/2026-09-06/un/work/lalapay-docs")
OUT.mkdir(exist_ok=True)
manifest = json.loads((ROOT / "docs-manifest.json").read_text(encoding="utf-8"))
baseline = json.loads((OLD / "docs-manifest.json").read_text(encoding="utf-8"))
changed = []
unchanged = []
for doc in baseline["documents"]:
    a, b = (OLD / doc["path"]).read_bytes(), (ROOT / doc["path"]).read_bytes()
    (unchanged if a == b else changed).append(doc["path"])
assert len(changed) == 48
assert len(manifest["documents"]) == 160

preserved = [p for p in ROOT.rglob("*") if p.is_file() and
             (p.relative_to(ROOT).as_posix().startswith("docs-engineering/archive/")
              or p.name in {"agent_payment_platform_authoritative_v4_4_Final.md",
                            "LALAPAY-AUDIT-RECHECK-3.md",
                            "LALAPAY-DOCUMENTATION-AUDIT-REPORT.md"}
              or p.suffix == ".json" and "/fixtures/" in p.as_posix())]
for p in preserved:
    assert p.read_bytes() == (OLD / p.relative_to(ROOT)).read_bytes(), p

for item in manifest["documents"]:
    p = ROOT / item["path"]
    if p.suffix == ".md" and "/spec/" not in item["path"]:
        # Fenced examples can be long, but every fence must have its partner.
        lines = p.read_text(encoding="utf-8").splitlines()
        assert sum(line.lstrip().startswith("```") for line in lines) % 2 == 0, p

paths = sorted(p for p in ROOT.rglob("*") if p.is_file())
assert len(paths) == 172
archive_path = OUT / "LalaPay-2.1.0-Updated-Documentation.zip"
with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for p in paths:
        archive.write(p, p.relative_to(ROOT).as_posix())
with zipfile.ZipFile(archive_path) as archive:
    names = archive.namelist()
    assert len(names) == len(set(names)) == len(paths)
    assert archive.testzip() is None
    for p in paths:
        assert archive.read(p.relative_to(ROOT).as_posix()) == p.read_bytes()
    assert archive.read("docs-manifest.json") == (ROOT / "docs-manifest.json").read_bytes()

release_note = OUT / "LalaPay-2.1.0-Release-Review.md"
shutil.copyfile(ROOT / "RELEASE-REVIEW.md", release_note)
check = json.loads((BASE / "work/final-package-verification.json").read_text(encoding="utf-8"))
assert check["result"] == "PASS", check.get("result")
record = json.loads((ROOT / "VERIFICATION-RESULTS.json").read_text(encoding="utf-8"))
summary = {
    "release": "2.1.0", "checked_at_utc": datetime.now(timezone.utc).isoformat(),
    "documentation_verifier": check,
    "verifier_regressions": record["verifier_regression_suite"],
    "zip": {
        "filename": archive_path.name, "bytes": archive_path.stat().st_size,
        "sha256": hashlib.sha256(archive_path.read_bytes()).hexdigest(),
        "entries": len(paths), "unique_paths": True, "crc_check": "PASS",
        "every_entry_matches_verified_source_bytes": True, "root_manifest_bytes_match": True
    },
    "changes": {"live_count": 160, "changed": len(changed), "unchanged": len(unchanged),
                "historical_and_fixture_files_checked_unchanged": len(preserved)},
    "limits": record["remaining_implementation_evidence"]
}
(OUT / "LalaPay-2.1.0-Verification-Summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(OUT / "LalaPay-2.1.0-Updated-Documentation.zip.sha256").write_text(
    summary["zip"]["sha256"] + "  " + archive_path.name + "\n", encoding="ascii")
print(json.dumps({"zip": str(archive_path), "bytes": archive_path.stat().st_size,
                  "entries_verified": len(paths), "changed_live_files": len(changed),
                  "regression_tests": record["verifier_regression_suite"]["tests_run"],
                  "status": "PASS"}, indent=2))
