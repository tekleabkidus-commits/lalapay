"""Freeze029 source-only evidence; preflight before record and request mutation."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-029';BASE=REQ.parent/'S2A-REQ-028';BASE_SHA='aefc5db876f1e4bab7ad9d5cd9294ef51dc417f00cb336b5f9de7be13622f184';RUN=OUT/'validation-20260909T093004Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==336 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((RUN/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
for name,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256'),('INPUT-MANIFEST.json','inputManifestSha256'),('INPUT-ARCHIVE-MAP.json','inputArchiveMapSha256')]:assert sha(RUN/name)==result[key]
mapping=json.loads((RUN/'INPUT-ARCHIVE-MAP.json').read_text());im=json.loads((RUN/'INPUT-MANIFEST.json').read_text());assert len(mapping)==len(im)==48
assert {r['path']:r['sha256'] for r in mapping}=={r['path']:r['sha256'] for r in im}
assert all(sha(RUN/r['archivePath'])==r['sha256']==sha(ROOT/r['path']) for r in mapping)
assert len(result['outputs'])==6 and all(sha(RUN/'outputs'/r['path'])==r['sha256']==sha(OUT/r['path']) for r in result['outputs'])
v=json.loads((OUT/'VALIDATION.json').read_text());assert (v['facts'],v['newUnits'],v['priorFactsPreserved'],v['sourceContextUnits'])==(65,7,763,276)
facts=json.loads((OUT/'FACT-LEDGER.json').read_text())['facts'];assert len(facts)==65 and all(f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' for f in facts)
rep=json.loads((OUT/'CURRENT-REPRESENTATION.json').read_text())['combined'];assert rep=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
selection=json.loads((OUT/'SUPPLEMENTAL-SURFACE-SELECTION.json').read_text());assert selection['outsideOriginal967']==7 and selection['insideOriginal967']==0
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==135 and all(sha(ROOT/p)==h for p,h in software.items())
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert sha(ROOT/catalog)==base[catalog]=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'baseRequest':'S2A-REQ-028','baseManifestSha256':BASE_SHA,'sameSoftwareAs':'S2A-REQ-026','inputs':119,'builtArtifacts':16,'identities':[{'path':p,'sha256':h} for p,h in software.items()],'newSoftwareChecks':'NONE','qualification':'Exact026/027 bytes. Prior producer66unit155browser and independentB026closure stay scoped historical evidence.'})
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
selected=set(records+[mp,REQ.parent/'S2A-REQ-028.md',ROOT/catalog,ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
selected.update(ROOT/p for p in software);selected.update(ROOT/r['path'] for r in im)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
for number,count in [('026',1058),('027',304)]:
 d=json.loads((U0/'preparation-028'/f'B{number}-DISPOSITION.json').read_text())
 for field in ['report','manifest']+(['factReview'] if number=='027' else []):
  p=ROOT/d[field+'Path'];assert sha(p)==d[field+'Sha256'];selected.add(p)
 bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==count and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles)
selected.update(U0/p for p in ['preparation-026/B024-DISPOSITION.json','preparation-026/CHECKPOINT-IDENTITY.json','preparation-026/20260909T084126Z/RESULTS.json','preparation-026/20260909T084126Z/INPUT-MANIFEST.json','preparation-026/20260909T084126Z/SOURCE-INPUT.json','preparation-027/B025-DISPOSITION.json','preparation-027/CHECKPOINT-IDENTITY.json'])
for p in records:
 data=p.read_bytes();assert data==(BASE/'snapshot'/p.relative_to(ROOT)).read_bytes() and b'## REQ029 ' not in data
selected.update(U0/'preparation-028'/n for n in ['B026-DISPOSITION.json','B027-DISPOSITION.json','B027-VERIFICATION-ATTEMPTS.json','verify-b027-first-attempt.py','b027-verification-retry.stdout.log','b027-verification-retry.stderr.log'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
future=['PACKAGING-PREFLIGHT.json','RECORD-PREFIXES.json','EXECUTION.md','NEXT-ACTION.md','GIT-IDENTITY.json','CHECKPOINT-IDENTITY.json']
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected|{OUT/n for n in future})
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceCatalog':catalog,'sha256':sha(ROOT/catalog),'selected':True,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected|{OUT/n for n in future}),'shortArchiveInputs':len(mapping),'baseFilesVerified':len(base),'beforeRecordAndSnapshotMutation':True})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ029 — Agent addendum inventory source reconciliation, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
details={'':'Parent:65newfacts7agentaddendumunits, no softwarechange; B028reviewpending and029proposed.','U0.01':'828facts147/208units61unnamed structuralentries retained/open;276contexts,7outside967inside208. Allpriorqueues/ledgers immutable; no wholeunitacceptance.','U0.02':'Transfer/limits/statement requirements named with privacy/preview/agentstatement binding gaps; next remaining U0.02components/states/keyedcopy. No component changed here.','U0.03':'Exact026-028119inputs16artifacts; no build/dependency/backendchange. Originalcatalog and shortmappedsourcearchives verified.','U0.04':'65future required source scenarios, no newsoftwaretests. Prior02666unit155browser remains scoped historical evidence. Auth/Files/financial/AT/device/deployed gapsOPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p),'base028PrefixBytes':(BASE/'snapshot'/p.relative_to(ROOT)).stat().st_size,'intermediateContinuity':'NONE; exact028record prefix'}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Agent addendum source reconciliation\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews02965facts/276contexts separately after028; allimplementationOPEN. A continues source-defined U0.02 components/dialogs/states/keyedcopy with exact bounded runtime evidence. Keep61structural identities/open gaps and allfrozenhistory. User4870untouched; U0NOT_GRANTED.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-029','createdAt':now,'baseManifestSha256':BASE_SHA,'facts':65,'newUnits':7,'sourceContextUnits':276,'combinedFacts':828,'combinedNamedUnits':147,'unnamedUnits':61,'structuralClassification':'61_PROPOSED_REMAIN_UNNAMED_OPEN','remainingSubstantiveUnits':0,'softwareChanged':False,'B026':'PASS_SCOPED_F01_CLOSED_LEAD_VERIFIED','B027':'PASS_SCOPED_53_QUALIFIED_INTERPRETATIONS_LEAD_ACCEPTED_ONLY_AT_THAT_SCOPE','B028':'PENDING_AT_CAPTURE','B029':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-029','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-028','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'65agent addendum sourcefacts7newunits276contexts;61structuralidentitiesretained; unchanged026-028software; tenrecordappends andB028pending','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-029.md',f"""# S2A-REQ-029 — seven agent addendum source units

