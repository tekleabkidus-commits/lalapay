from pathlib import Path
import csv
import hashlib
import json
import re
import sys

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "documentation"
sys.path.insert(0, str(ROOT / "scripts"))
import verify_documentation as verifier

manifest = json.loads((ROOT / "docs-manifest.json").read_text(encoding="utf-8"))
changes = json.loads((BASE / "work/changed-live-files.json").read_text(encoding="utf-8"))
log = ROOT / "CHANGELOG.md"
s = log.read_text(encoding="utf-8")
table = """### Changed live files

| Document | Version | Class |
|---|---|---|
| `CHANGELOG.md` | 2.0.0 → 2.1.0 | MINOR (release record) |
"""
for d in sorted(changes, key=lambda d: d["path"]):
    table += f"| `{d['path']}` | {d['old_version']} → {d['new_version']} | {d.get('class', 'MINOR')} |\n"
s, count = re.subn(r"### Changed live files\n.*?(?=\*\*Changed live files:)", table + "\n", s, count=1, flags=re.S)
assert count == 1
log.write_text(s, encoding="utf-8")
for item in manifest["documents"]:
    path = ROOT / item["path"]
    if path.suffix != ".json":
        metadata, _ = verifier.split_metadata(path.read_text(encoding="utf-8"))
        for key in (*verifier.METADATA_FIELDS, "supersedes"):
            if key in metadata:
                item[key] = metadata[key]
            else:
                item.pop(key, None)
    item["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
(ROOT / "docs-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
paths = sorted(p for p in ROOT.rglob("*") if p.is_file() and p.name != "PACKAGE-CONTENTS-SHA256.csv")
assert not any("__pycache__" in p.parts or p.suffix == ".pyc" for p in paths), "Generated files must not enter release."
with (ROOT / "PACKAGE-CONTENTS-SHA256.csv").open("w", encoding="utf-8", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow(["path", "bytes", "sha256"])
    for path in paths:
        data = path.read_bytes()
        writer.writerow([path.relative_to(ROOT).as_posix(), len(data), hashlib.sha256(data).hexdigest()])
print(json.dumps({"live_files": len(manifest["documents"]), "package_files": len(paths)+1, "changed_live_files": len(changes)+1}))
