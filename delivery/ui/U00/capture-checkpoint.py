"""Create a new immutable S2A checkpoint; fails instead of overwriting a request."""
from pathlib import Path
import datetime,hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'delivery/ui/U00';REQ=ROOT/'supervision/requests/S2A/S2A-REQ-001'
REQ.mkdir(parents=True,exist_ok=False)
verification=json.loads((OUT/'LATEST-VERIFICATION.json').read_text(encoding='utf-8'));run=verification['run']
source_manifest=json.loads((OUT/'U0.01/inventory-validation.json').read_text(encoding='utf-8'))['inputManifest']
selected=set()
for folder in ['frontend','delivery/ui/U00','claude-codex-stage-kit-1.0.1/ui/U00','implementation-playbook-1.0.1/ui/U00']:
    for p in (ROOT/folder).rglob('*'):
        if not p.is_file() or any(part in p.parts for part in ['node_modules','.verification','test-results','playwright-report','__pycache__']):continue
        relative=p.relative_to(ROOT).as_posix()
        if '/verification/' in relative and f'/verification/{run}/' not in relative:continue
        selected.add(p)
for item in source_manifest:
    p=ROOT/item['path']
    if p.is_file():selected.add(p)
for name in ['supervision/SUP-007-REFERENCE-ADOPTION.md','supervision/PARALLEL-WORKSTREAMS.md','supervision/DOCUMENTATION-POLICY.md','supervision/IMPLEMENTER-INSTRUCTIONS.md','supervision/CHECKPOINT-TEMPLATE.md','supervision/SUPERVISOR-RUNBOOK.md']:
    selected.add(ROOT/name)
rows=[]
for p in sorted(selected):
    rel=p.relative_to(ROOT);dest=REQ/'snapshot'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
    data=dest.read_bytes();rows.append({'path':rel.as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
manifest={'requestId':'S2A-REQ-001','createdAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'repository':str(ROOT),'commit':None,'scope':'U0 first source-preparation checkpoint; no integration or gate acceptance','planning':'1.0.1','sourceRelease':'2.1.0','testedRun':run,'snapshotRoot':'snapshot','files':rows,'excluded':['Dependencies/node_modules','Isolated .verification scratch copies','Prior verification run folders (retained live; final portable run included)','Playwright traces from exploratory failure (failure log included)']}
path=REQ/'SNAPSHOT-MANIFEST.json';path.write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
identity=hashlib.sha256(path.read_bytes()).hexdigest()
(REQ/'IDENTITY.txt').write_text(identity+'  SNAPSHOT-MANIFEST.json\n',encoding='utf-8')
print(json.dumps({'request':'S2A-REQ-001','files':len(rows),'manifestSha256':identity,'path':str(path),'testedRun':run}))
