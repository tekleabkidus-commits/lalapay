from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "documentation"

def replace(path, old, new):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    if s.count(old) != 1:
        raise ValueError((path, old[:100], s.count(old)))
    p.write_text(s.replace(old, new), encoding="utf-8")

replace("CHANGELOG.md",
    "The independent review reports that CHG-0007 bumped four infrastructure headers while their bodies matched 1.5.1. The supplied 2.0.0 package confirms those recorded version changes; the original full 1.5.1 package was not available for a fresh body comparison. Original author rationale: unknown. Preserve the delivered records and identify this limitation; do not silently roll back versions or claim these labels represent verified functional changes. This annotation satisfies the review's alternative of recording the metadata issue, while future unexplained metadata-only changes fail comparative lint.",
    "Four CHG-0007 metadata-only changes are independently confirmed: reconstructing each prior header with the unchanged current body reproduces its exact archived 1.5.1 SHA-256 (4/4). The header changes include version, status EXPLANATORY→NORMATIVE, date, change_ref and supersedes; the bodies already described their normative roles. Original author rationale: unknown. Retain the delivered history and record this correction; no functional body change is claimed. The full 1.5.1 tree was not available and its broader diff was not rerun. VERIFICATION-RESULTS.json records the exact reconstruction evidence. Future unexplained metadata-only changes fail comparative lint.")
p = ROOT / "CHANGELOG.md"
s = p.read_text(encoding="utf-8").replace("Reported metadata-only; original rationale unknown; unchanged in this release", "Confirmed metadata-only (archived hash matched); original rationale unknown; unchanged in this release")
s = s.replace("root inventory remains160", "root inventory remains 160")
p.write_text(s, encoding="utf-8")

replace("RELEASE-REVIEW.md",
    "Add an honest historical note for infrastructure/01, /02, /05 and /06 in CHANGELOG. Retain those original version records, record unknown original rationale, and require explicit reasons for future metadata-only bumps. The original full 1.5.1 comparison was not rerun.",
    "Confirm all four unchanged bodies by reconstructing their prior headers and matching the archived 1.5.1 hashes. Record the version/status/date changes and unknown original rationale in CHANGELOG; retain the delivered history and require reasons for future metadata-only bumps. This verifies those four files only, not the original full 1.5.1 diff.")
replace("docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md",
    "The original 1.5.1 complete package was not supplied to this run; its prior full-tree comparison is not re-certified here. The archived 1.5.1 manifest and frozen historical files are retained byte-for-byte.",
    "The original 1.5.1 complete package was not supplied to this run; its prior full-tree comparison is not re-certified here. For RW-003 alone, reconstruction of each of the four prior headers with its unchanged current body matches the exact archived 1.5.1 full-file hash (4/4). This confirms metadata-only version/status/date/reference changes, while the original rationale remains unknown. The archived 1.5.1 manifest and frozen historical files are retained byte-for-byte.")
replace("docs-engineering/97-CONSISTENCY-MATRIX.md",
    "explicit prior-package body/version comparison; missing original 1.5.1 comparison reported NOT_RUN",
    "2.0.0 prior-package body/version comparison; four 1.5.1 files separately reconstructed and matched to archived hashes; full original 1.5.1 tree comparison NOT_RUN")
print("Recorded independently confirmed historical metadata corrections.")
