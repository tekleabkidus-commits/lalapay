from pathlib import Path
import hashlib,csv,json
ROOT=Path(__file__).resolve().parents[2];C=ROOT/'candidate-documentation-3.0.0';source=ROOT/'application/tooling/baseline/test_e001_literal_acceptance.py'
original=source.read_text(encoding='utf-8');needle="('2.1.0', 160)"
assert original.count(needle)==1
text=original.replace(needle,"('3.0.0', 160)")
header='# Candidate-only adaptation: the expected current library tuple is3.0.0/160.\n# Original E0.01 literal probes remain unchanged; all three negative mechanisms are retained.\n'
p=C/'scripts/test_candidate_literal_acceptance.py';p.write_bytes((header+text).encode())
provenance={'source':'application/tooling/baseline/test_e001_literal_acceptance.py','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'candidate_script':p.relative_to(C).as_posix(),'candidate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'changes':['two-line provenance comment','one explicit expected current library tuple2.1.0/160 to3.0.0/160'],'reason':'Original probe deliberately pins active2.1.0; candidate comparison must identify its own version without changing the active source/tool.'}
(C/'LITERAL-PROBE-PROVENANCE.json').write_bytes((json.dumps(provenance,indent=2)+'\n').encode())
with (C/'PACKAGE-CONTENTS-SHA256.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['path','bytes','sha256'])
 for p in sorted(C.rglob('*')):
  if p.is_file() and p.name!='PACKAGE-CONTENTS-SHA256.csv':w.writerow([p.relative_to(C).as_posix(),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()])
print('Added candidate-specific3 probes; original unchanged.')
