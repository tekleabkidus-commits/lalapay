from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,re,collections
own=Path(__file__).resolve().parent;out=own/'review-004';snap=out/'snapshot';folder=snap/'delivery/ui/U00/semantic-004';pb=snap/'implementation-playbook-1.0.1';sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
units={r['unit_id']:r for r in read(pb/'registers/SOURCE-UNITS.csv')};docs={r['doc_id']:r for r in read(pb/'registers/SOURCE-DOCUMENTS.csv')}
facts=json.loads((folder/'FACT-LEDGER.json').read_text(encoding='utf-8'))['facts'];assert len({r['id'] for r in facts})==len(facts)
queue=read(snap/'delivery/ui/U00/U0.01/source-coverage.csv');queue_ids={r['unit_id'] for r in queue}
sections=set(re.findall(r'SRC\d+-S\d+',(pb/'ui/U00/SOURCE-READING-LIST.md').read_text(encoding='utf-8-sig')))
reading={k for k,r in units.items() if r['section_id'] in sections};candidate={k for k,r in units.items() if r['primary_stage']=='U0' or any(x.strip().startswith('U0.') for x in re.split('[,;]',r['candidate_work_packages']))}
assert reading|candidate==queue_ids
verified_refs={};examples=[]
def check_ref(ref):
 uid=ref['unitId'];u=units[uid];p=snap/ref['path'];d=docs[ref['docId']]
 assert sha(p.read_bytes())==d['sha256']
 text='\n'.join(p.read_text(encoding='utf-8-sig').splitlines()[ref['lineStart']-1:ref['lineEnd']]).strip()
 assert text==ref['text']==u['text'] and sha(text.encode())==ref['textSha256']==u['text_sha256'],uid
 assert ref['docVersion']==d['source_version'] and ref['docId']==u['doc_id'] and ref['lineStart']==int(u['start_line']) and ref['lineEnd']==int(u['end_line'])
 verified_refs[uid]=ref
for f in facts:
 for ref in [f['source'],*f['contextSources'],*f['authorityOrInterpretationSources']]:check_ref(ref)
 assert f['anchor'] in f['source']['text'],f['id']
 uid=f['source']['unitId'];s=f['originalSelection'];u=units[uid]
 assert s['inU0ReadingList']==(uid in reading) and s['inU0CandidateWork']==(uid in candidate) and s['in967UnitQueue']==(uid in queue_ids)
 assert s['primaryStage']==u['primary_stage'] and s['candidateWorkPackages']==u['candidate_work_packages']
 assert f['gap']['id']==f['id']+'-GAP' and f['gap']['status']=='OPEN' and all(f['gap'].get(k) for k in ['implementationOwner','contractOwner','localClosure','integrationClosure'])
 for e in f['specificExistingExample']:
  p=snap/e['path'];assert sha(p.read_bytes())==e['sha256'];assert e['exactAnchor'] in p.read_text(encoding='utf-8').splitlines()[e['line']-1]
  examples.append({'fact':f['id'],'path':e['path'],'line':e['line'],'disposition':f['implementationDisposition'],'limitation':f['limitation']})
 for link in f['relatedInventoryEntries']:
  inv=json.loads((snap/link['inventoryPath']).read_text(encoding='utf-8'));index=int(link['jsonPointer'].split('/')[-1]);assert inv['screens'][index]['id']==link['id']
byunit=collections.OrderedDict()
for f in facts:byunit.setdefault(f['source']['unitId'],[]).append(f)
for doc in ['frontend/02','frontend/03','frontend/04','frontend/05']:
 lines=[]
 for uid,fs in byunit.items():
  if fs[0]['source']['docId']!=doc:continue
  ref=fs[0]['source'];lines.extend([f"{uid} {doc}:{ref['lineStart']}",ref['text']])
  lines += [f"{f['id']} [{f['facet']}] {f['requirement']}" for f in fs]
  lines.append('')
 (out/('PAIRED-'+doc.replace('/','-')+'.txt')).write_text('\n'.join(lines),encoding='utf-8')
context={r['unitId']:r for f in facts for r in [*f['contextSources'],*f['authorityOrInterpretationSources']]}
(out/'CONTEXT-SOURCES.txt').write_text('\n\n'.join(f"{k} {r['docId']}:{r['lineStart']}\n{r['text']}" for k,r in context.items()),encoding='utf-8')
nav=json.loads((folder/'NAVIGATION-DISCREPANCY.json').read_text(encoding='utf-8'))
assert set(nav['globalOnlyReading'])==reading-candidate
reconciliation=json.loads((folder/'UNIT-RECONCILIATION-QUEUE.json').read_text(encoding='utf-8'))
result={'created_at_utc':datetime.now(timezone.utc).isoformat(),'facts_verified':len(facts),'primary_units':len(byunit),'unique_primary_context_refs_verified':len(verified_refs),'proposed_unit_overlap':sum(uid in queue_ids for uid in byunit),'proposed_units_outside_original':sum(uid not in queue_ids for uid in byunit),'original_queue_units':len(queue),'original_reading_only':len(reading-candidate),'dispositions':dict(collections.Counter(f['implementationDisposition'] for f in facts)),'examples':examples,'navigation_keys':list(nav),'reconciliation_type':type(reconciliation).__name__,'reconciliation_keys':list(reconciliation) if isinstance(reconciliation,dict) else None,'result':'PASS_IDENTITY_ANCHORS_CONTEXT_AND_GAP_LINKS_ONLY; semantic review separate'}
(out/'INDEPENDENT-VALIDATION.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
