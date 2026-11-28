from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil
ROOT=Path(__file__).resolve().parents[2]
entry=ROOT/'work/e003_class_identity_checkpoint.md'
for p in [ROOT/'delivery/engineering/E00/EXECUTION.md',ROOT/'delivery/engineering/E00/E0.03/EXECUTION.md']:
 with p.open('a',encoding='utf-8') as f:f.write('\n\n'+entry.read_text(encoding='utf-8')+'\n')
out=ROOT/'supervision/requests/S1A/S1A-REQ-010';out.mkdir(exist_ok=False)
names=['application/tools/architecture/ArchitectureScanner.php','application/tools/architecture/policy.php','application/tests/Architecture/SecretAccessPathTest.php','work/e003_class_identity_checkpoint.md','evidence/e0/resumed/e003-class-identity-repair.xml','delivery/engineering/E00/EXECUTION.md','delivery/engineering/E00/E0.03/EXECUTION.md']
names += [p.relative_to(ROOT).as_posix() for p in (ROOT/'evidence/e0/resumed/commands').glob('*e003-class-identity-*')]
rows=[]
for n in sorted(names):
 p=out/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/n,p);rows.append({'path':n,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
m={'request':'S1A-REQ-010','at_utc':datetime.now(timezone.utc).isoformat(),'baseline_request':'S1A-REQ-009','baseline_manifest_sha256':'d37b50773cfd5777e8947bcb558a7fe8e18fa01de53f21cc431f72d5d32f69e1','application_changed_files':['tools/architecture/ArchitectureScanner.php','tests/Architecture/SecretAccessPathTest.php'],'files':rows}
p=out/'files-manifest.json';p.write_bytes((json.dumps(m,indent=2)+'\n').encode());print(len(rows),hashlib.sha256(p.read_bytes()).hexdigest())
