"""Append a dated evidence index; never replace earlier review identities."""
import hashlib,json
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reports=['S1B-REV-001.md','S1B-REV-002.md','S1B-REV-003.md','S1B-REV-005.md','req-003/e001/S1B-E001-003.md','req-003/e002-runtime/S1B-E002-RUN-003.md','req-003/e002-guards/S1B-E002-SEM-003.md','req-006/S1B-E003-006.md','r7/S1B-E001-007.md','retest-002/logs/S1B-F01-RETEST-002.md','retest-002/execution-docs/S1B-DOC-002.md','retest-005/S1B-DOC-005.md']
for base,excluded in [('req-003/e002-guards',{'dependency'}),('req-006',{'project','temp','composer-home','composer-cache','xdg-cache','xdg-config'}),('r7',{'w','t'})]:
    d=ROOT/base;target=d/'REVIEW-EVIDENCE-SHA256.json'
    assert not target.exists()
    rows=[]
    for p in sorted(d.rglob('*')):
        if p.is_file() and p.relative_to(d).parts[0] not in excluded:
            rows.append({'path':p.relative_to(d).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
    target.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'scope':base,'excluded_trees':sorted(excluded),'files':rows},indent=2),encoding='utf-8')
index=ROOT/'REVIEW-INDEX-20260909T0139.json';assert not index.exists()
rows=[{'path':r,'sha256':sha(ROOT/r)} for r in reports]
for r in ['req-003/e002-guards/REVIEW-EVIDENCE-SHA256.json','req-006/REVIEW-EVIDENCE-SHA256.json','r7/REVIEW-EVIDENCE-SHA256.json']:
    rows.append({'path':r,'sha256':sha(ROOT/r)})
index.write_text(json.dumps({'at_utc':datetime.now(timezone.utc).isoformat(),'reviewer_thread':'01a082e3-caf3-73c0-a346-faeba32c9d67','source_release':'2.1.0','reference_adoption':'SUP-007 bounded scope','reports_and_evidence_manifests':rows,'closed_findings':['S1B-PKG-001-F01','S1B-DOC-002-F01','S1B-DOC-002-F02','SUP-R001','S1B-E001-003-F01','S1B-E001-003-F02'],'open_findings':['S1B-E002-RUN-003-F01','S1B-E002-SEM-003-F01','S1B-E002-SEM-003-F02','S1B-E002-SEM-003-F03','S1B-E003-006-F01'],'stage_acceptance':'NOT_GRANTED'},indent=2),encoding='utf-8')
print(json.dumps({'index':str(index),'sha256':sha(index),'reports_and_manifests':len(rows)},indent=2))
