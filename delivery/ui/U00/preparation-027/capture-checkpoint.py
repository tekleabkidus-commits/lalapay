"""Freeze Checkout source reconciliation with exact unchanged024 software and ten prefixes."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;U0=OUT.parent
REQ=ROOT/'supervision/requests/S2A/S2A-REQ-027';BASE=REQ.parent/'S2A-REQ-026';BASE_SHA='a67b8056ca7581e0fd714c81526fc2ed31d1aa4f15403d5b9ce215ef733c566b';RUN=OUT/'validation-20260909T085613Z'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def write(p,v):p.write_text(v,encoding='utf-8')
assert not REQ.exists();mp=BASE/'SNAPSHOT-MANIFEST.json';assert sha(mp)==BASE_SHA
base={r['path']:r['sha256'] for r in json.loads(mp.read_text())['files']};assert len(base)==755 and all(sha(BASE/'snapshot'/p)==h for p,h in base.items())
result=json.loads((RUN/'RESULT.json').read_text());assert result['exitCode']==0 and result['scriptUnchanged']
assert sha(RUN/'stdout.log')==result['stdoutSha256'] and sha(RUN/'stderr.log')==result['stderrSha256'] and sha(RUN/'INPUT-MANIFEST.json')==result['inputManifestSha256'] and sha(RUN/'INPUT-ARCHIVE-MAP.json')==result['inputArchiveMapSha256']
mapping=json.loads((RUN/'INPUT-ARCHIVE-MAP.json').read_text());im=json.loads((RUN/'INPUT-MANIFEST.json').read_text());assert {r['path']:r['sha256'] for r in mapping}=={r['path']:r['sha256'] for r in im}
assert all(sha(RUN/r['archivePath'])==r['sha256']==sha(ROOT/r['path']) for r in mapping)
assert len(result['outputs'])==6 and all(sha(RUN/'outputs'/r['path'])==r['sha256']==sha(OUT/r['path']) for r in result['outputs'])
v=json.loads((OUT/'VALIDATION.json').read_text());assert v['facts']==53 and v['newUnits']==15 and v['priorFactsPreserved']==636 and v['sourceContextUnits']==168
facts=json.loads((OUT/'FACT-LEDGER.json').read_text())['facts'];assert len(facts)==53 and all(f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' for f in facts)
reads=json.loads((OUT/'SOURCE-READS.json').read_text())['records'];assert len(reads)==168
software={p:h for p,h in base.items() if p.startswith('frontend/')};assert len(software)==135
assert all(sha(ROOT/p)==h for p,h in software.items())
catalog='implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md';assert sha(ROOT/catalog)==base[catalog]=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557'
save(OUT/'FRONTEND-CARRY-FORWARD.json',{'baseRequest':'S2A-REQ-026','baseManifestSha256':BASE_SHA,'inputs':119,'builtArtifacts':16,'identities':[{'path':p,'sha256':h} for p,h in software.items()],'newSoftwareChecks':'NONE','qualification':'Exact026 bytes; producer66unit155browser is prior evidence. B024 title-consent finding repaired locally pending independentB026closure.'})
records=[p for scope in ['', 'U0.01','U0.02','U0.03','U0.04'] for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']]
selected=set(records+[mp,BASE.parent/'S2A-REQ-026.md',ROOT/catalog,ROOT/'supervision/previews/ui-review-020/USER-FEEDBACK.md'])
selected.update(ROOT/p for p in software);selected.update(ROOT/r['path'] for r in im)
selected.update(ROOT/p for p in base if p.startswith('supervision/reviews/S2B/') and (p.endswith('.md') or p.endswith('REPORT-MANIFEST.json') or p.endswith('FACT-REVIEW.csv')))
d=json.loads((OUT/'B025-DISPOSITION.json').read_text());assert sha(ROOT/d['reportPath'])==d['reportSha256'] and sha(ROOT/d['manifestPath'])==d['manifestSha256'] and sha(ROOT/d['factReviewPath'])==d['factReviewSha256']
bfiles=json.loads((ROOT/d['manifestPath']).read_text())['files'];assert len(bfiles)==302 and all(sha(ROOT/'supervision/reviews/S2B'/r['path'])==r['sha256'] for r in bfiles)
selected.update([ROOT/d['reportPath'],ROOT/d['manifestPath'],ROOT/d['factReviewPath'],U0/'preparation-026/B024-DISPOSITION.json',U0/'preparation-026/CHECKPOINT-IDENTITY.json',U0/'preparation-026/20260909T084126Z/RESULTS.json',U0/'preparation-026/20260909T084126Z/INPUT-MANIFEST.json',U0/'preparation-026/20260909T084126Z/SOURCE-INPUT.json'])
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
save(OUT/'PACKAGING-PREFLIGHT.json',{'sourceCatalog':catalog,'sha256':sha(ROOT/catalog),'selected':True,'maxSelectedPathCharacters':max(len(str(REQ/'snapshot'/p.relative_to(ROOT))) for p in selected),'shortArchiveInputs':len(mapping),'beforeRecordAndSnapshotMutation':True})
now=datetime.datetime.now(datetime.timezone.utc).isoformat();common=f'\n\n## REQ027 — Checkout inventory source reconciliation, {now}\n\n'+(OUT/'CAPTURE-NARRATIVE.md').read_text(encoding='utf-8')
details={'':'Parent:53new checkout source facts15units, no software change; B02594interpretations scopedPASS/leadqualifiedacceptance andB026repair retestpending.','U0.01':'689facts128/208units80withoutnamedfacts;168sourcecontexts. Preserve636/113/95 andallhistory/original967/195/124; allimplementationOPEN.','U0.02':'Remaining checkout screen/copy/journey requirements named; no new primitive or component.026current-copy consent repair awaitingBclosure.','U0.03':'Exact026119inputs16artifacts; no build/dependency/backend change. Original-path catalog and mappedsourceinput archives checked.','U0.04':'53facts are future required behavior/tests only; no new runtime tests.02666unit155browser priorproducer evidence, real session/Files/money/AT/deployed joinsOPEN.'};prefixes={}
for scope,detail in details.items():
 for p in [U0/scope/'EXECUTION.md',ROOT/'claude-codex-stage-kit-1.0.1/ui/U00'/scope/'SESSION-HANDOFF.md']:
  before=p.read_bytes();assert before.startswith((BASE/'snapshot'/p.relative_to(ROOT)).read_bytes()) and b'## REQ027 ' not in before
  prefixes[p.relative_to(ROOT).as_posix()]={'beforeBytes':len(before),'beforeSha256':sha(p)}
  with p.open('a',encoding='utf-8') as f:f.write(common+'\nChild-specific disposition: '+detail+'\n')
  assert p.read_bytes().startswith(before)
save(OUT/'RECORD-PREFIXES.json',prefixes);write(OUT/'EXECUTION.md','# Checkout source reconciliation\n'+common)
write(OUT/'NEXT-ACTION.md','# Next action\n\nB reviews02753checkout sourcefacts/168contexts independently and retests026separately. A next reconciles remaining structural versus nonstructural source units, retaining owner-contract/implementation gaps and allimmutable024-027history. Keep4870viewer andcurrentvisualdirection; noU0advancement.\n')
git=subprocess.run(['git','rev-parse','--verify','HEAD'],cwd=ROOT,capture_output=True);identity={'command':['git','rev-parse','--verify','HEAD'],'exitCode':git.returncode,'stdout':git.stdout.decode('utf-8','replace'),'stderr':git.stderr.decode('utf-8','replace'),'commit':None if git.returncode else git.stdout.decode().strip()};save(OUT/'GIT-IDENTITY.json',identity)
save(OUT/'CHECKPOINT-IDENTITY.json',{'request':'S2A-REQ-027','createdAt':now,'baseManifestSha256':BASE_SHA,'facts':53,'newUnits':15,'sourceContextUnits':168,'combinedFacts':689,'combinedNamedUnits':128,'unnamedUnits':80,'softwareChanged':False,'B025':'PASS_SCOPED_94_QUALIFIED_INTERPRETATIONS_LEAD_ACCEPTED_ONLY_AT_THAT_SCOPE','B026':'REPAIR_RETEST_PENDING','B027':'PENDING','stageAcceptance':'NOT_GRANTED'})
selected.update(p for p in OUT.rglob('*') if p.is_file() and '__pycache__' not in p.parts);assert all(len(str(REQ/'snapshot'/p.relative_to(ROOT)))<260 for p in selected)
REQ.mkdir(parents=True,exist_ok=False);entries=[]
for p in sorted(selected):
 rel=p.relative_to(ROOT);target=REQ/'snapshot'/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target);entries.append({'path':rel.as_posix(),'bytes':target.stat().st_size,'sha256':sha(target)})
save(REQ/'SNAPSHOT-MANIFEST.json',{'requestId':'S2A-REQ-027','createdAt':now,'type':'REVIEW_REQUEST','baseImplementation':'S2A-REQ-026','snapshotRoot':'snapshot','commit':identity['commit'],'scope':'53checkout sourcefacts15newunits168contexts; unchanged026software; tenrecord appends/B025scopedPASS/B026pending','files':entries,'stageAcceptance':'NOT_GRANTED'})
write(REQ.parent/'S2A-REQ-027.md',f"""# S2A-REQ-027 — remaining checkout source inventory

