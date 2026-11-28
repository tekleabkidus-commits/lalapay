from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def fail(message: str) -> None:
    raise SystemExit(f"VERIFY-FAIL: {message}")


request = read_json(ROOT / "REQUEST-MANIFEST.json")
if request["requestId"] != "S2A-REQ-045":
    fail("wrong request id")
if sha(ROOT / "REQUEST-MANIFEST.json") != "cd125e90f3c916ab52460d45016d94c3413bbeaf019c7ca05ce811a09c70105e":
    fail("request manifest hash changed")
if len(request["files"]) != 188:
    fail("manifest entry count changed")

for entry in request["files"]:
    archive = ROOT / "snapshot" / entry["archivePath"]
    if not archive.is_file():
        fail(f"missing archive object: {entry['archivePath']}")
    data = archive.read_bytes()
    if len(data) != entry["bytes"]:
        fail(f"byte count mismatch: {entry['path']}")
    if hashlib.sha256(data).hexdigest() != entry["sha256"]:
        fail(f"archive hash mismatch: {entry['path']}")

capture = read_json(ROOT / "CAPTURE.json")
if capture != {
    "capturedAt": capture["capturedAt"],
    "status": "PASS",
    "requestId": "S2A-REQ-045",
    "requestEntries": 188,
    "uniqueArchiveEntries": 176,
    "duplicateArchiveEntries": 12,
    "manifestSha256": "cd125e90f3c916ab52460d45016d94c3413bbeaf019c7ca05ce811a09c70105e",
    "scope": "Exact archivePath copy and hash verification; duplicate archive paths permitted only for identical bytes; no runtime claim.",
}:
    fail("capture result does not match the sealed capture")

submitted = read_json(ROOT / "snapshot" / "e" / "0ed183966d2084836bd47797.bin")
if submitted["exitCode"] != 0 or submitted["changedOuterInputs"] != []:
    fail("submitted outer result is not clean")
inner = read_json(ROOT / "snapshot" / "e" / "abebb92d9c98c934f9e4bc53.bin")
if inner["result"] != "PASS":
    fail("submitted inner result is not PASS")
if len(inner["builds"]) != 5 or len(inner["mutations"]) != 2 or len(inner["packageResolutions"]) != 4:
    fail("submitted probe counts changed")
for flag in ("backofficeChanged", "checkoutUnchangedOnBackofficeChange", "checkoutChanged", "oldVersionAssetsRetained"):
    if inner.get(flag) is not True:
        fail(f"submitted flag is false: {flag}")
if inner["limitation"] != "Local artifact separation and file-retention fixture only. No actual old-session completion or deployed retention window.":
    fail("submitted limitation changed")

retest = read_json(ROOT / "independent-retest-02" / "RESULT.json")
if retest["status"] != "PASS_SCOPED" or retest["inputFiles"] != 148 or retest["outerPostIdentities"] != 148:
    fail("corrected retest status/counts changed")
if retest["changedOuterInputs"] != [] or retest["probeBuilds"] != 5 or retest["probeMutations"] != 2:
    fail("corrected retest drift/counts changed")
retest_inner = read_json(ROOT / "independent-retest-02" / "inner-independence-results.json")
if retest_inner["result"] != "PASS" or len(retest_inner["builds"]) != 5 or len(retest_inner["mutations"]) != 2 or len(retest_inner["packageResolutions"]) != 4:
    fail("corrected inner retest counts changed")
for flag in ("backofficeChanged", "checkoutUnchangedOnBackofficeChange", "checkoutChanged", "oldVersionAssetsRetained"):
    if retest_inner.get(flag) is not True:
        fail(f"corrected inner retest flag is false: {flag}")
outer = read_json(ROOT / "independent-retest-02" / "OUTER-POST-IDENTITIES.json")
if outer != {"checked": 148, "changed": [], "status": "PASS_SCOPED"}:
    fail("corrected outer identity result changed")

first_stderr = (ROOT / "independent-retest" / "02-stderr.log").read_text(encoding="utf-8")
if "ENOENT" not in first_stderr or "independence-results.json" not in first_stderr:
    fail("first harness failure is not preserved")

continuity = read_json(ROOT / "snapshot" / "e" / "703b6799178ba5d34662a360.bin")
if len(continuity["files"]) != 10 or continuity["allTenAppends"] is not True:
    fail("continuity append count changed")
if any(item["beforeSha256"] == item["afterSha256"] for item in continuity["files"]):
    fail("continuity append lacks a before/after change")

# Every local Markdown link in the report must resolve inside this sealed package.
report = (ROOT / "S2B-U0-045.md").read_text(encoding="utf-8")
for target in re.findall(r"\]\(([^)]+)\)", report):
    if "://" in target or target.startswith("#"):
        continue
    target_path = (ROOT / target).resolve()
    if not target_path.is_file():
        fail(f"broken report link: {target}")
    if ROOT not in target_path.parents and target_path != ROOT:
        fail(f"report link escapes package: {target}")

verification = {
    "status": "PASS_SCOPED",
    "requestId": "S2A-REQ-045",
    "report": "S2B-U0-045.md",
    "reportSha256": sha(ROOT / "S2B-U0-045.md"),
    "requestManifestSha256": sha(ROOT / "REQUEST-MANIFEST.json"),
    "captureSha256": sha(ROOT / "CAPTURE.json"),
    "submittedResultsSha256": sha(ROOT / "snapshot" / "e" / "0ed183966d2084836bd47797.bin"),
    "submittedInnerResultsSha256": sha(ROOT / "snapshot" / "e" / "abebb92d9c98c934f9e4bc53.bin"),
    "correctedRetestResultSha256": sha(ROOT / "independent-retest-02" / "RESULT.json"),
    "correctedRetestInnerSha256": sha(ROOT / "independent-retest-02" / "inner-independence-results.json"),
    "outerIdentitySha256": sha(ROOT / "independent-retest-02" / "OUTER-POST-IDENTITIES.json"),
    "firstHarnessStderrSha256": sha(ROOT / "independent-retest" / "02-stderr.log"),
    "continuitySha256": sha(ROOT / "snapshot" / "e" / "703b6799178ba5d34662a360.bin"),
    "manifestEntries": 188,
    "uniqueArchiveEntries": 176,
    "duplicateArchiveEntries": 12,
    "findings": [],
    "scope": "Local C03 independence probe, U0 assessment update, and ten continuity appends only; no U0 or stage acceptance.",
}
(ROOT / "VERIFICATION.json").write_text(json.dumps(verification, indent=2) + "\n", encoding="utf-8")

manifest = {
    "type": "S2B_REVIEW_MANIFEST",
    "reviewId": "S2B-U0-045",
    "status": "PASS_SCOPED",
    "files": [],
}
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.name == "MANIFEST.json":
        continue
    manifest["files"].append(
        {
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha(path),
        }
    )
(ROOT / "MANIFEST.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

print(json.dumps({"status": "PASS_SCOPED", "files": len(manifest["files"]), "reportSha256": verification["reportSha256"]}, indent=2))
