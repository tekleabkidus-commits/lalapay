from pathlib import Path
from datetime import datetime,timezone
import json,csv,hashlib,re,ast
own=Path(__file__).resolve().parent;out=own/'review-016';snap=out/'snapshot';folder=snap/'delivery/ui/U00/preparation-016';old=snap/'delivery/ui/U00/semantic-004';prior=own/'review-015/snapshot';sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in rows(snap/'implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv')};queue={r['unit_id']:r for r in rows(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
ledger=json.loads((folder/'FACT-LEDGER.json').read_bytes());facts=ledger['facts'];assert len(facts)==97 and len({f['id'] for f in facts})==97 and ledger['stageAcceptance']=='NOT_GRANTED'
old_facts=json.loads((old/'FACT-LEDGER.json').read_bytes())['facts'];old_units=json.loads((old/'UNIT-RECONCILIATION-QUEUE.json').read_bytes())['units'];assert len(old_facts)==192 and len(old_units)==208
legacy=[]
for rel in ['delivery/ui/U00/semantic-004/FACT-LEDGER.json','delivery/ui/U00/semantic-004/UNIT-RECONCILIATION-QUEUE.json','delivery/ui/U00/semantic-004/NAVIGATION-DISCREPANCY.json','delivery/ui/U00/U0.01/source-coverage.csv','implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv','implementation-playbook-1.0.1/registers/SOURCE-DOCUMENTS.csv','implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md']:
 data=(snap/rel).read_bytes();assert data==(own/'review-004/snapshot'/rel).read_bytes();legacy.append({'path':rel,'equal_REQ004':True,'sha256':sha(data)})
assert ledger['prior192FactLedgerSha256']==sha((old/'FACT-LEDGER.json').read_bytes())
reading_sections=set(re.findall(r'SRC\d+-S\d+',(snap/'implementation-playbook-1.0.1/ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')))
reading={uid for uid,u in units.items() if u['section_id'] in reading_sections};candidate={uid for uid,u in units.items() if u['primary_stage']=='U0' or any(w.strip().startswith('U0.') for w in re.split('[,;]',u['candidate_work_packages']))}
assert reading|candidate==set(queue) and len(queue)==967 and len(reading-candidate)==195
nav=json.loads((folder/'NAVIGATION-DISCREPANCY.json').read_bytes());assert nav['originalUnionCount']==967 and nav['readingOnlyCount']==195 and nav['readingOnlyIds']==sorted(reading-candidate) and nav['sourceQueueSha256']==sha((snap/'delivery/ui/U00/U0.01/source-coverage.csv').read_bytes()) and nav['original004DiscrepancySha256']==sha((old/'NAVIGATION-DISCREPANCY.json').read_bytes()) and nav['mutation']=='NONE'
refs={};group={}
for f in facts:
 assert f['source']['unitId'] in queue and f['source']['docId']=='frontend/02' and f['anchor'] in f['source']['text'];assert f['surface']=='agent-portal' and f['pageRouteIsApiBinding'] is False and f['implementationStatus']=='OPEN' and f['implementationEvidence']==[] and f['wholeUnitAcceptance']=='NOT_CLAIMED' and f['interpretationStatus']=='PROPOSED_FOR_INDEPENDENT_AGENT_SOURCE_REVIEW' and all(f[k] for k in ['role','contractOwner','implementationOwner','gap'])
 group.setdefault(f['source']['unitId'],[]).append(f['id'])
 for r in [f['source'],*f['contextSources']]:
  if r['unitId'] in refs:assert refs[r['unitId']]==r
  refs[r['unitId']]=r
for r in refs.values():
 u=units[r['unitId']];d=docs[r['docId']];data=(snap/r['path']).read_bytes();text='\n'.join(data.decode('utf-8-sig').splitlines()[r['startLine']-1:r['endLine']]);assert sha(data)==r['fileSha256']==d['sha256'] and text==r['text']==u['text'] and sha(text.encode())==r['textSha256']==u['text_sha256'] and int(u['start_line'])==r['startLine'] and int(u['end_line'])==r['endLine'] and u['doc_id']==r['docId'];assert r['path']=='implementation-playbook-1.0.1/reference/baseline-2.1.0/'+d['source_path']
assert len(refs)==31 and set(group)=={'SRC071-U0009','SRC071-U0011',*(f'SRC071-U{i:04d}' for i in range(14,32))}
curated=ast.parse((folder/'curated-facts.py').read_text(encoding='utf-8'));authored=[]
for node in curated.body:
 if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name) and node.value.func.id=='unit':
  uid=ast.literal_eval(node.value.args[0]);lines=ast.literal_eval(node.value.args[1]).strip().splitlines()
  for i,line in enumerate(lines,1):
   facet,anchor,requirement=line.split('|',2);authored.append({'id':f'UISEM-016-{uid}-F{i:02d}','facet':facet,'anchor':anchor,'requirement':requirement})
assert authored==[{k:f[k] for k in ['id','facet','anchor','requirement']} for f in facts]
old_named={r['unitId'] for r in old_units if r['manualFactIds']};assert len(old_named)==37 and not old_named.intersection(group) and len(set(group)|old_named)==57
representation=json.loads((folder/'CURRENT-REPRESENTATION.json').read_bytes());current={r['unitId']:r for r in representation['units']};assert set(current)=={uid for uid,u in units.items() if u['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']};assert len(current)==208
for r in old_units:
 c=current[r['unitId']];assert all(c[k]==v for k,v in r.items()) and c['historical004Status']==r['status'] and c['historical004FactIds']==r['manualFactIds'] and c['new016FactIds']==group.get(r['unitId'],[]) and c['wholeUnitAcceptance']=='NOT_CLAIMED';named=bool(r['manualFactIds'] or c['new016FactIds']);assert c['currentRepresentation']==('NAMED_FACT_ASPECTS_004_AND_OR_016' if named else 'NO_NAMED_FACTS_IN_004_OR_016')
assert representation['historical004']=={'units':208,'namedFactUnits':37,'unitsWithoutNamedFacts':171,'facts':192} and representation['new016']=={'units':20,'facts':97,'review':'PENDING_B'} and representation['combined']=={'units':208,'namedFactUnits':57,'unitsWithoutNamedFacts':151,'facts':289,'wholeUnitsAcceptedByThisRecord':0}
validation=json.loads((folder/'VALIDATION.json').read_bytes())
for r in validation['inputs']:assert sha((snap/r['path']).read_bytes())==r['sha256']
run=folder/'validation-20260909T053009Z';r=json.loads((run/'RESULT.json').read_bytes());assert r['exitCode']==0 and r['scriptUnchanged'] and r['scriptSha256']==sha((folder/'build-reconciliation.py').read_bytes()) and r['validationSha256']==sha((folder/'VALIDATION.json').read_bytes())
for filename,key in [('stdout.log','stdoutSha256'),('stderr.log','stderrSha256')]:assert sha((run/filename).read_bytes())==r[key]
assert json.loads((run/'stdout.log').read_bytes())=={'facts':97,'newUnits':20,'combinedNamedUnits':57,'unitsWithoutNamedFacts':151,'status':'PASS_SOURCE_IDENTITY_AND_FACT_ANCHORS_ONLY'}
carry=json.loads((folder/'FRONTEND-CARRY-FORWARD.json').read_bytes());assert carry['manifestSha256']==sha((own/'review-015/SNAPSHOT-MANIFEST.json').read_bytes()) and not carry['frontendDelta'] and carry['newSoftwareTests']=='NONE' and len(carry['frontendInputs'])==100
for rel,digest in carry['frontendInputs'].items():assert sha((snap/'frontend'/rel).read_bytes())==digest and (snap/'frontend'/rel).read_bytes()==(prior/'frontend'/rel).read_bytes()
identity=json.loads((folder/'CHECKPOINT-IDENTITY.json').read_bytes());assert not identity['frontendDelta'] and identity['B015Review']=='PENDING' and identity['stageAcceptance']=='NOT_GRANTED'
prefix=json.loads((folder/'RECORD-PREFIXES.json').read_bytes());records=[]
for stage in ['', 'U0.01','U0.02','U0.03','U0.04']:
 pair=[]
 for rel in [Path('delivery/ui/U00')/stage/'EXECUTION.md',Path('claude-codex-stage-kit-1.0.1/ui/U00')/stage/'SESSION-HANDOFF.md']:
  before=(prior/rel).read_bytes();data=(snap/rel).read_bytes();p=prefix[rel.as_posix()];assert len(before)==p['beforeBytes'] and sha(before)==p['beforeSha256'] and data.startswith(before);block=data[len(before):];pair.append(block)
  for required in [b'97',b'20',b'289',b'57',b'151',b'967',b'195',b'124',b'OPEN',b'B015 remains pending',b'7540b233777700da54b7744427d4ac83818684c4a36501ea92a0d357320c2417',b'NOT_GRANTED']:assert required in block,(rel,required)
  records.append({'path':rel.as_posix(),'REQ015_prefix_preserved':True,'append_bytes':len(block),'sha256':sha(data)})
 assert pair[0]==pair[1],stage
# These notes record the agent's completed semantic reading; the checks above are mechanical identity checks only.
notes={
9:'Header/shell facts preserve lifecycle revocation, grant/feature gating and owner-supplied freshness. Named grouped navigation is an aspect, not an exhaustive route implementation.',
11:'UI capability mirrors server authority. A page address or child relationship grants no permission; applicable lifecycle/assignment/grant checks remain with owners.',
14:'Authentication entry and challenge flow are owned by backend08. Optional TOTP does not bypass a required challenge; generic role metadata does not require prior authentication to display login.',
15:'Dashboard counters and float are supplied, day/configuration owned; jump-ins are navigation only. No browser balance or rank derivation follows.',
16:'Active authorized assignments carry distinct waiting-expiry and submitted-SLA timers. Submitted never auto-expires; row references do not authorize detail access.',
17:'This route-only inventory row delegates data/actions to section4. Earlier004 qualifications persist and no additional dialog contract is inferred.',
18:'The own assigned-withdrawal list uses supplied fields and inherited refresh; reference navigation does not widen assignment scope.',
19:'This route-only row delegates to section5 and owner state/reason rules; it creates no command route or new eligibility rule.',
20:'Wizard visibility requires the named grant and remains subject to lifecycle, owner validation and MFA/Files joins. Missing grant hides the entry.',
21:'History is restricted to the viewer own authorized manual deposits; statuses remain supplied owner states.',
22:'Account presentation is masked and versioned. Add/approval, ceilings and edits preserve historical assignment snapshots; the safe version note is not authority metadata.',
23:'Float/statement values and signs are supplied. Dates use persisted statement windows; empty-final zero differs from unavailable. Export is a gated request, not an invented download URL.',
24:'Transfer summary requires section6B viewer separation: parent safe gross/recovery flag only; recipient may see own exact recovery/net. Feature/limits/preview/MFA remain owner gates.',
25:'Own KPI configuration, published rank and confidence are supplied; reporting selection is read-only and authorizes no ranking mutation.',
26:'Leaderboard visibility is governed by tenant policy; highlighting own position does not grant access to other private projections.',
27:'Own aggregate presence and BUSY controls share an owner state; no implicit availability or hierarchy permission is inferred.',
28:'Primary/secondary Telegram connection states depend on owner link/events; deep-link, disconnect and stale relink are requirements only, not actions performed.',
29:'Notification center/preferences preserve locked hierarchy rows; no local control may override a locked preference.',
30:'Profile/security operations remain authentication-owner flows; safe session list data does not expose credentials or grant revocation authority.',
31:'Support comes from tenant branding configuration. Routes/contacts are prospective UI data and no message or contact action was performed.'}
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as stream:
 fields=['fact_id','unit_id','source_doc','line_start','facet','anchor','requirement','semantic_disposition','confidence','scope','qualification','implementation_status','contract_owner'];writer=csv.DictWriter(stream,fieldnames=fields);writer.writeheader()
 for f in facts:
  uid=f['source']['unitId'];writer.writerow({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['startLine'],'facet':f['facet'],'anchor':f['anchor'],'requirement':f['requirement'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; agent source/text review; not whole-unit, implementation or owner acceptance','qualification':notes[int(uid.split('-U')[1])],'implementation_status':'OPEN','contract_owner':f['contractOwner']})
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'request_files':163,'new_named_facts':97,'new_named_units':20,'distinct_source_context_refs':31,'literal_authoring_rows_reproduced_without_executing_producer':97,'source_context_identities':list(refs.values()),'legacy_byte_identity':legacy,'union_count':967,'reading_only_count':195,'source_surface_units':208,'prior_named_facts':192,'prior_named_units':37,'combined_named_facts':289,'combined_named_units':57,'units_without_named_facts':151,'whole_unit_acceptance':'NOT_CLAIMED','new_implementation_statuses':{'OPEN':97},'records':records,'paired_appends':5,'producer_validation':r,'producer_scripts_executed_by_B':False,'software_tests':'NOT_RERUN_UNCHANGED_116_INPUTS_AND_ARTIFACTS','B015_pending_at_capture':'TRUTHFUL_PRIOR_TO_FINAL_B015','agent_semantic_disposition':'PASS_SCOPED','confirmed_findings':[],'stage_acceptance':'NOT_GRANTED'}
(out/'INDEPENDENT-VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps({k:result[k] for k in ['request_files','new_named_facts','new_named_units','distinct_source_context_refs','union_count','reading_only_count','combined_named_facts','combined_named_units','units_without_named_facts','new_implementation_statuses','paired_appends','agent_semantic_disposition']},indent=2))
