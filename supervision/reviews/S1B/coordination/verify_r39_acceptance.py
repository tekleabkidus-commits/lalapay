from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];Q=P/'supervision/requests/S1A/S1A-REQ-039';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'evidence/e0/resumed/r39-acceptance-reconciliation.json';a=json.loads(receipt.read_text());entry=P/a['entry'];assert sha(entry)==a['entry_sha256'];body=entry.read_bytes();assert b'## E0-CHG-A47' in body
rows=[]
for row in a['live']:
 prior=(Q/row['path']).read_bytes();raw=(P/row['path']).read_bytes();assert len(prior)==row['before_bytes'] and hashlib.sha256(prior).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==prior and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert raw[row['before_bytes']:row['after_bytes']].replace(b'\r\n',b'\n').strip()==body.replace(b'\r\n',b'\n').strip()
 rows.append({'path':row['path'],'REQ039_A46_prefix_preserved':True,'A47_prefix_bytes':row['after_bytes'],'A47_prefix_sha256':row['after_sha256']})
assert len(rows)==15
index=B/'REVIEW-INDEX-20260909T0916.json';assert sha(index)=='77d3831abfffd3057537281197546af6ef9475bd0dd3033bf70b7925926ecedb'
for row in json.loads(index.read_text())['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r39/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==30 and all(sha(B/'r39'/f['path'])==f['sha256'] for f in e['files'])
c=json.loads((B/'r39/copied-inputs.json').read_text());count=0
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in c[key].items():assert sha(B/'r39'/folder/rel)==pin and sha(P/folder/rel)==pin;count+=1
assert count==228
audit=json.loads((B/'r39/input-audit.json').read_text());assert sha(Q/'files-manifest.json')==audit['manifest_sha256'] and len(audit['manifest']['files'])==274
assert all(sha(Q/f['path'])==f['sha256'] for f in audit['manifest']['files'])
out=D/'r39-acceptance-verified.json';assert not out.exists();now=datetime.now(timezone.utc)
out.write_text(json.dumps({'at_utc':now.isoformat(),'receipt_sha256':sha(receipt),'A47_entry_sha256':sha(entry),'sealed_r39_index_sha256':sha(index),'sealed_r39_evidence_entries_verified':30,'immutable_request_members_verified':274,'current_and_B_candidate_source_members_verified':228,'all15_handoffs':rows,'text_comparison':'CRLF/LF normalized for appended prose only; recorded prefix bytes/hashes exact.','scope':'Acceptance bookkeeping only; proposed public memory-backed PASS, all source/operational/qualified/full-stage gates unchanged. No new behavior test, scratch run or archive.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text(encoding='utf-8');note=f"Acceptance reconciliation {now.strftime('%Y-%m-%d %H:%M UTC')}: all15 A47 closure appends and exact REQ039/A46 prefixes independently verified against receipt {sha(receipt)}.30 r39 evidence,274 immutable members and228 current/B code-source identities remain intact. Proof coordination/r39-acceptance-verified.json SHA256 {sha(out)}. Sealed r39 untouched; all open gates unchanged. No further acknowledgment loop or rerun required.\n\n"
status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'proof':str(out),'proof_sha256':sha(out),'receipt_sha256':sha(receipt),'handoffs':15,'evidence':30},indent=2))
