from pathlib import Path
import datetime,hashlib,json
root=Path(__file__).resolve().parents[4]
out=root/"delivery/ui/U00/consolidation-p3"
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
paths=["delivery/ui/U00/EXECUTION.md","delivery/ui/U00/U0.01/EXECUTION.md","delivery/ui/U00/U0.02/EXECUTION.md","delivery/ui/U00/U0.03/EXECUTION.md","delivery/ui/U00/U0.04/EXECUTION.md","claude-codex-stage-kit-1.0.1/ui/U00/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.01/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.02/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.03/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.04/SESSION-HANDOFF.md"]
def info(rel):
 p=root/rel;b=p.read_bytes();return {"path":rel,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest()}
before=[info(p) for p in paths]
section=f"""

## B047 independent disposition — {stamp}

S2B report supervision/reviews/S2B/review-047/S2B-U0-047.md SHA-256 5ebebd7758bd61f1435513eaf040e878a3a7de3ea0e2981afdc6e37ffca1b51e is fully read and independently carried here. PASS_SCOPED — no confirmed product finding. S2B captured and hash-checked all 33 REQ047 request entries, independently reconstructed the matrix, and reran the bounded checks with npm ci plus 50 targeted tests. All 21 exports and 14 matrix checks passed; 148 frontend identities were unchanged. No real AT/device/language-owner/backend/Auth/Files/MFA/provider/deployed/production or U0/stage acceptance is inferred. REQ044/B044, REQ045/B045, REQ046/B046 and REQ047 remain immutable; 4870 remains untouched and unprobed. Retain U0 and all substage gates open.
"""
for rel in paths:
 p=root/rel;p.write_text(p.read_text(encoding="utf-8")+section,encoding="utf-8")
after=[info(p) for p in paths]
disp={"recordedAt":stamp,"reportPath":"supervision/reviews/S2B/review-047/S2B-U0-047.md","reportSha256":"5ebebd7758bd61f1435513eaf040e878a3a7de3ea0e2981afdc6e37ffca1b51e","manifestPath":"supervision/reviews/S2B/review-047/MANIFEST.json","manifestSha256":"4fe7f3ae696089068ad70404ee82bb56b17a76769424c68a813303da1670d38f","status":"PASS_SCOPED","finding":"No confirmed product finding.","scope":"Independent review of immutable S2A-REQ-047 local component/tier/qualification matrix and targeted checks.","limits":"No real AT/device/language-owner/backend/Auth/Files/MFA/provider/deployed/production or U0/stage acceptance.","next":"Retain U0 and all substage gates open."}
(out/"B047-DISPOSITION.json").write_text(json.dumps(disp,indent=2)+"\n",encoding="utf-8")
post={"recordedAt":stamp,"review":"B047","files":[{"path":p,"beforeBytes":b["bytes"],"beforeSha256":b["sha256"],"afterBytes":a["bytes"],"afterSha256":a["sha256"]} for p,b,a in zip(paths,before,after)],"allTenAppends":True,"continuity":"REQ047 capture remains immutable; this post-review continuity addendum is outside the immutable REQ047 snapshot."}
(out/"POST-REVIEW-047.json").write_text(json.dumps(post,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"allTenAppends":True,"dispositionSha256":hashlib.sha256((out/"B047-DISPOSITION.json").read_bytes()).hexdigest(),"postReviewSha256":hashlib.sha256((out/"POST-REVIEW-047.json").read_bytes()).hexdigest()},indent=2))

