from pathlib import Path
import datetime, hashlib, json

root = Path(__file__).resolve().parents[4]
out = root / "delivery/ui/U00/consolidation-p4"
stamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
paths = [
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


def info(rel: str) -> dict:
    p = root / rel
    b = p.read_bytes()
    return {"path": rel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


before = [info(p) for p in paths]
section = f"""

## B048 independent disposition — {stamp}

S2B report `supervision/reviews/S2B/review-048/S2B-U0-048.md` SHA-256 `4476165716919711a53a12fe0fb71a73ac1672aa570b31319f0a402e801f6f0d` is fully read and independently carried here. `PASS_SCOPED` — no confirmed product finding. S2B hash-checked all 33 REQ048 request entries, reconstructed the P4 package from seven captured inputs, and reran the bounded generator/retest with exit 0. Reproduced P4 SHA-256 `eff29931a52f5541f193ddea245717989084fbe0d0c10c68ea20b046a007a3fd`; command evidence SHA-256 `49de9eab5a633f7e557908aa5d72c2a85ee0397f0a30837e1c0370a1ea960f70`; outer identity evidence SHA-256 `e231517f47b360622fc322b8a4d2819e550e420b6e98e87611c87537938f19f2`. Independent counts remain 102 + 70 = 172 unique screens, downstream owner join 172/172, and 16 current + 4 supplement = 20 journey occurrences.

Source qualifications are retained: `UIINV-SA-040` and `UIINV-CO-029` have explicit empty `userAction` arrays, and four journey base IDs recur across current/supplement with unique source-occurrence keys. These are source facts, not product findings. Semantic/runtime/U0/stage gates remain open. No backend/Auth/Files/MFA/provider/financial/AT/device/locale/deployment/production inference is made. REQ044/B044 through REQ048 remain immutable; 4870 remains untouched and unprobed. The ten REQ048 continuity appends remain the only post-request mutation.
"""
for rel in paths:
    p = root / rel
    p.write_text(p.read_text(encoding="utf-8") + section, encoding="utf-8")
after = [info(p) for p in paths]

disp = {
    "recordedAt": stamp,
    "reportPath": "supervision/reviews/S2B/review-048/S2B-U0-048.md",
    "reportSha256": "4476165716919711a53a12fe0fb71a73ac1672aa570b31319f0a402e801f6f0d",
    "manifestPath": "supervision/reviews/S2B/review-048/MANIFEST.json",
    "manifestSha256": "1f2d0179e908838762b90f6923edecfa036827235ce707f4be0a695d77460f39",
    "status": "PASS_SCOPED",
    "finding": "No confirmed product finding.",
    "scope": "Independent review and bounded retest of immutable S2A-REQ-048 P4 inventory and journey handoff.",
    "retest": {"exitCode": 0, "screenRecords": 172, "journeyOccurrences": 20, "ownerJoin": "172/172", "reproducedResultSha256": "eff29931a52f5541f193ddea245717989084fbe0d0c10c68ea20b046a007a3fd"},
    "qualifications": ["UIINV-SA-040 explicit empty userAction", "UIINV-CO-029 explicit empty userAction", "four journey base IDs recur across current/supplement; source-occurrence keys preserve both"],
    "limits": "Semantic/runtime/U0/stage gates remain open; no backend/Auth/Files/MFA/provider/financial/AT/device/locale/deployment/production inference.",
    "next": "Retain U0 and all substage gates open.",
}
(out / "B048-DISPOSITION.json").write_text(json.dumps(disp, indent=2) + "\n", encoding="utf-8")
post = {
    "recordedAt": stamp,
    "review": "B048",
    "files": [{"path": p, "beforeBytes": b["bytes"], "beforeSha256": b["sha256"], "afterBytes": a["bytes"], "afterSha256": a["sha256"]} for p, b, a in zip(paths, before, after)],
    "allTenAppends": True,
    "continuity": "REQ048 capture and snapshot remain immutable; this post-review continuity addendum is outside the immutable REQ048 snapshot.",
}
(out / "POST-REVIEW-048.json").write_text(json.dumps(post, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"allTenAppends": True, "dispositionSha256": hashlib.sha256((out / 'B048-DISPOSITION.json').read_bytes()).hexdigest(), "postReviewSha256": hashlib.sha256((out / 'POST-REVIEW-048.json').read_bytes()).hexdigest()}, indent=2))
