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


manifest = read_json(ROOT / "REQUEST-MANIFEST.json")
if manifest["requestId"] != "S2A-REQ-048":
    fail("wrong request id")
if sha(ROOT / "REQUEST-MANIFEST.json") != "d43163f29836dd803888c61f0b241f5a92fade9fce9864bbbaa428b6c30d4a23":
    fail("request manifest hash changed")
if sha(ROOT / "REQUEST.md") != "a9ce34b0c6f06ff426c609d4efc2e3fd929e918af528bd7d237aebda1a8f7c6b":
    fail("request hash changed")
if len(manifest["files"]) != 33:
    fail("manifest entry count changed")

archive_hashes = {}
path_hashes = {}
for entry in manifest["files"]:
    archive = ROOT / "snapshot" / entry["archivePath"]
    if not archive.is_file():
        fail(f"missing archive object: {entry['archivePath']}")
    data = archive.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != entry["bytes"] or digest != entry["sha256"]:
        fail(f"archive content mismatch: {entry['path']}")
    if entry["archivePath"] in archive_hashes and archive_hashes[entry["archivePath"]] != digest:
        fail(f"duplicate archive hash mismatch: {entry['archivePath']}")
    archive_hashes[entry["archivePath"]] = digest
    path_hashes[entry["path"].replace("\\", "/")] = digest

capture = read_json(ROOT / "CAPTURE.json")
if capture["status"] != "PASS" or capture["requestId"] != "S2A-REQ-048":
    fail("capture status changed")
if (capture["requestEntries"], capture["uniqueArchiveEntries"], capture["duplicateArchiveEntries"]) != (33, 33, 0):
    fail("capture counts changed")
if capture["manifestSha256"] != "d43163f29836dd803888c61f0b241f5a92fade9fce9864bbbaa428b6c30d4a23":
    fail("capture manifest hash changed")

inventory = read_json(ROOT / "snapshot" / "e" / "3220942958b0f29f97b28af0.bin")
if len(inventory["records"]) != 172 or len(inventory["journeys"]) != 20:
    fail("inventory record counts changed")
if len({record["identity"] for record in inventory["records"]}) != 172:
    fail("screen identities are not unique")
if len({journey["identityKey"] for journey in inventory["journeys"]}) != 20:
    fail("journey identity keys are not unique")
required = ["identity", "sourceReference", "requiredRole", "allowedState", "userAction", "expectedOutcome", "errorEmptyLoadingTreatment", "owner", "unresolvedDependency", "preservedSourceRecord"]
for kind, rows in (("screen", inventory["records"]), ("journey", inventory["journeys"])):
    for row in rows:
        if any(key not in row for key in required):
            fail(f"missing required {kind} field: {row.get('identity')}")
        if not (row["sourceReference"] or {}).get("path"):
            fail(f"missing source path: {row.get('identity')}")
        if not row["requiredRole"] or not row["allowedState"] or row["expectedOutcome"] is None or row["owner"] is None or row["unresolvedDependency"] is None:
            fail(f"empty structural field: {row.get('identity')}")
for identity in ("UIINV-SA-040", "UIINV-CO-029"):
    row = next(record for record in inventory["records"] if record["identity"] == identity)
    if row["userAction"] != []:
        fail(f"expected explicit no-action source row changed: {identity}")
if any(row["status"] != "PROVISIONAL_SOURCE_MAP" for row in inventory["records"]):
    fail("screen status changed")
if any(row["status"] != "REPRESENTATIVE_SOURCE_JOURNEY; NOT_EXHAUSTIVE" for row in inventory["journeys"]):
    fail("journey status changed")
for item in inventory["inputManifest"]:
    normalized = item["path"].replace("\\", "/")
    if path_hashes.get(normalized) != item["sha256"]:
        fail(f"inventory input hash not tied to request archive: {item['path']}")

p4 = read_json(ROOT / "snapshot" / "e" / "8a83a3edceb6dbbeb1476153.bin")
if p4 != {
    "package": "P4",
    "status": "PASS_STRUCTURAL_SOURCE_HANDOFF",
    "screenRecords": 172,
    "journeyRecords": 20,
    "screenIdentityUnique": True,
    "journeyIdentityUnique": True,
    "requiredFieldsPresent": True,
    "semanticAcceptance": "OPEN",
    "runtimeEvidence": "NOT_RUN",
    "generated": p4["generated"],
}:
    fail("P4 result changed")

