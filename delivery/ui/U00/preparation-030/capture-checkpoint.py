"""Freeze shared review-copy repair only after canonical checks and bounded path preflight."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;FRONT=ROOT/'frontend';U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-030';BASE=REQ.parent/'S2A-REQ-029';BASE_SHA='93096c021136495d3ed2054a2cff1f65f9d6fd7bba27e3312184e358b1c9688a';FINAL=OUT/'20260909T094327Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==326 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((FINAL/'RESULTS.json').read_text());assert result['status']=='PASS_SCOPED' and result['changedInputs']==[] and len(result['commands'])==6
assert all(c['exitCode']==0 and sha(FINAL/c['stdout'])==c['stdoutSha256'] and sha(FINAL/c['stderr'])==c['stderrSha256'] for c in result['commands'])
assert '163 passed' in (FINAL/'06-stdout.log').read_text() and '66 passed' in (FINAL/'03-stdout.log').read_text()
inputs=json.loads((FINAL/'INPUT-MANIFEST.json').read_text());assert len(inputs)==121 and all(sha(FRONT/p)==h for p,h in inputs.items()) and sha(FINAL/'INPUT-MANIFEST.json')==result['inputManifestSha256']
delta=[{'path':'frontend/'+p,'beforeSha256':base.get('frontend/'+p),'afterSha256':h} for p,h in inputs.items() if base.get('frontend/'+p)!=h];assert len(delta)==4 and sum(r['beforeSha256'] is None for r in delta)==2
work=FRONT/'.verification/preparation-030-20260909T094327Z/frontend'
for rel,h in inputs.items():
 assert sha(work/rel)==h;p=FINAL/'inputs/frontend'/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(work/rel,p)
history=[]
for name,failed in [('baseline-20260909T093711Z',True),('fixed-20260909T093906Z',True),('fixed-20260909T094147Z',False)]:
 run=OUT/name;r=json.loads((run/'RESULTS.json').read_text());assert not r['changedInputs'] and sha(run/'INPUT-MANIFEST.json')==r['inputManifestSha256'];ri=json.loads((run/'INPUT-MANIFEST.json').read_text());assert len(ri)==121 and all(sha(run/'inputs/frontend'/p)==h for p,h in ri.items())
 for i,c in enumerate(r['commands'],1):assert sha(run/f'{i:02d}-stdout.log')==c['stdoutSha256'] and sha(run/f'{i:02d}-stderr.log')==c['stderrSha256']
 stats=json.loads((run/'repair-results.json').read_text())['stats'];assert stats['unexpected']==(8 if failed else 0) and stats['expected']==(0 if failed else 8) and stats['skipped']==0
 sourceInput=json.loads((run/'SOURCE-INPUT.json').read_text());assert sha(run/sourceInput['archivePath'])==sourceInput['sha256'];assert [c['exitCode'] for c in r['commands']]==([0,0,1] if failed else [0,0,0])
 history.append({'run':name,'exits':[c['exitCode'] for c in r['commands']],'stats':stats,'qualification':'Firstfixed loaded unchanged live sharedpackage and did not exercise draft' if name=='fixed-20260909T093906Z' else 'Baseline live package matched originalbaseline; not hermetic' if failed else 'Correct local sharedpackage resolution/hash asserted'})
run=OUT/'fixed-20260909T094147Z';resolution=json.loads((run/'PACKAGE-RESOLUTION.json').read_text());assert sha(run/'RUNNER.py')==resolution['runnerSha256'] and resolution['localSharedSourceSha256']==inputs['packages/design-system/src/primitives.tsx'] and '/consent-repair-030-fixed-' in resolution['resolved']
integration=json.loads((OUT/'INTEGRATION.json').read_text());assert len(integration['files'])==4 and all(sha(ROOT/r['path'])==r['afterSha256'] for r in integration['files'])
source=json.loads((OUT/'SOURCE-CONTRACT.json').read_text());reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];basis=json.loads((OUT/'SOURCE-BASIS.json').read_text());assert len(reads)==6 and len(source['unitAspects'])==6
assert all(sha(ROOT/r['path'])==r['sha256'] for r in basis['sourceRegisters']) and all(sha(ROOT/r['path'])==r['fileSha256'] for r in reads)
catalog=ROOT/'implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';sourceInput=json.loads((FINAL/'SOURCE-INPUT.json').read_text());assert ROOT/sourceInput['path']==catalog and sha(catalog)==sourceInput['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
continuity=json.loads((OUT/'DRAFT-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
selected=set(records+[catalog,mp,BASE.parent/'S2A-REQ-029.md',ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md',U0/'U0.02/DESIGN-SYSTEM.md'])
selected.update([U0/'U0.01/source-coverage.csv',U0/'U0.01/inventory-agent-backoffice.json',U0/'U0.01/inventory-admin-checkout.json',ROOT/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md'])
selected.update(FRONT/p for p in inputs);selected.update(ROOT/r['path'] for r in basis['sourceRegisters']);selected.update(ROOT/r['path'] for r in reads)
selected.update(ROOT/p for p in base if (p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv'))) or (p.startswith('delivery/ui/U00/') and p.endswith(('FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json','REMAINDER-AUDIT.json','REVIEW-LEDGER.md'))))
dispositions=[]
for number in ['028']+(['029'] if (OUT/'B029-DISPOSITION.json').exists() else []):
 d=json.loads((OUT/f'B{number}-DISPOSITION.json').read_text())
 for key in ['report','manifest','factReview']:
  p=ROOT/d[key+'Path'];assert sha(p)==d[key+'Sha256'];selected.add(p)
 bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==d['verifiedFiles'] and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles);dispositions.append(d)
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
builtSources=[(FRONT/'apps'/app/'dist'/p.relative_to(FINAL/'built'/app/'dist'),p) for app in ['agent-portal','backoffice','saas-admin','iframe-checkout'] for p in (FINAL/'built'/app/'dist').rglob('*') if p.is_file()];assert len(builtSources)==16
future=[OUT/n for n in ['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']]
preflight=selected|set(future)|{p for p,_ in builtSources};assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in preflight)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceFixture':sourceInput,'selectedAtDeclaredPath':True,'frontendInputs':121,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in preflight),'beforeDistRecordSnapshotMutation':True})
backup=FRONT/'.verification/preparation-030-previous-live-dist';assert not backup.exists();built=[];artifactRows=[]
for app in ['agent-portal','backoffice','saas-admin','iframe-checkout']:
 src=FINAL/'built'/app/'dist';live=FRONT/'apps'/app/'dist';dst=backup/app/'dist';assert live.resolve().is_relative_to((FRONT/'apps'/app).resolve()) and dst.resolve().is_relative_to((FRONT/'.verification').resolve()) and not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
 if live.exists():shutil.move(str(live),str(dst))
 shutil.copytree(src,live)
 for p in src.rglob('*'):
  if p.is_file():
   target=live/p.relative_to(src);assert sha(target)==sha(p);built.append(target);rel=target.relative_to(ROOT).as_posix();artifactRows.append({'path':rel,'sha256':sha(target),'sameAs029':base.get(rel)==sha(target)})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ030 — shared dialog review-copy repair, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
for d in dispositions:common+=f"\nVerified scoped review {d['reportPath']} SHA256 {d['reportSha256']}; manifest {d['manifestSha256']}, {d['verifiedFiles']} entries. {d['disposition']}. All implementation/whole-unit/U0 gates remain OPEN.\n"
details={'':'Parent: sharedownedreviewlabels/tier repair,121inputs4deltas16artifacts,66unit163browserPASS; independent030reviewpending.','U0.01':'828facts147/20861structural entries retainidentity/unnamed/open; six bounded source units, no newsemanticfacts. B02874interpretations/classification scopedPASS;029separate perlatestdisposition.','U0.02':'Sharedtitle/audit/button/tier/guidance reset checkbox byresolvedvalue, Cancel focus and parentdraft preservation; caller domain/editedconsequence identity remains required. Same21interactiveprimitives.','U0.03':'121inputs4delta/2new16builtartifacts. Firstfixed wrongsharedpackage resolution qualified; correctedlocaljunctionhashverified. No dependency/backend/rootCI change; legacycatalog selected.','U0.04':'8baseline truefirstchangefails;8firstfixedfailures didnotexercise patchedpackage; corrected8PASS16freshresets16equal6outsidepreservations. Full66unit163browserPASS. Auth/Files/financial/AT/device/locale/deployed gapsOPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ030 ' not in before;prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'intermediateContinuity':'DRAFT-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Shared dialog review-copy repair\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB independently reviews immutable030sharedlabel/tier repair, preserving026scopedclosure and allfailedloader/baselinehistory. A continues source-defined U0.02component/dialog/state/keyedcopy work and complete field/permission/binding inventory while actualAuth/Files/runtime/AT/device/deployedgates remainOPEN. Preserve allfrozen029/030bytes and user4870. NoU0advancement.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-030','createdAt':now,'baseManifestSha256':BASE_SHA,'frontendDelta':delta,'builtArtifacts':artifactRows,'targetedHistory':history,'sharedRepair':'A_CONFIRMED_REPAIRED_PENDING_B030','B028':'PASS_SCOPED_74_INTERPRETATIONS_AND_REMAINDER_CLASSIFICATION','B029':'PASS_SCOPED_SEPARATELY_RECORDED' if len(dispositions)>1 else 'PENDING_AT_CAPTURE','B030':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(built);selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-030','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-029','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'Shared dialog-owned label/tier consent reset;8regressions66unit163browser;6sourceunits; preserved loader/baseline failures andtenrecords','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-030.md',f'''# S2A-REQ-030 — shared dialog-owned review copy

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files.121frontendinputs4deltas2modified2new16artifacts. Sharedtitle/audit/cancel/confirm/severe-tier/severekeyboard text joins callerreviewidentity; changed/defaultcopy clearscheckbox/Cancel focus, equal/unusedcopy and parentdrafts retained. Domain/editedconsequence identity stays caller-owned. No financialpermission/policy/API/layout/dependency/newprimitive.

Baseline093711Z8true firstchangefailures; firstfixed093906Z8failures loaded liveoriginalpackage anddidnotexercise patchedsharedfile. Originalrunner/inputs/raw/traces andresolutiondiagnostic preserved. Corrected094147Zlocalsharedjunction/assertedhash8PASS,16freshresets16equal6outsidepreservations; actualcustomdeposit/typedblockcallers included. Fourfilesintegratedexact excepttest4999→4320. Canonical094327Zall6checks66unit163browserPASS/noinputdrift. Legacycatalogexactoriginalpath andallinputs/builds included. No freshinstall/audit/actualAT/financialintegrationclaim.

Sixboundedsourceunits/no newsemanticfacts;828facts147/20861structural remainunnamed/open; original967/exact195/124/allhistory unchanged. B028364-file74fact/classificationpass verified; later029dispositionifpresent in CHECKPOINT-IDENTITY and appendedrecords. Allten preserve029prefix+030progress andappendactualchecks/failures/reviews/gaps. Userexact“all good” visualdirection/4870untouched. Independent030reviewpending/U0andchildrenNOT_GRANTED; AcontinuesremainingU0.02source-readywork.
''')
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-030','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'frontendInputs':len(inputs),'frontendDelta':len(delta),'builtArtifacts':len(built),'unchangedArtifacts':sum(r['sameAs029'] for r in artifactRows)}))
