"""Create a new release workspace; preserve previous releases and execution history."""
from pathlib import Path
import hashlib
import json
import shutil
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'evidence' / 'documentation-1.0.1'
OUT.mkdir(parents=True, exist_ok=True)

def inventory(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}

record = {'recorded_at_utc': datetime.now(timezone.utc).isoformat(), 'roots': {}}
for name in ['documentation', 'implementation-playbook-1.0.0', 'claude-codex-stage-kit-1.0.0', 'outputs', 'evidence/e0', 'reviews']:
    record['roots'][name] = inventory(ROOT / name)
target = OUT / 'before-sha256.json'
if target.exists():
    raise SystemExit('Preservation snapshot already exists; inspect before resuming')
target.write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
for stem in ['implementation-playbook', 'claude-codex-stage-kit']:
    shutil.copytree(ROOT / f'{stem}-1.0.0', ROOT / f'{stem}-1.0.1', ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
kit = ROOT / 'claude-codex-stage-kit-1.0.1'
shutil.copytree(ROOT / 'reviews', kit / 'reviews')
shutil.copytree(ROOT / 'evidence/e0', kit / 'execution-evidence/e0')
print('Copied new 1.0.1 workspaces and all existing live records; previous versions unchanged.')
