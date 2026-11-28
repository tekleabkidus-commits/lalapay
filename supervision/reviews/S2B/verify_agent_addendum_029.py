from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,csv,hashlib,re,ast,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-029';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-029';prior=own/'review-028/snapshot'
sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_bytes())
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')};queue={r['unit_id']:r for r in rows(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
manifest=read(out/'SNAPSHOT-MANIFEST.json');assert sha((out/'SNAPSHOT-MANIFEST.json').read_bytes())=='93096c021136495d3ed2054a2cff1f65f9d6fd7bba27e3312184e358b1c9688a' and len(manifest['files'])==326
for r in manifest['files']:
 data=(snap/r['path']).read_bytes();assert len(data)==r['bytes'] and sha(data)==r['sha256']
ledger=read(folder/'FACT-LEDGER.json');facts=ledger['facts'];assert len(facts)==len({f['id'] for f in facts})==65 and ledger['stageAcceptance']=='NOT_GRANTED' and ledger['priorFacts']==763
legacy=[]
for rel in ['delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv','implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md']:
 data=(snap/rel).read_bytes();assert data==(own/'review-004/snapshot'/rel).read_bytes();legacy.append({'path':rel,'equal_REQ004':True,'sha256':sha(data)})
for number in ['016','019','022','025','027','028']:
 for name in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=Path('delivery/ui/U00/preparation-'+number)/name;data=(snap/rel).read_bytes();assert data==(own/('review-'+number)/'snapshot'/rel).read_bytes();legacy.append({'path':rel.as_posix(),'equal_prior':number,'sha256':sha(data)})
