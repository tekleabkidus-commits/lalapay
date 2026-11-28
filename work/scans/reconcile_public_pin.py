"""Preserve and prove a scanner hit is an approved public source checksum, then retain values in record form."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json
ROOT=Path(__file__).resolve().parents[2];OUT=Path(__file__).resolve().parent/'public-pin-finding';OUT.mkdir()
path=ROOT/'application/docs/governance/secret-contract-source-pins.json';before=path.read_bytes();obj=json.loads(before)
assert isinstance(obj['sources'],dict) and len(obj['sources'])==5
catalog={r['path']:r for r in csv.DictReader((ROOT/'implementation-playbook-1.0.1/PACKAGE-CONTENTS-SHA256.csv').open(encoding='utf-8-sig'))}
proof=[]
for name,digest in obj['sources'].items():
    original=ROOT/'documentation/docs-engineering'/name
    rel='reference/baseline-2.1.0/docs-engineering/'+name
    actual=hashlib.sha256(original.read_bytes()).hexdigest()
    assert actual==digest==catalog[rel]['sha256']
    proof.append({'source':name,'matches_original_source':True,'matches_approved_inventory':True})
(OUT/'before.json').write_bytes(before)
replacement={'schema_version':2,'source_release':obj['source_release'],
    'sources':[{'path':name,'sha256':digest} for name,digest in obj['sources'].items()]}
after=(json.dumps(replacement,indent=2)+'\n').encode()
assert {r['path']:r['sha256'] for r in replacement['sources']}==obj['sources']
path.write_bytes(after);(OUT/'after.json').write_bytes(after)
record={'at_utc':datetime.now(timezone.utc).isoformat(),'classification':'VERIFIED_PUBLIC_SOURCE_CHECKSUM_FALSE_POSITIVE',
    'scanner_rule':'generic-api-key','original_location':'application/docs/governance/secret-contract-source-pins.json:6',
    'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':hashlib.sha256(after).hexdigest(),
    'all_five_source_values_preserved':True,'proof':proof,
    'action':'Represent path/hash pairs as records. No scanner rule, allowlist, ignore fingerprint or source2.1.0 content changed.',
    'credential_finding':False,'rotation':'NOT_APPLICABLE: value is exact independently pinned document digest, not issued secret material'}
(OUT/'classification.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'classification':record['classification'],'source_values_verified':len(proof),'representation_updated':True}))
