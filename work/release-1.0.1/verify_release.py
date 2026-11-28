from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, zipfile

ROOT = Path(__file__).resolve().parents[2]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
before = json.loads((ROOT/'evidence/documentation-1.0.1/before-sha256.json').read_text())
checked = 0
for root, entries in before['roots'].items():
    for rel, digest in entries.items():
        assert sha(ROOT/root/rel) == digest, f'Original drift: {root}/{rel}'
        checked += 1
play = ROOT/'implementation-playbook-1.0.1'
embedded = ROOT/'claude-codex-stage-kit-1.0.1/playbook'
members = [p for p in play.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc']
assert {p.relative_to(play) for p in members} == {p.relative_to(embedded) for p in embedded.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}
for p in members:
    assert sha(p) == sha(embedded/p.relative_to(play)), p
for name in ['LalaPay-Implementation-Playbook-1.0.1','LalaPay-Claude-Codex-Stage-Kit-1.0.1']:
    p=ROOT/'outputs'/f'{name}.zip'
    report=json.loads((ROOT/'outputs'/f'{name}-Verification.json').read_text())
    assert sha(p)==report['sha256']
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(set(z.namelist()))
        assert all(not n.startswith(('/', '\\')) and '..' not in Path(n).parts for n in z.namelist())
result={'result':'PASS','checked_at_utc':datetime.now(timezone.utc).isoformat(),
        'original_files_unchanged':checked,'embedded_playbook_files_identical':len(members),
        'archive_reports':'Both output verification JSON files contain byte-verified members and SHA256.',
        'limits':'Release snapshot before E0 resumption. Live handoffs will continue independently; original 2.1.0 and 1.0.0 assets remain frozen.'}
(ROOT/'evidence/documentation-1.0.1/final-release-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
