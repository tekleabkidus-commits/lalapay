from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


BASE = Path(__file__).resolve().parent
RUN = BASE / "independent-retest-02"
assert not RUN.exists(), "one-time retest already exists"
RUN.mkdir()
archive_root = BASE / "snapshot"
manifest = json.loads((BASE / "REQUEST-MANIFEST.json").read_text(encoding="utf-8"))
path_map = json.loads((BASE / "PATH-MAP.json").read_text(encoding="utf-8"))

input_paths = [
    "delivery/ui/U00/U0.01/inventory-agent-backoffice.json",
    "delivery/ui/U00/U0.01/inventory-admin-checkout.json",
    "delivery/ui/U00/preparation-044/DOWNSTREAM-OWNERS.json",
    "delivery/ui/U00/preparation-037/CURRENT-JOURNEYS.json",
    "delivery/ui/U00/preparation-037/JOURNEY-SUPPLEMENT.json",
    "delivery/ui/U00/preparation-037/COVERAGE-DELTA.json",
    "delivery/ui/U00/U0-EXIT-ASSESSMENT.md",
]
for relative in input_paths:
    source = archive_root / path_map[relative]
    target = RUN / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())

generator_rel = "delivery/ui/U00/consolidation-p4/build-p4-inventory.py"
generator = RUN / generator_rel
generator.parent.mkdir(parents=True, exist_ok=True)
generator.write_bytes((archive_root / path_map[generator_rel]).read_bytes())


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identities() -> dict[str, str]:
    result = {}
    for relative in input_paths:
        path = RUN / relative
        result[relative] = digest(path)
    return result


before = identities()
start = datetime.now(timezone.utc).isoformat()
probe = subprocess.run([sys.executable, str(generator)], cwd=RUN, capture_output=True)
end = datetime.now(timezone.utc).isoformat()
(RUN / "probe-stdout.log").write_bytes(probe.stdout)
(RUN / "probe-stderr.log").write_bytes(probe.stderr)
commands = [{
    "command": [sys.executable, str(generator)],
    "cwd": str(RUN),
    "start": start,
    "end": end,
    "exitCode": probe.returncode,
    "stdoutSha256": hashlib.sha256(probe.stdout).hexdigest(),
    "stderrSha256": hashlib.sha256(probe.stderr).hexdigest(),
}]
(RUN / "COMMANDS.json").write_text(json.dumps(commands, indent=2) + "\n", encoding="utf-8")
if probe.returncode != 0:
    raise SystemExit("P4 generator failed")

out_dir = RUN / "delivery/ui/U00/consolidation-p4"
for name in ["CONSOLIDATED-INVENTORY.json", "CONSOLIDATED-INVENTORY.md", "P4-RESULT.json"]:
    source = out_dir / name
    if not source.is_file():
        raise RuntimeError(f"missing generated output: {source}")
    shutil.copyfile(source, RUN / f"reproduced-{name}")

after = identities()
changed = sorted(path for path in set(before) | set(after) if before.get(path) != after.get(path))
outer = {"checked": len(before), "changed": changed, "status": "PASS_SCOPED" if not changed else "FAIL"}
(RUN / "OUTER-POST-IDENTITIES.json").write_text(json.dumps(outer, indent=2) + "\n", encoding="utf-8")

result = json.loads((out_dir / "P4-RESULT.json").read_text(encoding="utf-8"))
summary = {
    "status": "PASS_SCOPED" if result.get("status") == "PASS_STRUCTURAL_SOURCE_HANDOFF" and not changed else "FAIL_SCOPED",
    "completedAt": datetime.now(timezone.utc).isoformat(),
    "screenRecords": result.get("screenRecords"),
    "journeyRecords": result.get("journeyRecords"),
    "outerPostIdentities": len(after),
    "changedOuterInputs": changed,
    "scope": "Independent reconstruction of the captured P4 source inputs and build script only; structural handoff checks, no semantic/runtime acceptance.",
}
(RUN / "RESULT.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
