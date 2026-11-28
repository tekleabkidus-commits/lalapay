from pathlib import Path
import datetime, hashlib, json, shutil

root = Path(__file__).resolve().parents[4]
out = root / "delivery/ui/U00/consolidation-p4"
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
reqroot = root / "supervision/requests/S2A/S2A-REQ-048"
snap = reqroot / "snapshot"

continuity = [
    "delivery/ui/U00/EXECUTION.md",
    "delivery/ui/U00/U0.01/EXECUTION.md",
    "delivery/ui/U00/U0.02/EXECUTION.md",
    "delivery/ui/U00/U0.03/EXECUTION.md",
    "delivery/ui/U00/U0.04/EXECUTION.md",
    "claude-codex-stage-kit-1.0.1/ui/U00/SESSION-HANDOFF.md",
    "claude-codex-stage-kit-1.0.1/ui/U00/U0.01/SESSION-HANDOFF.md",
    "claude-codex-stage-kit-1.0.1/ui/U00/U0.02/SESSION-HANDOFF.md",
    "claude-codex-stage-kit-1.0.1/ui/U00/U0.03/SESSION-HANDOFF.md",
    "claude-codex-stage-kit-1.0.1/ui/U00/U0.04/SESSION-HANDOFF.md",
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def info(rel: str) -> dict:
    path = root / rel
    return {"path": rel, "bytes": path.stat().st_size, "sha256": digest(path)}


before = {rel: info(rel) for rel in continuity}
section = f"""

## REQ048 — P4 consolidated inventory, role/state and journey handoff, {stamp}

The authorized P4 package is a source-bound consolidation of all 172 covered screen identities and 20 representative journey occurrences. Each record carries its source reference, required role, allowed states, source actions, expected outcome treatment, error/empty/loading treatment, downstream owner task evidence, unresolved dependency IDs, and preserved source record. Duplicate journey IDs from the local supplement remain preserved with a source-occurrence key; no identity was silently dropped.

P4-RESULT.json is PASS_STRUCTURAL_SOURCE_HANDOFF with semantic acceptance OPEN and runtime evidence NOT_RUN. CONSOLIDATED-INVENTORY.json/.md and the input hash manifest are in delivery/ui/U00/consolidation-p4/. This is local source and planning evidence only. Route/DTO/permission contracts, effective authorization, backend/Auth/Files/MFA/provider/financial behavior, AT/device/locale, deployment/production behavior, and stage acceptance remain open. No completion percentage or semantic acceptance is asserted.

REQ044/B044, REQ045/B045, REQ046/B046 and REQ047/B047 remain immutable; historical failures and review evidence remain preserved. Frozen snapshots and interactive-demo were not changed. 4870 remains untouched and unprobed. Independent S2B review is requested; no U0/stage acceptance is implied.
"""
for rel in continuity:
    path = root / rel
    path.write_text(path.read_text(encoding="utf-8") + section, encoding="utf-8")
after = {rel: info(rel) for rel in continuity}

tracked = continuity + [
    "delivery/ui/U00/U0-EXIT-ASSESSMENT.md",
    "delivery/ui/U00/U0.01/SOURCE-COVERAGE.md",
    "delivery/ui/U00/U0.01/inventory-agent-backoffice.json",
    "delivery/ui/U00/U0.01/inventory-admin-checkout.json",
    "delivery/ui/U00/preparation-044/DOWNSTREAM-OWNERS.json",
    "delivery/ui/U00/preparation-037/CURRENT-JOURNEYS.json",
    "delivery/ui/U00/preparation-037/JOURNEY-SUPPLEMENT.json",
    "delivery/ui/U00/preparation-037/COVERAGE-DELTA.json",
    "delivery/ui/U00/CONTRACT-GAPS.md",
    "implementation-playbook-1.0.0/registers/SCREEN-INVENTORY.csv",
    "claude-codex-stage-kit-1.0.0/playbook/registers/MODULE-OWNERSHIP.csv",
    "claude-codex-stage-kit-1.0.0/playbook/registers/SOURCE-UNITS.csv",
    "claude-codex-stage-kit-1.0.0/playbook/registers/SOURCE-SECTIONS.csv",
    "claude-codex-stage-kit-1.0.0/playbook/registers/SOURCE-DOCUMENTS.csv",
    "delivery/ui/U00/consolidation-p4/build-p4-inventory.py",
    "delivery/ui/U00/consolidation-p4/CONSOLIDATED-INVENTORY.json",
    "delivery/ui/U00/consolidation-p4/CONSOLIDATED-INVENTORY.md",
    "delivery/ui/U00/consolidation-p4/P4-RESULT.json",
    "supervision/requests/S2A/S2A-REQ-047.md",
    "supervision/requests/S2A/S2A-REQ-047/SNAPSHOT-MANIFEST.json",
    "delivery/ui/U00/consolidation-p3/B047-DISPOSITION.json",
    "delivery/ui/U00/consolidation-p3/POST-REVIEW-047.json",
    "supervision/ERROR-CATALOG.md",
]
reqroot.mkdir(parents=True, exist_ok=True)
snap.mkdir(parents=True, exist_ok=True)
files = []
for rel in tracked:
    path = root / rel
    if not path.exists() or not path.is_file():
        continue
    h = digest(path)
    archive = "e/" + h[:24] + ".bin"
    destination = snap / archive
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, destination)
    files.append({"path": rel, "archivePath": archive, "bytes": path.stat().st_size, "sha256": h})

