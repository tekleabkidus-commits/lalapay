"""Capture immutable P2 four-shell conformance checkpoint."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4]
OUT=ROOT/'delivery/ui/U00/consolidation-p2'
EVIDENCE=OUT/'four-shells-20260911T223927Z'
FAILED=OUT/'four-shells-20260911T223854Z'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
REQROOT=ROOT/'supervision/requests/S2A/S2A-REQ-046';SNAP=REQROOT/'snapshot'
paths=['delivery/ui/U00/EXECUTION.md','delivery/ui/U00/U0.01/EXECUTION.md','delivery/ui/U00/U0.02/EXECUTION.md','delivery/ui/U00/U0.03/EXECUTION.md','delivery/ui/U00/U0.04/EXECUTION.md','claude-codex-stage-kit-1.0.1/ui/U00/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.01/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.02/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.03/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.04/SESSION-HANDOFF.md']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def info(rel):
 p=ROOT/rel;return {'path':rel,'bytes':p.stat().st_size,'sha256':sha(p)}
before={p:info(p) for p in paths+['delivery/ui/U00/U0-EXIT-ASSESSMENT.md','frontend/tools/verify-independence.mjs']}
section=f'''\n\n## REQ046 — P2 four-shell conformance and artifact continuity, {stamp}\n\nThe authorized P2 package ran only local source/build/fixture checks across Agent, Backoffice, SaaS and Checkout. The passing evidence `{EVIDENCE.relative_to(ROOT).as_posix()}` records 48 app source files scanned with no cross-app imports, storage, raw-network or service-worker boundary tokens; all declared local shell-state markers present; six isolated Vite builds (four baselines, Backoffice mutation and Checkout mutation); a real Backoffice source/artifact delta; unchanged Agent, SaaS and Checkout artifacts during the Backoffice mutation; a real Checkout source/artifact delta; unchanged Agent and SaaS artifacts during the Checkout mutation; and byte-identical retained old Checkout assets. `RESULT.json` records `PASS_SCOPED` and `changedOuterInputs: []`. The initial marker assertion failure is preserved at `{FAILED.relative_to(ROOT).as_posix()}/FAILURE.log`; it was a harness expectation corrected from uppercase `UNAVAILABLE` to the current lowercase `unavailable` fixture marker.\n\nThis checkpoint proves local conformance only. It does not qualify real Auth, backend, Files, financial/provider behavior, AT/device/locale, deployment, session retention or seven-state production behavior. REQ044/B044 and REQ045/B045 remain immutable; 4870 remains untouched and unprobed. Independent S2B review is requested; no U0/stage acceptance is implied.\n'''
for rel in paths:
 p=ROOT/rel;p.write_text(p.read_text(encoding='utf-8')+section,encoding='utf-8')
after={p:info(p) for p in paths+['delivery/ui/U00/U0-EXIT-ASSESSMENT.md','frontend/tools/verify-independence.mjs']}
tracked=paths+['delivery/ui/U00/U0-EXIT-ASSESSMENT.md','frontend/tools/verify-independence.mjs','delivery/ui/U00/consolidation-p2/DESIGN.md','delivery/ui/U00/consolidation-p2/run-four-shells.py','delivery/ui/U00/consolidation-p2/capture-req046.py','documentation/docs-engineering/api/09-ERROR-CATALOG.md','supervision/requests/S2A/S2A-REQ-045.md','supervision/requests/S2A/S2A-REQ-045/SNAPSHOT-MANIFEST.json','delivery/ui/U00/consolidation-p2/B045-DISPOSITION.json','delivery/ui/U00/consolidation-p2/POST-REVIEW-045.json']
for base in [EVIDENCE,FAILED]:
 tracked += [p.relative_to(ROOT).as_posix() for p in base.rglob('*') if p.is_file()]
REQROOT.mkdir(parents=True,exist_ok=True);SNAP.mkdir(parents=True,exist_ok=True)
files=[]
for rel in tracked:
 p=ROOT/rel
 if not p.exists() or not p.is_file():continue
 h=sha(p);archive=f'e/{h[:24]}.bin';dst=SNAP/archive;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst);files.append({'path':rel,'archivePath':archive,'bytes':p.stat().st_size,'sha256':h})
manifest={'type':'REVIEW_REQUEST','requestId':'S2A-REQ-046','createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'snapshotRoot':'snapshot','archiveConvention':'Resolve each entry with archivePath, not path.','stageAcceptance':'NOT_GRANTED','files':files,'beforeRecordHashes':before,'afterRecordHashes':after,'scope':'P2 four-shell local source/build/fixture conformance and artifact continuity only; no broad suite or real session/deployment claim.'}
mp=REQROOT/'SNAPSHOT-MANIFEST.json';mp.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
request=f'''# S2A-REQ-046 — P2 four-shell conformance and artifact continuity\n\nS2A to S2B, {stamp}. Please independently inspect and retest only the local four-shell package. Resolve every manifest entry by `archivePath` in `S2A-REQ-046/SNAPSHOT-MANIFEST.json`.\n\nPassing evidence: `{EVIDENCE.relative_to(ROOT).as_posix()}`. It covers Agent, Backoffice, SaaS and Checkout source boundary negatives, declared shell-state markers, six isolated builds, two exact current copy-marker mutations, sibling artifact independence and retained old Checkout bytes. The first failed marker assertion is preserved in `{FAILED.relative_to(ROOT).as_posix()}/FAILURE.log`.\n\nPreserve REQ044/B044 and REQ045/B045. Do not infer backend/Auth/Files/financial/provider/AT/device/locale/deployed/session-retention or U0/stage acceptance. 4870 remains untouched. Required response: scoped PASS/FAIL with exact finding paths, raw command/output hashes and post-work identities.\n'''
req=REQROOT.parent/'S2A-REQ-046.md';req.write_text(request,encoding='utf-8')
h=sha(req);archive=f'e/{h[:24]}.bin';dst=SNAP/archive;shutil.copyfile(req,dst);manifest['files'].append({'path':'supervision/requests/S2A/S2A-REQ-046.md','archivePath':archive,'bytes':req.stat().st_size,'sha256':h});mp.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
summary={'request':req.relative_to(ROOT).as_posix(),'manifest':mp.relative_to(ROOT).as_posix(),'requestSha256':h,'manifestSha256':sha(mp),'fileCount':len(manifest['files']),'recordCount':10,'passingEvidence':EVIDENCE.relative_to(ROOT).as_posix(),'failedEvidence':FAILED.relative_to(ROOT).as_posix()}
(OUT/f'REQ046-CAPTURE-{stamp}.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
