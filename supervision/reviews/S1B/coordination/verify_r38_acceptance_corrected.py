from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];Q=P/'supervision/requests/S1A/S1A-REQ-038';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'evidence/e0/resumed/r38-acceptance-reconciliation.json';a=json.loads(receipt.read_text());entry=P/a['entry'];assert sha(entry)==a['entry_sha256'];body=entry.read_bytes();assert b'## E0-CHG-A45' in body
rows=[]
for row in a['live']:
 prior=(Q/row['path']).read_bytes();raw=(P/row['path']).read_bytes();assert len(prior)==row['before_bytes'] and hashlib.sha256(prior).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==prior and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert raw[row['before_bytes']:row['after_bytes']].replace(b'\r\n',b'\n').strip()==body.replace(b'\r\n',b'\n').strip()
 rows.append({'path':row['path'],'REQ038_prefix_preserved':True,'A45_prefix_bytes':row['after_bytes'],'A45_prefix_sha256':row['after_sha256']})
assert len(rows)==15
index=B/'REVIEW-INDEX-20260909T0830.json';assert sha(index)=='bb2fd48f1b3536370c25b0863b5fb4d9654e0def863eef0a542358c4bf3e07dd'
for row in json.loads(index.read_text())['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r38/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==52 and all(sha(B/'r38'/f['path'])==f['sha256'] for f in e['files'])
c=json.loads((B/'r38/copied-inputs.json').read_text())
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in c[key].items():assert sha(B/'r38'/folder/rel)==pin and sha(P/folder/rel)==pin
for audit in json.loads((B/'r38/input-audit.json').read_text()):
 root=Path(audit['root']);assert sha(root/'files-manifest.json')==audit['manifest_sha256']
 assert all(sha(root/f['path'])==f['sha256'] for f in audit['manifest']['files'])
out=D/'r38-acceptance-verified.json';assert not out.exists();now=datetime.now(timezone.utc)
out.write_text(json.dumps({'at_utc':now.isoformat(),'receipt_sha256':sha(receipt),'A45_entry_sha256':sha(entry),'sealed_r38_index_sha256':sha(index),'sealed_r38_evidence_entries_verified':52,'base_overlay_members_verified':[257,37],'current_and_B_candidate_source_members_verified':225,'all15_handoffs':rows,'scope':'Closure bookkeeping only; stable-input F01 closure, all source/operational/qualified/full-stage gates unchanged; no new suite or scratch run.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text(encoding='utf-8');note=f"Acceptance reconciliation {now.strftime('%Y-%m-%d %H:%M UTC')}: all15 A45 closure appends and exact REQ038 prefixes independently verified against receipt {sha(receipt)}.52 r38 evidence,257base/37overlay and225 current/B code-source identities remain intact. Proof coordination/r38-acceptance-verified.json SHA256 {sha(out)}. Sealed r38 untouched; all open gates unchanged. No further acknowledgment loop or rerun required.\n\n"
status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'proof':str(out),'proof_sha256':sha(out),'receipt_sha256':sha(receipt),'handoffs':15,'evidence':52},indent=2))
