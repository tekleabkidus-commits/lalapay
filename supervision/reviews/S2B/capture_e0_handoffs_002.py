from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

own = Path(__file__).resolve().parent
root = own.parents[2]
source = root / 'supervision/requests/S1A/S1A-REQ-005'
out = own / 'handoff-002'
sha = lambda b: hashlib.sha256(b).hexdigest()
manifest_bytes = (source / 'files-manifest.json').read_bytes()
assert sha(manifest_bytes) == '8adbe0b7a5d26829c410bacd92e1fa0e39f7f6ccda9d07ba88a342243a11867e'
manifest = json.loads(manifest_bytes)
out.mkdir(parents=True, exist_ok=True)
assert not (out / 'INPUT-VERIFICATION.json').exists(), 'Preserve old result; use new identity'
rows = []
handoffs = []
for row in manifest['files']:
    rel = Path(row['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    data = (source / rel).read_bytes()
    assert len(data) == row['bytes'] and sha(data) == row['sha256'], row['path']
    rows.append({'path': row['path'], 'sha256': sha(data), 'bytes': len(data)})
    if row['path'].startswith('delivery/engineering/') or row['path'].endswith('/CATALOG.json'):
        dest = out / 'inputs/REQ-005' / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    if row['path'].endswith('/EXECUTION.md'):
        for number, line in enumerate(data.decode('utf-8').splitlines(), 1):
            if '.ui_handoff[' in line and line.startswith('| E0.'):
                cols = [col.strip() for col in line.strip('|').split('|')]
                assert len(cols) == 5, line
                handoffs.append(dict(zip(('id','obligation','producer_status','owner_consumer','closure_evidence'), cols)) | {'path': row['path'], 'line': number})
assert len(handoffs) == 12 and len({x['id'] for x in handoffs}) == 12
(out / 'inputs/REQ-005/files-manifest.json').write_bytes(manifest_bytes)
extra = []
for rel in ('supervision/SUP-007-REFERENCE-ADOPTION.md', 'supervision/CONTROL.json',
            'supervision/reviews/S1B/retest-005/S1B-DOC-005.md'):
    data = (root / rel).read_bytes()
    dest = out / 'inputs' / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    extra.append({'path': rel, 'sha256': sha(data), 'bytes': len(data)})
(out / 'E0-UI-HANDOFFS.json').write_text(json.dumps(handoffs, indent=2) + '\n', encoding='utf-8')
result = {'id':'S2B-HANDOFF-002', 'captured_at_utc':datetime.now(timezone.utc).isoformat(),
          'producer_manifest_sha256':sha(manifest_bytes), 'verified_req005_files': rows,
          'additional_inputs':extra, 'handoff_count':len(handoffs),
          'result':'PASS_INPUT_IDENTITIES_AND_HANDOFF_EXTRACTION_ONLY',
          'application_test_status':'NOT_RUN', 'integration_acceptance':'NOT_GRANTED'}
(out / 'INPUT-VERIFICATION.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'files':len(rows), 'handoffs':len(handoffs),'result':result['result'],'timestamp':result['captured_at_utc']}))
