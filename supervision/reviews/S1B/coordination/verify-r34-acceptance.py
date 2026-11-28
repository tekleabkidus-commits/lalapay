from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;P=R.parents[3];S=R.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt_path=P/'evidence/e0/resumed/r34-acceptance-reconciliation.json';receipt=json.loads(receipt_path.read_text())
entry=P/receipt['entry'];assert sha(entry)==receipt['entry_sha256']
text=entry.read_text(encoding='utf-8').strip();assert text.startswith('## E0-CHG-A37')
checked=[]
for name,expected in receipt['live_after_sha256'].items():
 p=P/name;raw=p.read_bytes();assert sha(p)==expected
 original=P/'supervision/requests/S1A/S1A-REQ-034'/name;assert raw.startswith(original.read_bytes())
 live=p.read_text(encoding='utf-8');assert live.endswith(text+'\n') or live.rstrip().endswith(text)
 assert live.index('## E0-CHG-A36')<live.index('## E0-CHG-A37')
 checked.append({'path':name,'sha256':expected,'REQ034_prefix_preserved':True,'A36_then_A37_entry_preserved':True})
assert len(checked)==15
index=S/'REVIEW-INDEX-20260909T0642.json';assert sha(index)=='12db0a6936d3dbd9e621a43479258ab9f56f61e03155486a6e6064772788fce8'
for row in json.loads(index.read_text())['reports_and_evidence']:assert sha(S/row['path'])==row['sha256']
e=S/'r34/REVIEW-EVIDENCE-SHA256.json';evidence=json.loads(e.read_text());assert len(evidence['files'])==9
for row in evidence['files']:assert sha(S/'r34'/row['path'])==row['sha256']
out=R/'r34-acceptance-verified.json';assert not out.exists()
result={'at_utc':datetime.now(timezone.utc).isoformat(),'receipt_sha256':sha(receipt_path),'A37_entry_sha256':sha(entry),'sealed_r34_index_sha256':sha(index),'sealed_r34_evidence_entries_verified':9,'live_handoffs':checked,'scope':'Scoped review acceptance reconciliation only; no source/runtime/full-cleanup/qualified/stage promotion','next':'Lead selects next separately bounded preparation assignment; no new review checkpoint supplied'}
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
status=S/'STATUS.md';old=status.read_text(encoding='utf-8');note='Acceptance reconciliation: A36/A37 now recorded in all15 ordinary histories. B verified the r34 receipt, exact current hashes, preserved REQ034 prefixes, ordered A36/A37 entries and unchanged sealed r34 evidence. See coordination/r34-acceptance-verified.json. No new review finding or gate change; next separately bounded assignment remains with the lead.\n\n'
status.write_text(old.replace('# S1B review status\n\n','# S1B review status\n\n'+note,1),encoding='utf-8')
print(json.dumps({'live_handoffs_verified':15,'sealed_evidence_entries_unchanged':9,'receipt':str(out),'receipt_sha256':sha(out)},indent=2))
