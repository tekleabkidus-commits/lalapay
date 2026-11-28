from pathlib import Path
import json,hashlib,difflib
own=Path(__file__).resolve().parent;out=own/'retest-003';work=out/'frontend';prior=own/'review-001/reproduction'
for d in ['reviewer-harness','reviewer-tests']:(work/d).mkdir()
for name in ['index.html','vite.config.ts']:(work/'reviewer-harness'/name).write_bytes((prior/name).read_bytes())
body=(prior/'main.tsx').read_text(encoding='utf-8');updated=body.replace('<DangerousDialog open={open}', '<DangerousDialog reviewedContextId={`reviewer-preview-${version}`} open={open}')
assert updated!=body and updated.count('reviewedContextId')==1
(work/'reviewer-harness/main.tsx').write_text(updated,encoding='utf-8')
(out/'REPRODUCTION-ADAPTER.diff').write_text(''.join(difflib.unified_diff(body.splitlines(True),updated.splitlines(True),fromfile='BASE/reproduction/main.tsx',tofile='RETEST/reviewer-harness/main.tsx')),encoding='utf-8')
test=(prior/'findings.spec.ts').read_text(encoding='utf-8').replace('F02-stale-affirmation.png','F02-reaffirmation-cleared.png')
(work/'reviewer-tests/findings.spec.ts').write_text(test,encoding='utf-8')
(work/'reviewer.playwright.config.ts').write_bytes((prior/'reviewer.playwright.config.ts').read_bytes())
manifest=json.loads((out/'CAPTURE-RESULT.json').read_text(encoding='utf-8'))
records=[r for r in manifest['files'] if r['path'].endswith(('EXECUTION.md','SESSION-HANDOFF.md')) and (r['path'].startswith('delivery/ui/U00/') and r['path'].count('/') in [4,5] or r['path'].startswith('claude-codex-stage-kit-1.0.1/ui/U00/'))]
# Explicit ten current record paths, independent of deeper repair execution files.
records=[];appends=[]
for child in ['', 'U0.01','U0.02','U0.03','U0.04']:
 for family,name in [('delivery/ui/U00','EXECUTION.md'),('claude-codex-stage-kit-1.0.1/ui/U00','SESSION-HANDOFF.md')]:
  rel=Path(family)/child/name;old=own/'review-002/snapshot'/rel;new=out/'snapshot'/rel
  a=old.read_bytes();b=new.read_bytes();assert b.startswith(a),rel
  records.append({'path':rel.as_posix(),'prefix_preserved':True,'base_sha256':hashlib.sha256(a).hexdigest(),'current_sha256':hashlib.sha256(b).hexdigest()})
  appends.append(str(rel)+'\n'+b[len(a):].decode('utf-8'))
(out/'RECORD-APPEND-VERIFICATION.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
(out/'CURRENT-APPENDS.md').write_text('\n\n'.join(appends),encoding='utf-8')
print(json.dumps({'record_prefixes_verified':len(records),'reproduction_change':'Only required context identity prop and screenshot output name; original assertions unchanged'},indent=2))