continuity = read_json(ROOT / "snapshot" / "e" / "010f6b498e9cc5242a678816.bin")
if len(continuity["files"]) != 10 or continuity["allTenAppends"] is not True:
    fail("continuity append count changed")
if any(item["beforeSha256"] == item["afterSha256"] for item in continuity["files"]):
    fail("continuity append lacks before/after change")
b047 = read_json(ROOT / "snapshot" / "e" / "f5a8623c319eeb3eaab86a07.bin")
if b047["status"] != "PASS_SCOPED":
    fail("B047 disposition changed")

retest = read_json(ROOT / "independent-retest-02" / "RESULT.json")
if retest["status"] != "PASS_SCOPED" or retest["screenRecords"] != 172 or retest["journeyRecords"] != 20 or retest["outerPostIdentities"] != 7 or retest["changedOuterInputs"] != []:
    fail("independent retest summary changed")
commands = read_json(ROOT / "independent-retest-02" / "COMMANDS.json")
if len(commands) != 1 or commands[0]["exitCode"] != 0:
    fail("independent command status changed")
if sha(ROOT / "independent-retest-02" / "probe-stdout.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855" or sha(ROOT / "independent-retest-02" / "probe-stderr.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("independent command streams are not empty")
retest_p4 = read_json(ROOT / "independent-retest-02" / "reproduced-P4-RESULT.json")
if retest_p4["status"] != "PASS_STRUCTURAL_SOURCE_HANDOFF" or retest_p4["screenRecords"] != 172 or retest_p4["journeyRecords"] != 20 or retest_p4["requiredFieldsPresent"] is not True:
    fail("reproduced P4 result changed")
if retest_p4["semanticAcceptance"] != "OPEN" or retest_p4["runtimeEvidence"] != "NOT_RUN":
    fail("reproduced P4 scope changed")
outer = read_json(ROOT / "independent-retest-02" / "OUTER-POST-IDENTITIES.json")
if outer != {"checked": 7, "changed": [], "status": "PASS_SCOPED"}:
    fail("independent outer identity record changed")

# Every local Markdown link in the report must resolve inside this sealed package.
report = (ROOT / "S2B-U0-048.md").read_text(encoding="utf-8")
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
    "requestId": "S2A-REQ-048",
    "report": "S2B-U0-048.md",
    "reportSha256": sha(ROOT / "S2B-U0-048.md"),
    "requestManifestSha256": sha(ROOT / "REQUEST-MANIFEST.json"),
    "captureSha256": sha(ROOT / "CAPTURE.json"),
    "submittedInventorySha256": sha(ROOT / "snapshot" / "e" / "3220942958b0f29f97b28af0.bin"),
    "submittedResultSha256": sha(ROOT / "snapshot" / "e" / "8a83a3edceb6dbbeb1476153.bin"),
    "correctedRetestResultSha256": sha(ROOT / "independent-retest-02" / "RESULT.json"),
    "correctedRetestCommandsSha256": sha(ROOT / "independent-retest-02" / "COMMANDS.json"),
    "correctedRetestP4ResultSha256": sha(ROOT / "independent-retest-02" / "reproduced-P4-RESULT.json"),
    "outerIdentitySha256": sha(ROOT / "independent-retest-02" / "OUTER-POST-IDENTITIES.json"),
    "continuitySha256": sha(ROOT / "snapshot" / "e" / "010f6b498e9cc5242a678816.bin"),
    "manifestEntries": 33,
    "findings": [],
    "qualifications": [
        "P4 is a source projection; semantic acceptance and runtime evidence remain open.",
        "Two screen rows carry explicit empty userAction arrays from their source records; no required key is missing.",
        "Four journey base IDs recur across current and supplement sources but have unique identityKey values.",
    ],
    "scope": "Local P4 source-bound inventory, representative journey handoff and structural generator check only; no U0 or stage acceptance.",
}
(ROOT / "VERIFICATION.json").write_text(json.dumps(verification, indent=2) + "\n", encoding="utf-8")

sealed = {
    "type": "S2B_REVIEW_MANIFEST",
    "reviewId": "S2B-U0-048",
    "status": "PASS_SCOPED",
    "files": [],
}
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.name == "MANIFEST.json":
        continue
    sealed["files"].append({"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": sha(path)})
(ROOT / "MANIFEST.json").write_text(json.dumps(sealed, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS_SCOPED", "files": len(sealed["files"]), "reportSha256": verification["reportSha256"]}, indent=2))