S2A to S2B, {now}. ManifestSHA256 `{sha(REQ/'SNAPSHOT-MANIFEST.json')}`,{len(entries)}files.53authoredfacts15previouslyunnamed frontend05units168exactsource-context joins.689cumulativefacts128of208units80withoutnamedfacts, everyimplementationOPEN/no wholeunitacceptance. All15alreadyin208and967; exact195reading-only/124separategaps and636/113/95historyunchanged. Source2.1.0/adopted1.0.1,U0childrenNOT_GRANTED.

ReviewFACT-LEDGER/REVIEW-LEDGER/SOURCE-READS andfirst085613Zarchivedvalidation:53anchors15disjointunits168contexts, {len(mapping)}shortmappedinputs6outputs/raw. Newrequestrequiresfreshsession; publicrefneverauth; expiry/PNFterminalwithseparateagentverifiedlatecashrecourse; sessionpolling/noiframebroadcast; exactpostMessage/noiframeSW; qualitativebundlebudget/ODRretryguidance remainowned. No softwareorsemanticacceptancefromvalidator. Firstcapture-authoring helper stopped onan absent optionalreplacement beforecreatingthecapturer; savedcorrectedprepare-capture diagnosticsretainthat qualification.

Exact026119inputs16artifacts135identitiesunchanged,755basefilesverified; no newsoftwarechecks/build/install/audit. B025302-file94interpretations scopedPASSverified andleadaccepted onlyqualifiedinterpretations; B026independentconsentretestpending andB024findingnotclosedhere. Alltenrecordspreserveprefixes andappendactualsource/review/gaps. Userexact“all good” visualdirection andstable4870untouched. Acontinuesremainingstructural/nonstructuralreconciliation whileBownsimmutable027review.
""")
assert all(sha(REQ/'snapshot'/r['path'])==r['sha256'] for r in entries)
print(json.dumps({'request':'S2A-REQ-027','files':len(entries),'manifestSha256':sha(REQ/'SNAPSHOT-MANIFEST.json'),'sourceFacts':53,'newUnits':15,'validationInputs':len(mapping),'softwareIdentitiesUnchanged':len(software)}))
