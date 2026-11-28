from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, sys

sys.stdout.reconfigure(encoding="utf-8")
root = Path(__file__).resolve().parents[3]
request_dir = root / "supervision/requests/S2A/S2A-REQ-046"
out = root / "supervision/reviews/S2B/review-046"
assert not out.exists(), "One-time capture already exists"
manifest_bytes = (request_dir / "SNAPSHOT-MANIFEST.json").read_bytes()
assert sha256(manifest_bytes).hexdigest() == "cf999bdc39f0b2ca871b3a55d45560f34ad98a4da0778400f14837d882df1bf3"
manifest = json.loads(manifest_bytes)
assert len(manifest["files"]) == 206
out.mkdir()
(out / "REQUEST-MANIFEST.json").write_bytes(manifest_bytes)
(out / "REQUEST.md").write_bytes((request_dir.parent / "S2A-REQ-046.md").read_bytes())
path_map = {}
archive_hashes = {}
for entry in manifest["files"]:
    archive = entry["archivePath"]
    source = request_dir / "snapshot" / archive
    data = source.read_bytes()
    assert len(data) == entry["bytes"] and sha256(data).hexdigest() == entry["sha256"], entry["path"]
    if archive in archive_hashes:
        assert archive_hashes[archive] == entry["sha256"], archive
    archive_hashes[archive] = entry["sha256"]
    path_map[entry["path"]] = archive
    target = out / "snapshot" / archive
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert target.read_bytes() == data
    else:
        target.write_bytes(data)
(out / "PATH-MAP.json").write_text(json.dumps(path_map, indent=2) + "\n", encoding="utf-8")
result = {
    "capturedAt": datetime.now(timezone.utc).isoformat(),
    "status": "PASS",
    "requestId": "S2A-REQ-046",
    "requestEntries": len(manifest["files"]),
    "uniqueArchiveEntries": len(archive_hashes),
    "duplicateArchiveEntries": len(manifest["files"]) - len(archive_hashes),
    "manifestSha256": sha256(manifest_bytes).hexdigest(),
    "scope": "Exact archivePath copy and hash verification; duplicate archive paths permitted only for identical bytes; no runtime claim.",
}
(out / "CAPTURE.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
