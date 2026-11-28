from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import json,csv,hashlib,re,ast,sys
sys.stdout.reconfigure(encoding='utf-8')
own=Path(__file__).resolve().parent;root=own.parents[2];out=own/'review-028';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-028';prior=own/'review-027/snapshot'
sha=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_bytes())
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')};queue={r['unit_id']:r for r in rows(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
manifest=read(out/'SNAPSHOT-MANIFEST.json');assert sha((out/'SNAPSHOT-MANIFEST.json').read_bytes())=='aefc5db876f1e4bab7ad9d5cd9294ef51dc417f00cb336b5f9de7be13622f184' and len(manifest['files'])==336
for r in manifest['files']:
 data=(snap/r['path']).read_bytes();assert len(data)==r['bytes'] and sha(data)==r['sha256']
ledger=read(folder/'FACT-LEDGER.json');facts=ledger['facts'];assert len(facts)==len({f['id'] for f in facts})==74 and ledger['stageAcceptance']=='NOT_GRANTED' and ledger['priorFacts']==689
legacy=[]
for rel in ['delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv','implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md']:
 data=(snap/rel).read_bytes();assert data==(own/'review-004/snapshot'/rel).read_bytes();legacy.append({'path':rel,'equal_REQ004':True,'sha256':sha(data)})
for number in ['016','019','022','025','027']:
 for name in ['FACT-LEDGER.json','CURRENT-REPRESENTATION.json','NAVIGATION-DISCREPANCY.json']:
  rel=Path('delivery/ui/U00/preparation-'+number)/name;data=(snap/rel).read_bytes();assert data==(own/('review-'+number)/'snapshot'/rel).read_bytes();legacy.append({'path':rel.as_posix(),'equal_prior':number,'sha256':sha(data)})