sections=set(re.findall(r'SRC\d+-S\d+',(snap/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')));reading={uid for uid,u in units.items() if u['section_id'] in sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))};assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
nav=read(folder/'NAVIGATION-DISCREPANCY.json');assert nav['originalUnionCount']==967 and nav['readingOnlyCount']==195 and nav['readingOnlyIds']==sorted(reading-candidate) and nav['sourceQueueSha256']==sha((snap/'delivery/ui/U00/U0.01/source-coverage.csv').read_bytes()) and nav['mutation']=='NONE'
for r in nav['priorDiscrepancies']:assert sha((snap/r['path']).read_bytes())==r['sha256']
priorrep=read(snap/'delivery/ui/U00/preparation-028/CURRENT-REPRESENTATION.json');previous=priorrep['units'];surface={r['unitId'] for r in previous};assert len(surface)==208
refs={};group={}
for f in facts:
 assert f['source']['unitId'] in surface and f['source']['docId'] in {'frontend/02'} and f['anchor'] in f['source']['text'];assert f['surface']==('agent-portal' if f['source']['docId']=='frontend/02' else 'tenant-backoffice') and f['pageRouteIsApiBinding'] is False and f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' and f['interpretationStatus']=='PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW' and all(f[k] for k in ['role','contractOwner','implementationOwner','gap']);group.setdefault(f['source']['unitId'],[]).append(f['id'])
 for r in [f['source'],*f['contextSources']]:
  if r['unitId'] in refs:assert refs[r['unitId']]==r
  refs[r['unitId']]=r
def verify_ref(r):
 u=units[r['unitId']];d=docs[u['doc_id']];data=(snap/r['path']).read_bytes();text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==d['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'];assert r['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
for r in refs.values():verify_ref(r);assert r['docId']==units[r['unitId']]['doc_id']
expected={f'SRC071-U{i:04d}' for i in [65,66,67,68,70,71,72]};assert len(refs)==276 and set(group)==expected and len({r['docId'] for r in refs.values()})==13
assert {r['unitId']:r for r in read(folder/'SOURCE-READS.json')['records']}==refs
authored=[]
for node in ast.parse((folder/'curated-facts.py').read_text(encoding='utf-8')).body:
 if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='unit':
  uid=ast.literal_eval(node.value.args[0]);lines=ast.literal_eval(node.value.args[1]).strip().splitlines()
  for i,line in enumerate(lines,1):
   facet,anchor,requirement=line.split('|',2);authored.append({'id':f'UISEM-029-{uid}-F{i:02d}','facet':facet,'anchor':anchor,'requirement':requirement})
assert authored==[{k:f[k] for k in ['id','facet','anchor','requirement']} for f in facts]
oldkeys=['historical004FactIds','new016FactIds','new019FactIds','new022FactIds','new025FactIds','new027FactIds','new028FactIds'];old_named={r['unitId'] for r in previous if any(r[k] for k in oldkeys)};assert len(old_named)==140 and not old_named.intersection(group) and len(set(group)|old_named)==147
representation=read(folder/'CURRENT-REPRESENTATION.json');current={r['unitId']:r for r in representation['units']};assert set(current)==surface=={uid for uid,u in units.items() if u['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']}
for r in previous:
 c=current[r['unitId']];assert all(c[k]==v for k,v in r.items() if k!='currentRepresentation') and c['historical028Representation']==r['currentRepresentation'] and c['new029FactIds']==group.get(r['unitId'],[]) and c['wholeUnitAcceptance']=='NOT_CLAIMED';named=bool(any(r[k] for k in oldkeys) or c['new029FactIds']);assert c['currentRepresentation']==('NAMED_FACT_ASPECTS_004_016_019_022_025_027_028_AND_OR_029' if named else 'NO_NAMED_FACTS_IN_004_016_019_022_025_027_028_OR_029')
for k in ['historical004','historical016','historical019','new022','historical022Combined','new025','historical025Combined','new027','historical027Combined','new028']:assert representation[k]==priorrep[k]
assert representation['historical028Combined']==priorrep['combined'] and representation['new029']=={'facts':65,'units':7,'review':'PENDING_B'} and representation['combined']=={'facts':828,'units':208,'namedFactUnits':147,'unitsWithoutNamedFacts':61,'wholeUnitsAcceptedByThisRecord':0}
selection=read(folder/'SUPPLEMENTAL-SURFACE-SELECTION.json');assert selection['selectedUnits']==7 and selection['outsideOriginal967']==7 and selection['insideOriginal967']==0 and {r['unitId'] for r in selection['units']}==set(group)
for r in selection['units']:
 u=units[r['unitId']];assert r['inOriginal967Queue']==(r['unitId'] in queue) and r['inOriginal208SurfaceInventory'] and r['unitId'] in surface and r['primaryStage']==u['primary_stage'] and r['candidateWorkPackages']==u['candidate_work_packages'] and r['sectionId']==u['section_id']
assert set(group)-set(queue)==expected
validation=read(folder/'VALIDATION.json');assert len(validation['inputs'])==44
for r in validation['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run=folder/'validation-20260909T093004Z';record=read(run/'RESULT.json');assert record['exitCode']==0 and record['scriptUnchanged'] and record['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and record['inputArchiveMapSha256']==sha((run/'INPUT-ARCHIVE-MAP.json').read_bytes());inputs=read(run/'INPUT-MANIFEST.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(inputs)==len(mapping)==48 and inputs==[{k:r[k] for k in ['path','sha256']} for r in mapping]
for r in mapping:assert sha((run/r['archivePath']).read_bytes())==r['sha256']==sha((snap/r['path']).read_bytes())
assert next(r for r in mapping if r['path']=='delivery/ui/U00/preparation-029/build-reconciliation.py')['sha256']==record['scriptSha256']
for filename,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256')]:assert sha((run/filename).read_bytes())==record[key]
for r in record['outputs']:assert sha((run/'outputs'/r['path']).read_bytes())==r['sha256'] and (run/'outputs'/r['path']).read_bytes()==(folder/r['path']).read_bytes()
assert read(run/'stdout.log')=={'facts':65,'newUnits':7,'combinedFacts':828,'combinedNamedUnits':147,'unitsWithoutNamedFacts':61,'contextUnits':276,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'} and len(record['outputs'])==6 and (run/'stderr.log').read_bytes()==b''
carry=read(folder/'FRONTEND-CARRY-FORWARD.json');assert carry['baseManifestSha256']==sha((own/'review-028/SNAPSHOT-MANIFEST.json').read_bytes()) and carry['newSoftwareChecks']=='NONE' and carry['inputs']==119 and carry['builtArtifacts']==16 and len(carry['identities'])==135
for r in carry['identities']:assert sha((snap/r['path']).read_bytes())==r['sha256'] and (snap/r['path']).read_bytes()==(prior/r['path']).read_bytes()==(own/'retest-026/snapshot'/r['path']).read_bytes()
identity=read(folder/'CHECKPOINT-IDENTITY.json');assert not identity['softwareChanged'] and identity['B026']=='PASS_SCOPED_F01_CLOSED_LEAD_VERIFIED' and identity['stageAcceptance']=='NOT_GRANTED' and identity['baseManifestSha256']==carry['baseManifestSha256'] and identity['B028']=='PENDING_AT_CAPTURE' and identity['B029']=='PENDING'
pack=read(folder/'PACKAGING-PREFLIGHT.json');assert sha((snap/pack['sourceCatalog']).read_bytes())==pack['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and pack['shortArchiveInputs']==48 and pack['baseFilesVerified']==336
previous_folder=snap/'delivery/ui/U00/preparation-028';audit=read(previous_folder/'REMAINDER-AUDIT.json');assert (previous_folder/'REMAINDER-AUDIT.json').read_bytes()==(prior/'delivery/ui/U00/preparation-028/REMAINDER-AUDIT.json').read_bytes()
structural={r['unitId'] for r in audit['records'] if r['proposedClassification']!='SUBSTANTIVE_PENDING'};assert len(structural)==61 and surface-old_named-set(group)==structural
for r in audit['records']:verify_ref(r)
prior_B_audit=read(own/'review-028/REMAINDER-REVIEW.json');assert prior_B_audit['all80_source_records_read'] and set(prior_B_audit['remaining_substantive_after028'])==expected and prior_B_audit['source_audit_sha256']==sha((previous_folder/'REMAINDER-AUDIT.json').read_bytes())
prefix=read(folder/'RECORD-PREFIXES.json');records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  key=rel.as_posix();before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[key];assert data.startswith(before) and len(before)==p['base028PrefixBytes']==p['beforeBytes'] and sha(before)==p['beforeSha256'] and p['intermediateContinuity']=='NONE; exact028record prefix';block=data[len(before):];pair.append(block)
  for required in ['65','276','828','147','61','763','140','68','967','195','124','allimplementationOPEN','attributionerratum','NOT_GRANTED','all good','093004Z','B028','B026','B027','provider-lineage','no result inferred']:assert required.encode() in block,(key,required)
  assert block.count(b'## REQ029 ')==1;records.append({'path':key,'REQ028_prefix_preserved':True,'final_append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
dispositions={}
for number,count in [('026',1058),('027',304)]:
 d=read(previous_folder/f'B{number}-DISPOSITION.json');assert d['verifiedFiles']==count and (previous_folder/f'B{number}-DISPOSITION.json').read_bytes()==(prior/f'delivery/ui/U00/preparation-028/B{number}-DISPOSITION.json').read_bytes()
 for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]+([('factReviewPath','factReviewSha256')] if number=='027' else []):assert sha((root/d[p]).read_bytes())==d[h]
 m=read(root/d['manifestPath']);assert len(m['files'])==count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 if number=='027':assert len(rows(root/d['factReviewPath']))==53
 dispositions[number]=d
for name in ['B027-VERIFICATION-ATTEMPTS.json','verify-b027-first-attempt.py','b027-verification-retry.stdout.log','b027-verification-retry.stderr.log']:
 assert (previous_folder/name).read_bytes()==(prior/'delivery/ui/U00/preparation-028'/name).read_bytes()
preparations={}
for label,script,helper,count in [('validator','build-reconciliation.py','prepare-validator.py',26),('capture','capture-checkpoint.py','prepare-capture.py',16)]:
 preparation=read(folder/(label.upper()+'-PREPARATION.json'));base=prior/'delivery/ui/U00/preparation-028'/script;assert sha(base.read_bytes())==preparation['baseScriptSha256'] and sha((folder/script).read_bytes())==preparation['preparedScriptSha256'];pairs=ast.literal_eval(next(n for n in ast.parse((folder/helper).read_text(encoding='utf-8')).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='pairs' for t in n.targets)).value);assert len(pairs)==len(preparation['replacements'])==count;text=base.read_text(encoding='utf-8')
 if label=='capture':text=text.replace('S2A-REQ-028','S2A-REQ-TARGET').replace('S2A-REQ-027','S2A-REQ-028').replace('S2A-REQ-TARGET','S2A-REQ-029')
 for (a,b),r in zip(pairs,preparation['replacements']):assert r=={'old':a,'new':b,'matches':text.count(a)};text=text.replace(a,b)
 preparations[label]=preparation
# Reviewer-authored conclusions after all65 facts and276 complete source/context units.
notes={
'SRC071-U0065':'Default-OFF parent-to-current-direct-child only, same tenant/currency/distinct accounts. Sender ACTIVE/no OUTSTANDING or applicable stop; recipient ACTIVE or separately approved risk-frozen exception. Explicit positive transfer limits and live boundary/allowance/policy/hierarchy/MFA apply; transfer caps consume on successful normal execution, not drafts/retries/corrections. No hierarchy guarantee/liability/standing ledger access or invented monetary defaults. Feature OFF preserves history and separately authorized correction; applicable emergency/financial-write stops still bind.',
'SRC071-U0066':'Authoritative eligible-child projection, exact immutable amount/counterparty intent and advisory own AVAILABLE/gross preview. Parent cannot see exact recipient debt/recovery/net in any projection/error/history/notification. Safe warning requires acknowledgement. Opaque server binding privately covers versions/obligations/relationship/policy/actor/amount; compact api04 confirm DTO versus detailed domain31 preview remains an owner join, not a fabricated endpoint or client hash authority. Changed impact clears consent/refetches; definitive rejection uses fresh request key with same transfer ref. Unchanged uncertain/MFA intent retains key; changed amount/recipient requires withdraw/new intent. Risk exception never releases restriction.',
'SRC071-U0067':'Numbers are source examples, not computed or executed evidence. Atomic out/in pair and separate valid recovery entries remain distinct. Each party sees its own balance; parent only gross and safe flag. Recipient/staff see exact own recovery/net as authorized. Gross is not promised spendable funds; supplied net is required for that claim.',
'SRC071-U0068':'Normal DRAFT/POSTED differs from correction-only APPROVAL_PENDING/APPROVED/SUPERSEDED. Ordinary guard failures leave DRAFT actionable. Uncertain outcome requires existing intent/receipt lookup and same unchanged key, never guessed rollback/second undo/offline queue. Creator-bound permanent intent survives cache expiry/credential rotation. Receipts expose own leg/outcome and safe counterparty scope. Posted original remains immutable. Only full evidence/reason/MFA/distinct-maker-checker correction, with original relation/new reference, current source AVAILABLE/zero debt and applicable emergency/financial-write guards. Ordinary lifecycle restriction alone differs from these gates. Failed correction stays APPROVED without partial debit/automatic debt; current receiving-parent recovery may require fresh approval. No correction-of-correction or generic transfer-leg reversal.',
'SRC071-U0070':'Separate per-limit consumption/release basis and stored admitted event/window govern assignment, redirection and upward confirmation delta. Created Monday/assigned Tuesday consumes Tuesday; prior count stays and releases use original window. Example2000→2500 consumes supplied500 on confirmation day without client subtraction. Refused increase has no partial amount/exposure/hold/cap/provider effect and never permits false receipt to evade a cap. Current timezone does not rewrite history/headroom.',
'SRC071-U0071':'Api02 section8 is a provider-lineage/player-finality statement and excludes agent-float transfers. Shared source lifecycle/revision/availability meanings do not authorize that endpoint or imply agent own-account DTO/route/permissions/basis. Own ledger statements include own transfer leg/recovery under domain31. OPEN/CLOSING/FINAL, historical window, complete captured preview, stable revision/cursor, safe correction notice and retained old/new artifacts are required. No timer/max-ID/partial capture proves FINAL; unavailable has null totals/digest, not zero. True empty FINAL has complete valid identity and supplied zeros. Correction pending keeps prior FINAL; published replacement needs notice, never silent mixed pages or wallet mutation. Actual canonicalization/digest/capture/admission/budget/retention proofs remain runtime-owner work.',
'SRC071-U0072':'Nine facts describe required future duplicate/uncertainty/stale/hierarchy/feature/permission/lifecycle/debt/cap/privacy/receipt/full-correction/statement/midnight scenarios. They neither exhaust source acceptance nor demonstrate execution. Actual generated contract/Auth/Files/financial/runtime and AT/device/locale/deployed qualification remain open.'}
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as stream:
 fields=['fact_id','unit_id','source_doc','line_start','facet','anchor','requirement','semantic_disposition','confidence','scope','qualification','implementation_status','contract_owner'];writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
 for f in facts:
  uid=f['source']['unitId'];writer.writerow({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['startLine'],'facet':f['facet'],'anchor':f['anchor'],'requirement':f['requirement'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; agent source/text review; not whole-unit,implementation or owner acceptance','qualification':notes[uid],'implementation_status':'OPEN','contract_owner':f['contractOwner']})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':326,'new_named_facts':65,'new_named_units':7,'distinct_source_context_refs':276,'source_documents':13,'literal_authoring_rows_reproduced_without_executing_producer':65,'source_context_identities':list(refs.values()),'legacy_byte_identity':legacy,'union_count':967,'reading_only_count':195,'source_surface_units':208,'prior_named_facts':763,'prior_named_units':140,'combined_named_facts':828,'combined_named_units':147,'units_without_named_facts':61,'selected_units_outside_original967':7,'remaining_structural_ids':sorted(structural),'B028_remainder_review_sha256':sha((own/'review-028/REMAINDER-REVIEW.json').read_bytes()),'whole_unit_acceptance':'NOT_CLAIMED','new_implementation_statuses':{'OPEN':65},'records':records,'paired_final_appends':5,'producer_validation':{'run':run.name,'record':record,'exact_inputs':48,'outputs':6,'mapped_bytes_verified':True},'prior_dispositions':dispositions,'preparations':preparations,'producer_scripts_executed_by_B':False,'software_tests':'NOT_RERUN_UNCHANGED_135_INPUTS_AND_ARTIFACTS','B028_pending_at_capture':'TRUTHFUL; later scoped74fact/remainder interpretation report remains separate','agent_semantic_disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','new_named_facts','new_named_units','distinct_source_context_refs','combined_named_facts','combined_named_units','units_without_named_facts','paired_final_appends','agent_semantic_disposition']},indent=2))
