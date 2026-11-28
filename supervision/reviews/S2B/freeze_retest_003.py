from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
own=Path(__file__).resolve().parent;out=own/'retest-003';sha=lambda b:hashlib.sha256(b).hexdigest()
assert not (out/'REPORT-MANIFEST.json').exists()
files=[p for p in out.rglob('*') if p.is_file() and not any(x in p.relative_to(out).parts for x in ['snapshot','frontend'])]
for rel in ['reviewer-harness/main.tsx','reviewer-harness/index.html','reviewer-harness/vite.config.ts','reviewer-tests/findings.spec.ts','reviewer.playwright.config.ts']:files.append(out/'frontend'/rel)
files += [own/n for n in ['prepare_retest_003.py','capture_repair_003.py','prepare_retest_reproductions.py','run_retest_003.py','freeze_retest_003.py']]
rows=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(set(files))]
result={'report':'S2B-UI-003','created_at_utc':datetime.now(timezone.utc).isoformat(),'result':'PASS_SCOPED','closed_findings':['S2B-UI-001-F01','S2B-UI-001-F02'],'stage_acceptance':'NOT_GRANTED','request_manifest_sha256':'8b47d653b450f518a8874f2c369026689475370f6d4419f801f20d45da382c6b','files':rows}
(out/'REPORT-MANIFEST.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
verification=[]
for m,base in [(out/'REPORT-MANIFEST.json',own),(own/'review-001/REPORT-MANIFEST.json',own),(own/'handoff-002/REPORT-MANIFEST.json',own/'handoff-002')]:
 d=json.loads(m.read_text(encoding='utf-8'));bad=[r['path'] for r in d['files'] if sha((base/r['path']).read_bytes())!=r['sha256']]
 verification.append({'manifest':m.relative_to(own).as_posix(),'manifest_sha256':sha(m.read_bytes()),'files':len(d['files']),'mismatches':bad});assert not bad
# Reverify captured repair input bytes after all review work.
request=json.loads((out/'SNAPSHOT-MANIFEST.json').read_text(encoding='utf-8'));bad=[r['path'] for r in request['files'] if sha((out/'snapshot'/r['path']).read_bytes())!=r['sha256']];assert not bad
record={'created_at_utc':datetime.now(timezone.utc).isoformat(),'reports':verification,'repair_input_files_reverified':len(request['files']),'repair_input_mismatches':bad}
(own/'FINAL-EVIDENCE-VERIFICATION-UI003.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'report_sha256':sha((out/'S2B-UI-003.md').read_bytes()),'manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'evidence_files':len(rows),'verification':record},indent=2))
