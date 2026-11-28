from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];Q=P/'supervision/requests/S1A/S1A-REQ-043';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'evidence/e0/resumed/r43-acceptance-reconciliation.json';a=json.loads(receipt.read_text());entry=P/a['entry'];assert sha(entry)==a['entry_sha256'];body=entry.read_bytes();assert b'## E0-CHG-A55' in body and a['finding']=='WDG042-F01' and a['disposition']=='CLOSED_SCOPED_INDEPENDENT_RETEST'
rows=[]
for row in a['live']:
 prior=(Q/row['path']).read_bytes();raw=(P/row['path']).read_bytes();assert len(prior)==row['before_bytes'] and hashlib.sha256(prior).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==prior and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert raw[row['before_bytes']:row['after_bytes']].replace(b'\r\n',b'\n').strip()==body.replace(b'\r\n',b'\n').strip()
 rows.append({'path':row['path'],'REQ043_A54_prefix_preserved':True,'A55_prefix_bytes':row['after_bytes'],'A55_prefix_sha256':row['after_sha256']})
assert len(rows)==15
index=B/'REVIEW-INDEX-20260909T1839.json';assert sha(index)=='48a17a54ca8895a9eafae724b851f039ebb561ab8c518121ed9a2d58f26d8820'
idx=json.loads(index.read_text());assert idx['closed_findings'][0]['id']=='WDG042-F01' and not idx['open_current_repair_findings']
for row in idx['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r43/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==24 and all(sha(B/'r43'/f['path'])==f['sha256'] and (B/'r43'/f['path']).stat().st_size==f['bytes'] for f in e['files'])
c=json.loads((B/'r43/copied-inputs.json').read_text());count=0
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in c[key].items():assert sha(B/'r43'/folder/rel)==pin and sha(P/folder/rel)==pin;count+=1
assert count==237
audit=json.loads((B/'r43/input-audit.json').read_text());assert sha(Q/'files-manifest.json')==audit['manifest_sha256'] and len(audit['manifest']['files'])==284
assert all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in audit['manifest']['files'])
out=D/'r43-acceptance-verified.json';assert not out.exists();now=datetime.now(timezone.utc)
out.write_text(json.dumps({'at_utc':now.isoformat(),'receipt_sha256':sha(receipt),'A55_entry_sha256':sha(entry),'sealed_r43_index_sha256':sha(index),'sealed_r43_evidence_entries_verified':24,'immutable_request_members_verified':284,'current_and_B_candidate_source_members_verified':237,'finding':'WDG042-F01','finding_status':'CLOSED_SCOPED_INDEPENDENT_RETEST','all15_handoffs':rows,'text_comparison':'CRLF/LF normalized for appended prose only; recorded prefix bytes/hashes exact.','scope':'Acceptance bookkeeping only. Sealed repair and embedded original failing evidence unchanged; no behavioral rerun/scratch/writer/resource/host/runtime or archive work. Operational and stage gates unchanged.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text(encoding='utf-8');note=f"Acceptance reconciliation {now.strftime('%Y-%m-%d %H:%M UTC')}: all15 A55 closure appends and exact REQ043/A54 prefixes independently verified against receipt {sha(receipt)}.24 r43 evidence,284 immutable members and237 current/B code-source identities remain intact. WDG042-F01 CLOSED only at scoped independent retest. Proof coordination/r43-acceptance-verified.json SHA256 {sha(out)}. Sealed r43 untouched; remaining open gates unchanged. No further acknowledgment loop or rerun required.\n\n"
status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'proof':str(out),'proof_sha256':sha(out),'receipt_sha256':sha(receipt),'entry_sha256':sha(entry),'handoffs':15,'evidence':24,'finding':'WDG042-F01 CLOSED_SCOPED_INDEPENDENT_RETEST'},indent=2))
