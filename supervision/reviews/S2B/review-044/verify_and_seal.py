from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, re, sys

sys.stdout.reconfigure(encoding='utf-8')
base = Path(__file__).resolve().parent
assert not (base / 'MANIFEST.json').exists(), 'Review already sealed; do not rerun'

request = json.loads((base / 'REQUEST-MANIFEST.json').read_text(encoding='utf-8'))
assert request['requestId'] == 'S2A-REQ-044'
assert len(request['files']) == 1226
for entry in request['files']:
    p = base / 'snapshot' / entry['archivePath']
    data = p.read_bytes()
    assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256'], entry['path']

front = json.loads((base / 'FRONTEND-BASELINE.json').read_text(encoding='utf-8'))
assert len(front) == 164
for entry in front:
    p = base / entry['path']
    data = p.read_bytes()
    assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256'], entry['path']

capture = json.loads((base / 'CAPTURE.json').read_text(encoding='utf-8'))
assert capture['requestFiles'] == 1226 and capture['frontendInputs'] == 148 and capture['artifacts'] == 16
commands = json.loads((base / 'independent-commands/RESULT.json').read_text(encoding='utf-8'))
assert commands['status'] == 'PASS_SCOPED' and commands['commandsCompleted'] == 8 and not commands['changed']
work = json.loads((base / 'independent-commands/POST-WORK-IDENTITIES.json').read_text(encoding='utf-8'))
assert work['status'] == 'PASS_SCOPED' and work['checked'] == 164 and not work['changed']

report = base / 'S2B-U0-044.md'
report_text = report.read_text(encoding='utf-8')
links = re.findall(r'\]\(([^)]+)\)', report_text)
for link in links:
    assert not link.startswith(('http://', 'https://'))
    assert (base / link).resolve().is_file(), link

verified = {
    'status': 'PASS_SCOPED',
    'verifiedAt': datetime.now(timezone.utc).isoformat(),
    'requestEntries': 1226,
    'frontendEntries': 164,
    'reportLinks': len(links),
    'applicationTestsRunByVerifier': False,
    'scope': 'Independent review record integrity, request archive hashes, submitted run result, post-run worktree identities and report links. No application rerun by this verifier.',
}
(base / 'VERIFICATION.json').write_text(json.dumps(verified, indent=2) + '\n', encoding='utf-8')

entries = []
for p in sorted(base.rglob('*')):
    if not p.is_file() or p.name == 'MANIFEST.json' or '__pycache__' in p.parts:
        continue
    data = p.read_bytes()
    entries.append({'path': p.relative_to(base).as_posix(), 'bytes': len(data), 'sha256': sha256(data).hexdigest()})
manifest = {'createdAt': datetime.now(timezone.utc).isoformat(), 'scope': 'S2B independent disposition for S2A REQ-044; excludes MANIFEST itself.', 'files': entries}
(base / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
for entry in entries:
    data = (base / entry['path']).read_bytes()
    assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256'], entry['path']
print(json.dumps({**verified, 'sealedFiles': len(entries), 'manifestSha256': sha256((base / 'MANIFEST.json').read_bytes()).hexdigest()}, indent=2))
