from pathlib import Path
import json
import re

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "documentation"
previous = Path("C:/Users/Kidus/Documents/Codex/2026-09-06/un/work/lalapay-docs")
baseline = json.loads((previous / "docs-manifest.json").read_text(encoding="utf-8"))
old_by_path = {d["path"]: d for d in baseline["documents"]}
mismatches = json.loads((BASE / "work/classification-mismatches.json").read_text(encoding="utf-8"))
existing = json.loads((BASE / "work/changed-live-files.json").read_text(encoding="utf-8"))
known = {d["path"] for d in existing}
new = []
paragraphs = []
for mismatch in mismatches:
    path = mismatch["path"]
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"^status:.*$", "status: " + mismatch["body_status"], s, count=1, flags=re.M)
    if path not in known:
        old_version = old_by_path[path]["doc_version"]
        a, b, c = map(int, old_version.split("."))
        version = f"{a}.{b}.{c+1}"
        for field, value in {
            "doc_version": version, "changed_on": "2026-09-06",
            "change_ref": "CHG-0008", "supersedes": old_version
        }.items():
            if re.search(rf"^{field}:", s, re.M):
                s = re.sub(rf"^{field}:.*$", field + ": " + value, s, count=1, flags=re.M)
            else:
                s = s.replace("change_ref: CHG-0008", "change_ref: CHG-0008\n" + field + ": " + value, 1)
        item = {"path": path, "doc_id": mismatch["doc_id"], "old_version": old_version, "new_version": version, "class": "PATCH (metadata correction)"}
        existing.append(item)
        new.append(item)
        paragraphs.append(f"{mismatch['doc_id']} {old_version} → {version}: metadata-only; rationale: align front-matter status {mismatch['metadata_status']} → {mismatch['body_status']} with this document's already explicit body classification. Body text and existing requirements are unchanged.")
    p.write_text(s, encoding="utf-8")

log = ROOT / "CHANGELOG.md"
s = log.read_text(encoding="utf-8")
marker = "### Changed live files"
s = s.replace(marker,
    "### Classification consistency found by the new verifier\n\n"
    "The verifier identified 23 older front-matter/body classification mismatches. Two already substantively edited documents (operations/03 and qa/11) have their labels aligned within their existing MINOR change. The other 21 receive explicit PATCH metadata corrections below; no body authority or behavior is newly introduced.\n\n"
    + "\n\n".join(paragraphs) + "\n\n" + marker, 1)
marker = "**Changed live files: 27.**"
rows = "".join(f"| `{d['path']}` | {d['old_version']} → {d['new_version']} | PATCH (metadata correction) |\n" for d in new)
s = s.replace(marker, rows + "\n**Changed live files: " + str(len(existing) + 1) + ".**", 1)
log.write_text(s, encoding="utf-8")
(BASE / "work/changed-live-files.json").write_text(json.dumps(existing, indent=2), encoding="utf-8")

p = ROOT / "RELEASE-REVIEW.md"
s = p.read_text(encoding="utf-8")
s = s.replace("## Why bounded complete captures",
    "The new verifier additionally found 23 pre-existing front-matter/body classification mismatches. Their labels now agree with their already stated body authority. The 21 otherwise unchanged documents receive explained PATCH metadata updates; two already edited documents include the correction in their MINOR update.\n\n## Why bounded complete captures", 1)
p.write_text(s, encoding="utf-8")

p = ROOT / "docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md"
s = p.read_text(encoding="utf-8")
s += "\n**Additional verifier finding.** Twenty-three pre-existing metadata/body classification mismatches were corrected to match the body authority already present. Twenty-one otherwise unchanged documents carry explained PATCH metadata updates; operations/03 and qa/11 include their corrections in this batch's substantive changes. The negative regression suite retains the unexplained-metadata-bump rejection.\n"
p.write_text(s, encoding="utf-8")
print(json.dumps({"classification_labels_aligned": len(mismatches), "new_metadata_only_patch_files": len(new), "changed_live_files": len(existing)+1}))
