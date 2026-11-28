from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
root = Path(__file__).resolve().parents[4]
out = Path(__file__).resolve().parent
assert root.name == 'Lapay'
assert not (out / 'SUPPLEMENT-MANIFEST.json').exists(), 'One-time capture already exists'
baseline = root / 'supervision/reviews/S2B/review-041'
source_root = 'implementation-playbook-1.0.1/reference/baseline-2.1.0/docs-engineering/frontend/'
entries = []
for rel in [
    'frontend/tools/verify-independence.mjs',
    'frontend/apps/backoffice/src/main.tsx',
    'frontend/apps/iframe-checkout/src/main.tsx',
    'frontend/apps/agent-portal/src/InteractionGallery.tsx',
    'frontend/packages/api-client/src/authority.ts',
    'frontend/packages/api-client/src/intent.ts',
    'frontend/packages/realtime-client/src/index.ts',
    'snapshot/' + source_root + '08-FRONTEND-STATE-MANAGEMENT.md',
    'snapshot/' + source_root + '10-FRONTEND-ACCESSIBILITY-RESPONSIVENESS.md',
]:
    original = baseline / rel
    data = original.read_bytes()
    target = out / 'baseline041' / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    assert not target.exists()
    target.write_bytes(data)
    assert data == original.read_bytes()
    entries.append({'original': original.relative_to(root).as_posix(), 'path': target.relative_to(out).as_posix(), 'bytes': len(data), 'sha256': sha256(data).hexdigest(), 'readScope': 'FULL'})
rel = source_root + '01-FRONTEND-ARCHITECTURE.md'
original = root / rel
data = original.read_bytes()
target = out / 'inputs' / rel
target.parent.mkdir(parents=True, exist_ok=True)
assert not target.exists()
target.write_bytes(data)
assert data == original.read_bytes()
entries.append({'original': rel, 'path': target.relative_to(out).as_posix(), 'bytes': len(data), 'sha256': sha256(data).hexdigest(), 'readScope': 'FULL'})

assessment = (out / 'inputs/delivery/ui/U00/U0-EXIT-ASSESSMENT.md').read_text(encoding='utf-8')
ac_ids = sorted(set(re.findall(r'U0\.0[1-4]-AC0[1-5]', assessment)))
deliverables = {f'D0{i}': len(re.findall(r'^\| D0' + str(i) + r' ', assessment, re.M)) for i in range(1, 5)}
assert len(ac_ids) == 20
assert all(count == 4 for count in deliverables.values())
named = {}
for n in range(1, 5):
    text = (out / f'inputs/implementation-playbook-1.0.1/ui/U00/U0.0{n}/README.md').read_text(encoding='utf-8')
    section = text.split('## Screen and interaction specifications\n', 1)[1].split('## Acceptance scenarios\n', 1)[0]
    named[f'U0.0{n}'] = re.findall(r'^### (.+)$', section, re.M)
assert sum(map(len, named.values())) == 10
office = (out / 'baseline041/frontend/apps/backoffice/src/main.tsx').read_text(encoding='utf-8')
checkout = (out / 'baseline041/frontend/apps/iframe-checkout/src/main.tsx').read_text(encoding='utf-8')
probe = (out / 'baseline041/frontend/tools/verify-independence.mjs').read_text(encoding='utf-8')
checks = {
    'assessmentDeliverableOccurrences': deliverables,
    'assessmentAcceptanceIds': ac_ids,
    'namedScreensFromControllingREADMEs': named,
    'backofficeProbeTargetPresent': 'Consequences before confirmation' in office,
    'checkoutProbeTargetPresent': 'Your payment, clearly explained' in checkout,
    'probeRequiresBackofficeArtifactDelta': "throw new Error('Probe did not change backoffice output')" in probe,
    'probeRequiresCheckoutArtifactDelta': "throw new Error('Checkout version probe did not change artifact')" in probe,
    'interpretation': 'Presence and read-only code checks only. No build, runtime, test or stage pass is asserted.'
}
assert checks['backofficeProbeTargetPresent'] is False
assert checks['checkoutProbeTargetPresent'] is False
assert checks['probeRequiresBackofficeArtifactDelta'] and checks['probeRequiresCheckoutArtifactDelta']
(out / 'SUPPLEMENT-MANIFEST.json').write_text(json.dumps({'capturedAt': datetime.now(timezone.utc).isoformat(), 'files': entries}, indent=2) + '\n', encoding='utf-8')
(out / 'READ-ONLY-CHECKS.json').write_text(json.dumps(checks, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'supplementFiles': len(entries), **checks}, indent=2))
