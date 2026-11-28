from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-012';old=P/'supervision/requests/S1A/S1A-REQ-011'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for p in sorted((S/'delivery/engineering/E00').rglob('EXECUTION.md')):
 rel=p.relative_to(S);q=old/rel;assert p.read_bytes().startswith(q.read_bytes())
 rows.append({'path':rel.as_posix(),'prior_sha256':sha(q),'current_sha256':sha(p),'has_A10_append':'## E0-CHG-A10' in p.read_text(encoding='utf-8'),'unchanged':p.read_bytes()==q.read_bytes()})
assert len(rows)==7
prov=json.loads((R/'application/tooling/migrations/provenance.json').read_text())
original=Path(prov['source_proposal'])
for n,h in prov['original_hashes'].items():assert sha(original/n)==h
assert len(prov['original_hashes'])==17
# These live original reads verify only preservation of explicitly recorded historical IDs.
(R/'supplement.json').write_text(json.dumps({'execution_prefixes':rows,'17_recorded_inherited_artifacts_preserved':True,'original_reference':prov['source_proposal'],'scope':'Original Temp artifact identity preservation only, never substitute for immutable review application'},indent=2)+'\n',encoding='utf-8')
print('Seven execution prefixes and17 inherited original identities verified')
