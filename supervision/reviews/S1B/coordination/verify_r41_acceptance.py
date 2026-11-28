from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];Q=P/'supervision/requests/S1A/S1A-REQ-041';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'evidence/e0/resumed/r41-acceptance-reconciliation.json';a=json.loads(receipt.read_text());entry=P/a['entry'];assert sha(entry)==a['entry_sha256'];body=entry.read_bytes();assert b'## E0-CHG-A51' in body
rows=[]
for row in a['live']:
 prior=(Q/row['path']).read_bytes();raw=(P/row['path']).read_bytes();assert len(prior)==row['before_bytes'] and hashlib.sha256(prior).hexdigest()==row['before_sha256']
 assert raw[:row['before_bytes']]==prior and hashlib.sha256(raw[:row['after_bytes']]).hexdigest()==row['after_sha256']
 assert raw[row['before_bytes']:row['after_bytes']].replace(b'\r\n',b'\n').strip()==body.replace(b'\r\n',b'\n').strip()
 rows.append({'path':row['path'],'REQ041_A50_prefix_preserved':True,'A51_prefix_bytes':row['after_bytes'],'A51_prefix_sha256':row['after_sha256']})
assert len(rows)==15
index=B/'REVIEW-INDEX-20260909T1218.json';assert sha(index)=='1d29e0843e2feed55d819f8d2dfb3db57aec15f168c73d446bf3d7d5153893c4'
for row in json.loads(index.read_text())['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r41/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==25 and all(sha(B/'r41'/f['path'])==f['sha256'] and (B/'r41'/f['path']).stat().st_size==f['bytes'] for f in e['files'])
c=json.loads((B/'r41/copied-inputs.json').read_text());count=0
for key,folder in [('code','candidate-fixture'),('candidate','candidate-documentation-3.0.0-r3')]:
 for rel,pin in c[key].items():assert sha(B/'r41'/folder/rel)==pin and sha(P/folder/rel)==pin;count+=1
assert count==234
audit=json.loads((B/'r41/input-audit.json').read_text());assert sha(Q/'files-manifest.json')==audit['manifest_sha256'] and len(audit['manifest']['files'])==318
assert all(sha(Q/f['path'])==f['sha256'] and (Q/f['path']).stat().st_size==f['bytes'] for f in audit['manifest']['files'])
scratch_audit=json.loads((B/'r41/evidence-audit.json').read_text());scratch=scratch_audit['original_scratch_files_preserved'];assert len(scratch)==42
for row in scratch:
 p=P/row['path'];st=p.stat();assert sha(p)==row['sha256'] and (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)==(row['device'],row['inode'],row['bytes'],row['mtime_ns'])
assert sha(P/'work/transaction040/public-scratch-20260909T093244264014Z/RESULTS.json')==scratch_audit['scratch_results_sha256']
out=D/'r41-acceptance-verified.json';assert not out.exists();now=datetime.now(timezone.utc)
out.write_text(json.dumps({'at_utc':now.isoformat(),'receipt_sha256':sha(receipt),'A51_entry_sha256':sha(entry),'sealed_r41_index_sha256':sha(index),'sealed_r41_evidence_entries_verified':25,'immutable_request_members_verified':318,'current_and_B_candidate_source_members_verified':234,'original_A_scratch_files_and_stat_identities_preserved':42,'original_A_scratch_results_preserved':True,'all15_handoffs':rows,'text_comparison':'CRLF/LF normalized for appended prose only; recorded prefix bytes/hashes exact.','scope':'Acceptance bookkeeping only; proposed decoder/assessment PASS, all Linux/crash/independent-tip/source/operational/qualified/full-stage gates unchanged. No new behavior/scratch/writer/actual Linux or archive work.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text(encoding='utf-8');note=f"Acceptance reconciliation {now.strftime('%Y-%m-%d %H:%M UTC')}: all15 A51 closure appends and exact REQ041/A50 prefixes independently verified against receipt {sha(receipt)}.25 r41 evidence,318 immutable members,234 current/B code-source identities and42 original A public scratch content/stat identities remain intact. Proof coordination/r41-acceptance-verified.json SHA256 {sha(out)}. Sealed r41 untouched; all open gates unchanged. No further acknowledgment loop or rerun required.\n\n"
status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8');print(json.dumps({'proof':str(out),'proof_sha256':sha(out),'receipt_sha256':sha(receipt),'entry_sha256':sha(entry),'handoffs':15,'evidence':25,'scratch_files_preserved':42},indent=2))
