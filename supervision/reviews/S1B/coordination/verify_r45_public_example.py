from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
D=Path(__file__).resolve().parent;B=D.parent;P=B.parents[2];sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=P/'work/application-errors-repair/public-example/PROVENANCE.json';assert sha(receipt)=='92b724ae56ba0766db79ab9e34600b493c38e6027d7783ab67cbe572a578cb5b';r=json.loads(receipt.read_text())
pin='464604db82e6fb659097ace370e64441101db982e30ed824e3771f8ed3faa433';q=P/'supervision/requests/S1A/S1A-REQ-016';assert sha(q/'files-manifest.json')=='6f72e58db56132f2f2da33b0ade4b2958faa7c6ee1d4a884be9a6704fcc3b480'
m={x['path']:x for x in json.loads((q/'files-manifest.json').read_text())['files']};assert m['application/.env.example']['sha256']==pin and m['application/.env.example']['bytes']==202
for key in ('recovered_from','independent_B016_copy','current_example_matches','supplement'):
 row=r[key];assert row['sha256']==pin and sha(P/row['path'])==pin and (P/row['path']).stat().st_size==202
for row in r['actual_20260909T030632_before_after_inventories']:
 assert m[row['path']]['sha256']==row['sha256'] and sha(q/row['path'])==row['sha256']==sha(P/row['path'])
 assert json.loads((q/row['path']).read_text())['.env.example']==pin
target=D/'r45-public-example';assert not target.exists();target.mkdir();shutil.copy2(receipt,target/'PROVENANCE.json');shutil.copy2(P/r['supplement']['path'],target/'.env.example')
index=B/'REVIEW-INDEX-20260909T2002.json';assert sha(index)=='0d5df8fd42a289217a77e84b0f7aa0b80371f773930e8dfeab297a287581712c'
for row in json.loads(index.read_text())['reports_and_evidence']:assert sha(B/row['path'])==row['sha256']
e=json.loads((B/'r45/REVIEW-EVIDENCE-SHA256.json').read_text());assert len(e['files'])==51 and all(sha(B/'r45'/x['path'])==x['sha256'] for x in e['files'])
out=D/'r45-public-example-verified.json';assert not out.exists();out.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'receipt_sha256':sha(receipt),'public_example_sha256':pin,'public_example_bytes':202,'immutable016_and_B016_and_contemporaneous0306_maps_match':True,'sealed_r45_evidence_preserved':51,'qualification':r['qualification'],'finding_status':'APP045-F02 remains OPEN pending separately frozen complete-input/fail-closed-test repair and retest; supplemental provenance does not prove045 execution-time capture. APP045-F01 unchanged.','scope':'Only named public example and its historical metadata verified. No broad016 sweep, other environment file, source/candidate mutation or suite rerun.'},indent=2)+'\n',encoding='utf-8')
status=B/'STATUS.md';old=status.read_text();note='Public-example supplement independently verified: coordination/r45-public-example-verified.json SHA256 '+sha(out)+'.202-byte public example matches immutable016, B016 and both contemporaneous03:06 E0 inventories. This does not reconstruct missing045-time capture or close APP045-F02; complete-input/fail-closed test repair and retest remain required. All51 sealed r45 evidence entries remain intact.\n\n';status.write_text('# S1B review status\n\n'+note+old.removeprefix('# S1B review status\n\n'),encoding='utf-8')
print(json.dumps({'proof_sha256':sha(out),'public_example_sha256':pin,'r45_evidence_preserved':51,'findings':'APP045-F01/F02 OPEN'}))
