"""Freeze a source-only interpretation packet and exact unchanged frontend carry-forward."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-016';BASE=REQ.parent/'S2A-REQ-015'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,data):p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,text):p.write_text(text,encoding='utf-8')
assert not REQ.exists()
mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)=='1817c7c7990fc3c95377246fb7c768e50818b56118d64e993665fb6fb37981b8'
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
validation=OUT/'validation-20260909T053009Z';result=json.loads((validation/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
assert sha(OUT/'build-reconciliation.py')==result['scriptSha256'] and sha(OUT/'VALIDATION.json')==result['validationSha256']
assert sha(validation/'stdout.log')==result['stdoutSha256'] and sha(validation/'stderr.log')==result['stderrSha256']
validated=json.loads((OUT/'VALIDATION.json').read_text());assert validated['facts']==97 and validated['newUnits']==20
assert all(sha(ROOT/r['path'])==r['sha256'] for r in validated['inputs'])
inputs=json.loads((BASE/'snapshot/delivery/ui/U00/preparation-015/20260909T052150Z/INPUT-MANIFEST.json').read_text());assert len(inputs)==100
assert all(sha(FRONT/p)==h for p,h in inputs.items())
built=[FRONT/p for p in [r.removeprefix('frontend/') for r in base if r.startswith('frontend/apps/') and '/dist/' in r]]
assert len(built)==16 and all(sha(p)==base[p.relative_to(ROOT).as_posix()] for p in built)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'from':'S2A-REQ-015','manifestSha256':sha(mp),'frontendInputs':inputs,'builtArtifacts':[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)} for p in built],'frontendDelta':[],'newSoftwareTests':'NONE','producer015Evidence':'Final052150Z97 browser/30 unit/all six checks pass; B015 review pending, no new016 qualification'})
common=f'''

## REQ016 — agent screen source facts, {now}

U0.01 adds97 individually authored facts across20 exact frontend02 units:18 screen inventory rows plus header/navigation/lifecycle and server-gating context. Each source anchor, full unit text/hash, frozen file, actor boundary and contract owner is recorded in FACT-LEDGER.json. Routes are page destinations, never inferred API bindings or permission grants. All new fact-associated implementation statuses remain OPEN, without treating97 facts as97 independently sized work packages. Current local components do not constitute authenticated inventory screens.

The proposed facts cover login/MFA/no-enumeration, dashboard supplied counters/float and navigation-only actions, active deposit/withdrawal lists/timers/filters, contract-specific details, grant-gated manual entry and own history, masked/versioned accounts/approval, owner float/statement fields, own-view transfers, read-only performance, policy-governed ranking, own presence, Telegram linking, locked notification preferences, profile/security and configured support. Context explicitly preserves submitted-never-auto-expires, persisted statement windows and parent-versus-recipient transfer privacy; gross/linked recovery does not expose exact child debt or resulting balance. No service/account/financial operation was performed.

The original004 ledger192 facts/37 units and all gaps stay byte-identical to its frozen snapshot. New20 units are disjoint from that37. CURRENT-REPRESENTATION.json derives289 named facts across57 of208 units, leaving151 without named facts. This measures named-fact representation only, not complete unit coverage, accepted interpretation or implementation. The frozen004 count171 remains truthful for its original scope. The original967 reading/candidate union and195 reading-only discrepancy are recomputed and preserved without register/queue mutation. The124 inventory gaps remain separate.

Actual source validation20260909T053009Z exits0 with captured stdout/stderr/time/script identity. It checks97 literal anchors, unique ids,20 new units, exact source/register hashes, legacy192 facts/208-unit record identity, disjoint representation and967/195 selection. Context links for expiry, transfer privacy and persisted statement windows are included. This is mechanical record validation; it is not independent semantic approval or a software test. Earlier draft generations passed anchor checks; final captured validation uses the augmented context links. No failed validation or weakened assertion is concealed.

All100 frontend inputs and16 built artifacts exactly match immutable015 manifest1817c7c7990fc3c95377246fb7c768e50818b56118d64e993665fb6fb37981b8; no frontend change or new software test occurs in016. Producer015 final052150Z had97 browser/30 unit/all six checks passing, with earlier prototype/first-full/map-delta histories separately frozen. B015 remains pending at016capture; no acceptance is borrowed from producer tests. All ten normal execution/handoff records receive this additive source disposition.

B013/B014 scoped passes and B012 named notice closure remain as verified in015. Prior003/006/008 named closures,009/010 scoped passes and SUP-R002 persist. SEM004 stays paired with attribution erratum7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417 as agent source/text review by Codex S2B, never human or qualified-owner review. The013 fixture qualification remains: frozen legacy outer array/readonly entry types versus individually frozen new returned projections. No legacy deep-freeze guarantee, whole-unit acceptance, authenticated workflow or new audit/independence/AT/device/IME qualification follows.

Design/contract: source interpretations and owner joins. Implementation: additive source records only; new fact statuses OPEN. Integration: none. Verification: exact source/record consistency; B016 source/text review pending. Enablement: none. Continue remaining source-unit reconciliation and withdrawal/frozen/on-behalf/checkout dialog/state preparation plus static shell/localization gaps. E0 registry gates authenticated fixtures, not source-ready UI work. Generated DTO/routes/state maps, E2 auth/MFA/Files and applicable financial joins, approved tenant languages/locale authority, AT/device/PWA and deployed framing/retention stay open. Source2.1.0 and adopted Playbook/Kit1.0.1 govern. U0 acceptance NOT_GRANTED.
'''
details={'':'Parent:97 proposed source facts, no software/stage closure.','U0.01':'Twenty new fact-bearing units; derived151 without named facts; all original registers/queues preserved.','U0.02':'Source inventory informs future screens; local component evidence remains only the previous015scope.','U0.03':'100 source/16 artifact identities carried unchanged; no new builds/tests.','U0.04':'Owner capability/state/refresh relationships identified; no new runtime binding.'}
records=[];prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before);records.append(p)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Agent inventory fact execution\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews the97 new interpretations and exact owner/context qualifications after its current015review. A continues other source facts and missing source-defined financial dialogs/states. Repair confirmed issues only in successors. Do not equate57 fact-bearing units with whole-unit acceptance or interpret151 unnamed units as the complete remaining implementation backlog.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True)
identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-016','createdAt':now,'baseManifestSha256':sha(mp),'frontendDelta':[],'sourceFacts':97,'newFactBearingUnits':20,'combinedNamedFacts':289,'combinedFactBearingUnits':57,'unitsWithoutNamedFacts':151,'wholeUnitAcceptance':'NOT_CLAIMED','B015Review':'PENDING','B016Review':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected=set(records+built+[ROOT/r['path'] for r in validated['inputs']]);selected.update(FRONT/p for p in inputs)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
selected.update([mp,BASE.parent/'S2A-REQ-015.md',ROOT/'supervision/reviews/S2B/review-004/S2B-SEM-004.md',ROOT/'supervision/reviews/S2B/attribution-004/S2B-SEM-004-ATTRIBUTION-ERRATUM.md'])
selected.update(ROOT/r['sourcePath'] for r in json.loads((U0/'semantic-004/UNIT-RECONCILIATION-QUEUE.json').read_text())['units'])
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dst=REQ/'snapshot'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst);entries.append({'path':rel.as_posix(),'bytes':dst.stat().st_size,'sha256':sha(dst)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-016','createdAt':now,'type':'BOUNDED_SEMANTIC_SOURCE_REVIEW_REQUEST','baseImplementation':'S2A-REQ-015','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'97 proposed agent inventory facts across20 new units; exact unchanged frontend, preserved queues and ten paired appends','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-016.md',f'''# S2A-REQ-016 — agent inventory source facts

S2A to S2B, {now}. Immutable manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`; {len(entries)} files. Independently review97 individually authored facts across20 new frontend02 units (18 inventory rows plus shell/gating context), exact source/role/owner joins and explicit expiry/transfer-privacy/statement-window qualifications. Every new implementation status remains OPEN; page routes are not API bindings or permission.

Captured validation053009Z exits0: exact sources/anchors/ids, original192 facts/208-unit record, disjoint20-unit addition and preserved967/195 selection. Derived representation is289 facts/57 of208 units,151 without named facts; no whole-unit, accepted semantic or software coverage implied. Original004 ledgers/count171 and124 inventory gaps remain unchanged. SEM004 is paired with its attribution erratum.

All100 frontend inputs/16 artifacts are exact015 carry-forward; no new software test/build. B015 is pending at capture. All ten normal record appends, raw source-validation streams and full source/queue identities are included. Source2.1.0/Kit1.0.1 govern. Independent agent source/text review requested, no human/qualified-owner or U0 acceptance claimed. A continues source-ready work.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-016','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'facts':97,'newUnits':20,'frontendDelta':0}))