S2A to S2B, {now}. Manifest SHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`, {len(entries)}files.65facts7previouslyunnamedfrontend02units276contexts. Proposed828facts147/208units61structural/source-metadata entries remainunnamed/open; no implementation orwholeunitacceptance. All7outside967inside208; actualallocations/original967/exact195/124 andallpriorledgers unchanged. Source2.1.0/adopted1.0.1/U0NOT_GRANTED.

Review FACT-LEDGER/REVIEW-LEDGER/SOURCE-READS and first093004Zarchivedvalidator:65anchors7disjointunits276contexts,{len(mapping)}shortmappedinputs6outputs/raw. Transferprivacy/preview/intent/retry/receipt/correction/limits and immutable statement/zero/null requirements are qualified. Api02providerlineage semantics do not bindagentportal; own-accountroute/DTO/permission/basis remainsOPEN. Same135software026-028/no newsoftwarechecks or resources. Originalcatalog/pathpreflight/noHEAD retained.

B02874facts/proposed19substantive61structural audit remainspending; new02965facts separate. ReverifiedB0261058closure/B027304sourcepass/leadscopedacceptance andexact028recordprefixes. Alltenappendedactualsource/review/gaps. Source-read nonexistentdomains32 andemptyoutofrangeapi02helperqualified, correctedfullrelevantread; unarchivedanchorpreflightnotreplayableevidence. Userexact“all good”/stable4870untouched. AcontinuesremainingU0.02components/states/keyedcopy whileBreviewsimmutable028/029.
""")
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-029','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'sourceFacts':65,'newUnits':7,'validationInputs':len(mapping),'softwareIdentitiesUnchanged':len(software)}))
