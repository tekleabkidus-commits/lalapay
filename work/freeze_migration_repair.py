from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[1];entry=ROOT/'work/e004_repair_checkpoint.md'
for p in [ROOT/'delivery/engineering/E00/EXECUTION.md',ROOT/'delivery/engineering/E00/E0.04/EXECUTION.md']:
 with p.open('a',encoding='utf-8') as f:f.write('\n\n'+entry.read_text(encoding='utf-8')+'\n')
out=ROOT/'supervision/requests/S1A/S1A-REQ-013';out.mkdir(exist_ok=False)
names=['application/tooling/migrations/migration_lint.py','application/tooling/migrations/test_migration_lint.py','application/tooling/migrations/README.md','work/e004_repair_checkpoint.md','delivery/engineering/E00/EXECUTION.md','delivery/engineering/E00/E0.04/EXECUTION.md','evidence/e0/resumed/e004-review-repair-positive-cli.json','supervision/SUP-010-FIXTURE-STORE-ENCRYPTION-PROPOSAL.md']
names += [p.relative_to(ROOT).as_posix() for p in (ROOT/'evidence/e0/resumed/commands').glob('*e004-review-repair-*')]
rows=[]
for n in sorted(set(names)):
 p=out/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/n,p);rows.append({'path':n,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
p=out/'files-manifest.json';p.write_bytes((json.dumps({'request':'S1A-REQ-013','at_utc':datetime.now(timezone.utc).isoformat(),'base_request':'S1A-REQ-012','base_manifest_sha256':'5e7d35127e5eb520edc4f99b0a5476941634577b9bf9c4f939c1d046aa63b055','application_changed_files':['tooling/migrations/migration_lint.py','tooling/migrations/test_migration_lint.py','tooling/migrations/README.md'],'files':rows},indent=2)+'\n').encode());print(len(rows),hashlib.sha256(p.read_bytes()).hexdigest())
