from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
own=Path(__file__).resolve().parent;out=own/'review-001';work=own/'precheck-001/frontend'
sha=lambda b:hashlib.sha256(b).hexdigest()
assert not (out/'REPORT-MANIFEST.json').exists()
for folder in ['evidence','reproduction']:(out/folder).mkdir(exist_ok=True)
for name in ['F01-support-390.png','F01-error-link-390.png','F02-stale-affirmation.png','results.json']:
 shutil.copyfile(work.parent/'delivery/ui/U00/reviewer-findings'/name,out/'evidence'/name)
shutil.copyfile(own/'review-002/independent-commands/findings-regressions.log',out/'evidence/findings-regressions.log')
for source,name in [('reviewer-harness/main.tsx','main.tsx'),('reviewer-harness/index.html','index.html'),('reviewer-harness/vite.config.ts','vite.config.ts'),('reviewer-tests/findings.spec.ts','findings.spec.ts'),('reviewer.playwright.config.ts','reviewer.playwright.config.ts')]:shutil.copyfile(work/source,out/'reproduction'/name)
selected=[p for p in out.rglob('*') if p.is_file() and 'snapshot' not in p.relative_to(out).parts]
selected += [own/'review-002'/p for p in ['CAPTURE-RESULT.json','SNAPSHOT-MANIFEST.json','S2A-REQ-002.md','MAPPING-VERIFICATION.json']]
selected += list((own/'review-002/independent-commands').glob('*'))
selected += [own/'precheck-001/INDEPENDENT-CHECKS.json',own/'precheck-001/npm-ci.log']
selected += list((own/'precheck-001/independent-commands').glob('*'))
selected += [p for p in (own/'precheck-001/delivery/ui/U00').rglob('*') if p.is_file() and 'reviewer-findings' not in p.parts]
selected += [own/n for n in ['capture_formal_review_001.py','capture_supplement_002.py','inspect_review_records.py','verify_supplement_mapping.py','run_review_additions.py','freeze_ui_review_001.py']]
rows=[{'path':p.relative_to(own).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(set(selected))]
record={'report':'S2B-UI-001','created_at_utc':datetime.now(timezone.utc).isoformat(),'result':'CHANGES_REQUESTED','findings':['S2B-UI-001-F01','S2B-UI-001-F02'],'base_manifest':'fa9a1b0ced8cfb5d4877b97d4754bc51b276caaf0b0b869f67bf4b9a911139ef','supplement_manifest':'df176a085c9f6ccbffa30a9fb765f6e9b206d833ebc2637dda13a7a6e831ef0a','files':rows}
(out/'REPORT-MANIFEST.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
handoff=own/'handoff-002';assert not (handoff/'REPORT-MANIFEST.json').exists()
hr=[{'path':p.relative_to(handoff).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(handoff.rglob('*')) if p.is_file()]
(handoff/'REPORT-MANIFEST.json').write_text(json.dumps({'created_at_utc':datetime.now(timezone.utc).isoformat(),'report':'S2B-HANDOFF-002','files':hr},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'ui_report_sha256':sha((out/'S2B-UI-001.md').read_bytes()),'ui_manifest_sha256':sha((out/'REPORT-MANIFEST.json').read_bytes()),'evidence_files':len(rows),'handoff_manifest_sha256':sha((handoff/'REPORT-MANIFEST.json').read_bytes())},indent=2))
