from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


BASE = Path(__file__).resolve().parent
RUN = BASE / "independent-retest"
assert not RUN.exists(), "one-time retest already exists"
RUN.mkdir()

source_base = BASE.parent / "review-046" / "independent-retest-03" / "frontend"
frontend = RUN / "frontend"
shutil.copytree(
    source_base,
    frontend,
    ignore=shutil.ignore_patterns("node_modules", ".verification", "dist", "test-results", "playwright-report", "__pycache__"),
)

manifest = json.loads((BASE / "REQUEST-MANIFEST.json").read_text(encoding="utf-8"))
archive_root = BASE / "snapshot"
source_entries = [entry for entry in manifest["files"] if entry["path"].startswith("frontend/")]
assert len(source_entries) == 12
for entry in source_entries:
    local = frontend / entry["path"].removeprefix("frontend/")
    if not local.is_file():
        raise RuntimeError(f"missing reconstruction source: {entry['path']}")
    data = local.read_bytes()
    if len(data) != entry["bytes"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
        raise RuntimeError(f"REQ047 source mismatch against sealed REQ046 reconstruction: {entry['path']}")

generator_entry = next(entry for entry in manifest["files"] if entry["path"].endswith("consolidation-p3/generate-p3-matrix.py"))
generator = RUN / "delivery/ui/U00/consolidation-p3/generate-p3-matrix.py"
generator.parent.mkdir(parents=True, exist_ok=True)
generator.write_bytes((archive_root / generator_entry["archivePath"]).read_bytes())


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
cache = (BASE.parent / "review-044" / "npm-cache").resolve()
npm = shutil.which("npm") or "npm"
commands = []
start = datetime.now(timezone.utc).isoformat()
install = subprocess.run(
    [npm, "ci", "--cache", str(cache), "--prefer-offline", "--no-audit", "--no-fund"],
    cwd=frontend,
    capture_output=True,
)
end = datetime.now(timezone.utc).isoformat()
commands.append({
    "command": [npm, "ci", "--cache", str(cache), "--prefer-offline", "--no-audit", "--no-fund"],
    "cwd": str(frontend),
    "start": start,
    "end": end,
    "exitCode": install.returncode,
    "stdoutSha256": hashlib.sha256(install.stdout).hexdigest(),
    "stderrSha256": hashlib.sha256(install.stderr).hexdigest(),
})
(RUN / "npm-stdout.log").write_bytes(install.stdout)
(RUN / "npm-stderr.log").write_bytes(install.stderr)
if install.returncode != 0:
    raise SystemExit("npm ci failed")

start = datetime.now(timezone.utc).isoformat()
probe = subprocess.run([sys.executable, str(generator)], cwd=RUN, capture_output=True)
end = datetime.now(timezone.utc).isoformat()
commands.append({
    "command": [sys.executable, str(generator)],
    "cwd": str(RUN),
    "start": start,
    "end": end,
    "exitCode": probe.returncode,
    "stdoutSha256": hashlib.sha256(probe.stdout).hexdigest(),
    "stderrSha256": hashlib.sha256(probe.stderr).hexdigest(),
})
(RUN / "probe-stdout.log").write_bytes(probe.stdout)
(RUN / "probe-stderr.log").write_bytes(probe.stderr)
if probe.returncode != 0:
    raise SystemExit("P3 generator failed")

result_path = RUN / "delivery/ui/U00/consolidation-p3/P3-RESULT.json"
matrix_path = RUN / "delivery/ui/U00/consolidation-p3/COMPONENT-TIER-MATRIX.md"
stdout_path = RUN / "delivery/ui/U00/consolidation-p3/targeted-tests-stdout.log"
stderr_path = RUN / "delivery/ui/U00/consolidation-p3/targeted-tests-stderr.log"
for path in (result_path, matrix_path, stdout_path, stderr_path):
    if not path.is_file():
        raise RuntimeError(f"missing generated evidence: {path}")
for path in (result_path, matrix_path, stdout_path, stderr_path):
    shutil.copyfile(path, RUN / f"reproduced-{path.name}")

after = identities(frontend)
changed = sorted(set(before) | set(after))
changed = [path for path in changed if before.get(path) != after.get(path)]
result = json.loads(result_path.read_text(encoding="utf-8"))
outer = {"checked": len(before), "changed": changed, "status": "PASS_SCOPED" if not changed else "FAIL"}
(RUN / "OUTER-POST-IDENTITIES.json").write_text(json.dumps(outer, indent=2) + "\n", encoding="utf-8")
(RUN / "COMMANDS.json").write_text(json.dumps(commands, indent=2) + "\n", encoding="utf-8")
summary = {
    "status": "PASS_SCOPED" if result.get("status") == "PASS_SCOPED" and not changed else "FAIL_SCOPED",
    "completedAt": datetime.now(timezone.utc).isoformat(),
    "capturedReq047SourceEntries": len(source_entries),
    "outerPostIdentities": len(after),
    "changedOuterInputs": changed,
    "componentCount": result.get("componentCount"),
    "targetedExitCode": result.get("targetedExitCode"),
    "scope": "Independent reconstruction using captured REQ047 component sources and sealed REQ046 dependency context; generator and three targeted Vitest files only; no broad suite or production qualification.",
}
(RUN / "RESULT.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
