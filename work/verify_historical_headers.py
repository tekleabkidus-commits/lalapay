from pathlib import Path
import hashlib
import json
import re

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE / "documentation"
history = json.loads((ROOT / "docs-engineering/archive/docs-manifest.json").read_text(encoding="utf-8"))
by_id = {d["doc_id"]: d for d in history["documents"]}
results = []
for number in ["01", "02", "05", "06"]:
    doc_id = f"infrastructure/{number}"
    old = by_id[doc_id]
    current = (ROOT / old["path"]).read_text(encoding="utf-8")
    body = re.sub(r"\A---\n.*?\n---\n", "", current, count=1, flags=re.S)
    change = "CHG-0001" if number == "05" else "CHG-0000 (original library 1.0.0)"
    header = f"---\ndoc_id: {doc_id}\ndoc_version: {old['doc_version']}\nstatus: EXPLANATORY\nchanged_on: 2026-08-26\nchange_ref: {change}\n---\n"
    reconstructed = (header + body).encode("utf-8")
    digest = hashlib.sha256(reconstructed).hexdigest()
    assert digest == old["sha256"], (doc_id, digest, old["sha256"])
    results.append({
        "doc_id": doc_id, "path": old["path"], "archived_1_5_1_sha256": old["sha256"],
        "reconstructed_sha256": digest, "match": True,
        "unchanged_body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
        "reconstructed_prior_metadata": {
            "doc_version": old["doc_version"], "status": "EXPLANATORY",
            "changed_on": "2026-08-26", "change_ref": change, "supersedes": None
        },
        "delivered_2_0_0_metadata": {
            "doc_version": "2.0.0", "status": "NORMATIVE", "changed_on": "2026-09-06",
            "change_ref": "CHG-0007", "supersedes": old["doc_version"]
        }
    })
record = {
    "method": "Reconstruct the four prior files from explicitly recorded prior headers and byte-identical current bodies (UTF-8, LF, no BOM), then compare full-file SHA256 to the preserved 1.5.1 manifest.",
    "scope": "Four named files only. This does not repeat the whole 1.5.1 package comparison or establish the original author's rationale.",
    "results": results
}
(BASE / "work/historical-header-verification.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print("4/4 prior files reconstructed exactly against archived SHA-256; bodies unchanged, header version/status/date/reference fields changed.")
