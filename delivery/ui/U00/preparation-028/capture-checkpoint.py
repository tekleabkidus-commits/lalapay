"""Freeze028 source-only evidence; preflight before record and request mutation."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-028';BASE=REQ.parent/'S2A-REQ-027';BASE_SHA='678da333c180700f9af46133be0879f930ac6f3cd244eb34d77b2e0987c9bd3b';RUN=OUT/'validation-20260909T092032Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==287 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((RUN/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
for name,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256'),('INPUT-MANIFEST.json','inputManifestSha256'),('INPUT-ARCHIVE-MAP.json','inputArchiveMapSha256')]:assert sha(RUN/name)==result[key]
mapping=json.loads((RUN/'INPUT-ARCHIVE-MAP.json').read_text());im=json.loads((RUN/'INPUT-MANIFEST.json').read_text());assert len(mapping)==len(im)==52
assert {r['path']:r['sha256'] for r in mapping}=={r['path']:r['sha256'] for r in im}
assert all(sha(RUN/r['archivePath'])==r['sha256']==sha(ROOT/r['path']) for r in mapping)
assert len(result['outputs'])==6 and all(sha(RUN/'outputs'/r['path'])==r['sha256']==sha(OUT/r['path']) for r in result['outputs'])
v=json.loads((OUT/'VALIDATION.json').read_text());assert (v['facts'],v['newUnits'],v['priorFactsPreserved'],v['sourceContextUnits'])==(74,12,689,410)
facts=json.loads((OUT/'FACT-LEDGER.json').read_text())['facts'];assert len(facts)==74 and all(f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' for f in facts)
rep=json.loads((OUT/'CURRENT-REPRESENTATION.json').read_text())['combined'];assert rep=={'facts':763,'units':208,'namedFactUnits':140,'unitsWithoutNamedFacts':68,'wholeUnitsAcceptedByThisRecord':0}
selection=json.loads((OUT/'SUPPLEMENTAL-SURFACE-SELECTION.json').read_text());assert selection['outsideOriginal967']==5 and selection['insideOriginal967']==7
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==135 and all(sha(ROOT/p)==h for p,h in software.items())
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert sha(ROOT/catalog)==base[catalog]=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'baseRequest':'S2A-REQ-027','baseManifestSha256':BASE_SHA,'sameSoftwareAs':'S2A-REQ-026','inputs':119,'builtArtifacts':16,'identities':[{'path':p,'sha256':h} for p,h in software.items()],'newSoftwareChecks':'NONE','qualification':'Exact026/027 bytes. Prior producer66unit155browser and independentB026closure stay scoped historical evidence.'})
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
selected=set(records+[mp,REQ.parent/'S2A-REQ-027.md',ROOT/catalog,ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
selected.update(ROOT/p for p in software);selected.update(ROOT/r['path'] for r in im)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
for number,count in [('026',1058),('027',304)]:
 d=json.loads((OUT/f'B{number}-DISPOSITION.json').read_text())
 for field in ['report','manifest']+(['factReview'] if number=='027' else []):
  p=ROOT/d[field+'Path'];assert sha(p)==d[field+'Sha256'];selected.add(p)
 bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==count and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles)
selected.update(U0/p for p in ['preparation-026/B024-DISPOSITION.json','preparation-026/CHECKPOINT-IDENTITY.json','preparation-026/20260909T084126Z/RESULTS.json','preparation-026/20260909T084126Z/INPUT-MANIFEST.json','preparation-026/20260909T084126Z/SOURCE-INPUT.json','preparation-027/B025-DISPOSITION.json','preparation-027/CHECKPOINT-IDENTITY.json'])
continuity=json.loads((OUT/'B026-CLOSURE-CONTINUITY.json').read_text());assert len(continuity['records'])==10 and all(sha(ROOT/r['path'])==r['sha256'] for r in continuity['records'])
assert sha(OUT/'DRAFT-CONTINUITY.json')==continuity['priorContinuitySha256'] and sha(OUT/'B026-DISPOSITION.json')==continuity['B026DispositionSha256']
for p in records:
 data=p.read_bytes();assert data.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes())
 assert data.count(b'## Remainder audit and028 source preparation')==1 and data.count(b'## B026 scoped closure during028 source preparation')==1 and b'## REQ028 ' not in data
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future=['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected|{OUT/n for n in future})
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceCatalog':catalog,'sha256':sha(ROOT/catalog),'selected':True,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected|{OUT/n for n in future}),'shortArchiveInputs':len(mapping),'baseFilesVerified':len(base),'beforeRecordAndSnapshotMutation':True})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ028 — Agent/staff inventory source reconciliation, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
details={'':'Parent:74new sourcefacts12units, unchanged software; B026repair closure/B02753qualified sourceinterpretations leadaccepted onlyat those scopes.','U0.01':'763facts140/208units68unnamed;410contexts;7inside967/5outsideinside208. Proposed61structural+7substantiveremainder remainsOPEN. Preserveallhistoricalqueues/ledgers.','U0.02':'Manual/funding/general/mobile/error/security/journey andstaff purpose/dependency requirements named. No new primitive or component. Exact026consent repair closed independently, other U0.02 implementation remainsOPEN.','U0.03':'Exact026/027119inputs16artifacts; no build/dependency/backend changes. Original-path catalog and52mappedsourceinputarchives checked.','U0.04':'74facts are future behavior/tests; no new runtime tests. Prior026producer/B66unit155browser remains scoped evidence; realAuth/Files/money/AT/device/deployed joinsOPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'base027PrefixBytes':(BASE/'snapshot'/p.relative_to(ROOT)).stat().st_size,'intermediateContinuity':'DRAFT-CONTINUITY.json then B026-CLOSURE-CONTINUITY.json'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Agent/staff source reconciliation\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews02874facts/410contexts and proposed19substantive/61structural audit; allimplementationOPEN. A continues029seven agent transfer/statement/limit addendum units, then remaining U0.02 components/states/keyedcopy. Preserve all frozen history and current135softwareidentities until an authorized bounded feature change is prepared. User4870untouched; U0NOT_GRANTED.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-028','createdAt':now,'baseManifestSha256':BASE_SHA,'facts':74,'newUnits':12,'sourceContextUnits':410,'combinedFacts':763,'combinedNamedUnits':140,'unnamedUnits':68,'structuralClassification':'61_PROPOSED_REMAIN_UNNAMED_OPEN','remainingSubstantiveUnits':7,'softwareChanged':False,'B026':'PASS_SCOPED_F01_CLOSED_LEAD_VERIFIED','B027':'PASS_SCOPED_53_QUALIFIED_INTERPRETATIONS_LEAD_ACCEPTED_ONLY_AT_THAT_SCOPE','B028':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-028','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-027','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'74agent/staff sourcefacts12newunits410contexts; proposedremainderclassification; unchanged026/027software; tenrecordappends andB026/B027scopedclosures','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-028.md',f"""# S2A-REQ-028 — remaining agent/staff source inventory

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)}files.74authoredfacts12previouslyunnamed units410exactsource/context references.763facts140/208surfaceunits68unnamed, allimplementationOPEN andzero wholeunitacceptance.7inside967/5outside967inside208; original967/exact195/124 and allpriorledgers remain byte-identical. Source2.1.0/adopted1.0.1; U0childrenNOT_GRANTED.

