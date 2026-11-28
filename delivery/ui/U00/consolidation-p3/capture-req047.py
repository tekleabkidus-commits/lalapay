from pathlib import Path
import datetime,hashlib,json,shutil
root=Path(__file__).resolve().parents[4]
out=root/"delivery/ui/U00/consolidation-p3"
matrix=out/"P3-RESULT.json"
stamp=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
reqroot=root/"supervision/requests/S2A/S2A-REQ-047"
snap=reqroot/"snapshot"
paths=["delivery/ui/U00/EXECUTION.md","delivery/ui/U00/U0.01/EXECUTION.md","delivery/ui/U00/U0.02/EXECUTION.md","delivery/ui/U00/U0.03/EXECUTION.md","delivery/ui/U00/U0.04/EXECUTION.md","claude-codex-stage-kit-1.0.1/ui/U00/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.01/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.02/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.03/SESSION-HANDOFF.md","claude-codex-stage-kit-1.0.1/ui/U00/U0.04/SESSION-HANDOFF.md"]
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def info(rel):
 p=root/rel
 return {"path":rel,"bytes":p.stat().st_size,"sha256":digest(p)}
before={p:info(p) for p in paths}
section=f"""

## REQ047 — P3 component, tier and qualification matrix, {stamp}

The authorized P3 package generated an exact index of all 21 implemented shared design-system exports, their source files, caller authority, local states, dangerous confirmation tier and verified local examples. The bounded checks passed: all exports present; 44px target token; visible focus; reduced-motion handling; 640/1024 responsive breakpoints; alert plus linked-field error summary; polite refresh announcement; linked submit-error summary; expanded two-times copy; Tabs/dialog/combobox/collection keyboard paths; and no sensitive boundary tokens. Targeted Vitest checks (tokens.test.ts, lifecycle-fixture.test.ts, document-title.test.ts) exited 0. The matrix and raw logs are in delivery/ui/U00/consolidation-p3/.

This is local source and fixture evidence only. Manual screen-reader, physical-device, language-owner, backend/Auth/Files/MFA/provider, deployed and production qualification remain open. Dangerous tiers are presentation fixtures; caller authority and real authorization remain external contracts. REQ044/B044, REQ045/B045 and REQ046/B046 remain immutable; 4870 remains untouched and unprobed. Independent S2B review is requested; no U0/stage acceptance is implied.
"""
for rel in paths:
 p=root/rel
 p.write_text(p.read_text(encoding="utf-8")+section,encoding="utf-8")
after={p:info(p) for p in paths}
tracked=paths+["delivery/ui/U00/U0-EXIT-ASSESSMENT.md","frontend/packages/design-system/src/index.ts","frontend/packages/design-system/src/primitives.tsx","frontend/packages/design-system/src/SearchableCombobox.tsx","frontend/packages/design-system/src/VirtualizedTable.tsx","frontend/packages/design-system/src/TypedConfirmationDialog.tsx","frontend/packages/design-system/src/styles.css","frontend/packages/design-system/src/component-copy.tsx","frontend/apps/agent-portal/src/LifecyclePanel.tsx","frontend/apps/agent-portal/src/CollectionExample.tsx","frontend/tests/tokens.test.ts","frontend/tests/lifecycle-fixture.test.ts","frontend/tests/document-title.test.ts","delivery/ui/U00/consolidation-p3/generate-p3-matrix.py","delivery/ui/U00/consolidation-p3/COMPONENT-TIER-MATRIX.md","delivery/ui/U00/consolidation-p3/P3-RESULT.json","delivery/ui/U00/consolidation-p3/targeted-tests-stdout.log","delivery/ui/U00/consolidation-p3/targeted-tests-stderr.log","supervision/requests/S2A/S2A-REQ-046.md","supervision/requests/S2A/S2A-REQ-046/SNAPSHOT-MANIFEST.json","delivery/ui/U00/consolidation-p2/B046-DISPOSITION.json","delivery/ui/U00/consolidation-p2/POST-REVIEW-046.json"]
reqroot.mkdir(parents=True,exist_ok=True)
snap.mkdir(parents=True,exist_ok=True)
files=[]
for rel in tracked:
 p=root/rel
 if not p.exists() or not p.is_file(): continue
 h=digest(p);archive="e/"+h[:24]+".bin";dst=snap/archive;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst)
 files.append({"path":rel,"archivePath":archive,"bytes":p.stat().st_size,"sha256":h})
manifest={"type":"REVIEW_REQUEST","requestId":"S2A-REQ-047","createdAt":datetime.datetime.now(datetime.timezone.utc).isoformat(),"snapshotRoot":"snapshot","archiveConvention":"Resolve each entry with archivePath, not path.","stageAcceptance":"NOT_GRANTED","files":files,"beforeRecordHashes":before,"afterRecordHashes":after,"scope":"P3 local component/tier/qualification matrix and targeted checks only; no real AT/device/language-owner/backend/Auth/Files/MFA/provider/deployed/production qualification."}
mp=reqroot/"SNAPSHOT-MANIFEST.json"
mp.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
request=f"""# S2A-REQ-047 — P3 component, tier and qualification matrix

S2A to S2B, {stamp}. Please independently inspect the exact 21-component matrix and rerun only its bounded local checks. Resolve every entry by archivePath in S2A-REQ-047/SNAPSHOT-MANIFEST.json.

The matrix covers implemented shared primitives, caller authorities, local state families, standard/severe/typed confirmation tiers and verified local examples. P3-RESULT.json records PASS_SCOPED for all targeted checks and targeted Vitest exit 0. Raw stdout/stderr are included. No broad suite is requested.

Preserve REQ044/B044, REQ045/B045 and REQ046/B046. Do not infer real screen-reader, physical-device, language-owner, backend/Auth/Files/MFA/provider, deployed or production qualification, or U0/stage acceptance. 4870 remains untouched and unprobed. Required response: scoped PASS/FAIL with exact finding paths, raw command/output hashes and post-work identities.
"""
req=reqroot.parent/"S2A-REQ-047.md"
req.write_text(request,encoding="utf-8")
h=digest(req);archive="e/"+h[:24]+".bin";shutil.copyfile(req,snap/archive)
manifest["files"].append({"path":"supervision/requests/S2A/S2A-REQ-047.md","archivePath":archive,"bytes":req.stat().st_size,"sha256":h})
mp.write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
summary={"request":req.relative_to(root).as_posix(),"manifest":mp.relative_to(root).as_posix(),"requestSha256":h,"manifestSha256":digest(mp),"fileCount":len(manifest["files"]),"recordCount":10,"matrixResult":matrix.relative_to(root).as_posix(),"matrixSha256":digest(matrix)}
(out/f"REQ047-CAPTURE-{stamp}.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
print(json.dumps(summary,indent=2))

