"""Freeze the additive evidence repair; never replace held release archives."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

ROOT=Path(__file__).resolve().parents[2]
target=ROOT/'supervision/requests/S1A/S1A-REQ-002'
target.mkdir(exist_ok=False)
names=['work/release-1.0.1/run.py','work/run_e0.py','work/test_evidence_runners.py',
       'work/release-1.0.1/reconcile_log_hashes.py','evidence/documentation-1.0.1/log-hash-reconciliation.json',
       'delivery/engineering/E00/source-identity.json']
names += [p.relative_to(ROOT).as_posix() for p in (ROOT/'delivery/engineering/E00').rglob('EXECUTION.md')]
audit=json.loads((ROOT/names[4]).read_text())
names += [row[key] for row in audit['records'] for key in ['record','log']]
for directory in ['evidence/documentation-1.0.1/commands','evidence/e0/resumed/commands']:
    names += [p.relative_to(ROOT).as_posix() for p in (ROOT/directory).glob('*raw-log-regression*')]
rows=[]
for name in sorted(set(names)):
    src=ROOT/name; dst=target/name
    dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(src,dst)
    rows.append({'path':name,'bytes':dst.stat().st_size,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()})
manifest={'request':'S1A-REQ-002','at_utc':datetime.now(timezone.utc).isoformat(),
          'root':'C:/Users/Kidus/Documents/ChatGPT/Lapay','branch':'main','HEAD':None,
          'scope':'Additive raw-log repair and seven execution records; no application acceptance requested.',
          'files':rows}
(target/'files-manifest.json').write_bytes((json.dumps(manifest,indent=2)+'\n').encode())
print(len(rows),hashlib.sha256((target/'files-manifest.json').read_bytes()).hexdigest())