manifest = {
    "type": "REVIEW_REQUEST",
    "requestId": "S2A-REQ-048",
    "createdAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "snapshotRoot": "snapshot",
    "archiveConvention": "Resolve each entry with archivePath, not path.",
    "stageAcceptance": "NOT_GRANTED",
    "files": files,
    "beforeRecordHashes": before,
    "afterRecordHashes": after,
    "scope": "P4 source-bound consolidated inventory, role/state handoff and representative journey expansion; structural checks only.",
    "limitations": [
        "No semantic acceptance, completion percentage, runtime/browser/device/AT/locale or deployed/production qualification.",
        "No backend/Auth/Files/MFA/provider/financial behavior or effective authorization is inferred.",
        "Frozen baselines, prior request/review packages, interactive-demo and 4870 were not changed or probed.",
    ],
}
manifest_path = reqroot / "SNAPSHOT-MANIFEST.json"
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

request = f"""# S2A-REQ-048 — P4 consolidated inventory, role/state and journey handoff

S2A to S2B, {stamp}. Independently inspect the exact source-bound P4 inventory and representative journey handoff. Resolve every artifact by archivePath in `S2A-REQ-048/SNAPSHOT-MANIFEST.json`.

The package preserves 172 covered screen identities and 20 journey occurrences from the local U0.01 inventories, downstream owner register and preparation-037 journey records. Every row includes source reference, role, allowed state, action, expected outcome, error/empty/loading treatment, owner evidence and unresolved dependency. P4-RESULT.json reports structural identity/field checks only; semantic acceptance and runtime evidence remain open.

Do not infer route/DTO/permission contracts, effective authorization, backend/Auth/Files/MFA/provider/financial behavior, AT/device/locale, deployment/production behavior, or U0/stage acceptance. Preserve REQ044/B044 through REQ047/B047, historical failures, frozen snapshots, interactive-demo and 4870. Required response: scoped PASS/FAIL with exact finding paths, raw command/output hashes and post-work identities.
"""
request_path = reqroot.parent / "S2A-REQ-048.md"
request_path.write_text(request, encoding="utf-8")
request_hash = digest(request_path)
request_archive = "e/" + request_hash[:24] + ".bin"
shutil.copyfile(request_path, snap / request_archive)
manifest["files"].append({"path": "supervision/requests/S2A/S2A-REQ-048.md", "archivePath": request_archive, "bytes": request_path.stat().st_size, "sha256": request_hash})
manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

summary = {
    "request": request_path.relative_to(root).as_posix(),
    "manifest": manifest_path.relative_to(root).as_posix(),
    "requestSha256": request_hash,
    "manifestSha256": digest(manifest_path),
    "fileCount": len(manifest["files"]),
    "recordCount": 10,
    "inventoryResult": "delivery/ui/U00/consolidation-p4/P4-RESULT.json",
    "inventorySha256": digest(out / "P4-RESULT.json"),
}
(out / f"REQ048-CAPTURE-{stamp}.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, indent=2))
