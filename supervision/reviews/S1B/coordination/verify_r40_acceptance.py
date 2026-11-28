from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];Q=P/'supervision/requests/S1A/S1A-REQ-040';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'evidence/e0/resumed/r40-acceptance-reconciliation.json';a=json.loads(receipt.read_text());entry=P/a['entry'];assert sha(entry)==a['entry_sha256'];body=entry.read_bytes();assert b'## E0-CHG-A49' in body
rows=[]
for row in a['live']:
 prior=(Q/row['path']).read_bytes();raw=(P/row['path']).read_bytes();assert len(prior)==row['before_bytes'] and hashlib.sha256(prior).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==prior and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert raw[row['before_bytes']:row['after_bytes']].replace(b'\r\n',b'\n').strip()==body.replace(b'\r\n',b'\n').strip()
 rows.append({'path':row['path'],'REQ040_A48_prefix_preserved':True,'A49_prefix_bytes':row['after_bytes'],'A49_prefix_sha256':row['after_sha256']})
assert len(rows)==15
index=B/'REVIEW-INDEX-20260909T1133.json';assert sha(index)=='6420db3e63fc78f75d3f665380ced323cf45142b060fff07da3cc32fbba091b4'
for row in json.loads(index.read_text())['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r40/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==28 and all(sha(B/'r40'/f['path'])==f['sha256'] for f in e['files'])
c=json.loads((B/'r40/copied-inputs.json').read_text());count=0
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in c[key].items():assert sha(B/'r40'/folder/rel)==pin and sha(P/folder/rel)==pin;count+=1
assert count==231
audit=json.loads((B/'r40/input-audit.json').read_text());assert sha(Q/'files-manifest.json')==audit['manifest_sha256'] and len(audit['manifest']['files'])==313
assert all(sha(Q/f['path'])==f['sha256'] for f in audit['manifest']['files'])
scratch=json.loads((B/'r40/evidence-audit.json').read_text())['original_and_frozen_A_scratch_files'];assert len(scratch)==42
for row in scratch:assert sha(P/row['original_path'])==row['sha256'] and (P/row['original_path']).stat().st_size==row['bytes']
out=D/'r40-acceptance-verified.json';assert not out.exists();now=datetime.now(timezone.utc)
out.write_text(json.dumps({'at_utc':now.isoformat(),'receipt_sha256':sha(receipt),'A49_entry_sha256':sha(entry),'sealed_r40_index_sha256':sha(index),'sealed_r40_evidence_entries_verified':28,'immutable_request_members_verified':313,'current_and_B_candidate_source_members_verified':231,'original_A_scratch_files_preserved':42,'all15_handoffs':rows,'text_comparison':'CRLF/LF normalized for appended prose only; recorded prefix bytes/hashes exact.','scope':'Acceptance bookkeeping only; proposed physical-adapter PASS, all Linux/crash/independent-tip/source/operational/qualified/full-stage gates unchanged. No new behavior/scratch/actual Linux or archive work.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text(encoding='utf-8');note=f"Acceptance reconciliation {now.strftime('%Y-%m-%d %H:%M UTC')}: all15 A49 closure appends and exact REQ040/A48 prefixes independently verified against receipt {sha(receipt)}.28 r40 evidence,313 immutable members,231 current/B code-source identities and42 original A public scratch files remain intact. Proof coordination/r40-acceptance-verified.json SHA256 {sha(out)}. Sealed r40 untouched; all open gates unchanged. No further acknowledgment loop or rerun required.\n\n"
status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'proof':str(out),'proof_sha256':sha(out),'receipt_sha256':sha(receipt),'handoffs':15,'evidence':28,'scratch_files_preserved':42},indent=2))