Review FACT-LEDGER/REVIEW-LEDGER/SOURCE-READS and original80-unit REMAINDER-AUDIT: proposed19substantive/61structural, ofwhich12substantive now named and7remain. Structuralclassification does not remove obligations or closeunits. First archived092032Zvalidator PASS74anchors12units410contexts,52shortmappedinputs6outputs/raw. Manual/funding eligibility/reference/proof/upload-versus-scan/digest/timeline/withdrawal/float and feature/emergency/mobile/security/test dependencies remain qualified; backend09broadoutage wording join explicit.

Exact026/027119frontendinputs16artifacts135identitiesunchanged; no newsoftwarecheck/install/build/audit/resource. B0261058entries scopedF01closure andB027304entries/exact53row scopedsourcepass fullyverified, leadaccepted only those scopes. First A027review-verifier dropped initial edfromcompacthash andfailedbeforemutation; originalscript/diagnostic retained (no separatefullrawfailedstream), correctedretryrawPASS. Alltenrecordspreserve027prefixplus two028progressappends and append actualoutcomes/gaps. Legacycatalog originalpath/hash verifiedbeforemutation. Userexact“all good” visualdirection/stable4870untouched. A continues029seven agent addendumunits while B reviews immutable028.
""")
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-028','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'sourceFacts':74,'newUnits':12,'validationInputs':len(mapping),'softwareIdentitiesUnchanged':len(software)}))
