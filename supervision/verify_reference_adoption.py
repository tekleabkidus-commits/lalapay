"""Read-only comparison of reviewed documentation archives and live candidates."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent.parent
PACKAGES = [
    ("LalaPay-Implementation-Playbook-1.0.1.zip", "implementation-playbook-1.0.1", "add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b"),
    ("LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip", "claude-codex-stage-kit-1.0.1", "b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d"),
]
def sha(data):
    return hashlib.sha256(data).hexdigest()

def original_fields(value):
    if isinstance(value, dict):
        return {k: original_fields(v) for k, v in value.items() if k != "mapped_source_ids"}
    if isinstance(value, list):
        return [original_fields(v) for v in value]
    return value

result = {"checked_at_utc": datetime.now(timezone.utc).isoformat(), "scope": "Reference archive/current-tree identity and original catalog semantics only; not application or stage acceptance", "packages": []}
for filename, directory, expected_hash in PACKAGES:
    archive = ROOT / "outputs" / filename
    before = sha(archive.read_bytes())
    if before != expected_hash:
        raise RuntimeError(f"Reviewed archive identity changed: {filename}")
    target = (ROOT / directory).resolve()
    equal, changed, missing = [], [], []
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            if entry.is_dir():
                continue
            parts = Path(entry.filename).parts
            if len(parts) < 2:
                raise RuntimeError(f"Unrooted archive member: {entry.filename}")
            relative = Path(*parts[1:])
            path = (target / relative).resolve()
            if not path.is_relative_to(target):
                raise RuntimeError("Archive path escaped candidate root")
            if not path.is_file():
                missing.append(relative.as_posix())
                continue
            archived = z.read(entry)
            live = path.read_bytes()
            if live == archived:
                equal.append(relative.as_posix())
            else:
                changed.append({"path": relative.as_posix(), "archive_sha256": sha(archived), "live_sha256": sha(live), "exact_archive_prefix_retained": live.startswith(archived), "normalized_archive_prefix_retained": live.replace(b"\r\n", b"\n").startswith(archived.replace(b"\r\n", b"\n")), "live_bytes": len(live)})
    if sha(archive.read_bytes()) != before:
        raise RuntimeError("Archive changed during comparison")
    result["packages"].append({"archive": filename, "archive_sha256": before, "current_root": str(target), "identical_member_count": len(equal), "changed": changed, "missing": missing})

old_path = ROOT / "implementation-playbook-1.0.0/registers/CATALOG.json"
new_path = ROOT / "implementation-playbook-1.0.1/registers/CATALOG.json"
old_bytes, new_bytes = old_path.read_bytes(), new_path.read_bytes()
old_catalog, new_catalog = json.loads(old_bytes), json.loads(new_bytes)
result["catalog"] = {
    "old_sha256": sha(old_bytes), "new_sha256": sha(new_bytes),
    "declared_version_change": [old_catalog["version"], new_catalog["version"]],
    "source_release_unchanged": old_catalog["source_release"] == new_catalog["source_release"],
    "all_stage_substage_original_fields_equal": original_fields(old_catalog["stages"]) == original_fields(new_catalog["stages"]),
    "stage_counts": [len(old_catalog["stages"]), len(new_catalog["stages"])],
    "substage_counts": [sum(len(x["substages"]) for x in old_catalog["stages"]), sum(len(x["substages"]) for x in new_catalog["stages"])],
    "comparison_note": "The first whole-catalog comparison also included the intentionally changed package version and returned false. Compare all original stage/substage fields separately from that declared release metadata; no source/dependency difference is waived."
}
source = ROOT / "outputs/LalaPay-2.1.0-Updated-Documentation.zip"
result["source_sha256"] = sha(source.read_bytes())
result["source_identity_matches"] = result["source_sha256"] == "5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552"
result["disposition"] = "IDENTITY_COMPARISON_COMPLETE_REQUIRES_LEAD_DISPOSITION_OF_LIVE_CHANGES"
output = ROOT / "supervision/REFERENCE-ADOPTION-VERIFICATION.json"
output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