sections=set(re.findall(r'SRC\d+-S\d+',(snap/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')));reading={uid for uid,u in units.items() if u['section_id'] in sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))};assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
nav=read(folder/'NAVIGATION-DISCREPANCY.json');assert nav['originalUnionCount']==967 and nav['readingOnlyCount']==195 and nav['readingOnlyIds']==sorted(reading-candidate) and nav['sourceQueueSha256']==sha((snap/'delivery/ui/U00/U0.01/source-coverage.csv').read_bytes()) and nav['mutation']=='NONE'
for r in nav['priorDiscrepancies']:assert sha((snap/r['path']).read_bytes())==r['sha256']
priorrep=read(snap/'delivery/ui/U00/preparation-027/CURRENT-REPRESENTATION.json');previous=priorrep['units'];surface={r['unitId'] for r in previous};assert len(surface)==208
refs={};group={}
for f in facts:
 assert f['source']['unitId'] in surface and f['source']['docId'] in {'frontend/02','frontend/03'} and f['anchor'] in f['source']['text'];assert f['surface']==('agent-portal' if f['source']['docId']=='frontend/02' else 'tenant-backoffice') and f['pageRouteIsApiBinding'] is False and f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' and f['interpretationStatus']=='PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW' and all(f[k] for k in ['role','contractOwner','implementationOwner','gap']);group.setdefault(f['source']['unitId'],[]).append(f['id'])
 for r in [f['source'],*f['contextSources']]:
  if r['unitId'] in refs:assert refs[r['unitId']]==r
  refs[r['unitId']]=r
def verify_ref(r):
 u=units[r['unitId']];d=docs[u['doc_id']];data=(snap/r['path']).read_bytes();text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==d['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'];assert r['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
for r in refs.values():verify_ref(r);assert r['docId']==units[r['unitId']]['doc_id']
expected={f'SRC071-U{i:04d}' for i in [4,7,50,52,53,55,57,59,61,63]}|{'SRC072-U0007','SRC072-U0046'};assert len(refs)==410 and set(group)==expected and len({r['docId'] for r in refs.values()})==21
assert {r['unitId']:r for r in read(folder/'SOURCE-READS.json')['records']}==refs
authored=[]
for node in ast.parse((folder/'curated-facts.py').read_text(encoding='utf-8')).body:
 if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='unit':
  uid=ast.literal_eval(node.value.args[0]);lines=ast.literal_eval(node.value.args[1]).strip().splitlines()
  for i,line in enumerate(lines,1):
   facet,anchor,requirement=line.split('|',2);authored.append({'id':f'UISEM-028-{uid}-F{i:02d}','facet':facet,'anchor':anchor,'requirement':requirement})
assert authored==[{k:f[k] for k in ['id','facet','anchor','requirement']} for f in facts]
oldkeys=['historical004FactIds','new016FactIds','new019FactIds','new022FactIds','new025FactIds','new027FactIds'];old_named={r['unitId'] for r in previous if any(r[k] for k in oldkeys)};assert len(old_named)==128 and not old_named.intersection(group) and len(set(group)|old_named)==140
representation=read(folder/'CURRENT-REPRESENTATION.json');current={r['unitId']:r for r in representation['units']};assert set(current)==surface=={uid for uid,u in units.items() if u['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']}
for r in previous:
 c=current[r['unitId']];assert all(c[k]==v for k,v in r.items() if k!='currentRepresentation') and c['historical027Representation']==r['currentRepresentation'] and c['new028FactIds']==group.get(r['unitId'],[]) and c['wholeUnitAcceptance']=='NOT_CLAIMED';named=bool(any(r[k] for k in oldkeys) or c['new028FactIds']);assert c['currentRepresentation']==('NAMED_FACT_ASPECTS_004_016_019_022_025_027_AND_OR_028' if named else 'NO_NAMED_FACTS_IN_004_016_019_022_025_027_OR_028')
for k in ['historical004','historical016','historical019','new022','historical022Combined','new025','historical025Combined','new027']:assert representation[k]==priorrep[k]
assert representation['historical027Combined']==priorrep['combined'] and representation['new028']=={'facts':74,'units':12,'review':'PENDING_B'} and representation['combined']=={'facts':763,'units':208,'namedFactUnits':140,'unitsWithoutNamedFacts':68,'wholeUnitsAcceptedByThisRecord':0}
selection=read(folder/'SUPPLEMENTAL-SURFACE-SELECTION.json');assert selection['selectedUnits']==12 and selection['outsideOriginal967']==5 and selection['insideOriginal967']==7 and {r['unitId'] for r in selection['units']}==set(group)
for r in selection['units']:
 u=units[r['unitId']];assert r['inOriginal967Queue']==(r['unitId'] in queue) and r['inOriginal208SurfaceInventory'] and r['unitId'] in surface and r['primaryStage']==u['primary_stage'] and r['candidateWorkPackages']==u['candidate_work_packages'] and r['sectionId']==u['section_id']
assert set(group)-set(queue)=={f'SRC071-U{i:04d}' for i in [50,52,53,55,59]}
# Semantic classification follows a complete, independent reading of all80 records.
audit=read(folder/'REMAINDER-AUDIT.json');assert len(audit['records'])==80 and {r['unitId'] for r in audit['records']}==surface-old_named
substantive=expected|{f'SRC071-U{i:04d}' for i in [65,66,67,68,70,71,72]};counts=Counter();remainder=[]
for r in audit['records']:
 verify_ref(r);t=r['text'];uid=r['unitId']
 if uid in substantive:classification='SUBSTANTIVE_PENDING'
 elif t.startswith('---\ndoc_id:'):classification='SOURCE_METADATA'
 elif t.startswith('#'):classification='HEADING'
 elif t=='---':classification='SEPARATOR'
 elif t.startswith('|'):classification='TABLE_HEADER_OR_SEPARATOR'
 else:assert t in ['**Actions by status:**','Format: page — data/filters — actions (permission) — notes.'];classification='STRUCTURAL_LABEL'
 assert classification==r['proposedClassification'] and r['classificationReview']=='PENDING_B' and r['wholeUnitAcceptance']=='NOT_CLAIMED' and r['implementationStatus']=='OPEN';counts[classification]+=1
 remainder.append({'unit_id':uid,'classification':classification,'B_disposition':'SOURCE_CLASSIFICATION_SUPPORTED','new028_fact_count':len(group.get(uid,[])),'still_unnamed':uid not in group,'qualification':'Navigation/source identity retained; no waiver, whole-unit acceptance or implementation claim.'})
assert dict(counts)==audit['proposedCounts']=={'SOURCE_METADATA':4,'HEADING':47,'SUBSTANTIVE_PENDING':19,'SEPARATOR':4,'TABLE_HEADER_OR_SEPARATOR':4,'STRUCTURAL_LABEL':2}
for r in audit['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
validation=read(folder/'VALIDATION.json');assert len(validation['inputs'])==49
for r in validation['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run=folder/'validation-20260909T092032Z';record=read(run/'RESULT.json');assert record['exitCode']==0 and record['scriptUnchanged'] and record['inputManifestSha256']==sha((run/'INPUT-MANIFEST.json').read_bytes()) and record['inputArchiveMapSha256']==sha((run/'INPUT-ARCHIVE-MAP.json').read_bytes());inputs=read(run/'INPUT-MANIFEST.json');mapping=read(run/'INPUT-ARCHIVE-MAP.json');assert len(inputs)==len(mapping)==52 and inputs==[{k:r[k] for k in ['path','sha256']} for r in mapping]
for r in mapping:assert sha((run/r['archivePath']).read_bytes())==r['sha256']==sha((snap/r['path']).read_bytes())
assert next(r for r in mapping if r['path']=='delivery/ui/U00/preparation-028/build-reconciliation.py')['sha256']==record['scriptSha256']
for filename,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256')]:assert sha((run/filename).read_bytes())==record[key]
for r in record['outputs']:assert sha((run/'outputs'/r['path']).read_bytes())==r['sha256'] and (run/'outputs'/r['path']).read_bytes()==(folder/r['path']).read_bytes()
assert read(run/'stdout.log')=={'facts':74,'newUnits':12,'combinedFacts':763,'combinedNamedUnits':140,'unitsWithoutNamedFacts':68,'contextUnits':410,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'} and len(record['outputs'])==6 and (run/'stderr.log').read_bytes()==b''
carry=read(folder/'FRONTEND-CARRY-FORWARD.json');assert carry['baseManifestSha256']==sha((own/'review-027/SNAPSHOT-MANIFEST.json').read_bytes()) and carry['newSoftwareChecks']=='NONE' and carry['inputs']==119 and carry['builtArtifacts']==16 and len(carry['identities'])==135
for r in carry['identities']:assert sha((snap/r['path']).read_bytes())==r['sha256'] and (snap/r['path']).read_bytes()==(prior/r['path']).read_bytes()==(own/'retest-026/snapshot'/r['path']).read_bytes()
identity=read(folder/'CHECKPOINT-IDENTITY.json');assert not identity['softwareChanged'] and identity['B026']=='PASS_SCOPED_F01_CLOSED_LEAD_VERIFIED' and identity['stageAcceptance']=='NOT_GRANTED' and identity['baseManifestSha256']==carry['baseManifestSha256'] and identity['B028']=='PENDING'
pack=read(folder/'PACKAGING-PREFLIGHT.json');assert sha((snap/pack['sourceCatalog']).read_bytes())==pack['sha256']=='a42c1ce2b9e943f4794ec365a60476b689711afa9aa5fa0aae33ed67c5380557' and pack['shortArchiveInputs']==52 and pack['baseFilesVerified']==287
draft=read(folder/'DRAFT-CONTINUITY.json');closure=read(folder/'B026-CLOSURE-CONTINUITY.json');assert draft['auditSha256']==sha((folder/'REMAINDER-AUDIT.json').read_bytes()) and closure['priorContinuitySha256']==sha((folder/'DRAFT-CONTINUITY.json').read_bytes()) and closure['B026DispositionSha256']==sha((folder/'B026-DISPOSITION.json').read_bytes())
draftrows={r['path']:r for r in draft['records']};closerows={r['path']:r for r in closure['records']};prefix=read(folder/'RECORD-PREFIXES.json');records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  key=rel.as_posix();before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[key];dr=draftrows[key];cr=closerows[key];assert data.startswith(before) and len(before)==p['base027PrefixBytes']==dr['beforeBytes'] and sha(before)==dr['beforeSha256'] and sha(data[:cr['beforeBytes']])==dr['sha256']==cr['beforeSha256'] and sha(data[:p['beforeBytes']])==cr['sha256']==p['beforeSha256'];block=data[p['beforeBytes']:];pair.append(block)
  for required in ['74','12','763','140','68','689','128','80','967','195','124','implementation OPEN','agent-attribution erratum','NOT_GRANTED','all good','092032Z','19substantive','61structural','B026 final PASS_SCOPED','B027 PASS_SCOPED']:assert required.encode() in block,(key,required)
  assert block.count(b'## REQ028 ')==1;records.append({'path':key,'REQ027_prefix_preserved':True,'two_intermediate_progress_prefix_hashes_verified':True,'final_append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
dispositions={}
for number,count in [('026',1058),('027',304)]:
 d=read(folder/f'B{number}-DISPOSITION.json');assert d['verifiedFiles']==count
 for p,h in [('reportPath','reportSha256'),('manifestPath','manifestSha256')]+([('factReviewPath','factReviewSha256')] if number=='027' else []):assert sha((root/d[p]).read_bytes())==d[h]
 m=read(root/d['manifestPath']);assert len(m['files'])==count
 for r in m['files']:assert sha((own/r['path']).read_bytes())==r['sha256']
 if number=='027':assert len(rows(root/d['factReviewPath']))==53
 dispositions[number]=d
attempt=read(folder/'B027-VERIFICATION-ATTEMPTS.json');assert sha((folder/'verify-b027-first-attempt.py').read_bytes())==attempt['originalVerifierSha256'] and sha((folder/'verify-b027.py').read_bytes())==attempt['retry']['scriptSha256'] and attempt['exitCode']==1 and attempt['retry']['exitCode']==0
for filename,key in [('b027-verification-retry.stdout.log','stdoutSha256'),('b027-verification-retry.stderr.log','stderrSha256')]:assert sha((folder/filename).read_bytes())==attempt['retry'][key]
assert attempt['actualHash']==dispositions['027']['manifestSha256'] and attempt['expectedHash']==attempt['actualHash'][2:]
preparation=read(folder/'VALIDATOR-PREPARATION.json');base=prior/'delivery/ui/U00/preparation-027/build-reconciliation.py';assert sha(base.read_bytes())==preparation['baseScriptSha256'] and sha((folder/'build-reconciliation.py').read_bytes())==preparation['preparedScriptSha256'];pairs=ast.literal_eval(next(n for n in ast.parse((folder/'prepare-validator.py').read_text(encoding='utf-8')).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='pairs' for t in n.targets)).value);assert len(pairs)==len(preparation['replacements'])==29;text=base.read_text(encoding='utf-8')
for (a,b),r in zip(pairs,preparation['replacements']):assert r=={'old':a,'new':b,'matches':text.count(a)};text=text.replace(a,b)
# Per-unit conclusions are reviewer-authored following all74 facts,410 contexts and80 remainder records.
notes={
'SRC071-U0004':'Shared source authority and current server/cache/session/reference/draft boundaries apply to every screen; status maps are canonical and scope/auth checks remain server-owned.',
'SRC071-U0007':'Purpose covers every role/status/field/action and distinct financial confirmation contract; named local fixtures cannot establish complete journeys.',
'SRC071-U0050':'Mandatory provider lookup and explicit identity; real reference, dedicated reason, applicable evidence, eligible same-tenant/player EXPIRED/PNF linkage and tenant optional/mandatory policy. Preserve domain09 reference supersede default with fraud signal. Exact strings and advisory AVAILABLE do not replace transaction guards. Manual deposits have no expiry,PNF or customization; hold/provider finality and one debit remain owned. MFA same unchanged intent; changed input requires fresh review/key.',
'SRC071-U0052':'Completed selected upload and authoritative persisted tenant file-row digest precede submit; scan PENDING permits submit but finance review waits AVAILABLE. Explicit frontend02/domain29 rules qualify backend09 section8 broader outage wording; owner join remains. Proofless allowed by policy seals null; immutable tuple and atomic linked approval settlement apply. APPROVED is dual-only first approval, SINGLE posts EXECUTED atomically. Cash-out AVAILABLE is advisory at submission and binding at execution. Request never reserves float; no agent execution/settlement command. Tenant-wide transactional nonresubmittable digest blocklist and all-prior-outcome reuse rule apply. DEC022 remains interim; bank reference requiredness is not invented.',
'SRC071-U0053':'Effective projection and FEATURE_DISABLED refetch; features/emergency/lifecycle/circuit are distinct. Existing payment work follows owner rules; unposted transfer cannot bypass a stopped party. Server window end/bound/limit_key only; player cancellation reconciles with no performance penalty.',
'SRC071-U0055':'Same authorized content/actions across breakpoints, server-derived visible timers and mobile focus/Cancel. Numeric keyboard is a hint not a new reference-character restriction. Bank switching retains own work only, not new-routing eligibility; return reconciles. No financial offline queue or sensitive SW cache; real device evidence remains open.',
'SRC071-U0057':'Skeletons are not empty proof; no invented zero/balance or success. Uniform foreign/not-found response. Realtime loss supports stale-marked poll/refresh; full API failure disables mutations.',
'SRC071-U0059':'Current authorized assignee reveal and sanctioned copy require actual server audit. No leakage to URL/title/history/log/storage; React text escaping/no dangerous HTML. No screenshot-prevention claim.',
'SRC071-U0061':'Canonical map action absence, material consent changes, processing/unpaid interposition,409 refetch/reconfirm and ambiguous same-intent retry require full matrices. Golden mobile exact deposit,withdrawal process/claim,manual recourse are future evidence. Keyboard/44px/expansion snapshots do not prove AT/device/locale/backend acceptance. Manual Refresh always reconciles reads and never replays money.',
'SRC071-U0063':'Exact generated api04 commands and self scope remain owner joins. Compact source tables do not define missing routes/DTOs. All frontend/domain dependencies and Auth/Files/runtime gates remain open.',
'SRC072-U0007':'Tenant operational/configuration surface remains separate from SaaS authority. Each action/read requires current canonical permissions/feature/policy and dangerous confirmations/MFA/dual/evidence/audit as classed.',
'SRC072-U0046':'Canonical security03 and api05 exact bindings govern tenant staff. Source pointers and inherited frontend/domain contracts are dependencies, not fabricated endpoints or integration acceptance.'}
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as stream:
 fields=['fact_id','unit_id','source_doc','line_start','facet','anchor','requirement','semantic_disposition','confidence','scope','qualification','implementation_status','contract_owner'];writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
 for f in facts:
  uid=f['source']['unitId'];writer.writerow({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['startLine'],'facet':f['facet'],'anchor':f['anchor'],'requirement':f['requirement'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; agent source/text review; not whole-unit,implementation or owner acceptance','qualification':notes[uid],'implementation_status':'OPEN','contract_owner':f['contractOwner']})
(out/'REMAINDER-REVIEW.json').write_text(json.dumps({'source_audit_sha256':sha((folder/'REMAINDER-AUDIT.json').read_bytes()),'all80_source_records_read':True,'counts':dict(counts),'remaining_substantive_after028':sorted(substantive-set(group)),'records':remainder},indent=2)+'\n',encoding='utf-8')
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':336,'new_named_facts':74,'new_named_units':12,'distinct_source_context_refs':410,'source_documents':21,'literal_authoring_rows_reproduced_without_executing_producer':74,'source_context_identities':list(refs.values()),'legacy_byte_identity':legacy,'union_count':967,'reading_only_count':195,'source_surface_units':208,'prior_named_facts':689,'prior_named_units':128,'combined_named_facts':763,'combined_named_units':140,'units_without_named_facts':68,'selected_units_outside_original967':5,'whole_unit_acceptance':'NOT_CLAIMED','new_implementation_statuses':{'OPEN':74},'records':records,'paired_final_appends':5,'producer_validation':{'run':run.name,'record':record,'exact_inputs':52,'outputs':6,'mapped_bytes_verified':True},'prior_dispositions':dispositions,'B027_verification_attempts':attempt,'validator_preparation':preparation,'producer_scripts_executed_by_B':False,'software_tests':'NOT_RERUN_UNCHANGED_135_INPUTS_AND_ARTIFACTS','remainder_counts':dict(counts),'agent_semantic_disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','new_named_facts','new_named_units','distinct_source_context_refs','combined_named_facts','combined_named_units','units_without_named_facts','paired_final_appends','remainder_counts','agent_semantic_disposition']},indent=2))
