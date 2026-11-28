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
if manifest["requestId"] != "S2A-REQ-047":
    fail("wrong request id")
if sha(ROOT / "REQUEST-MANIFEST.json") != "9c08be317ea22c23274855dd1e61c4fdbb4b1b8507b03dcef1c6d49ae85328d1":
    fail("request manifest hash changed")
if sha(ROOT / "REQUEST.md") != "15b2fe3e179b2b441bec280b7ba40dcca9bd8b71f41d2c2921c5320de12e9801":
    fail("request hash changed")
if len(manifest["files"]) != 33:
    fail("manifest entry count changed")

path_hashes = {}
for entry in manifest["files"]:
    archive = ROOT / "snapshot" / entry["archivePath"]
    if not archive.is_file():
        fail(f"missing archive object: {entry['archivePath']}")
    data = archive.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if len(data) != entry["bytes"] or digest != entry["sha256"]:
        fail(f"archive content mismatch: {entry['path']}")
    path_hashes[entry["path"]] = entry["sha256"]

capture = read_json(ROOT / "CAPTURE.json")
if capture["status"] != "PASS" or capture["requestId"] != "S2A-REQ-047":
    fail("capture status changed")
if (capture["requestEntries"], capture["uniqueArchiveEntries"], capture["duplicateArchiveEntries"]) != (33, 33, 0):
    fail("capture counts changed")
if capture["manifestSha256"] != "9c08be317ea22c23274855dd1e61c4fdbb4b1b8507b03dcef1c6d49ae85328d1":
    fail("capture manifest hash changed")

p3 = read_json(ROOT / "snapshot" / "e" / "7c00db680259657c203151e0.bin")
if p3["status"] != "PASS_SCOPED" or p3["componentCount"] != 21 or p3["targetedExitCode"] != 0:
    fail("submitted P3 result status/count changed")
if len(p3["components"]) != 21 or any(component["exportPresent"] is not True for component in p3["components"]):
    fail("submitted component export result changed")
if len(p3["checks"]) != 14 or any(value is not True for value in p3["checks"].values()):
    fail("submitted qualification checks changed")
if len(p3["targetedCommand"]) < 2:
    fail("targeted command missing")
if "50 passed" not in (ROOT / "snapshot" / "e" / "9f20e902c26a26046abfd9b7.bin").read_text(encoding="utf-8"):
    fail("submitted targeted test output changed")
if sha(ROOT / "snapshot" / "e" / "e3b0c44298fc1c149afbf4c8.bin") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("submitted targeted stderr is not empty")
for component in p3["components"]:
    source = component["source"]
    if source not in path_hashes or component["sourceSha256"] != path_hashes[source]:
        fail(f"component source hash not tied to request archive: {component['name']}")

continuity = read_json(ROOT / "snapshot" / "e" / "a31264edd7a03278a86f78c7.bin")
if len(continuity["files"]) != 10 or continuity["allTenAppends"] is not True:
    fail("continuity append count changed")
if any(item["beforeSha256"] == item["afterSha256"] for item in continuity["files"]):
    fail("continuity append lacks before/after change")
b046 = read_json(ROOT / "snapshot" / "e" / "f0e1db9688e5d8b46e9eb38e.bin")
if b046["status"] != "PASS_SCOPED":
    fail("B046 disposition changed")

retest = read_json(ROOT / "independent-retest" / "RESULT.json")
if retest["status"] != "PASS_SCOPED" or retest["capturedReq047SourceEntries"] != 12 or retest["outerPostIdentities"] != 148 or retest["changedOuterInputs"] != []:
    fail("independent retest summary changed")
if retest["componentCount"] != 21 or retest["targetedExitCode"] != 0:
    fail("independent retest component/check status changed")
commands = read_json(ROOT / "independent-retest" / "COMMANDS.json")
if len(commands) != 2 or any(command["exitCode"] != 0 for command in commands):
    fail("independent retest command status changed")
if sha(ROOT / "independent-retest" / "npm-stderr.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("independent npm stderr is not empty")
if sha(ROOT / "independent-retest" / "probe-stderr.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("independent generator stderr is not empty")
retest_p3 = read_json(ROOT / "independent-retest" / "reproduced-P3-RESULT.json")
if retest_p3["status"] != "PASS_SCOPED" or retest_p3["componentCount"] != 21 or retest_p3["targetedExitCode"] != 0:
    fail("reproduced P3 result changed")
if len(retest_p3["components"]) != 21 or any(component["exportPresent"] is not True for component in retest_p3["components"]):
    fail("reproduced component export result changed")
if len(retest_p3["checks"]) != 14 or any(value is not True for value in retest_p3["checks"].values()):
    fail("reproduced qualification checks changed")
if "50 passed" not in (ROOT / "independent-retest" / "reproduced-targeted-tests-stdout.log").read_text(encoding="utf-8"):
    fail("reproduced targeted test output changed")
if sha(ROOT / "independent-retest" / "reproduced-targeted-tests-stderr.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("reproduced targeted stderr is not empty")
outer = read_json(ROOT / "independent-retest" / "OUTER-POST-IDENTITIES.json")
if outer != {"checked": 148, "changed": [], "status": "PASS_SCOPED"}:
    fail("independent outer identity result changed")

# Every local Markdown link in the report must resolve inside this sealed package.
report = (ROOT / "S2B-U0-047.md").read_text(encoding="utf-8")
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
    "requestId": "S2A-REQ-047",
    "report": "S2B-U0-047.md",
    "reportSha256": sha(ROOT / "S2B-U0-047.md"),
    "requestManifestSha256": sha(ROOT / "REQUEST-MANIFEST.json"),
    "captureSha256": sha(ROOT / "CAPTURE.json"),
    "submittedMatrixSha256": sha(ROOT / "snapshot" / "e" / "04ff565f9d88a9a6d9f927a5.bin"),
    "submittedResultSha256": sha(ROOT / "snapshot" / "e" / "7c00db680259657c203151e0.bin"),
    "submittedTargetedStdoutSha256": sha(ROOT / "snapshot" / "e" / "9f20e902c26a26046abfd9b7.bin"),
    "correctedRetestResultSha256": sha(ROOT / "independent-retest" / "RESULT.json"),
    "correctedRetestCommandsSha256": sha(ROOT / "independent-retest" / "COMMANDS.json"),
    "correctedRetestP3ResultSha256": sha(ROOT / "independent-retest" / "reproduced-P3-RESULT.json"),
    "outerIdentitySha256": sha(ROOT / "independent-retest" / "OUTER-POST-IDENTITIES.json"),
    "continuitySha256": sha(ROOT / "snapshot" / "e" / "a31264edd7a03278a86f78c7.bin"),
    "manifestEntries": 33,
    "findings": [],
    "scope": "Local P3 component/tier/qualification matrix and targeted checks only; no U0 or stage acceptance.",
}
(ROOT / "VERIFICATION.json").write_text(json.dumps(verification, indent=2) + "\n", encoding="utf-8")

sealed = {
    "type": "S2B_REVIEW_MANIFEST",
    "reviewId": "S2B-U0-047",
    "status": "PASS_SCOPED",
    "files": [],
}
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or path.name == "MANIFEST.json":
        continue
    sealed["files"].append(
        {
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": sha(path),
        }
    )
(ROOT / "MANIFEST.json").write_text(json.dumps(sealed, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS_SCOPED", "files": len(sealed["files"]), "reportSha256": verification["reportSha256"]}, indent=2))
