from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

own = Path(__file__).resolve().parent
root = own.parents[2]
source = root / 'frontend'
evidence = root / 'delivery/ui/U00/verification/20260908T220612Z'
out = own / 'precheck-001'
manifest_bytes = (evidence / 'INPUT-MANIFEST.json').read_bytes()
sha = lambda b: hashlib.sha256(b).hexdigest()
assert sha(manifest_bytes) == '8ab9d66848629bf99b7b1f3d915c056caec1f6a17e86f41a9af8bb65bd4a782b'
manifest = json.loads(manifest_bytes)
assert not (out / 'CAPTURE-RESULT.json').exists(), 'Use a new immutable precheck identity'
collected, mismatch = {}, []
for relative, expected in manifest.items():
    rel = Path(relative)
    assert not rel.is_absolute() and '..' not in rel.parts
    path = source / rel
    data = path.read_bytes() if path.exists() else None
    actual = sha(data) if data is not None else None
    if actual != expected:
        mismatch.append({'path':relative,'expected':expected,'actual':actual})
    else:
        collected[relative] = data
out.mkdir(parents=True, exist_ok=True)
if not mismatch:
    for relative, data in collected.items():
        dest = out / 'frontend' / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        assert sha(dest.read_bytes()) == manifest[relative]
(out / 'PRODUCER-INPUT-MANIFEST.json').write_bytes(manifest_bytes)
(out / 'PRODUCER-RESULTS.json').write_bytes((evidence / 'RESULTS.json').read_bytes())
result = {'id':'S2B-PRECHECK-001', 'captured_at_utc':datetime.now(timezone.utc).isoformat(),
          'scope':'Previous producer verification code identity only; formal first checkpoint and five execution/current handoff records still pending',
          'producer_input_manifest_sha256':sha(manifest_bytes),'file_count':len(manifest),
          'mismatches':mismatch, 'code_copied':not mismatch,
          'status':'MATCHING_CODE_INPUTS_COPIED_FOR_PRELIMINARY_REVIEW' if not mismatch else 'STALE_DO_NOT_RUN',
          'implementation_acceptance':'NOT_GRANTED', 'tests':'NOT_RUN_BY_S2B'}
(out / 'CAPTURE-RESULT.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
print(json.dumps(result, indent=2))
