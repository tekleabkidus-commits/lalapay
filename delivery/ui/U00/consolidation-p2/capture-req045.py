"""Capture the immutable C03 P2 request/checkpoint after the live probe."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[4]
OUT=ROOT/'delivery/ui/U00/consolidation-p2'
EVIDENCE=OUT/'independence-live-20260911T214155Z'
stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
REQROOT=ROOT/'supervision/requests/S2A/S2A-REQ-045'
SNAP=REQROOT/'snapshot'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def record(p):
    b=p.read_bytes();return {'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
records=[
 'delivery/ui/U00/EXECUTION.md','delivery/ui/U00/U0.01/EXECUTION.md','delivery/ui/U00/U0.02/EXECUTION.md','delivery/ui/U00/U0.03/EXECUTION.md','delivery/ui/U00/U0.04/EXECUTION.md',
 'claude-codex-stage-kit-1.0.1/ui/U00/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.01/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.02/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.03/SESSION-HANDOFF.md','claude-codex-stage-kit-1.0.1/ui/U00/U0.04/SESSION-HANDOFF.md']
tracked=records+[
 'delivery/ui/U00/U0-EXIT-ASSESSMENT.md','frontend/tools/verify-independence.mjs',
 'delivery/ui/U00/consolidation-p2/DESIGN.md','delivery/ui/U00/consolidation-p2/run-independence-live.py','delivery/ui/U00/consolidation-p2/capture-req045.py',
 'documentation/docs-engineering/api/09-ERROR-CATALOG.md',
 'supervision/requests/S2A/S2A-REQ-044.md','supervision/requests/S2A/S2A-REQ-044/SNAPSHOT-MANIFEST.json',
 'delivery/ui/U00/preparation-044/B044-DISPOSITION.json','delivery/ui/U00/preparation-044/POST-REVIEW-044.json']
evidence_files=[p for p in EVIDENCE.rglob('*') if p.is_file()]
tracked += [p.relative_to(ROOT).as_posix() for p in evidence_files]
before={p:record(ROOT/p) for p in records+['delivery/ui/U00/U0-EXIT-ASSESSMENT.md','frontend/tools/verify-independence.mjs']}
section=f'''\n\n## REQ045 — P2 C03 independence-marker repair, {stamp}\n\nC03 P2 repair is locally implemented in the live frontend verifier. Both probes now mutate explicit current copy markers in `apps/backoffice/src/app-copy.ts` and `apps/iframe-checkout/src/app-copy.ts`; the obsolete `main.tsx` targets are removed from the check. The isolated run `{EVIDENCE.relative_to(ROOT).as_posix()}` used only `node tools/verify-independence.mjs` in a disposable copy and passed five Vite builds (Checkout baseline, Backoffice baseline/mutation, Checkout independence rebuild, Checkout mutation rebuild). It proved a non-empty Backoffice source and artifact delta, unchanged Checkout artifact hashes after the Backoffice mutation, a separate Checkout source and artifact delta, local `@lalapay` package resolution to copied package sources, and byte-identical retained old Checkout assets. `RESULTS.json` records exit 0, `changedOuterInputs: []`, stdout SHA-256 `a2e6e4ac519cc672bcb59ef378155caae23c0fa078707b808161c9e07b731ab3`, stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, and live verifier SHA-256 `837cc35aaE1761911F950DBD26215811935D76A83F3FFF169FA412E5C4D94312` (case-insensitive).\n\nInputs and outputs are sealed by `supervision/requests/S2A/S2A-REQ-045/SNAPSHOT-MANIFEST.json`; prior REQ044 snapshot SHA-256 `2f5b09e841900f26ba1210a2e40c0c991c3c193d5347f340d56168b40477e4dc` and original error catalog SHA-256 `a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557` are carried as immutable references. No backend/Auth/Files/financial/provider/AT/device/locale/deployed/session-retention claim is made. The old-session completion and deployed retention requirement remains open. Historical failures and qualified limitations remain preserved in REQ044/B044 evidence. S2B independent review is requested; no stage acceptance or U0 closure is implied.\n'''
for rel in records:
    p=ROOT/rel
    p.write_text(p.read_text(encoding='utf-8')+section,encoding='utf-8')
after={p:record(ROOT/p) for p in records+['delivery/ui/U00/U0-EXIT-ASSESSMENT.md','frontend/tools/verify-independence.mjs']}
REQROOT.mkdir(parents=True,exist_ok=True);SNAP.mkdir(parents=True,exist_ok=True)
files=[]
for rel in tracked:
    src=ROOT/rel
    if not src.exists() or not src.is_file(): continue
    h=digest(src); archive=f'e/{h[:24]}.bin';dst=SNAP/archive;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    files.append({'path':rel,'archivePath':archive,'bytes':src.stat().st_size,'sha256':h})
manifest={'type':'REVIEW_REQUEST','requestId':'S2A-REQ-045','createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'snapshotRoot':'snapshot','archiveConvention':'Resolve each entry with archivePath, not path.','stageAcceptance':'NOT_GRANTED','files':files,'beforeRecordHashes':before,'afterRecordHashes':after,'probeEvidence':EVIDENCE.relative_to(ROOT).as_posix(),'scope':'C03 P2 local independence-marker repair only; no broad suite or real session/deployment claim.'}
manifest_path=REQROOT/'SNAPSHOT-MANIFEST.json';manifest_path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
request=f'''# S2A-REQ-045 — P2 C03 independence-marker repair\n\nS2A to S2B, {stamp}. Please independently inspect and retest the scoped C03 repair. Resolve all manifest entries by `archivePath` in `S2A-REQ-045/SNAPSHOT-MANIFEST.json`; the manifest is immutable after this capture.\n\nThe live `frontend/tools/verify-independence.mjs` now targets the current `app-copy.ts` fixture markers. The isolated run `{EVIDENCE.relative_to(ROOT).as_posix()}` passed with exit 0 and no outer-input drift. It proves local package resolution, Backoffice source/artifact change, Checkout byte independence during the Backoffice change, a separate Checkout artifact change, and retained old Checkout bytes. Read raw `stdout.log`, `stderr.log`, `independence-results.json`, `evidence.json`, build outputs and `RESULTS.json`.\n\nReview scope is limited to this local probe, changed verifier, changed U0 assessment, and ten continuity-record appends. Preserve the prior REQ044/B044 evidence and all historical failures. Do not infer backend/Auth/Files/financial/provider/AT/device/locale/deployed/session-retention proof or U0/stage acceptance. 4870 remains untouched and unprobed.\n\nRequired response: scoped PASS/FAIL with exact finding paths, raw command/output hashes, and post-work source/artifact identity check.\n'''
(REQROOT.parent/'S2A-REQ-045.md').write_text(request,encoding='utf-8')
summary={'request':'supervision/requests/S2A/S2A-REQ-045.md','manifest':'supervision/requests/S2A/S2A-REQ-045/SNAPSHOT-MANIFEST.json','manifestSha256':digest(manifest_path),'requestSha256':digest(REQROOT.parent/'S2A-REQ-045.md'),'recordCount':len(records),'fileCount':len(files),'beforeRecordHashes':before,'afterRecordHashes':after}
(OUT/f'REQ045-CAPTURE-{stamp}.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
