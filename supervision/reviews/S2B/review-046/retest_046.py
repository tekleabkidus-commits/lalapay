from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


BASE = Path(__file__).resolve().parent
RUN = BASE / "independent-retest-03"
assert not RUN.exists(), "one-time retest already exists"
RUN.mkdir()
archive_root = BASE / "snapshot"
manifest = json.loads((BASE / "REQUEST-MANIFEST.json").read_text(encoding="utf-8"))
input_entries = [
    entry
    for entry in manifest["files"]
    if "/four-shells-20260911T223927Z/inputs/" in entry["path"]
]
assert len(input_entries) == 168

frontend = RUN / "frontend"
for entry in input_entries:
    prefix = entry["path"].split("/inputs/", 1)[1]
    target = frontend / prefix
    target.parent.mkdir(parents=True, exist_ok=True)
    source = archive_root / entry["archivePath"]
    target.write_bytes(source.read_bytes())

# The submitted runner snapshots `inputs/` after its two fixture mutations.
# Restore the declared original markers before executing the probe again.
restored_markers = []
for relative, replacement, original in [
    ("apps/backoffice/src/app-copy.ts", "Independent four-shell backoffice fixture", "Consequences before confirmation"),
    ("apps/iframe-checkout/src/app-copy.ts", "Independent four-shell checkout fixture", "Your payment, clearly explained"),
]:
    path = frontend / relative
    text = path.read_text(encoding="utf-8")
    if text.count(replacement) != 1 or original in text:
        raise RuntimeError(f"cannot restore captured post-run marker in {relative}")
    path.write_text(text.replace(replacement, original), encoding="utf-8", newline="")
    restored_markers.append({"path": relative, "replacement": replacement, "original": original})
(RUN / "RESTORED-MARKERS.json").write_text(json.dumps(restored_markers, indent=2) + "\n", encoding="utf-8")

# The probe creates this retained fixture itself. Keep the captured copy beside
# the runnable reconstruction so it can still be compared after the probe.
retained = frontend / "retained-checkout-vN"
captured_retained = RUN / "captured-retained-checkout-vN"
shutil.copytree(retained, captured_retained)
shutil.rmtree(retained)

script_entry = next(
    entry
    for entry in manifest["files"]
    if entry["path"] == "delivery/ui/U00/consolidation-p2/run-four-shells.py"
)
script = RUN / "delivery/ui/U00/consolidation-p2/run-four-shells.py"
script.parent.mkdir(parents=True, exist_ok=True)
script.write_bytes((archive_root / script_entry["archivePath"]).read_bytes())


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identities(root: Path) -> dict[str, str]:
    result = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in {"node_modules", ".verification", "dist", "test-results", "playwright-report", "__pycache__"} for part in path.relative_to(root).parts):
            continue
        result[path.relative_to(root).as_posix()] = digest(path)
    return result


before = identities(frontend)
retained_before = identities(captured_retained)
commands = []
cache = Path("supervision/reviews/S2B/review-044/npm-cache").resolve()
npm = shutil.which("npm") or "npm"
python = sys.executable

start = datetime.now(timezone.utc).isoformat()
install = subprocess.run(
    [npm, "ci", "--cache", str(cache), "--prefer-offline", "--no-audit", "--no-fund"],
    cwd=frontend,
    capture_output=True,
)
end = datetime.now(timezone.utc).isoformat()
commands.append(
    {
        "command": [npm, "ci", "--cache", str(cache), "--prefer-offline", "--no-audit", "--no-fund"],
        "cwd": str(frontend),
        "start": start,
        "end": end,
        "exitCode": install.returncode,
        "stdoutSha256": hashlib.sha256(install.stdout).hexdigest(),
        "stderrSha256": hashlib.sha256(install.stderr).hexdigest(),
    }
)
(RUN / "npm-stdout.log").write_bytes(install.stdout)
(RUN / "npm-stderr.log").write_bytes(install.stderr)
if install.returncode != 0:
    raise SystemExit("npm ci failed")

start = datetime.now(timezone.utc).isoformat()
probe = subprocess.run([python, str(script)], cwd=RUN, capture_output=True)
end = datetime.now(timezone.utc).isoformat()
commands.append(
    {
        "command": [python, str(script)],
        "cwd": str(RUN),
        "start": start,
        "end": end,
        "exitCode": probe.returncode,
        "stdoutSha256": hashlib.sha256(probe.stdout).hexdigest(),
        "stderrSha256": hashlib.sha256(probe.stderr).hexdigest(),
    }
)
(RUN / "probe-stdout.log").write_bytes(probe.stdout)
(RUN / "probe-stderr.log").write_bytes(probe.stderr)
if probe.returncode != 0:
    raise SystemExit("four-shell probe failed")

evidence_root = RUN / "delivery/ui/U00/consolidation-p2"
evidence_dirs = sorted(evidence_root.glob("four-shells-*"))
assert len(evidence_dirs) == 1
evidence = evidence_dirs[0]
inner_result = evidence / "RESULT.json"
assert inner_result.is_file()
shutil.copyfile(inner_result, RUN / "inner-RESULT.json")
shutil.copyfile(evidence / "INPUT-MANIFEST.json", RUN / "inner-INPUT-MANIFEST.json")
for log in sorted(evidence.glob("*-stdout.log")) + sorted(evidence.glob("*-stderr.log")):
    shutil.copyfile(log, RUN / log.name)

after = identities(frontend)
retained_after = identities(captured_retained)
changed = sorted(
    set(before) | set(after),
    key=str,
)
changed = [path for path in changed if before.get(path) != after.get(path)]
retained_changed = sorted(
    set(retained_before) | set(retained_after),
    key=str,
)
retained_changed = [path for path in retained_changed if retained_before.get(path) != retained_after.get(path)]
outer = {
    "checked": len(before),
    "changed": changed,
    "retainedChecked": len(retained_before),
    "retainedChanged": retained_changed,
    "status": "PASS_SCOPED" if not changed and not retained_changed else "FAIL",
}
(RUN / "OUTER-POST-IDENTITIES.json").write_text(json.dumps(outer, indent=2) + "\n", encoding="utf-8")
(RUN / "COMMANDS.json").write_text(json.dumps(commands, indent=2) + "\n", encoding="utf-8")
result = {
    "status": "PASS_SCOPED",
    "completedAt": datetime.now(timezone.utc).isoformat(),
    "inputFiles": len(input_entries),
    "runnableInputFiles": len(before),
    "outerPostIdentities": len(after),
    "changedOuterInputs": changed,
    "retainedInputFiles": len(retained_before),
    "retainedChanged": retained_changed,
    "probeBuilds": len(json.loads(inner_result.read_text(encoding="utf-8"))["builds"]),
    "probeMutations": len(json.loads(inner_result.read_text(encoding="utf-8"))["mutations"]),
    "scope": "Independent reconstruction from captured REQ046 inputs, fresh dependency install from copied cache, four-shell probe only; no browser/server/full-suite/deployment/session claim.",
}
(RUN / "RESULT.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
