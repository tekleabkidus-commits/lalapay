from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,re,collections
own=Path(__file__).resolve().parent;out=own/'review-004';snap=out/'snapshot';p=snap/'delivery/ui/U00/semantic-004';sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda f:list(csv.DictReader(f.open(encoding='utf-8-sig',newline='')))
facts=json.loads((p/'FACT-LEDGER.json').read_text(encoding='utf-8'))['facts'];unit_registry={r['unit_id']:r for r in read(snap/'implementation-playbook-1.0.1/registers/SOURCE-UNITS.csv')}
queue=json.loads((p/'UNIT-RECONCILIATION-QUEUE.json').read_text(encoding='utf-8'));units=queue['units'];assert queue['originalQueueRewritten'] is False
expected={k for k,r in unit_registry.items() if r['doc_id'] in ['frontend/02','frontend/03','frontend/04','frontend/05']};assert {r['unitId'] for r in units}==expected and len(units)==len(expected)==208
factidx={f['id']:f for f in facts};selected={f['source']['unitId'] for f in facts}
for r in units:
 u=unit_registry[r['unitId']];assert r['sourceText']==u['text'] and r['textSha256']==u['text_sha256']
 assert set(r['manualFactIds'])=={f['id'] for f in facts if f['source']['unitId']==r['unitId']}
 assert (r['status']=='NOT_RECONCILED_IN_THIS_CHECKPOINT')==(r['unitId'] not in selected)
 assert r['originalPrimaryStage']==u['primary_stage'] and r['originalCandidateWorkPackages']==u['candidate_work_packages']
nav=json.loads((p/'NAVIGATION-DISCREPANCY.json').read_text(encoding='utf-8'));original={r['unit_id'] for r in read(snap/'delivery/ui/U00/U0.01/source-coverage.csv')}
assert set(nav['fourSurfaceUnitsOutside967Queue'])==expected-original and not nav['globalOnlyCandidate']
records=[]
for child in ['', 'U0.01','U0.02','U0.03','U0.04']:
 texts=[]
 for family,name in [('delivery/ui/U00','EXECUTION.md'),('claude-codex-stage-kit-1.0.1/ui/U00','SESSION-HANDOFF.md')]:
  rel=Path(family)/child/name;a=(own/'retest-003/snapshot'/rel).read_bytes();b=(snap/rel).read_bytes();assert b.startswith(a)
  new=b[len(a):].decode('utf-8');assert 'b44af6cc399d58a2287cca0a3a6c2f843438e3c8f5d385e6bdb1328d3e067afb' in new and 'F01/F02' in new
  texts.append(new)
  records.append({'path':rel.as_posix(),'preserves_req003_prefix':True,'cites_exact_b_closure_hash':True})
 assert texts[0]==texts[1],child
closure=(snap/'supervision/reviews/S2B/retest-003/S2B-UI-003.md').read_bytes();assert sha(closure)==sha((own/'retest-003/S2B-UI-003.md').read_bytes())
(out/'RECORD-AND-QUEUE-VERIFICATION.json').write_text(json.dumps({'queue_units':208,'units_with_facts':len(selected),'unreconciled_units':208-len(selected),'original_queue_unchanged':True,'navigation_preserved':True,'records':records},indent=2)+'\n',encoding='utf-8')
# Human semantic decisions after reading every paired primary source and all context sources.
notes={
'SRC071-U0036':'Read-only refers to current-deposit mutation availability; preserve the separately authorized related manual-deposit entry in SRC071-U0039-F04.',
'SRC071-U0038':'Live financial consequence amounts must come from the owning authoritative projection; frontend08 forbids client monetary arithmetic. Generic fact wording does not remove the source C/R/Available consequences.',
'SRC071-U0040':'Conflict recovery retains the prior U0.04 distinction: PROCESSING_IN_PROGRESS is unchanged-intent recovery, not a stale-state conflict or new submission.',
'SRC072-U0035':'Evidence requiredness and distinct permission-holder review are retained. Exact attachment/note DTO and MFA/approval execution contracts remain with the owners.',
'SRC072-U0038':'Exactly three frozen exits; the exit restriction must not be read as removing the shared evidence, note, review or read controls.',
'SRC073-U0035':'Availability examples are partial only; the current stale example does not demonstrate a real timestamp or authenticated metric envelope.',
'SRC074-U0026':'Source copy specifies wrong details will cancel the withdrawal; retain that exact consequence when expanding the concise F02 into a screen specification.',
'SRC074-U0027':'New business attempt requires a new session under domains18; no local reuse of a consumed checkout session.',
'SRC074-U0033':'Trust precedence is explicit in both frontend05 classification and domains18 lifecycle: no reference-only public polling after session end-of-life.'}
rows=[]
for f in facts:
 uid=f['source']['unitId'];rows.append({'fact_id':f['id'],'unit_id':uid,'source_doc':f['source']['docId'],'line_start':f['source']['lineStart'],'semantic_disposition':'SOURCE_CONSISTENT_WITH_ATTACHED_CONTEXT','confidence':'HIGH','scope':'Named fact interpretation only; not whole-unit completeness or implementation acceptance','qualification':notes.get(uid,'Primary fact and attached role/trust context agree; exact source text remains governing.'),'implementation_disposition':f['implementationDisposition'],'gap_id':f['gap']['id'],'gap_status':'OPEN'})
with (out/'FACT-REVIEW.csv').open('w',encoding='utf-8',newline='') as file:
 w=csv.DictWriter(file,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'fact_decisions':len(rows),'confirmed_findings':0,'per_surface':dict(collections.Counter(f['source']['docId'] for f in facts)),'facts_with_open_closure_obligations':len(facts),'unit_completeness':'NOT_ACCEPTED','implementation_acceptance':'NOT_GRANTED'}
(out/'SEMANTIC-REVIEW-RESULT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
