from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];Q=P/'supervision/requests/S1A/S1A-REQ-042';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'evidence/e0/resumed/r42-review-reconciliation.json';a=json.loads(receipt.read_text());entry=P/a['entry'];assert sha(entry)==a['entry_sha256'];body=entry.read_bytes();assert b'## E0-CHG-A53' in body and a['finding']=='WDG042-F01' and a['disposition']=='OPEN_REPAIR_REQUIRED'
rows=[]
for row in a['live']:
 prior=(Q/row['path']).read_bytes();raw=(P/row['path']).read_bytes();assert len(prior)==row['before_bytes'] and hashlib.sha256(prior).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==prior and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert raw[row['before_bytes']:row['after_bytes']].replace(b'\r\n',b'\n').strip()==body.replace(b'\r\n',b'\n').strip()
 rows.append({'path':row['path'],'REQ042_A52_prefix_preserved':True,'A53_prefix_bytes':row['after_bytes'],'A53_prefix_sha256':row['after_sha256']})
assert len(rows)==15
index=B/'REVIEW-INDEX-20260909T1823.json';assert sha(index)=='22d45f9806d99aaffcff213af20daccf5ae3b98fd62fd610bb099274eedcc737'
idx=json.loads(index.read_text());assert idx['open_current_repair_findings'][0]['id']=='WDG042-F01'
for row in idx['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r42/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==29 and all(sha(B/'r42'/f['path'])==f['sha256'] and (B/'r42'/f['path']).stat().st_size==f['bytes'] for f in e['files'])
c=json.loads((B/'r42/copied-inputs.json').read_text());count=0
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in c[key].items():assert sha(B/'r42'/folder/rel)==pin and sha(P/folder/rel)==pin;count+=1
assert count==237
audit=json.loads((B/'r42/input-audit.json').read_text());assert sha(Q/'files-manifest.json')==audit['manifest_sha256'] and len(audit['manifest']['files'])==274
assert all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in audit['manifest']['files'])
out=D/'r42-reconciliation-verified.json';assert not out.exists();now=datetime.now(timezone.utc)
out.write_text(json.dumps({'at_utc':now.isoformat(),'receipt_sha256':sha(receipt),'A53_entry_sha256':sha(entry),'sealed_r42_index_sha256':sha(index),'sealed_r42_evidence_entries_verified':29,'immutable_request_members_verified':274,'current_and_B_candidate_source_members_verified':237,'finding':'WDG042-F01','finding_status':'OPEN_REPAIR_REQUIRED','all15_handoffs':rows,'text_comparison':'CRLF/LF normalized for appended prose only; recorded prefix bytes/hashes exact.','scope':'Finding reconciliation bookkeeping only. Failing042 unchanged, no repair/behavioral rerun/scratch/writer/resource/host/runtime or archive work; all qualification and stage gates unchanged.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text(encoding='utf-8');note=f"Review reconciliation {now.strftime('%Y-%m-%d %H:%M UTC')}: all15 A53 finding appends and exact REQ042/A52 prefixes independently verified against receipt {sha(receipt)}.29 r42 evidence,274 immutable members and237 current/B code-source identities remain intact. WDG042-F01 remains OPEN_REPAIR_REQUIRED; no fix applied. Proof coordination/r42-reconciliation-verified.json SHA256 {sha(out)}. Sealed r42 untouched; all open gates unchanged. No further acknowledgment loop or rerun required.\n\n"
status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'proof':str(out),'proof_sha256':sha(out),'receipt_sha256':sha(receipt),'entry_sha256':sha(entry),'handoffs':15,'evidence':29,'finding':'WDG042-F01 OPEN'},indent=2))
