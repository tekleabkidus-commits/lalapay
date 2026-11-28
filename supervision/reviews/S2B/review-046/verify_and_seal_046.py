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
if manifest["requestId"] != "S2A-REQ-046":
    fail("wrong request id")
if sha(ROOT / "REQUEST-MANIFEST.json") != "cf999bdc39f0b2ca871b3a55d45560f34ad98a4da0778400f14837d882df1bf3":
    fail("request manifest hash changed")
if len(manifest["files"]) != 206:
    fail("manifest entry count changed")
if sha(ROOT / "REQUEST.md") != "5f833eb3060dbc3f860c3955d7079bd32f38141dc9db191d7a1527c0b2f62ab2":
    fail("request hash changed")

archive_hashes = {}
for entry in manifest["files"]:
    archive = ROOT / "snapshot" / entry["archivePath"]
    if not archive.is_file():
        fail(f"missing archive object: {entry['archivePath']}")
    data = archive.read_bytes()
    if len(data) != entry["bytes"]:
        fail(f"byte count mismatch: {entry['path']}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != entry["sha256"]:
        fail(f"archive hash mismatch: {entry['path']}")
    if entry["archivePath"] in archive_hashes and archive_hashes[entry["archivePath"]] != digest:
        fail(f"duplicate archive hash mismatch: {entry['archivePath']}")
    archive_hashes[entry["archivePath"]] = digest

capture = read_json(ROOT / "CAPTURE.json")
if capture["status"] != "PASS" or capture["requestId"] != "S2A-REQ-046":
    fail("capture status changed")
if (capture["requestEntries"], capture["uniqueArchiveEntries"], capture["duplicateArchiveEntries"]) != (206, 189, 17):
    fail("capture counts changed")
if capture["manifestSha256"] != "cf999bdc39f0b2ca871b3a55d45560f34ad98a4da0778400f14837d882df1bf3":
    fail("capture manifest hash changed")

submitted = read_json(ROOT / "snapshot" / "e" / "a3d4c3f4f9cdcaada9fe5637.bin")
if submitted["status"] != "PASS_SCOPED" or submitted["staticSourceFiles"] != 48 or submitted["forbidden"] != []:
    fail("submitted static scan changed")
if len(submitted["builds"]) != 6 or any(build["exitCode"] != 0 for build in submitted["builds"]):
    fail("submitted build result changed")
if len(submitted["mutations"]) != 2 or submitted["oldCheckoutRetained"] is not True or submitted["changedOuterInputs"] != []:
    fail("submitted artifact result changed")
if any(state["missing"] for state in submitted["stateMarkers"].values()):
    fail("submitted state marker result changed")
expected_mutations = [
    ("apps/backoffice/src/app-copy.ts", "Consequences before confirmation", "Independent four-shell backoffice fixture"),
    ("apps/iframe-checkout/src/app-copy.ts", "Your payment, clearly explained", "Independent four-shell checkout fixture"),
]
for mutation, expected in zip(submitted["mutations"], expected_mutations):
    if (mutation["path"], mutation["old"], mutation["new"]) != expected:
        fail(f"submitted mutation changed: {mutation}")

failure = (ROOT / "snapshot" / "e" / "cbf352093b7350b5a8239dac.bin").read_text(encoding="utf-8")
if "RuntimeError: shell state marker missing" not in failure or "uppercase `UNAVAILABLE`" not in failure:
    fail("submitted failure qualification changed")

first = (ROOT / "independent-retest" / "probe-stderr.log").read_text(encoding="utf-8")
second = (ROOT / "independent-retest-02" / "probe-stderr.log").read_text(encoding="utf-8")
if "FileExistsError" not in first or "retained-checkout-vN" not in first:
    fail("first reviewer reconstruction failure not preserved")
if "expected one marker" not in second or "app-copy.ts" not in second:
    fail("second reviewer reconstruction failure not preserved")

retest = read_json(ROOT / "independent-retest-03" / "RESULT.json")
if retest["status"] != "PASS_SCOPED" or retest["inputFiles"] != 168 or retest["runnableInputFiles"] != 148 or retest["retainedInputFiles"] != 4:
    fail("corrected retest counts changed")
if retest["outerPostIdentities"] != 148 or retest["changedOuterInputs"] != [] or retest["retainedChanged"] != []:
    fail("corrected retest drift changed")
if retest["probeBuilds"] != 6 or retest["probeMutations"] != 2:
    fail("corrected retest probe counts changed")
commands = read_json(ROOT / "independent-retest-03" / "COMMANDS.json")
if len(commands) != 2 or any(item["exitCode"] != 0 for item in commands):
    fail("corrected command result changed")
if sha(ROOT / "independent-retest-03" / "npm-stderr.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("npm stderr is not empty")
if sha(ROOT / "independent-retest-03" / "probe-stderr.log") != "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855":
    fail("corrected probe stderr is not empty")
inner = read_json(ROOT / "independent-retest-03" / "inner-RESULT.json")
if inner["status"] != "PASS_SCOPED" or inner["staticSourceFiles"] != 48 or inner["forbidden"] != []:
    fail("corrected inner static scan changed")
if len(inner["builds"]) != 6 or any(build["exitCode"] != 0 for build in inner["builds"]):
    fail("corrected inner builds changed")
if len(inner["mutations"]) != 2 or inner["oldCheckoutRetained"] is not True or inner["changedOuterInputs"] != []:
    fail("corrected inner artifact result changed")
if any(state["missing"] for state in inner["stateMarkers"].values()):
    fail("corrected inner marker result changed")
for mutation, expected in zip(inner["mutations"], expected_mutations):
    if (mutation["path"], mutation["old"], mutation["new"]) != expected:
        fail(f"corrected mutation changed: {mutation}")
outer = read_json(ROOT / "independent-retest-03" / "OUTER-POST-IDENTITIES.json")
if outer != {"checked": 148, "changed": [], "retainedChecked": 4, "retainedChanged": [], "status": "PASS_SCOPED"}:
    fail("corrected outer identity record changed")

continuity = read_json(ROOT / "snapshot" / "e" / "6e390e92360bee275bbeadd4.bin")
if len(continuity["files"]) != 10 or continuity["allTenAppends"] is not True:
    fail("continuity append count changed")
if any(item["beforeSha256"] == item["afterSha256"] for item in continuity["files"]):
    fail("continuity append lacks before/after change")

# Every local Markdown link in the report must resolve inside this sealed package.
report = (ROOT / "S2B-U0-046.md").read_text(encoding="utf-8")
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
    "requestId": "S2A-REQ-046",
    "report": "S2B-U0-046.md",
    "reportSha256": sha(ROOT / "S2B-U0-046.md"),
    "requestManifestSha256": sha(ROOT / "REQUEST-MANIFEST.json"),
    "captureSha256": sha(ROOT / "CAPTURE.json"),
    "submittedResultSha256": sha(ROOT / "snapshot" / "e" / "a3d4c3f4f9cdcaada9fe5637.bin"),
    "submittedFailureSha256": sha(ROOT / "snapshot" / "e" / "cbf352093b7350b5a8239dac.bin"),
    "correctedRetestResultSha256": sha(ROOT / "independent-retest-03" / "RESULT.json"),
    "correctedRetestCommandsSha256": sha(ROOT / "independent-retest-03" / "COMMANDS.json"),
    "correctedRetestInnerSha256": sha(ROOT / "independent-retest-03" / "inner-RESULT.json"),
    "outerIdentitySha256": sha(ROOT / "independent-retest-03" / "OUTER-POST-IDENTITIES.json"),
    "firstReconstructionStderrSha256": sha(ROOT / "independent-retest" / "probe-stderr.log"),
    "secondReconstructionStderrSha256": sha(ROOT / "independent-retest-02" / "probe-stderr.log"),
    "continuitySha256": sha(ROOT / "snapshot" / "e" / "6e390e92360bee275bbeadd4.bin"),
    "manifestEntries": 206,
    "uniqueArchiveEntries": 189,
    "duplicateArchiveEntries": 17,
    "findings": [],
    "qualifications": [
        "Submitted inputs were captured after the two fixture mutations; corrected retest restored the two declared originals.",
        "Submitted changedOuterInputs is a literal result field; corrected retest supplied the bounded pre/post check.",
        "Two intermediate reviewer reconstruction failures are preserved and are not product findings.",
    ],
    "scope": "Local four-shell source/state/artifact conformance and ten continuity appends only; no U0 or stage acceptance.",
}
(ROOT / "VERIFICATION.json").write_text(json.dumps(verification, indent=2) + "\n", encoding="utf-8")

sealed = {
    "type": "S2B_REVIEW_MANIFEST",
    "reviewId": "S2B-U0-046",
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
