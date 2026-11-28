from pathlib import Path
import csv,json,hashlib,collections
own=Path(__file__).resolve().parent;base=own/'review-001/snapshot';add=own/'review-002/snapshot'
read=lambda p:list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
queue=read(base/'delivery/ui/U00/U0.01/source-coverage.csv');idx={r['unit_id']:r for r in queue}
rows=read(add/'delivery/ui/U00/followup-002/FOUNDATION-SOURCE-UNIT-SUPPLEMENT.csv')
result=[]
for r in rows:
 old=idx[r['unit_id']]
 for k,j in [('source_path','source_path'),('start_line','start_line'),('end_line','end_line'),('source_text_sha256','text_sha256')]:assert r[k]==old[j],(r['unit_id'],k)
 refs=r['implementation_or_evidence'].split(';')
 missing=[p for p in refs if not (base/p).exists() and not (add/p).exists()]
 assert not missing,(r['unit_id'],missing)
 affected=[]
 if old['doc_id']=='frontend/10' and int(r['start_line'])<=40<=int(r['end_line']):affected.append('S2B-UI-001-F01')
 if old['doc_id']=='frontend/09' and int(r['start_line'])<=49<=int(r['end_line']):affected.append('S2B-UI-001-F02')
 if old['doc_id']=='frontend/08' and int(r['start_line'])<=78<=int(r['end_line']):affected.append('S2B-UI-001-F02')
 result.append({'unit_id':r['unit_id'],'source_identity_matches':True,'evidence_paths_exist':True,'disposition':r['disposition'],'active_findings':affected,'review':'Source/trace integrity checked; bounded code/evidence review only; no full semantic/integration PASS'})
output={'queue_units':len(queue),'supplement_units':len(rows),'verified_rows':result,'semantic_acceptance':'NOT_GRANTED','scope':'60 rows independently matched to immutable original unit identity and evidence paths; broad mapping is not full conformance.'}
(own/'review-002/MAPPING-VERIFICATION.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'units':len(rows),'affected_rows':[r for r in result if r['active_findings']]},indent=2))
