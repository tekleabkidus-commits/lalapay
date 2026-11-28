from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
base = Path(__file__).resolve().parent
assert not (base / 'MANIFEST.json').exists(), 'Sealed output already exists; do not rerun'
started = datetime.now(timezone.utc).isoformat()
checked = []
for manifest_name, prefix in [('INPUT-MANIFEST.json', 'inputs'), ('SUPPLEMENT-MANIFEST.json', '')]:
    manifest = json.loads((base / manifest_name).read_text(encoding='utf-8'))
    for entry in manifest['files']:
        path = base / prefix / entry['path']
        data = path.read_bytes()
        assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256'], str(path)
        checked.append(path.relative_to(base).as_posix())
assert len(checked) == 39 and len(set(checked)) == 39
report = base / 'S2B-U0-EXIT-CHALLENGE.md'
text = report.read_text(encoding='utf-8')
links = re.findall(r'\]\(([^)]+)\)', text)
for link in links:
    assert not link.startswith('http')
    assert (base / link).resolve().is_file(), link
checks = json.loads((base / 'READ-ONLY-CHECKS.json').read_text(encoding='utf-8'))
assert len(checks['assessmentAcceptanceIds']) == 20
assert sum(checks['assessmentDeliverableOccurrences'].values()) == 16
assert sum(map(len, checks['namedScreensFromControllingREADMEs'].values())) == 10
assert not checks['backofficeProbeTargetPresent'] and not checks['checkoutProbeTargetPresent']
assert checks['probeRequiresBackofficeArtifactDelta'] and checks['probeRequiresCheckoutArtifactDelta']
result = {'status': 'PASS_SCOPED', 'startedAt': started, 'completedAt': datetime.now(timezone.utc).isoformat(), 'checkedCapturedFiles': len(checked), 'checkedReportLinks': len(links), 'reportSha256': sha256(report.read_bytes()).hexdigest(), 'applicationTestsRun': False, 'browserOrPortsUsed': False, 'scope': 'Assessment capture integrity, structural/source checks and report links. Not a whole-chain rerun, software test or stage acceptance.'}
(base / 'VERIFICATION.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
entries = []
for path in sorted(base.rglob('*')):
    if not path.is_file() or '__pycache__' in path.parts:
        continue
    data = path.read_bytes()
    entries.append({'path': path.relative_to(base).as_posix(), 'bytes': len(data), 'sha256': sha256(data).hexdigest()})
manifest = {'createdAt': datetime.now(timezone.utc).isoformat(), 'scope': 'Bounded U0 assessment challenge; manifest excludes itself.', 'files': entries}
(base / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
for entry in entries:
    data = (base / entry['path']).read_bytes()
    assert len(data) == entry['bytes'] and sha256(data).hexdigest() == entry['sha256']
print(json.dumps({**result, 'sealedFiles': len(entries), 'manifestSha256': sha256((base / 'MANIFEST.json').read_bytes()).hexdigest()}, indent=2))
