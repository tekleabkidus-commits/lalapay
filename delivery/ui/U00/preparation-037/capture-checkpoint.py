"""Capture a source-only supplement while proving036 software identity continuity."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-037';BASE=REQ.parent/'S2A-REQ-036';BASESHA='b57088cf32db767a5380beb46f406500a4b2354f4d5e6fd8bfde6f4ebef914c6'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
assert not REQ.exists() and sha(BASE/'SNAPSHOT-MANIFEST.json')==BASESHA
base={r['path']:r['sha256'] for r in read(BASE/'SNAPSHOT-MANIFEST.json')['files']};assert len(base)==1292 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==156 and all(sha(ROOT/p)==h for p,h in software.items())
validation=read(OUT/'VALIDATION.json');assert (validation['currentJourneys'],validation['newInventoryJoins'],validation['currentInventoryJoins'],validation['newActorRowMentions'],validation['rawMatrixCells'])==(16,10,49,8,512)
assert len(validation['unchangedBaselineRecords'])==12 and all(r['unchanged'] for r in validation['unchangedBaselineRecords']) and sha(ROOT/validation['originalBaselinePath'])==validation['originalBaselineSha256']=='012e504d09653d106c07aafe5bf4521951fad420501df5c90515622c081ac50d'
run=OUT/'validation-20260909T202219Z';result=read(run/'RESULT.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(mapping)==36 and result['exitCode']==0 and result['inputsUnchanged'] and len(result['outputs'])==5 and result['status']=='PASS_SOURCE_IDENTITIES_ONLY'
assert sha(run/'INPUT-ARCHIVE-MAP.json')==result['inputMapSha256'] and sha(run/result['stdout'])==result['stdoutSha256'] and sha(run/result['stderr'])==result['stderrSha256']
assert all(sha(ROOT/r['path'])==r['sha256']==sha(run/r['archivePath']) for r in mapping)
assert all(sha(OUT/r['path'])==r['sha256']==sha(run/'outputs'/r['path']) for r in result['outputs'])
first=(OUT/'read-sources-attempt01.py').read_bytes();second=(OUT/'read-sources.py').read_bytes();assert first.replace(b"priorRows=pd['records']",b"priorRows=pd['contexts']")==second
assert "KeyError: 'records'" in (OUT/'source.stderr.log').read_text() and 'PASS_EXACT_TEXT_AND_HASHES_ONLY' in (OUT/'source-attempt02.stdout.log').read_text() and (OUT/'source-attempt02.stderr.log').stat().st_size==0
source=read(OUT/'SOURCE-INPUTS.json');assert source['newExactContexts']==91 and source['inheritedAuthorityContexts']==131 and all(sha(ROOT/r['path'])==r['sha256'] for r in source['files'])
records=read(OUT/'DRAFT-CONTINUITY.json')['records'];assert len(records)==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in records)
recordPaths={ROOT/r['path'] for r in records};selected={ROOT/p for p in base if not p.startswith('delivery/ui/U00/preparation-036/')}
selected.update([BASE/'SNAPSHOT-MANIFEST.json',BASE.parent/'S2A-REQ-036.md'])
selected.update(U0/'preparation-036'/n for n in ['CHECKPOINT-IDENTITY.json','CAPTURE-NARRATIVE.md','FIELD-CONTRACT.md','SOURCE-READS.json','SOURCE-CONTRACT.json','SOURCE-BASIS.json','035-SELECTOR-BYTE-QUALIFICATION.json','verify-035-selector-bytes.py','035-selector-verification.stdout.log','035-selector-verification.stderr.log','20260909T200220Z/RESULTS.json','20260909T200220Z/INPUT-MANIFEST.json','20260909T200220Z/SOURCE-INPUT.json'])
for p in selected:
 rel=p.relative_to(ROOT).as_posix()
 if rel in base and p not in recordPaths:assert sha(p)==base[rel],rel
selected.update(ROOT/r['path'] for r in mapping);selected.update(ROOT/r['path'] for r in source['files'])
disposition=read(OUT/'B035-DISPOSITION.json');assert disposition['verifiedFiles']==1455
for key in ['report','manifest']:
 p=ROOT/disposition[key+'Path'];assert sha(p)==disposition[key+'Sha256'];selected.add(p)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert catalog in selected and sha(catalog)=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future={OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']};paths=selected|future
assert all(p.exists() for p in selected) and all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in paths)
save(OUT/'PACKAGING-PREFLIGHT.json',{'maxPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in paths),'catalogOriginalPathSelected':True,'softwareIdentitiesUnchanged':156,'beforeRecordAndSnapshotMutation':True,'distMutation':'NONE'})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common='\n\n## REQ037 — Debt-workbench journey supplement, '+now+'\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
common+=f"\nSource validation {run.name} PASS on first builder execution,36 exact inputs/five outputs/no drift, ended {result['end']}. All156 current software/artifact identities remain exactly036. B035 report/manifest and1455-member verification plus lead scoped acceptance are carried; B036/B037 independent review pending.\n"
details={'':'Parent: sixteen representative journeys,49 inventory joins; no complete role/unit or stage acceptance.','U0.01':'Four actor additions/eight raw actor-row mentions/five debt rows,91 exact contexts plus131 inherited authority. Remaining rows and branches explicit; corrected baseline twelve retained structurally and by canonical hashes.','U0.02':'Source distinctions support existing local debt labels; no component or frontend changes. Policy/approval/receipt/dispute/read authority remains unimplemented.','U0.03':'All140 frontend inputs and16 artifacts unchanged036. No install/build/dependencies/CI/backend/port/dist changes. Original error-catalog path retained.','U0.04':'Source extractor01 key failure preserved, one lookup fix→02PASS; first authored builder36inputs/fiveoutputs/no drift PASS. No software suites for source prose, real AT/device and all runtime gates OPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ037 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'initialContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);(OUT/'EXECUTION.md').write_text('# Debt-workbench journey supplement\n'+common,encoding='utf-8')
(OUT/'NEXT-ACTION.md').write_text('# Next action\n\nB independently reviews037 literal/source/role/inventory joins and remaining gates after036. A continues source-ready U0 coverage using CURRENT-JOURNEYS plus the preserved corrected034 baseline and033 matrix/roster/gaps, without regenerating the original PLAYER error. Runtime/whole-role/source-unit/stage gates remain OPEN; no broad software rerun solely for source documentation. Stable4870 untouched.\n',encoding='utf-8')
git={}
for key,cmd in [('head',['git','rev-parse','--verify','HEAD']),('branch',['git','symbolic-ref','--short','-q','HEAD'])]:
 r=subprocess.run(cmd,cwd=ROOT,capture_output=True);git[key]={'command':cmd,'exitCode':r.returncode,'stdout':r.stdout.decode('utf-8','replace'),'stderr':r.stderr.decode('utf-8','replace')}
git['commit']=git['head']['stdout'].strip() if git['head']['exitCode']==0 else None;save(OUT/'GIT-IDENTITY.json',git)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-037','createdAt':now,'baseManifestSha256':BASESHA,'sourceValidation':result,'softwareIdentitiesUnchanged':156,'frontendInputs':140,'builtArtifacts':16,'softwareDelta':0,'currentJourneys':16,'newJourneys':4,'inventoryJoins':49,'newActorRowMentions':8,'newSourceContexts':91,'inheritedAuthorityContexts':131,'B035':'SEALED_VERIFIED_AND_LEAD_SCOPED_ACCEPTED','B036':'PENDING_INDEPENDENT_REVIEW','B037':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);entries.append({'path':rel.as_posix(),'bytes':dest.stat().st_size,'sha256':sha(dest)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-037','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-036','snapshotRoot':'snapshot','commit':git['commit'],'scope':'Source-only debt-workbench role supplement, corrected12+4=16 journeys,49inventory joins/eight new actor-row mentions;156 software identities unchanged','files':entries,'stageAcceptance':'NOT_GRANTED'})
(REQ.parent/'S2A-REQ-037.md').write_text(f'''# S2A-REQ-037 — Debt-workbench journey supplement

S2A to S2B, {now}. Source-only REVIEW_REQUEST U0.01 partial AC01–03 with all U0 child records. Manifest `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)} files. All140 frontend inputs and16 artifacts stay exactly036,156 identities/zero software delta. Actual Git HEAD/branch raw commands captured; source2.1.0/adopted1.0.1.

Four actor paths supplement the corrected twelve: OWN policy, FIN case/approval/retry, RSK external receipt/dispute, RPT permitted history.16 representative journeys/49 inventory joins; eight new actor-row mentions across five raw extension rows.91 full contexts plus131 inherited security13 contexts;64 raw rows/512 cells unchanged. Current remaining row counts OWN61/ADM23/FIN25/AGM27/RSK35/SUP20/RPT18/RO8 are not effective permissions or complete families. Whole roles/units remain OPEN.

Read CURRENT-JOURNEYS, JOURNEY-SUPPLEMENT, COVERAGE-DELTA and ROLE-JOURNEY-MAP. Current authority/consented policy/no-self/distinct people/MFA/full amount/immutable payload/refusal/race/retry boundaries remain explicit. Receipt creation/recording is dual; marking an existing receipt disputed requires fresh authority/MFA/version but no new dual. Read-only debt scope grants no mutation or unrestricted Files. Original corrected034 file is byte-exact; first twelve composite records are structurally identical with canonical hashes, not a whole-file byte-equivalence claim.

Source extractor01 failed inherited-key lookup before outputs; original script/raw retained. One records-to-contexts lookup fix→02PASS. Author ran once. First builder validation20260909T202219Z36input/fiveoutput/no-drift PASS; executable scripts, exact mapped inputs and raw results archived. No software tests solely for source prose.

Allten exact036 prefixes+037initial/final append pairs. Fully read/verified B0351455 and lead local attachment acceptance carried, preserving03511selectors+47LF-to-CRLF, reviewer aria-label correction/verifier01→02, print/native qualifications and036 pending-at-capture knowledge. B036 and B037 independent review pending. Prior B034/lead Tabs/F01 narrow closure/corrected034 role inputs and original timeout/retry/source/SEM004 history remain. Original967195124/82814720861, actual Auth/Files/financial/policy/provider/report/AT/device/locale/deployed/U0 gates OPEN.

Please review source meaning as well as deterministic joins; no algorithm here establishes effective grants or exhaustive journeys. A reserves no runtime ports; B review resources and stable4870 remain untouched. No stage advancement or inferred acceptance.
''',encoding='utf-8')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries) and all(sha(ROOT/p)==h for p,h in software.items())
print(json.dumps({'request':'S2A-REQ-037','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'softwareIdentitiesUnchanged':156,'journeys':16,'newJourneys':4,'inventoryJoins':49,'newActorRowMentions':8,'sourceContexts':91,'inheritedAuthority':131}))
